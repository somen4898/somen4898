"""Generate the profile card SVGs (card-light.svg, card-dark.svg). Run: python3 card.py"""

from html import escape

THEMES = {
    "light": dict(bg="#ffffff", bar="#f6f8fa", border="#d0d7de", text="#1f2328", muted="#59636e",
                  prompt="#1a7f37", fn="#0550ae", string="#0a3069", key="#8250df", name="#953800"),
    "dark": dict(bg="#0d1117", bar="#161b22", border="#30363d", text="#e6edf3", muted="#8b949e",
                 prompt="#3fb950", fn="#79c0ff", string="#a5d6ff", key="#d2a8ff", name="#ffa657"),
}

PROFILE = [
    ("name", "Somen Bandishti"),
    ("role", "Applied AI engineer"),
    ("focus", "LLM systems, RAG pipelines, agent tooling"),
    ("school", "MSc Applied AI, University of Warwick"),
    ("based", "Coventry, UK"),
]

PROJECTS = [
    ("withheld", "model routing and tool-call minimization for agents"),
    ("ii-structure", "structural code navigation for LLM agents"),
    ("Dry Run", "simulation testing harness for LangGraph agents"),
    ("Settl", "expense splitting with an AI chatbot"),
    ("LeveL", "a 90-day habit system with AI coaching"),
    ("Whelkwise", "a daily deduction puzzle with provably fair cases"),
]

W, PAD, BAR, LH, CH = 700, 28, 44, 26, 8.43  # CH: width of one 14px monospace character


def call(fn, arg):
    return [("prompt", "> "), ("fn", fn), ("text", "("), ("string", arg), ("text", ")")]


def row(label, label_cls, value, col):
    return [("text", "  "), (label_cls, label.ljust(col)), ("text", value)]


LINES = (
    [call("get_profile", '"somen4898"')]
    + [row(k, "key", v, 10) for k, v in PROFILE]
    + [[]]
    + [call("list_projects", "pinned=True")]
    + [row(n, "name", d, 15) for n, d in PROJECTS]
    + [[]]
    + [[("prompt", "✓ "), ("muted", "6 results · somen-portfolio.somen4898.workers.dev ")]]
)


def render(theme):
    c = THEMES[theme]
    height = BAR + PAD + len(LINES) * LH + PAD - 8
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{height}" viewBox="0 0 {W} {height}" '
        f'role="img" aria-label="Somen Bandishti: applied AI engineer. Projects: '
        f'{", ".join(n for n, _ in PROJECTS)}.">',
        "<style>",
        "text{font:14px ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace;white-space:pre}",
        *(f".{k}{{fill:{v}}}" for k, v in c.items() if k not in ("bg", "bar", "border")),
        ".l{opacity:0;animation:in .25s ease-out forwards}",
        ".cur{animation:blink 1.1s steps(1) infinite}",
        "@keyframes in{from{opacity:0;transform:translateY(3px)}to{opacity:1;transform:none}}",
        "@keyframes blink{50%{opacity:0}}",
        "@media (prefers-reduced-motion:reduce){.l{opacity:1;animation:none}.cur{animation:none}}",
        "</style>",
        f'<rect x=".5" y=".5" width="{W - 1}" height="{height - 1}" rx="10" fill="{c["bg"]}" stroke="{c["border"]}"/>',
        f'<path d="M.5 {BAR}V10.5a10 10 0 0 1 10-10h{W - 21}a10 10 0 0 1 10 10V{BAR}z" fill="{c["bar"]}" stroke="{c["border"]}"/>',
        *(f'<circle cx="{24 + i * 20}" cy="22" r="6" fill="{c["border"]}"/>' for i in range(3)),
        f'<text x="{W / 2}" y="27" text-anchor="middle" class="muted">somen4898 — agent session</text>',
    ]
    for i, line in enumerate(LINES):
        if not line:
            continue
        y = BAR + PAD + i * LH + 6
        spans = "".join(f'<tspan class="{cls}">{escape(s)}</tspan>' for cls, s in line)
        cursor = ""
        if i == len(LINES) - 1:
            x = PAD + sum(len(s) for _, s in line) * CH
            cursor = f'<rect class="cur prompt" x="{x:.0f}" y="{y - 12}" width="8" height="15"/>'
        out.append(
            f'<g class="l" style="animation-delay:{0.3 + i * 0.13:.2f}s">'
            f'<text x="{PAD}" y="{y}" xml:space="preserve">{spans}</text>{cursor}</g>'
        )
    out.append("</svg>")
    return "\n".join(out) + "\n"


for theme in THEMES:
    with open(f"card-{theme}.svg", "w") as f:
        f.write(render(theme))
