#!/usr/bin/env python3
"""Checagem das regras de DESIGN.md no index.html. Uso: python3 scripts/check-design.py"""
import io, re, sys, pathlib
html = io.open(pathlib.Path(__file__).resolve().parent.parent / "index.html", encoding="utf-8").read()
css = html[html.index("<style>"):html.index("</style>")]
roots = re.findall(r":root(?:\[[^\]]*\])?\{.*?\n\}", css, re.S)  # blocos de tokens: tema cafe (:root) e concreto (:root[data-theme])
rest = css
for r in roots: rest = rest.replace(r, "")
gated = re.search(r"@media \(hover:hover\) and \(pointer:fine\)\{.*?\n\}", rest, re.S)
outside = rest.replace(gated.group(0), "") if gated else rest
checks = [
    ("cor escrita direto fora do :root (use um token da paleta)", re.findall(r"#[0-9A-Fa-f]{3,8}\b", rest)),
    (":hover fora de @media (hover:hover) and (pointer:fine)", [l.strip() for l in outside.splitlines() if ":hover" in l]),
    ("hover que move (só cor/opacidade)", re.findall(r":hover[^{]*\{[^}]*transform", gated.group(0)) if gated else []),
    ("curva escrita direto (use var(--ease-out))", re.findall(r"cubic-bezier\([^)]*\)", rest)),
    ("transition: all", re.findall(r"transition:\s*all", rest)),
    ("ease-in em interface", re.findall(r"ease-in(?!-out)", rest)),
    ("scale(0)", re.findall(r"scale\(0\)", rest)),
]
fail = False
for name, hits in checks:
    if hits:
        fail = True
        print(f"✗ {name}: {len(hits)}")
        for h in hits[:5]: print("    ", h)
print("✓ tudo de acordo com DESIGN.md" if not fail else "")
sys.exit(1 if fail else 0)
