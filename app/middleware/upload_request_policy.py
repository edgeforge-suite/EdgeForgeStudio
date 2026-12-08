"""Request bounds for Studio multipart uploads and XML inspection."""

from __future__ import annotations

import json

from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from starlette._utils import get_route_path
from starlette.datastructures import Headers
from starlette.types import ASGIApp, Message, Receive, Scope, Send

from app.paths import TEMPLATE_DIR
from app.services.upload_limits import (
    max_inspection_bytes,
    multipart_request_limit_bytes,
    upload_request_too_large_message,
)

_PROTECTED_UPLOAD_PATHS = {
    "/upstream/ingest-file": {"format": "json"},
    "/project/open": {"format": "html", "back_href": "/", "back_label": "Project Setup"},
    "/knowledge/upload": {"format": "html", "back_href": "/knowledge", "back_label": "Knowledge Workspace"},
}
_XML_INSPECTION_PATHS = {"/upstream/edge-contract/inspect", "/downstream/edge-contract/inspect"}
_TEMPLATES = Jinja2Templates(directory=TEMPLATE_DIR)


class _RequestLimitExceeded(Exception):
    """Private signal used only to stop a chunked request before route handling."""


def _is_valid_multipart(content_type: str | None) -> bool:
    if not content_type:
        return False
    parts = [part.strip() for part in content_type.split(";")]
    if not parts or parts[0].lower() != "multipart/form-data":
        return False
    for part in parts[1:]:
        name, separator, value = part.partition("=")
        if separator and name.strip().lower() == "boundary" and value.strip().strip('"'):
            return True
    return False


def _parse_content_length(headers: Headers) -> int | None:
    values = headers.getlist("content-length")
    if not values:
        return None
    if len(values) != 1:
        raise ValueError
    raw = values[0].strip()
    if not raw or not raw.isascii() or not raw.isdecimal():
        raise ValueError
    return int(raw)


def upload_rejected_response(
    *,
    path: str,
    status_code: int,
    message: str,
) -> HTMLResponse:
    """Build a session-free HTML rejection page for form upload routes."""
    endpoint = _PROTECTED_UPLOAD_PATHS[path]
    content = _TEMPLATES.get_template("errors/upload_rejected.html").render(
        status_code=status_code,
        message=message,
        back_href=endpoint["back_href"],
        back_label=endpoint["back_label"],
    )
    return HTMLResponse(content, status_code=status_code)


async def _send_rejection(
    *,
    path: str,
    status_code: int,
    message: str,
    send: Send,
) -> None:
    if path in _XML_INSPECTION_PATHS or _PROTECTED_UPLOAD_PATHS[path]["format"] == "json":
        body = json.dumps({"ok": False, "error": message}, separators=(",", ":")).encode("utf-8")
        content_type = b"application/json; charset=utf-8"
    else:
        body = upload_rejected_response(
            path=path,
            status_code=status_code,
            message=message,
        ).body
        content_type = b"text/html; charset=utf-8"

    await send(
        {
            "type": "http.response.start",
            "status": status_code,
            "headers": [
                (b"content-type", content_type),
                (b"content-length", str(len(body)).encode("ascii")),
            ],
        }
    )
    await send({"type": "http.response.body", "body": body})


class UploadRequestPolicyMiddleware:
    """Bound protected multipart envelopes before request context or route parsing."""

    def __init__(self, app: ASGIApp) -> None:
        self.app = app

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] != "http" or scope["method"].upper() != "POST":
            await self.app(scope, receive, send)
            return

        path = scope["path"]
        if path not in _PROTECTED_UPLOAD_PATHS:
            await self.app(scope, receive, send)
            return

        headers = Headers(scope=scope)
        if not _is_valid_multipart(headers.get("content-type")):
            await _send_rejection(
                path=path,
                status_code=415,
                message="Upload request must use multipart/form-data.",
                send=send,
            )
            return

        request_limit = multipart_request_limit_bytes()
        try:
            content_length = _parse_content_length(headers)
        except ValueError:
            await _send_rejection(
                path=path,
                status_code=400,
                message="Upload request has an invalid Content-Length header.",
                send=send,
            )
            return

        if content_length is not None and content_length > request_limit:
            await _send_rejection(
                path=path,
                status_code=413,
                message=upload_request_too_large_message(request_limit),
                send=send,
            )
            return

        received = 0
        limit_exceeded = False
        buffered_response: list[Message] = []

        async def limited_receive() -> Message:
            nonlocal limit_exceeded, received
            message = await receive()
            if message["type"] == "http.request":
                received += len(message.get("body", b""))
                if received > request_limit:
                    limit_exceeded = True
                    raise _RequestLimitExceeded
            return message

        async def buffered_send(message: Message) -> None:
            buffered_response.append(message)

        try:
            await self.app(scope, limited_receive, buffered_send)
        except _RequestLimitExceeded:
            limit_exceeded = True

        if limit_exceeded:
            await _send_rejection(
                path=path,
                status_code=413,
                message=upload_request_too_large_message(request_limit),
                send=send,
            )
            return

        for message in buffered_response:
            await send(message)


class InspectionRequestLimitMiddleware:
    """Bound JSON before route parsing, inside shared-mode CSRF and concurrency controls."""

    def __init__(self, app: ASGIApp) -> None:
        self.app = app

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] != "http" or scope["method"] != "POST":
            await self.app(scope, receive, send)
            return
        path = get_route_path(scope)
        if path not in _XML_INSPECTION_PATHS:
            await self.app(scope, receive, send)
            return

        request_limit = max_inspection_bytes()
        size_error = f"Inspection request exceeds the {request_limit}-byte limit."
        try:
            content_length = _parse_content_length(Headers(scope=scope))
        except ValueError:
            await _send_rejection(path=path, status_code=400, message="Invalid Content-Length header.", send=send)
            return
        if content_length is not None and content_length > request_limit:
            await _send_rejection(path=path, status_code=413, message=size_error, send=send)
            return

        # Read at most the cap before JSON decoding. Replay a bounded body so
        # downstream exception handlers cannot turn an over-limit read into a 500.
        body = bytearray()
        while True:
            message = await receive()
            if message["type"] == "http.disconnect":
                return
            chunk = message.get("body", b"")
            if len(body) + len(chunk) > request_limit:
                await _send_rejection(path=path, status_code=413, message=size_error, send=send)
                return
            body.extend(chunk)
            if not message.get("more_body", False):
                break

        delivered = False

        async def inspection_receive() -> Message:
            nonlocal delivered
            if delivered:
                return await receive()
            delivered = True
            return {"type": "http.request", "body": bytes(body), "more_body": False}

        await self.app(scope, inspection_receive, send)
