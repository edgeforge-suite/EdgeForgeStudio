# ruff: noqa: UP031 -- retain the prototype validator and its diagnostic formatting.
r"""Content checks for a guide lab file (EdgeForge Guide, Phase 0.1).

usage: python3 -I labcheck.py src/lab1.json        # prints every problem; exit status 1 if there is one
build.py runs the same checks first and writes nothing when one fails.

What is checked, in plain terms:
- Structure. Every object has exactly its listed fields, with the right types. Unknown, missing, mistyped or
  duplicated fields are errors.
- Placeholders. {{KEY}} must name a text Setup value or a derived value, wherever it appears: commands, formatted
  text and derived values. Anything else that looks like a placeholder ({{key}}, {{ KEY }}, a lone {{ or }}) is an
  error. Derived values may not refer to themselves, directly or through others.
- Formatted text (steps, causes, "Before you start"). The only formatting is `code`, **bold** and {{KEY}}.
  Outside `code`, the characters * _ [ ] < > # | ~ \ are rejected, because they are Markdown or HTML this format
  does not support; an unmatched ` or ** is rejected too. Inside `code`, everything except a placeholder is
  shown literally, by design.
- Plain text (titles, labels, help, sources). Shown exactly as written. ` ** {{ and }} are rejected, because they
  would appear as stray characters.
- Commands. Each box has a mode. "chained": every line but the last ends with " &&", so the box stops at the
  first failure. "separate": independent lines; none may change directory or end with && or a backslash.
  "plain": one value pasted into a Studio field. No line may contain a delete command (rm).
- Dependencies. Each step lists the Setup values and the earlier steps its result relies on ("needs"). Every
  Setup value a step shows, directly or through a derived value, must be listed; extra ones are allowed.
"""

import json
import re
import sys

TOKEN = re.compile(r"\{\{([A-Z][A-Z0-9_]*)\}\}")
KEYNAME = re.compile(r"^[A-Z][A-Z0-9_]*$")
BOLD = re.compile(r"\*\*([^*]+)\*\*")
CONTROL = re.compile(r"[\x00-\x1f\x7f]")
RESERVED = "*_[]<>#|~\\"
DELETE = re.compile(r"(^|[;&|({]\s*|\bsudo\s+)rm(\s|$)")
MODES = ("chained", "separate", "plain")
TYPE_NAMES = {
    str: "text",
    int: "a whole number",
    list: "a list",
    dict: "an object",
    bool: "true or false",
}


class DuplicateKey(ValueError):
    pass


def _no_duplicates(pairs):
    seen = {}
    for k, v in pairs:
        if k in seen:
            raise DuplicateKey("duplicate field %r" % k)
        seen[k] = v
    return seen


def load(path):
    """Read a lab file. Returns (data, problems); data is None if the file isn't valid JSON."""
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f, object_pairs_hook=_no_duplicates), []
    except (ValueError, OSError) as e:
        return None, ["%s: not a valid lab file: %s" % (path, e)]


class Checker:
    def __init__(self, data):
        self.data, self.problems = data, []

    def bad(self, where, msg):
        self.problems.append("%s: %s" % (where, msg))

    # ---- structure
    def fields(self, obj, where, required, optional=None):
        """True if obj is an object with exactly these fields; types are checked per field."""
        optional = optional or {}
        if not isinstance(obj, dict):
            self.bad(where, "must be an object")
            return False
        ok = True
        for k in obj:
            if k not in required and k not in optional:
                self.bad(where, "unknown field %r" % k)
                ok = False
        for k in required:
            if k not in obj:
                self.bad(where, "missing field %r" % k)
                ok = False
        for k, t in list(required.items()) + list(optional.items()):
            if (
                k in obj
                and not isinstance(obj[k], t)
                or (t is int and isinstance(obj.get(k), bool))
            ):
                self.bad(
                    "%s.%s" % (where, k), "must be %s" % TYPE_NAMES.get(t, "text or an object")
                )
                ok = False
        return ok

    def text_list(self, value, where, kind, allow_empty=False):
        if not isinstance(value, list) or (not value and not allow_empty):
            self.bad(where, "must be a list" + ("" if allow_empty else " with at least one item"))
            return set()
        used = set()
        for i, t in enumerate(value):
            used |= kind(t, "%s[%d]" % (where, i))
        return used

    # ---- placeholders
    def placeholders(self, s, where):
        used = set()
        for k in TOKEN.findall(s):
            if k in self.choice_keys:
                self.bad(where, "{{%s}} is a choice, not a value to show" % k)
            elif k not in self.known:
                self.bad(where, "unknown placeholder {{%s}}" % k)
            else:
                used.add(k)
        rest = TOKEN.sub("", s)
        if "{{" in rest or "}}" in rest:
            self.bad(where, "malformed placeholder; write {{KEY}} with a known capitalized KEY")
        return used

    # ---- text kinds
    def basic(self, s, where):
        if not isinstance(s, str) or not s.strip():
            self.bad(where, "must be non-empty text")
            return False
        if CONTROL.search(s):
            self.bad(where, "contains a line break or control character")
            return False
        return True

    def plain(self, s, where):
        if self.basic(s, where):
            for mark in ("`", "**", "{{", "}}"):
                if mark in s:
                    self.bad(where, "plain text can't use %s: it would show literally" % mark)
        return set()

    def inline(self, s, where):
        if not self.basic(s, where):
            return set()
        parts = s.split("`")
        if len(parts) % 2 == 0:
            self.bad(where, "unmatched ` (code needs an opening and a closing backtick)")
            return set()
        used = set()
        for i, part in enumerate(parts):
            if i % 2:  # inside `code`: literal, except placeholders
                if part == "":
                    self.bad(where, "empty `code`")
                used |= self.placeholders(part, where)
                continue
            for m in BOLD.finditer(part):
                if m.group(1) != m.group(1).strip():
                    self.bad(where, "bold text can't start or end with a space")
            prose = BOLD.sub(lambda m: m.group(1), part)
            used |= self.placeholders(prose, where)
            found = sorted({c for c in TOKEN.sub("", prose) if c in RESERVED})
            if found:
                self.bad(
                    where,
                    "unsupported formatting %s outside `code` (only `code`, **bold** and {{KEY}} are supported; "
                    "put the text in `code` to show it literally)" % " ".join(found),
                )
        return used

    def fix(self, f, where):
        if isinstance(f, dict):
            if sorted(f) != sorted(self.platforms):
                self.bad(
                    where,
                    "a platform-specific fix needs exactly these platforms: %s"
                    % ", ".join(self.platforms),
                )
            used = set()
            for p, t in f.items():
                used |= self.inline(t, "%s.%s" % (where, p))
            return used
        return self.inline(f, where)

    def command(self, c, where):
        if not self.fields(c, where, {"label": str, "mode": str, "lines": list}, {"intro": str}):
            return set()
        self.plain(c["label"], where + ".label")
        used = self.inline(c["intro"], where + ".intro") if "intro" in c else set()
        mode, lines = c["mode"], c["lines"]
        if mode not in MODES:
            self.bad(where + ".mode", "must be one of %s" % ", ".join(MODES))
        if not lines:
            self.bad(where + ".lines", "needs at least one line")
        for i, line in enumerate(lines):
            w = "%s.lines[%d]" % (where, i)
            if not self.basic(line, w):
                continue
            if line != line.strip():
                self.bad(w, "starts or ends with a space")
            used |= self.placeholders(line, w)
            if DELETE.search(line):
                self.bad(w, "contains a delete command (rm); this guide gives none")
            last = i == len(lines) - 1
            if mode == "chained":
                if not last and not line.endswith(" &&"):
                    self.bad(w, "in a chained box every line but the last ends with ' &&'")
                if last and line.endswith("&&"):
                    self.bad(w, "the last line of a chained box can't end with &&")
            elif mode == "separate":
                if line.endswith("&&") or line.endswith("\\"):
                    self.bad(
                        w, "a separate box has independent lines; use mode 'chained' to join them"
                    )
                if re.match(r"cd(\s|$)", line):
                    self.bad(
                        w,
                        "a directory change must be in a chained box, so later lines can't run in the wrong folder",
                    )
        if mode == "chained" and len(lines) < 2:
            self.bad(where, "a chained box needs at least two lines")
        if mode == "plain" and len(lines) != 1:
            self.bad(where, "a plain box holds exactly one line")
        return used

    # ---- the whole file
    def run(self):
        d = self.data
        if not self.fields(
            d, "file", {"lab": dict, "setup": list, "derived": dict, "names": dict, "steps": list}
        ):
            return self.problems
        # setup first: it defines which placeholders exist
        self.choice_keys, text_keys, self.platforms, self.nouns = set(), [], [], {}
        for i, s in enumerate(d["setup"]):
            w = "setup[%d]" % i
            if not self.fields(
                s,
                w,
                {"key": str, "kind": str, "label": str, "noun": str, "help": str, "default": str},
                {"options": list, "example": str},
            ):
                if isinstance(s, dict) and isinstance(
                    s.get("key"), str
                ):  # keep later messages about this key accurate
                    (
                        self.choice_keys.add(s["key"])
                        if s.get("kind") == "choice"
                        else text_keys.append(s["key"])
                    )
                continue
            w = "setup[%d] (%s)" % (i, s["key"])
            if not KEYNAME.match(s["key"]):
                self.bad(w, "key must be capital letters, digits and _")
            if s["key"] in self.choice_keys or s["key"] in text_keys:
                self.bad(w, "duplicate key")
            for f in ("label", "noun", "help"):
                self.plain(s[f], w + "." + f)
            if "example" in s:
                self.plain(s["example"], w + ".example")
            if s["kind"] == "choice":
                self.choice_keys.add(s["key"])
                opts = s.get("options")
                if (
                    not isinstance(opts, list)
                    or not opts
                    or not all(
                        isinstance(o, list)
                        and len(o) == 2
                        and all(isinstance(x, str) and x for x in o)
                        for o in opts
                    )
                ):
                    self.bad(w + ".options", "must be a list of [value, label] pairs")
                    opts = []
                values = [o[0] for o in opts]
                if s["default"] not in values:
                    self.bad(w + ".default", "must be one of the options")
                if s["key"] == "PLATFORM":
                    self.platforms = values
            elif s["kind"] in ("path", "port", "folder"):
                text_keys.append(s["key"])
                if "options" in s:
                    self.bad(w, "only a choice has options")
                if (
                    s["kind"] == "port"
                    and s["default"]
                    and not (s["default"].isdigit() and 1024 <= int(s["default"]) <= 65535)
                ):
                    self.bad(w + ".default", "must be empty or a port from 1024 to 65535")
                if (
                    s["kind"] == "path"
                    and s["default"]
                    and not s["default"].startswith(("/", "~/", "$HOME/"))
                ):
                    self.bad(w + ".default", "must be empty or a full path")
            else:
                self.bad(w + ".kind", "must be choice, path or port")
        if not self.platforms:
            self.bad("setup", "needs a PLATFORM choice")
        self.text_keys = text_keys
        derived = d["derived"]
        for k in derived:
            if not KEYNAME.match(k):
                self.bad("derived." + k, "key must be capital letters, digits and _")
            if k in text_keys or k in self.choice_keys:
                self.bad("derived." + k, "already a Setup key")
        self.known = set(text_keys) | set(derived)
        for k, v in derived.items():
            if self.basic(v, "derived." + k):
                self.placeholders(v, "derived." + k)
        self.base = {}
        for k in derived:
            self.base_keys(k, ())

        lab = d["lab"]
        used = set()
        if self.fields(
            lab,
            "lab",
            {
                "id": str,
                "number": int,
                "track": str,
                "title": str,
                "goal": str,
                "before": list,
                "tested": str,
                "learned": str,
                "sources": list,
                "journey": str,
            },
        ):
            if not re.match(r"^lab-\d+$", lab["id"]):
                self.bad("lab.id", "must look like lab-1")
            for f in ("track", "title", "goal", "tested", "learned", "journey"):
                self.plain(lab[f], "lab." + f)
            used |= self.text_list(lab["before"], "lab.before", self.inline)
            for i, s in enumerate(lab["sources"]):
                w = "lab.sources[%d]" % i
                if self.fields(s, w, {"name": str, "tag": str, "sha": str}):
                    self.plain(s["name"], w + ".name")
                    self.plain(s["tag"], w + ".tag")
                    if not re.match(r"^[0-9a-f]{40}$", s["sha"]):
                        self.bad(w + ".sha", "must be a full 40-character commit")

        steps = d["steps"]
        if not steps:
            self.bad("steps", "needs at least one step")
        for i, st in enumerate(steps):
            n = i + 1
            w = "step %d" % n
            if not self.fields(
                st,
                w,
                {
                    "title": str,
                    "do": list,
                    "commands": list,
                    "see": str,
                    "ifnot": list,
                    "source": str,
                    "needs": dict,
                },
                {"after": list},
            ):
                continue
            su = self.inline(st["title"], w + ".title")
            su |= self.text_list(st["do"], w + ".do", self.inline)
            su |= self.text_list(
                st.get("after", []), w + ".after", self.inline, allow_empty="after" not in st
            )
            su |= self.inline(st["see"], w + ".see")
            self.plain(st["source"], w + ".source")
            for ci, c in enumerate(st["commands"]):
                su |= self.command(c, "%s.commands[%d]" % (w, ci))
            if not st["ifnot"]:
                self.bad(w + ".ifnot", "needs at least one likely cause")
            for ci, c in enumerate(st["ifnot"]):
                cw = "%s.ifnot[%d]" % (w, ci)
                if not self.fields(c, cw, {"symptom": str, "fix": (str, dict)}, {"action": str}):
                    continue
                su |= self.inline(c["symptom"], cw + ".symptom")
                su |= self.fix(c["fix"], cw + ".fix")
                if "action" in c and c["action"] not in text_keys:
                    self.bad(cw + ".action", "must be a text Setup key (%s)" % ", ".join(text_keys))
            used |= su
            needs = st["needs"]
            if self.fields(needs, w + ".needs", {"values": list, "steps": list}):
                vals, prev = needs["values"], needs["steps"]
                for v in vals:
                    if v not in text_keys:
                        self.bad(w + ".needs.values", "%r is not a text Setup key" % (v,))
                if len(set(map(str, vals))) != len(vals):
                    self.bad(w + ".needs.values", "lists a value twice")
                for s in prev:
                    if not isinstance(s, int) or isinstance(s, bool) or not 1 <= s < n:
                        self.bad(w + ".needs.steps", "%r must be an earlier step number" % (s,))
                if len(set(map(str, prev))) != len(prev):
                    self.bad(w + ".needs.steps", "lists a step twice")
                shown = set()
                for k in su:
                    shown |= self.base.get(k, {k})
                missing = sorted(shown - set(vals))
                if missing:
                    self.bad(
                        w + ".needs.values",
                        "the step shows %s but doesn't list it" % ", ".join(missing),
                    )

        names = d["names"]
        for k, v in names.items():
            if k not in self.known:
                self.bad("names." + k, "not a placeholder")
            self.plain(v, "names." + k)
        for k in sorted(used - set(names)):
            self.bad("names", "{{%s}} is used but has no name for the no-JavaScript legend" % k)
        return self.problems

    def base_keys(self, key, trail):
        """The Setup values a placeholder rests on; derived values resolve to their inputs."""
        if key in self.base:
            return self.base[key]
        if key not in self.data["derived"]:
            return {key}
        if key in trail:
            self.bad("derived." + key, "refers to itself through " + " -> ".join(trail + (key,)))
            return set()
        out = set()
        for k in TOKEN.findall(self.data["derived"][key]):
            if k in self.known:
                out |= self.base_keys(k, trail + (key,))
        self.base[key] = out
        return out


def check(data):
    """All problems in a parsed lab file, as readable lines. An empty list means it passed."""
    return Checker(data).run()


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__.split("\n\n")[1])
    data, problems = load(sys.argv[1])
    if data is not None:
        problems = check(data)
    for p in problems:
        print(p)
    print("%s: %s" % (sys.argv[1], "%d problem(s)" % len(problems) if problems else "passed"))
    sys.exit(1 if problems else 0)
