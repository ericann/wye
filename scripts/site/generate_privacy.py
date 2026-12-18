#!/usr/bin/env python3
"""Generate both published privacy pages from the single root Privacy Policy.md source."""
from pathlib import Path
import markdown

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Privacy Policy.md"
DOCS = ROOT / "docs"

def render(lang: str, title: str, description: str, prefix: str) -> str:
    policy = markdown.markdown(
        SOURCE.read_text(encoding="utf-8"),
        extensions=["extra", "sane_lists"],
        output_format="html5",
    )
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{description}">
<meta name="theme-color" content="#101b22">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Wye">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<link rel="canonical" href="https://ericann.github.io/WYE/{'zh/' if lang == 'zh-CN' else ''}privacy.html">
<link rel="alternate" hreflang="en" href="https://ericann.github.io/WYE/privacy.html">
<link rel="alternate" hreflang="zh-CN" href="https://ericann.github.io/WYE/zh/privacy.html">
<link rel="alternate" hreflang="x-default" href="https://ericann.github.io/WYE/privacy.html">
<title>{title}</title>
<link rel="icon" href="{prefix}favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{prefix}site.css">
</head>
<body>
<header class="site-header">
<a class="brand" href="{prefix}">Wye</a>
<nav aria-label="{'主导航' if lang == 'zh-CN' else 'Main navigation'}">
<a href="{prefix}features.html">{'功能' if lang == 'zh-CN' else 'Features'}</a>
<a href="{prefix}documentation.html">{'使用文档' if lang == 'zh-CN' else 'Documentation'}</a>
<a href="{prefix}use-cases.html">{'应用场景' if lang == 'zh-CN' else 'Use Cases'}</a>
<a href="{prefix}changelog.html">{'更新日志' if lang == 'zh-CN' else 'Changelog'}</a>
<a href="{prefix}blog.html">{'文章' if lang == 'zh-CN' else 'Journal'}</a>
</nav>
<div class="header-actions">
<a class="language-switch" href="{('../' if lang == 'zh-CN' else './zh/') }privacy.html" lang="{'en' if lang == 'zh-CN' else 'zh-CN'}">{'EN' if lang == 'zh-CN' else '中文'}</a>
<a class="nav-cta" href="https://github.com/ericann/WYE">GitHub ↗</a>
</div>
</header>
<main>
<section class="page-hero"><div class="wrap">
<p class="eyebrow">{'隐私与数据' if lang == 'zh-CN' else 'PRIVACY & DATA'}</p>
<h1>{'隐私政策' if lang == 'zh-CN' else 'Privacy Policy'}</h1>
<p>{'Wye 如何处理您的信息。' if lang == 'zh-CN' else 'How Wye handles your information.'}</p>
</div></section>
<article class="wrap content privacy-policy">{policy}</article>
</main>
<footer class="site-footer">
<div class="wrap footer-inner"><a class="brand" href="{prefix}">Wye</a>
<span>Salesforce Runtime Workspace</span>
<div><a href="{prefix}privacy.html">{'隐私' if lang == 'zh-CN' else 'Privacy'}</a><a href="https://github.com/ericann/WYE">GitHub</a></div>
</div>
<div class="wrap copyright">© 2026 Wye. {'为 Salesforce 专业人士打造。' if lang == 'zh-CN' else 'Built for Salesforce professionals.'}</div>
</footer>
</body></html>
"""

def main() -> None:
    if not SOURCE.is_file():
        raise SystemExit(f"Privacy source not found: {SOURCE}")
    (DOCS / "privacy.html").write_text(
        render("en", "Privacy Policy — Wye", "Wye privacy policy.", "./"),
        encoding="utf-8",
    )
    zh = DOCS / "zh"
    zh.mkdir(parents=True, exist_ok=True)
    (zh / "privacy.html").write_text(
        render("zh-CN", "隐私政策 — Wye", "Wye 隐私政策。", "../"),
        encoding="utf-8",
    )

if __name__ == "__main__":
    main()
