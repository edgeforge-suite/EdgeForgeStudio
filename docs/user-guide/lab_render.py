# ruff: noqa: UP031 -- retain the audited prototype string templates.
"""Render the lab controls and their dependency graph from validated content."""

import html
import json
import re

import directory
import labcheck
import shell


def render(data, screen_link, source_link, extra, status, looks, art):
    LAB, SETUP, DERIVED, NAMES, STEPS = (
        data[k] for k in ("lab", "setup", "derived", "names", "steps")
    )
    TOKEN = labcheck.TOKEN
    PLATFORM = dict(next(s["options"] for s in SETUP if s["key"] == "PLATFORM"))

    def esc(s):
        return html.escape(s, quote=True)

    def ph(text):
        """Escaped text with {{KEY}} shown as a named placeholder (the script fills it in)."""
        return TOKEN.sub(
            lambda m: '<span class="ph" data-ph="%s">%s</span>' % (m.group(1), m.group(1)),
            esc(text),
        )

    def inline(text):
        """The small inline format, already checked: `code` (literal apart from placeholders), **bold**, {{KEY}}."""
        out_ = []
        for i, part in enumerate(text.split("`")):
            if i % 2:
                out_.append("<code>%s</code>" % ph(part))
            else:
                out_.append(re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", ph(part)))
        return "".join(out_)

    def fix_html(fix):
        if isinstance(fix, dict):
            return "".join(
                '<span class="plat" data-plat="%s"><span class="plat-tag">%s:</span> %s</span>'
                % (p, esc(PLATFORM[p]), inline(t))
                for p, t in fix.items()
            )
        return inline(fix)

    def command_html(step_n, ci, cmd):
        tpl = "\n".join(cmd["lines"])
        cid = "cmd-%d-%d" % (step_n, ci)
        note = (
            '<span class="cmd-note">stops at the first failure</span>'
            if cmd["mode"] == "chained"
            else ""
        )
        return (
            '%s<div class="cmd" data-mode="%s">'
            '<div class="cmd-head"><span class="cmd-meta"><span class="cmd-label" id="%s-label">%s</span>%s</span>'
            '<button type="button" class="copy" data-copy="%s" hidden>Copy</button></div>'
            '<pre id="%s" tabindex="0" aria-labelledby="%s-label" data-tpl="%s" data-mode="%s"><code>%s</code></pre>'
            "</div>"
            % (
                ("<p>%s</p>" % inline(cmd["intro"])) if "intro" in cmd else "",
                cmd["mode"],
                cid,
                esc(cmd["label"]),
                note,
                cid,
                cid,
                cid,
                esc(tpl),
                "plain" if cmd["mode"] == "plain" else "shell",
                ph(tpl),
            )
        )

    def value_field(key, label, hint, placeholder):
        return (
            f'<div class="step-inline"><label for="inline-{key}">{label}</label>'
            f'<input id="inline-{key}" data-bind="{key}" aria-describedby="hint-{key} err-{key}" '
            f'placeholder="{placeholder}" autocomplete="off" spellcheck="false"><small id="hint-{key}">{hint}</small>'
            f'<small role="alert" id="err-{key}"></small></div>'
        )

    def step_html(n, st):
        causes = "".join(
            '<li id="fix-%d-%d"><p class="symptom">%s</p><p class="fix">%s</p>%s</li>'
            % (
                n,
                ci,
                inline(c["symptom"]),
                fix_html(c["fix"]),
                (
                    '<button type="button" class="goto" data-goto="%s" hidden>Edit this value</button>'
                    % c["action"]
                )
                if c.get("action")
                else "",
            )
            for ci, c in enumerate(st["ifnot"], 1)
        )
        boxes = [command_html(n, i, c) for i, c in enumerate(st["commands"])]
        after = "".join("<p>%s</p>" % inline(p) for p in st.get("after", []))
        figure = art.look(looks[str(n)], LAB["id"], n) if str(n) in looks else ""
        secondary = ""
        if LAB["id"] == "lab-2" and n == 1:
            boxes.insert(
                0,
                value_field(
                    "WORKDIR",
                    "Checkouts folder used in Lab 1",
                    "Use the same Engine and Studio checkouts.",
                    "~/edgeforge",
                ),
            )
            boxes.insert(
                2,
                value_field(
                    "STATE_DIR",
                    "Paste the new folder Studio printed",
                    "Use the folder from this fresh Studio session.",
                    "/tmp/…/studio-state",
                ),
            )
            boxes.insert(
                -1,
                value_field(
                    "WORKSPACE_NAME",
                    "Paste the session folder name",
                    "The Output Path below uses this session.",
                    "Session folder name",
                ),
            )
        if LAB["id"] == "lab-2" and n == 8:
            boxes.insert(
                0,
                value_field(
                    "APP_PORT",
                    "Paste the Local app base URL",
                    "Fills the three calls below.",
                    "http://127.0.0.1:18080",
                ),
            )

        if LAB["id"] == "lab-1":
            if n == 5:
                boxes.append(
                    value_field(
                        "STATE_DIR",
                        "Paste the folder Studio printed",
                        "Used in steps 7 and 11.",
                        "/tmp/…/studio-state",
                    )
                )
                secondary = f"<h4>Running Studio inside Docker?</h4>{after}"
                after = ""
            elif n == 7:
                boxes.insert(
                    -1,
                    value_field(
                        "WORKSPACE_NAME",
                        "Paste the folder name ls printed",
                        "The Output Path below uses this folder inside your Studio session.",
                        "Session folder name",
                    ),
                )
            elif n == 9:
                boxes.append(
                    value_field(
                        "APP_PORT",
                        "Paste the Local app base URL",
                        "The port fills the commands in steps 10 and 11.",
                        "http://127.0.0.1:18080",
                    )
                )
        if LAB["id"] == "lab-1" and n == 7:
            secondary = boxes.pop(0)
        if LAB["id"] == "lab-1" and n == 11:
            secondary = boxes.pop()
        place = (
            "In Studio"
            if LAB["id"] == "lab-2" or 6 <= n <= 9
            else "Terminal 2"
            if n == 10
            else "Terminal 1"
        )
        cmds = figure + "".join(boxes)
        return (
            '<li class="step" id="step-%d" data-step="%d">'
            '<div class="step-head"><span class="step-num" aria-hidden="true">%d</span>'
            '<div><p class="step-ordinal">%s</p><h3 tabindex="-1"><span class="sr-only">Step %d of %d: </span>%s</h3></div>'
            '<span class="seen-badge" hidden>Marked as seen · your note</span></div>'
            '<div class="step-body">%s%s%s'
            '<div class="see"><span class="see-label">You should see</span><p>%s</p></div>'
            '<div class="check" hidden>'
            '<button type="button" class="btn-seen" aria-pressed="false">I see this</button>'
            "</div>"
            '<p class="cleared" role="note" hidden></p>'
            '<details class="step-details"><summary>Details<span> · fixes and source</span></summary>'
            '<div class="ifnot" id="ifnot-%d"><h4>Something else happened</h4><ul>%s</ul></div>'
            '%s<p class="src">%s%s</p></details>'
            "</div></li>"
            % (
                n,
                n,
                n,
                place,
                n,
                len(STEPS),
                inline(st["title"]),
                "".join(
                    "<p>%s</p>"
                    % inline(p).replace(
                        "Lab 1 Step 5", '<a href="lab-1.html#step-5">Lab 1 Step 5</a>'
                    )
                    for p in st["do"]
                ),
                cmds,
                after,
                inline(st["see"]),
                n,
                causes,
                secondary,
                screen_link(n),
                source_link(st["source"]),
            )
        )

    def clears_for(key):
        """Which steps' notes a change to this Setup value clears, as [(step, via)]: via 0 means the step uses the
        value itself; otherwise it is the first earlier step it needs that is affected. Steps only need earlier
        steps (labcheck), so one pass in order covers chains of any length."""
        hit = {}
        for n, st in enumerate(STEPS, 1):
            if key in st["needs"]["values"]:
                hit[n] = 0
            else:
                via = [s for s in st["needs"]["steps"] if s in hit]
                if via:
                    hit[n] = via[0]
        return sorted(hit.items())

    def ranges(ns):
        parts, run = [], []
        for n in ns:
            if run and n == run[-1] + 1:
                run.append(n)
            else:
                if run:
                    parts.append(run)
                run = [n]
        if run:
            parts.append(run)
        words = []
        for r in parts:
            words += ["%d–%d" % (r[0], r[-1])] if len(r) > 2 else [str(n) for n in r]
        return ("step " if len(ns) == 1 else "steps ") + (
            ", ".join(words[:-1]) + " and " + words[-1] if len(words) > 1 else words[0]
        )

    CLEARS = {s["key"]: clears_for(s["key"]) if s["kind"] != "choice" else [] for s in SETUP}

    def clears_help(key):
        ns = [n for n, _ in CLEARS[key]]
        return (
            "Changing it clears your notes on %s, which use it or build on a step that does."
            % ranges(ns)
            if ns
            else "Changing it clears no notes."
        )

    def setup_html():
        rows = []
        for s in SETUP:
            fid = "setup-" + s["key"]
            if s["kind"] == "choice":
                opts = "".join(
                    '<label class="radio"><input type="radio" name="%s" value="%s"%s> %s</label>'
                    % (fid, v, " checked" if v == s["default"] else "", esc(lbl))
                    for v, lbl in s["options"]
                )
                rows.append(
                    '<fieldset class="field" data-key="%s"><legend>%s</legend><div class="radios">%s</div>'
                    '<p class="help">%s</p><p class="help clears">%s</p></fieldset>'
                    % (s["key"], esc(s["label"]), opts, esc(s["help"]), esc(clears_help(s["key"])))
                )
            else:
                ex = (' placeholder="%s"' % esc(s["example"])) if s.get("example") else ""
                mode = (
                    ' inputmode="numeric" maxlength="5"'
                    if s["kind"] == "port"
                    else ' maxlength="300" spellcheck="false" autocapitalize="off" autocomplete="off"'
                )
                rows.append(
                    '<div class="field" data-key="%s"><label for="%s">%s</label>'
                    '<input id="%s" name="%s" type="text" value="%s"%s%s aria-describedby="%s-help %s-clears %s-err">'
                    '<p class="help" id="%s-help">%s</p><p class="help clears" id="%s-clears">%s</p><p class="err" id="%s-err" hidden></p></div>'
                    % (
                        s["key"],
                        fid,
                        esc(s["label"]),
                        fid,
                        s["key"],
                        esc(s["default"]),
                        ex,
                        mode,
                        fid,
                        fid,
                        fid,
                        fid,
                        esc(s["help"]),
                        fid,
                        esc(clears_help(s["key"])),
                        fid,
                    )
                )
        legend = "".join("<li><code>%s</code>: %s</li>" % (k, esc(v)) for k, v in NAMES.items())
        return rows, legend

    config = (
        json.dumps(
            {
                "setup": SETUP,
                "derived": DERIVED,
                "lab": LAB["id"],
                "token": TOKEN.pattern,
                "titles": [st["title"].replace("`", "").replace("**", "") for st in STEPS],
                "clears": {k: [[n, via] for n, via in v] for k, v in CLEARS.items()},
            },
            ensure_ascii=True,
            separators=(",", ":"),
        )
        .replace("<", "\\u003c")
        .replace(">", "\\u003e")
        .replace("&", "\\u0026")
    )
    rows, legend = setup_html()
    steps = "".join(step_html(i + 1, st) for i, st in enumerate(STEPS))
    before = "".join("<li>%s</li>" % inline(b) for b in LAB["before"])

    body = """<main id="main">
<section class="intro" aria-labelledby="lab-title">
  <div class="wrap">
    {breadcrumb}
    <h1 id="lab-title">{title}</h1>
    <p class="goal">{goal}</p>
    <p class="lab-evidence">{tested} <a href="index.html#versions">How this lab was tested&nbsp;→</a></p>
  </div>
</section>
{context}{layout}<div class="wrap body">
  <section aria-labelledby="before-h" class="card">
    <h2 id="before-h">Before you start</h2>
    <ul class="bullets">{before}</ul>
  </section>
  <details class="card setup" id="setup">
    <summary>Your values</summary>
    <p>Your values and checkpoint notes stay in this browser. You mark what you saw yourself.</p>
    <p class="nojs">The interactive setup needs JavaScript. The commands below use these names instead:</p>
    <ul class="nojs legend">{legend}</ul>
    <form class="fields" hidden novalidate>{rows}</form>
    <p class="store" id="store-status" role="status"></p>{reset}
  </details>
  <section aria-labelledby="steps-h">
    <h2 id="steps-h">Steps</h2>
    <ol class="steps">{steps}</ol>
  </section>
  <section aria-labelledby="done-h" class="card">
    <h2 id="done-h">What you learned</h2>
    <p>{learned}</p>{extra}{pager}
  </section>
</div>{layout_end}
</main>""".format(
        title=esc(LAB["title"]),
        goal=esc(LAB["goal"]),
        tested=status,
        breadcrumb=directory.crumbs(
            [("Labs", "index.html#labs"), (f"Lab {LAB['number']} · " + LAB["title"], None)]
        ),
        pager='<nav class="page-pager" aria-label="Adjacent labs"><a href="index.html#labs">← Labs</a><a href="lab-2.html">Next: Lab 2 · build it yourself →</a></nav>'
        if LAB["number"] == 1
        else '<nav class="page-pager" aria-label="Adjacent labs"><a href="lab-1.html">← Lab 1 · Run the sample</a><a href="index.html#screens">Next: explore the screens →</a></nav>',
        context=shell.lab_context(STEPS, LAB),
        layout='<div class="lab-layout">' + shell.lab_nav(STEPS, LAB),
        layout_end="</div>",
        reset=RESET,
        before=before,
        legend=legend,
        rows="".join(rows),
        steps=steps,
        learned=esc(LAB["learned"]),
        extra=extra,
    )
    return body, config


RESET = """    <span class="reset-wrap" hidden>
      <button type="button" class="reset">Reset</button>
      <span class="reset-confirm" hidden>Clear your values and notes?
        <button type="button" class="reset-yes">Clear</button> <button type="button" class="reset-no">Cancel</button></span>
    </span>
"""
