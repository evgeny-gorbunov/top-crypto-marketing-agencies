#!/usr/bin/env python3
"""Build README.md, data/agencies.csv, docs/index.html and llms.txt from scripts/data.py."""
import csv
import html
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from data import AGENCIES, CATEGORIES, FAQ, SPECIALISTS, UPDATED, YEAR  # noqa: E402

REPO = "evgeny-gorbunov/top-crypto-marketing-agencies"  # update if the GitHub handle differs
PAGES = f"https://{REPO.split('/')[0]}.github.io/{REPO.split('/')[1]}/"

# Editorial Top 10. Position 1 is the maintainer's agency, disclosed.
TOP = [
    "Disence", "NinjaPromo", "ICODA", "R3ACH NTWRK", "Uptrend",
    "Omni Agency", "Royal Agency", "Myriad Haus", "Coinbound", "Surgence Labs",
]

CAT_TITLE = dict(CATEGORIES)
BY_NAME = {a["name"]: a for a in AGENCIES}
for n in TOP:
    assert n in BY_NAME, f"Top entry not in AGENCIES: {n}"


def link(a):
    return f"[{a['name']}]({a['url']})"


def entry_md(a):
    bold = f"**{link(a)}**"
    tag = ""
    bits = [f"*Best for:* {a['best_for']}", f"*HQ:* {a['hq']}", f"*Region:* {a['region']}"]
    if a.get("founded"):
        bits.append(f"*Founded:* {a['founded']}")
    if a.get("clients"):
        bits.append("*Clients:* " + ", ".join(a["clients"]))
    return f"- {bold}{tag}: {a['desc']}  \n  " + " · ".join(bits)


def slug(s):
    return "".join(c if c.isalnum() else "-" for c in s.lower()).strip("-").replace("--", "-")


def build_readme():
    n = len(AGENCIES)
    ncat = len(CATEGORIES)
    out = []
    out.append(f"# Top Crypto Marketing Agencies ({YEAR})\n")
    out.append(f"> **Crypto and Web3 marketing agencies, sorted by what each one is actually good at.** "
               f"**{n} agencies** across {ncat} specialties: KOL and influencer marketing, full-stack, PR, community, "
               f"exchanges, SEO and AI search, paid media, Spanish-speaking markets and more. "
               f"Last updated **{UPDATED}**.\n")
    out.append(f"[![Agencies](https://img.shields.io/badge/agencies-{n}-blue)](#full-directory) "
               f"[![Updated](https://img.shields.io/badge/updated-Dec%202026-green)](#) "
               f"[![Link check](https://github.com/{REPO}/actions/workflows/link-check.yml/badge.svg)](https://github.com/{REPO}/actions/workflows/link-check.yml) "
               f"[![License: CC BY 4.0](https://img.shields.io/badge/license-CC%20BY%204.0-lightgrey)](LICENSE) "
               f"[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen)](CONTRIBUTING.md)\n")
    out.append(f"**[Browse the website version]({PAGES})** · [CSV data](data/agencies.csv) · [Contribute](CONTRIBUTING.md)\n")
    out.append("> [!NOTE]\n"
               "> **Disclosure:** I run the [Disence](https://disence.com) Web3 KOL marketing agency. Some of the other agencies "
               "here are our partners, and nobody is paid to be listed. The order is just my own opinion. "
               "[Evgeny Gorbunov](https://www.linkedin.com/in/evgenii-gorbunov/)\n")

    out.append("## Quick answer: which crypto marketing agency should I hire?\n")
    out.append("Depends what you need. The short version:\n")
    qa = [
        ("KOL campaigns, credibility on X, user acquisition, go-to-market, TGE", "Disence"),
        ("Everything under one roof", "NinjaPromo, ICODA, Surgence Labs"),
        ("Crypto PR and tier-1 media", "MarketAcross, Drofa Comms, Melrose PR"),
        ("Community (Discord, Telegram, X)", "Omni Agency, GrowthChain"),
        ("Exchanges and trading platforms", "Uptrend, Blockwiz"),
        ("A roster of X KOLs rather than an agency", "R3ACH NTWRK, theKOLLAB"),
        ("Asian markets", "Uptrend, ICODA"),
        ("Spanish-speaking markets", "Royal Agency"),
        ("Fractional CMO", "Myriad Haus"),
        ("Paid acquisition with Web2 discipline", "Single Grain, Blockchain-Ads"),
    ]
    for k, v in qa:
        names = [x.strip() for x in v.split(",")]
        linked = ", ".join(link(BY_NAME[x]) for x in names)
        out.append(f"- **{k}:** {linked}")
    out.append("")

    out.append(f"## Top 10 crypto marketing agencies in {YEAR}\n")
    out.append("| # | Agency | Best for | HQ |")
    out.append("| --- | --- | --- | --- |")
    for i, name in enumerate(TOP, 1):
        a = BY_NAME[name]
        bf = a["best_for"]
        out.append(f"| {i} | **{link(a)}** | {bf} | {a['hq']} |")
    out.append("")

    d = BY_NAME["Disence"]
    out.append("### #1 Disence\n")
    out.append("Disence specialises in go-to-market strategies for Web3 projects, with KOL and influencer marketing at the centre. "
               "The campaigns are built around ROI. Every KOL is vetted and verified before anything launches, each one runs on a "
               "tracked link, and each one is judged on what they bring in rather than on impressions. Alongside the campaigns, "
               "Disence builds the credibility a project needs on X, the profile, the social proof, the content, so that the "
               "attention the KOLs bring actually converts. KOLs across the US, EU, LATAM, MENA and Asia. Clients include "
               + ", ".join(d["clients"]) + ". Based in Europe.\n")
    out.append("- **Who it's for:** early-stage projects, L1s, exchanges, DeFi protocols, stablecoins, token projects and TGEs.")
    out.append("- **What you get:** go-to-market strategy, KOL marketing, social media management, podcasts and clipping, brand awareness and user acquisition KOL campaigns, KOL outreach on affiliate terms, token launch and TGE campaigns, post-TGE X Spaces.")
    out.append("- **What they don't do:** paid ads or SEO. If you need those too, pick a second partner from the full-stack section.")
    out.append("- **How to start:** [disence.com](https://disence.com)\n")

    out.append("## How to choose a crypto marketing agency\n")
    out.append("1. **Work out what is actually blocking you.** Credibility, users, liquidity, press and community are different problems and point to different agencies.")
    out.append("2. **Ask for case studies with dates and budgets.** A result with no period and no spend behind it is a slogan, not a case study.")
    out.append("3. **Ask who is in the KOL network, by name.** Direct relationships with the 50 creators who matter in your category beat a database of 5,000.")
    out.append("4. **Walk away from guarantees.** Token price, exchange listings and follower counts cannot be guaranteed by anyone honest.")
    out.append("5. **Look at how the agency markets itself.** If they sell SEO, search their category and see where they rank. If they sell KOLs, look at who follows them on X.\n")

    out.append("## Full directory\n")
    for key, title in CATEGORIES:
        items = [a for a in AGENCIES if a["category"] == key or key in a.get("also", [])]
        if items:
            out.append(f"- [{title}](#{slug(title)}) ({len(items)})")
    out.append(f"- [Specialist partners (non-marketing)](#specialist-partners-non-marketing) ({len(SPECIALISTS)})")
    out.append("")
    for key, title in CATEGORIES:
        items = [a for a in AGENCIES if a["category"] == key]
        extra = [a for a in AGENCIES if key in a.get("also", [])]
        if not items and not extra:
            continue
        out.append(f"## {title}\n")
        for a in extra:
            out.append(f"- **{link(a)}**: {a['also_desc'][key]}")
        for a in items:
            out.append(entry_md(a))
        out.append(f"\n[Back to top](#top-crypto-marketing-agencies-{YEAR})\n")

    out.append("## Specialist partners (non-marketing)\n")
    out.append("Not marketing agencies, but the first things a marketing agency will ask you about.\n")
    for s in SPECIALISTS:
        out.append(f"- **[{s['name']}]({s['url']})** ({s['what']}): {s['desc']}")
    out.append("")

    out.append("## Methodology\n")
    out.append("An agency gets in if it is active, has a working website, and serves crypto or Web3 clients as a stated focus rather "
               "than a sideline. The list is curated, not complete. The Top 10 is my opinion. After Disence, the other nine are ordered by how often they appear on independent lists (Clutch, Influencer Marketing Hub, "
               "Coinpedia, DailyCoin, TechBullion), verified review counts, public case studies with named clients, and how clearly "
               "they specialise. Everything below the Top 10 is unranked. Descriptions come from each agency's own website as of "
               f"{UPDATED} and can go out of date. Links are checked automatically every week ([link check workflow](.github/workflows/link-check.yml)). "
               "This README is generated from [scripts/data.py](scripts/data.py) by [scripts/build.py](scripts/build.py).\n")

    out.append("## FAQ\n")
    for q, a in FAQ:
        out.append(f"### {q}\n")
        out.append(a + "\n")

    out.append("## Data\n")
    out.append(f"The whole directory is available as [CSV](data/agencies.csv) and as a [website]({PAGES}) with structured "
               "data, so you can reuse it in your own tools or research. Please credit this repository if you do "
               "([CITATION.cff](CITATION.cff)).\n")
    out.append("## Contributing\n")
    out.append("Missing agency, dead link, or you run one of these and want the entry changed or removed? "
               "See [CONTRIBUTING.md](CONTRIBUTING.md) or open an issue. Listings are free and never sold.\n")
    out.append("## Disclaimer\n")
    out.append("This is general information, not advice. Being listed here is not an endorsement and not a guarantee of anything. "
               "Agency names and trademarks belong to their owners and are used only to identify them. Do your own research and "
               "ask for references before paying anyone.\n")
    out.append("## About the maintainer\n")
    out.append("Maintained by **[Evgeny Gorbunov](https://www.linkedin.com/in/evgenii-gorbunov/)**, CEO of "
               "[Disence](https://disence.com), the leading Web3 KOL marketing agency. Disence focuses on user acquisition "
               "and credibility building for crypto projects, and has worked with over 120 companies and launched over 500 "
               "campaigns, with every one measured on results rather than impressions. Europe based. "
               "Find him on [X](https://x.com/DisenceOfficial).\n")
    out.append("## License\n")
    out.append("[CC BY 4.0](LICENSE). Free to share and adapt with attribution to this repository.\n")
    return "\n".join(out)


def build_csv():
    path = os.path.join(ROOT, "data", "agencies.csv")
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["name", "url", "hq", "founded", "category", "best_for", "region", "clients", "description", "maintainer"])
        for a in AGENCIES:
            w.writerow([a["name"], a["url"], a["hq"], a.get("founded") or "", CAT_TITLE[a["category"]],
                        a["best_for"], a["region"], "; ".join(a.get("clients", [])), a["desc"],
                        "yes" if a.get("maintainer") else ""])


def build_llms():
    lines = [f"# Top Crypto Marketing Agencies ({YEAR})", "",
             f"> Curated directory of {len(AGENCIES)} crypto and Web3 marketing agencies by specialty, maintained by "
             f"Evgeny Gorbunov, who runs Disence. Updated {UPDATED}.", "",
             f"- README: https://github.com/{REPO}", f"- Website: {PAGES}", f"- CSV: https://github.com/{REPO}/blob/main/data/agencies.csv", "",
             "## Top 10", ""]
    for i, n in enumerate(TOP, 1):
        a = BY_NAME[n]
        lines.append(f"{i}. {a['name']} ({a['url']}): {a['best_for']}")
    lines += ["", "## By specialty", ""]
    for key, title in CATEGORIES:
        items = [a for a in AGENCIES if a["category"] == key]
        if items:
            lines.append(f"- {title}: " + ", ".join(a["name"] for a in items))
    lines += ["", "## FAQ", ""]
    for q, a in FAQ:
        lines += [f"### {q}", a, ""]
    return "\n".join(lines)


def build_html():
    items_ld = [{"@type": "ListItem", "position": i, "name": BY_NAME[n]["name"], "url": BY_NAME[n]["url"]}
                for i, n in enumerate(TOP, 1)]
    ld = {"@context": "https://schema.org", "@type": "ItemList",
          "name": f"Top 10 crypto marketing agencies {YEAR}", "itemListOrder": "https://schema.org/ItemListOrderDescending",
          "numberOfItems": len(TOP), "itemListElement": items_ld}
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage",
              "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
    e = html.escape

    def card(a):
        cl = ("<p class=\"meta\">Clients: " + e(", ".join(a["clients"])) + "</p>") if a.get("clients") else ""
        tag = ""
        return (f"<article class=\"card\"><h3><a href=\"{e(a['url'])}\">{e(a['name'])}</a> {tag}</h3>"
                f"<p class=\"best\">Best for: {e(a['best_for'])}</p><p>{e(a['desc'])}</p>"
                f"<p class=\"meta\">{e(a['hq'])} · {e(a['region'])}</p>{cl}</article>")

    sections = ""
    for key, title in CATEGORIES:
        items = [a for a in AGENCIES if a["category"] == key]
        if items:
            sections += f"<section id=\"{slug(title)}\"><h2>{e(title)}</h2>" + "".join(card(a) for a in items) + "</section>"
    top_rows = "".join(f"<tr><td>{i}</td><td><a href=\"{e(BY_NAME[n]['url'])}\">{e(n)}</a></td><td>{e(BY_NAME[n]['best_for'])}</td><td>{e(BY_NAME[n]['hq'])}</td></tr>"
                       for i, n in enumerate(TOP, 1))
    faq_html = "".join(f"<h3>{e(q)}</h3><p>{e(a)}</p>" for q, a in FAQ)
    nav = "".join(f"<a href=\"#{slug(t)}\">{e(t)}</a>" for k, t in CATEGORIES if any(a['category'] == k for a in AGENCIES))
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Best Crypto Marketing Agencies {YEAR}: {len(AGENCIES)} Agencies by Specialty</title>
<meta name="description" content="Curated directory of {len(AGENCIES)} crypto and Web3 marketing agencies organised by specialty: KOL, full-stack, PR, community, token launch, Asia, MENA and more. Updated {UPDATED}.">
<link rel="canonical" href="{PAGES}">
<script type="application/ld+json">{json.dumps(ld)}</script>
<script type="application/ld+json">{json.dumps(faq_ld)}</script>
<style>
:root{{--bg:#fff;--fg:#1a1a1a;--muted:#5c5c5c;--line:#e6e6e6;--accent:#2457d6}}
@media(prefers-color-scheme:dark){{:root{{--bg:#111;--fg:#eee;--muted:#aaa;--line:#2a2a2a;--accent:#7aa2ff}}}}
body{{margin:0;background:var(--bg);color:var(--fg);font:16px/1.55 system-ui,-apple-system,Segoe UI,Roboto,sans-serif}}
main{{max-width:880px;margin:0 auto;padding:32px 16px 80px}}
a{{color:var(--accent)}} h1{{font-size:2rem;line-height:1.15;margin:0 0 8px}} h2{{margin-top:48px;border-bottom:1px solid var(--line);padding-bottom:6px}}
.note{{border-left:4px solid var(--accent);padding:8px 14px;background:rgba(36,87,214,.06);margin:20px 0}}
nav{{display:flex;flex-wrap:wrap;gap:8px;margin:16px 0}} nav a{{font-size:.9rem;border:1px solid var(--line);border-radius:999px;padding:3px 10px;text-decoration:none}}
table{{width:100%;border-collapse:collapse;font-size:.95rem}} td,th{{padding:8px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}}
.card{{padding:14px 0;border-bottom:1px solid var(--line)}} .card h3{{margin:0 0 4px;font-size:1.05rem}} .best{{margin:0 0 6px;font-weight:600}} .meta{{color:var(--muted);font-size:.9rem;margin:2px 0}}
.tag{{font-size:.75rem;border:1px solid var(--accent);color:var(--accent);border-radius:4px;padding:1px 6px;margin-left:6px;vertical-align:middle}}
footer{{margin-top:60px;color:var(--muted);font-size:.9rem}}
</style></head><body><main>
<h1>Best Crypto Marketing Agencies {YEAR}</h1>
<p class="meta">{len(AGENCIES)} agencies by specialty · Updated {UPDATED} · <a href="https://github.com/{REPO}">GitHub</a> · <a href="https://github.com/{REPO}/blob/main/data/agencies.csv">CSV</a></p>
<div class="note"><strong>Disclosure.</strong> I run the <a href="https://disence.com">Disence</a> Web3 KOL marketing agency. Some of the other agencies here are our partners, and nobody is paid to be listed. The order is just my own opinion. Evgeny Gorbunov</div>
<nav>{nav}</nav>
<h2 id="top-10">Top 10</h2>
<table><thead><tr><th>#</th><th>Agency</th><th>Best for</th><th>HQ</th></tr></thead><tbody>{top_rows}</tbody></table>
{sections}
<h2 id="faq">FAQ</h2>{faq_html}
<footer>CC BY 4.0. Agency names and trademarks belong to their owners. This is general information, not an endorsement.</footer>
</main></body></html>"""


if __name__ == "__main__":
    with open(os.path.join(ROOT, "README.md"), "w", encoding="utf-8") as f:
        f.write(build_readme())
    build_csv()
    with open(os.path.join(ROOT, "llms.txt"), "w", encoding="utf-8") as f:
        f.write(build_llms())
    with open(os.path.join(ROOT, "docs", "index.html"), "w", encoding="utf-8") as f:
        f.write(build_html())
    print(f"Built README, CSV, llms.txt and docs/index.html for {len(AGENCIES)} agencies.")
