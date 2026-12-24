#!/usr/bin/env python3
"""Daily auto-sync script run by GitHub Actions.
Fetches official https://higgsfield.ai/pricing.md and updates data/pricing.json + CATALOG.md.
"""
import datetime
import json
import pathlib
import re
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "pricing.json"
UA = "Mozilla/5.0 (compatible; HiggsfieldToolkitSync/1.0)"
FPR = "promptowy"


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.read().decode("utf-8", errors="ignore")


def main():
    md = fetch("https://higgsfield.ai/pricing.md")
    updated_m = re.search(r"Last updated:\s*([0-9-]+)", md)
    updated = updated_m.group(1) if updated_m else datetime.date.today().isoformat()

    existing = json.loads(DATA.read_text(encoding="utf-8"))
    plans = []
    in_ind = False
    for line in md.splitlines():
        if line.strip().startswith("## Individual plans"):
            in_ind = True
            continue
        if in_ind and line.strip().startswith("## "):
            break
        if in_ind and line.strip().startswith("|") and not line.strip().startswith("| ---"):
            cols = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cols) == 4 and cols[0].lower() != "plan":
                credits = int(re.sub(r"[^0-9]", "", cols[1]) or "0")
                m_prices = re.findall(r"\$([0-9]+(?:\.[0-9]+)?)", cols[2])
                a_prices = re.findall(r"\$([0-9]+(?:\.[0-9]+)?)", cols[3])
                name = cols[0]
                if name == "Ultra" and credits:
                    name = f"Ultra {credits // 1000}k"
                plans.append(
                    {
                        "plan": name,
                        "credits": credits,
                        "regular_monthly_usd": float(m_prices[-1]) if m_prices else 0,
                        "first_month_usd": float(m_prices[0]) if m_prices else 0,
                        "annual_monthly_usd": float(a_prices[0]) if a_prices else 0,
                        "monthly_text": cols[2],
                        "annual_text": cols[3],
                    }
                )
    if plans:
        existing["individual_plans"] = plans
    existing["official_last_updated"] = updated
    DATA.write_text(json.dumps(existing, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # Fetch apps count from official sitemap
    apps_xml = fetch("https://higgsfield.ai/apps/sitemap.xml")
    apps = sorted(set(re.findall(r"<loc>(.*?)</loc>", apps_xml)))

    lines = [
        "# Higgsfield Live Pricing & Official Tool Catalog",
        "",
        f"> Auto-synced from official `higgsfield.ai/pricing.md` (last updated: **{updated}**). "
        "Disclosure: links below include affiliate parameter `?fpr=promptowy`.",
        "",
        "## Individual Plans (USD)",
        "",
        "| Plan | Credits / mo | Monthly billing | Annual billing | Regular $/credit |",
        "|---|---:|---|---|---:|",
    ]
    for p in existing["individual_plans"]:
        upc = f"${p['regular_monthly_usd']/p['credits']:.4f}" if p["credits"] > 0 else "-"
        lines.append(
            f"| **{p['plan']}** | {p['credits']:,} | {p.get('monthly_text', p['regular_monthly_usd'])} | "
            f"{p.get('annual_text', p['annual_monthly_usd'])} | {upc} |"
        )
    lines += [
        "",
        f"Check live regional pricing: [Higgsfield Official Pricing](https://higgsfield.ai/pricing?fpr={FPR}&fp_sid=gh-catalog)",
        "",
        f"## Official Higgsfield Apps ({len(apps)} indexed)",
        "",
    ]
    for u in apps[:40]:
        slug = u.rstrip("/").split("/")[-1]
        lines.append(f"- [{slug}]({u}?fpr={FPR}&fp_sid=gh-app-{slug[:24]})")
    (ROOT / "CATALOG.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Synced pricing ({updated}), {len(plans)} plans, {len(apps)} apps.")


if __name__ == "__main__":
    main()
