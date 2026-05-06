#!/usr/bin/env python3
"""
Xinhua Stage 1 Outreach Brief Generator.

Creates a transformer-focused cold outreach brief from one public company URL.

Usage:
    python scripts/xinhuan_outreach_brief.py https://example.com
    python scripts/xinhuan_outreach_brief.py https://example.com --output-dir reports
"""

import argparse
import datetime as dt
import html
import json
import re
import ssl
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urljoin, urlparse
from urllib.request import Request, urlopen


XINHUAN = {
    "company": "Hefei Xinhuan Transformer Co., Ltd.",
    "website": "http://www.ahbianyaqi.cn/",
    "sender": "Chuck Cheng",
    "email": "wpwebsitecc@gmail.com",
    "phone": "+86 181 1040 2889",
    "description": (
        "We are a China-based transformer manufacturer specializing in customized "
        "power distribution solutions including oil-immersed, dry-type transformers, "
        "substations, and switchgear."
    ),
}


SUBPAGES = [
    "/",
    "/about",
    "/about-us",
    "/company",
    "/services",
    "/solutions",
    "/projects",
    "/portfolio",
    "/products",
    "/industries",
    "/contact",
    "/contact-us",
]


BUYER_TYPE_KEYWORDS = {
    "EPC contractor": [
        "epc",
        "engineering procurement construction",
        "design and build",
        "turnkey",
        "contractor",
        "electromechanical contracting",
    ],
    "Electrical contractor": [
        "electrical contractor",
        "electrical contracting",
        "mep contractor",
        "electromechanical",
        "installation",
        "commissioning",
    ],
    "Renewable energy developer": [
        "solar",
        "renewable",
        "photovoltaic",
        "pv",
        "wind",
        "battery energy storage",
        "bess",
    ],
    "Industrial factory": [
        "factory",
        "manufacturing plant",
        "industrial plant",
        "production facility",
        "warehouse",
        "cement",
        "mining",
        "oil and gas",
    ],
    "Distributor": [
        "distributor",
        "trading",
        "supplier",
        "stockist",
        "authorized dealer",
    ],
    "Utility": [
        "utility",
        "power distribution company",
        "electricity board",
        "grid",
        "transmission company",
    ],
}


FIT_SIGNALS = {
    "Product / Service Match": [
        "transformer",
        "substation",
        "switchgear",
        "medium voltage",
        "mv",
        "distribution",
        "power distribution",
        "11kv",
        "10kv",
        "33kv",
        "35kv",
    ],
    "Project Signal": [
        "project",
        "tender",
        "epc",
        "turnkey",
        "construction",
        "installation",
        "commissioning",
        "design",
        "engineering",
    ],
    "Procurement Potential": [
        "procurement",
        "supply",
        "supplier",
        "purchase",
        "sourcing",
        "contract",
        "materials",
    ],
    "Country / Logistics Fit": [
        "uae",
        "abu dhabi",
        "dubai",
        "qatar",
        "saudi",
        "oman",
        "kuwait",
        "middle east",
        "africa",
        "latin america",
        "southeast asia",
    ],
}


ROLE_HINTS = {
    "EPC contractor": "Project Manager, Procurement Manager, or Electrical Engineering Manager",
    "Electrical contractor": "Procurement Manager or Electrical Project Manager",
    "Renewable energy developer": "Project Development Manager, EPC Manager, or Procurement Manager",
    "Industrial factory": "Plant Manager, Maintenance Manager, or Procurement Manager",
    "Distributor": "Owner, General Manager, or Import/Purchasing Manager",
    "Utility": "Procurement Department or Substation/Distribution Engineering Manager",
    "Unknown": "Procurement Manager or Electrical Engineering Manager",
}


class PageParser(HTMLParser):
    """Small HTML parser that keeps visible text, title, links, and meta fields."""

    def __init__(self):
        super().__init__()
        self.title = ""
        self.meta = {}
        self.links = []
        self.text_parts = []
        self._tag = ""
        self._skip = False
        self._in_title = False

    def handle_starttag(self, tag, attrs):
        attrs_dict = dict(attrs)
        self._tag = tag
        if tag in {"script", "style", "noscript"}:
            self._skip = True
        elif tag == "title":
            self._in_title = True
        elif tag == "meta":
            name = attrs_dict.get("name") or attrs_dict.get("property")
            content = attrs_dict.get("content")
            if name and content:
                self.meta[name.lower()] = html.unescape(content.strip())
        elif tag == "a":
            href = attrs_dict.get("href", "")
            label = attrs_dict.get("title", "")
            self.links.append({"href": href, "text": html.unescape(label.strip())})

    def handle_endtag(self, tag):
        if tag in {"script", "style", "noscript"}:
            self._skip = False
        elif tag == "title":
            self._in_title = False
        self._tag = ""

    def handle_data(self, data):
        if self._skip:
            return
        text = html.unescape(re.sub(r"\s+", " ", data)).strip()
        if not text:
            return
        if self._in_title:
            self.title += text
        self.text_parts.append(text)

    @property
    def text(self):
        return "\n".join(self.text_parts)


def normalize_url(url):
    parsed = urlparse(url)
    if not parsed.scheme:
        return "https://" + url
    return url


def fetch_url(url, timeout=12):
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/120.0 Safari/537.36"
        )
    }
    req = Request(url, headers=headers)
    try:
        with urlopen(req, timeout=timeout, context=ctx) as resp:
            charset = resp.headers.get_content_charset() or "utf-8"
            return resp.status, resp.read().decode(charset, errors="replace")
    except HTTPError as exc:
        return exc.code, ""
    except (URLError, TimeoutError, OSError):
        return None, ""


def parse_page(html_text):
    parser = PageParser()
    try:
        parser.feed(html_text)
    except Exception:
        pass
    return parser


def collect_pages(url):
    url = normalize_url(url)
    parsed = urlparse(url)
    base = f"{parsed.scheme}://{parsed.netloc}"
    pages = []
    seen = set()

    for path in SUBPAGES:
        page_url = base if path == "/" else urljoin(base, path)
        if page_url in seen:
            continue
        seen.add(page_url)
        status, body = fetch_url(page_url)
        if status == 200 and body:
            parsed_page = parse_page(body)
            pages.append(
                {
                    "url": page_url,
                    "status": status,
                    "title": parsed_page.title.strip(),
                    "meta": parsed_page.meta,
                    "text": parsed_page.text,
                    "links": parsed_page.links,
                    "html": body,
                }
            )

    return pages


def compact_text(text, limit=7000):
    cleaned = re.sub(r"\s+", " ", text).strip()
    return cleaned[:limit]


def extract_company_name(pages, url):
    for page in pages:
        for key in ("og:site_name", "application-name"):
            value = page["meta"].get(key, "").strip()
            if value:
                return value
        if page["title"]:
            title = re.split(r"\s-\s|\||:", page["title"])[0].strip()
            if 2 < len(title) < 80:
                return title
    host = urlparse(normalize_url(url)).netloc
    return host.replace("www.", "").split(".")[0].title()


def extract_description(pages):
    for page in pages:
        for key in ("description", "og:description", "twitter:description"):
            value = page["meta"].get(key, "").strip()
            if value:
                return value
    all_text = " ".join(page["text"] for page in pages)
    sentences = re.split(r"(?<=[.!?])\s+", compact_text(all_text, 1200))
    for sentence in sentences:
        if 80 <= len(sentence) <= 260:
            return sentence
    return "No concise company description found on public pages."


def extract_contacts(pages):
    email_pattern = re.compile(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}")
    phone_pattern = re.compile(
        r"(?:\+\d{1,3}[\s.-]?)?(?:\(?\d{2,4}\)?[\s.-]?)?\d{3,4}[\s.-]?\d{3,4}(?:[\s.-]?\d{2,4})?"
    )
    emails = set()
    phones = set()
    social = set()

    for page in pages:
        combined = page["html"] + "\n" + page["text"]
        for email in email_pattern.findall(combined):
            if not email.lower().endswith((".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp")):
                emails.add(email)
        for phone in phone_pattern.findall(combined):
            digits = re.sub(r"\D", "", phone)
            if 7 <= len(digits) <= 15:
                phones.add(re.sub(r"\s+", " ", phone).strip())
        for match in re.findall(r"https?://(?:www\.)?linkedin\.com/[^\s\"'<>]+", combined, re.I):
            social.add(match.rstrip("/"))

    return {
        "emails": sorted(emails)[:8],
        "phones": sorted(phones)[:8],
        "social": sorted(social)[:5],
    }


def find_keyword_evidence(pages, keywords, max_items=3):
    evidence = []
    for page in pages:
        text = compact_text(page["text"], 12000)
        lower = text.lower()
        for keyword in keywords:
            idx = lower.find(keyword.lower())
            if idx >= 0:
                start = max(0, idx - 90)
                end = min(len(text), idx + 170)
                snippet = text[start:end].strip()
                evidence.append(
                    {
                        "keyword": keyword,
                        "snippet": snippet,
                        "source": page["url"],
                    }
                )
                break
        if len(evidence) >= max_items:
            break
    return evidence


def classify_buyer_type(pages):
    all_text = " ".join(
        " ".join([page.get("title", ""), " ".join(page.get("meta", {}).values()), page["text"]])
        for page in pages
    ).lower()
    scores = {}
    for buyer_type, keywords in BUYER_TYPE_KEYWORDS.items():
        scores[buyer_type] = sum(1 for kw in keywords if kw in all_text)
    if "contract" in all_text:
        scores["EPC contractor"] += 2
        scores["Electrical contractor"] += 2
    if "epc" in all_text:
        scores["EPC contractor"] += 2
    best = max(scores.items(), key=lambda item: item[1])
    if best[1] == 0:
        return "Unknown", "Low", []
    confidence = "High" if best[1] >= 3 else "Medium"
    evidence = find_keyword_evidence(pages, BUYER_TYPE_KEYWORDS[best[0]], max_items=2)
    return best[0], confidence, evidence


def assess_fit(pages):
    rows = []
    for signal, keywords in FIT_SIGNALS.items():
        evidence = find_keyword_evidence(pages, keywords, max_items=1)
        if evidence:
            finding = evidence[0]["snippet"]
            confidence = "High"
            source = evidence[0]["source"]
            points = 1
        else:
            finding = "No clear public signal found."
            confidence = "Low"
            source = "Not found"
            points = 0
        rows.append(
            {
                "signal": signal,
                "finding": finding,
                "confidence": confidence,
                "source": source,
                "points": points,
            }
        )
    return rows


def score_lead(buyer_type, contacts, fit_rows):
    score = 0
    notes = []

    priority_buyers = {
        "EPC contractor",
        "Electrical contractor",
        "Industrial factory",
        "Renewable energy developer",
    }
    secondary_buyers = {"Distributor", "Utility"}

    if buyer_type in priority_buyers:
        score += 25
        notes.append(f"Priority buyer type: {buyer_type}.")
    elif buyer_type in secondary_buyers:
        score += 15
        notes.append(f"Secondary buyer type: {buyer_type}.")
    else:
        score += 5
        notes.append("Buyer type is not clear from public pages.")

    fit_points = sum(row["points"] for row in fit_rows)
    score += fit_points * 12
    notes.append(f"{fit_points}/4 Xinhua relevance signals found.")

    if contacts["emails"] or contacts["phones"]:
        score += 15
        notes.append("Public email or phone was found.")
    elif contacts["social"]:
        score += 8
        notes.append("Social contact path was found.")
    else:
        notes.append("No direct public contact path found.")

    if any("Project Signal" == row["signal"] and row["points"] for row in fit_rows):
        score += 8
    if any("Country / Logistics Fit" == row["signal"] and row["points"] for row in fit_rows):
        score += 4

    score = min(score, 100)
    if score >= 90:
        grade = "A+"
    elif score >= 75:
        grade = "A"
    elif score >= 60:
        grade = "B"
    elif score >= 40:
        grade = "C"
    else:
        grade = "D"

    confidence = "High" if score >= 70 and len(contacts["emails"] + contacts["phones"]) > 0 else "Medium"
    if score < 50:
        confidence = "Low"

    return {"score": score, "grade": grade, "confidence": confidence, "notes": notes}


def pick_personalization_hooks(fit_rows, buyer_evidence):
    hooks = []
    for item in buyer_evidence:
        hooks.append(f"Their website references {item['keyword']}: {item['snippet']}")
    for row in fit_rows:
        if row["points"] and len(hooks) < 3:
            hooks.append(f"{row['signal']}: {row['finding']}")
    if not hooks:
        hooks.append("Their public website suggests a possible electrical or industrial business, but stronger project evidence is needed.")
    return hooks[:3]


def escape_md(text):
    return (text or "").replace("\n", " ").replace("|", "\\|").strip()


def source_label(url):
    if not url or url == "Not found":
        return "Not found"
    return f"[source]({url})"


def generate_email(company_name, buyer_type, best_role, hooks):
    hook = hooks[0] if hooks else f"I found {company_name} while researching electrical project companies."
    hook = re.sub(r"\s+", " ", hook)
    hook = hook[:230].rstrip()
    return {
        "subject": "Transformer supply for your projects",
        "body": (
            f"Hi,\n\n"
            f"{hook}\n\n"
            f"I am Chuck Cheng from {XINHUAN['company']} in China. We manufacture oil-immersed "
            f"and dry-type transformers, compact substations, and switchgear for industrial and "
            f"power distribution projects.\n\n"
            f"For projects requiring customized 10kV, 11kV, 33kV, or 35kV solutions, we can support "
            f"with fast technical response, ISO certifications, CE, IEC type test reports, and routine "
            f"test reports.\n\n"
            f"Do you currently source transformers for these projects, or is this handled by your "
            f"{best_role.lower()}?\n\n"
            f"Best regards,\n"
            f"{XINHUAN['sender']}\n"
            f"{XINHUAN['company']}\n"
            f"{XINHUAN['email']} | WhatsApp: {XINHUAN['phone']}"
        ),
    }


def generate_call_script(company_name, buyer_type, best_role, hooks):
    hook = hooks[0] if hooks else f"I saw that {company_name} may work in electrical or industrial projects."
    hook = re.sub(r"\s+", " ", hook)
    hook = hook[:180].rstrip()
    return (
        f"Hi, this is Chuck Cheng from Hefei Xinhuan Transformer in China. "
        f"{hook} I am calling to ask whether your team sources distribution or power "
        f"transformers for these projects, or if procurement is handled by your {best_role.lower()}."
    )


def generate_followup(company_name, best_role):
    return (
        f"Hi,\n\n"
        f"Following up on my note about transformer and compact substation supply for {company_name}. "
        f"If your team has upcoming 10kV, 11kV, 33kV, or 35kV requirements, I can send our catalog, "
        f"technical range, and ISO/CE/test report documents for review.\n\n"
        f"Is transformer sourcing handled by your {best_role.lower()}, or should I contact another department?\n\n"
        f"Best regards,\n"
        f"Chuck Cheng"
    )


def likely_objections():
    return [
        (
            "We already have a supplier.",
            "That makes sense. We are not asking you to replace a working supplier immediately. We can be a backup factory option for customized or urgent project requirements.",
        ),
        (
            "Your price may not be the lowest.",
            "Understood. Xinhua is positioned as flexible, fast, and project-oriented, not the cheapest. We can review the specification and suggest a practical technical-commercial option.",
        ),
        (
            "We need certificates and test reports.",
            "We can share ISO 9001, ISO 14001, ISO 45001, CE, IEC type test reports, and routine test reports where applicable.",
        ),
    ]


def missing_info(contacts, fit_rows):
    missing = []
    if not contacts["emails"]:
        missing.append("No direct public email found.")
    if not contacts["phones"]:
        missing.append("No direct public phone number found.")
    if not any(row["signal"] == "Project Signal" and row["points"] for row in fit_rows):
        missing.append("No strong public project or tender signal found.")
    if not any(row["signal"] == "Product / Service Match" and row["points"] for row in fit_rows):
        missing.append("No transformer, substation, switchgear, or medium-voltage signal found.")
    if not missing:
        missing.append("Named procurement or engineering decision maker is still unknown.")
    return missing


def recommended_action(score, best_role, contacts):
    if score["grade"] in {"A+", "A", "B"}:
        if contacts["emails"]:
            return f"Send the cold email to {contacts['emails'][0]} and ask to be connected with the {best_role}."
        if contacts["phones"]:
            return f"Call {contacts['phones'][0]} and ask for the {best_role}."
        return f"Use the website contact form or LinkedIn path and ask for the {best_role}."
    return "Keep as a research/nurture lead until stronger project or contact evidence is found."


def build_brief(url):
    pages = collect_pages(url)
    if not pages:
        raise RuntimeError(f"No public pages could be fetched from {url}")

    url = normalize_url(url)
    company_name = extract_company_name(pages, url)
    description = extract_description(pages)
    contacts = extract_contacts(pages)
    buyer_type, buyer_confidence, buyer_evidence = classify_buyer_type(pages)
    fit_rows = assess_fit(pages)
    score = score_lead(buyer_type, contacts, fit_rows)
    best_role = ROLE_HINTS.get(buyer_type, ROLE_HINTS["Unknown"])
    hooks = pick_personalization_hooks(fit_rows, buyer_evidence)
    email = generate_email(company_name, buyer_type, best_role, hooks)
    call_script = generate_call_script(company_name, buyer_type, best_role, hooks)
    followup = generate_followup(company_name, best_role)
    reviewed = [page["url"] for page in pages]

    return {
        "company_name": company_name,
        "url": url,
        "generated": dt.date.today().isoformat(),
        "description": description,
        "buyer_type": buyer_type,
        "buyer_confidence": buyer_confidence,
        "best_role": best_role,
        "best_channel": "Email" if contacts["emails"] else "Phone" if contacts["phones"] else "Website form / LinkedIn",
        "fit_rows": fit_rows,
        "contacts": contacts,
        "score": score,
        "hooks": hooks,
        "email": email,
        "call_script": call_script,
        "questions": [
            "Do you currently source distribution or power transformers for these projects?",
            "Are there upcoming 10kV, 11kV, 33kV, or 35kV requirements this quarter?",
            "Is transformer procurement handled by your team or another department?",
        ],
        "followup": followup,
        "objections": likely_objections(),
        "missing": missing_info(contacts, fit_rows),
        "action": recommended_action(score, best_role, contacts),
        "sources": reviewed,
    }


def render_markdown(brief):
    contacts_rows = []
    if brief["contacts"]["emails"] or brief["contacts"]["phones"] or brief["contacts"]["social"]:
        for email in brief["contacts"]["emails"] or [""]:
            contacts_rows.append(["Unknown", "Unknown", email, "Company contact path", "Website", "Medium"])
        for phone in brief["contacts"]["phones"]:
            contacts_rows.append(["Unknown", "Unknown", phone, "Company contact path", "Website", "Medium"])
        for social in brief["contacts"]["social"]:
            contacts_rows.append(["Unknown", "Unknown", social, "Social contact path", "Website", "Low"])
    else:
        contacts_rows.append(["Unknown", "Unknown", "Not found", "Unknown", "Not found", "Low"])

    fit_table = "\n".join(
        f"| {escape_md(row['signal'])} | {escape_md(row['finding'])} | {row['confidence']} | {source_label(row['source'])} |"
        for row in brief["fit_rows"]
    )
    contact_table = "\n".join(
        f"| {escape_md(name)} | {escape_md(title)} | {escape_md(contact)} | {escape_md(role)} | {escape_md(source)} | {conf} |"
        for name, title, contact, role, source, conf in contacts_rows
    )
    hooks = "\n".join(f"- {escape_md(hook)}" for hook in brief["hooks"])
    questions = "\n".join(f"{idx}. {q}" for idx, q in enumerate(brief["questions"], 1))
    objections = "\n".join(
        f"| {escape_md(objection)} | {escape_md(response)} |"
        for objection, response in brief["objections"]
    )
    missing = "\n".join(f"- {item}" for item in brief["missing"])
    sources = "\n".join(f"- [{url}]({url})" for url in brief["sources"])
    score_notes = "\n".join(f"- {note}" for note in brief["score"]["notes"])

    return f"""# Xinhua Cold Outreach Brief: {brief['company_name']}

Generated: {brief['generated']}
Website: {brief['url']}
Confidence: {brief['score']['confidence']}

## 1. Executive Snapshot

| Field | Detail |
|---|---|
| Company | {escape_md(brief['company_name'])} |
| Website | {brief['url']} |
| Country / Region | Unknown |
| Buyer Type | {escape_md(brief['buyer_type'])} ({brief['buyer_confidence']} confidence) |
| Likely Xinhua Fit | {brief['score']['grade']} - {brief['score']['score']}/100 |
| Best First Contact Role | {escape_md(brief['best_role'])} |
| Best Outreach Channel | {escape_md(brief['best_channel'])} |

## 2. Why This Company May Matter

- {escape_md(brief['description'])}
{score_notes}

## 3. Relevance To Xinhua

| Signal | Finding | Confidence | Source |
|---|---|---|---|
{fit_table}

## 4. Contact Intelligence

### Contacts Found

| Name | Title | Email / Phone | Likely Buying Role | Source | Confidence |
|---|---|---|---|---|---|
{contact_table}

### Best Role To Ask For

Ask for the {brief['best_role']}. This role is the most likely path to confirm transformer sourcing, technical requirements, and the procurement contact.

## 5. Personalization Hooks

{hooks}

## 6. Cold Email Draft

**Subject:** {brief['email']['subject']}

{brief['email']['body']}

## 7. Cold Call Opener

{brief['call_script']}

### First Qualifying Questions

{questions}

## 8. Follow-Up Message

{brief['followup']}

## 9. Likely Objections

| Objection | Suggested Response |
|---|---|
{objections}

## 10. Missing Information

{missing}

## 11. Recommended Next Action

{brief['action']}

## 12. Sources Reviewed

{sources}
"""


def slugify(value):
    slug = re.sub(r"[^A-Za-z0-9]+", "-", value).strip("-")
    return slug or "prospect"


def write_outputs(brief, output_dir, write_json=False):
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    stem = f"OUTREACH-BRIEF-{slugify(brief['company_name'])}"
    md_path = output_path / f"{stem}.md"
    md_path.write_text(render_markdown(brief), encoding="utf-8")
    json_path = None
    if write_json:
        json_path = output_path / f"{stem}.json"
        json_path.write_text(json.dumps(brief, indent=2, ensure_ascii=False), encoding="utf-8")
    return md_path, json_path


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Generate a Xinhua cold outreach brief from one company URL."
    )
    parser.add_argument("url", help="Prospect company website URL")
    parser.add_argument("--output-dir", default=".", help="Directory for generated files")
    parser.add_argument("--json", action="store_true", help="Also write structured JSON output")
    args = parser.parse_args(argv)

    try:
        brief = build_brief(args.url)
        md_path, json_path = write_outputs(brief, args.output_dir, args.json)
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print(f"Generated: {md_path}")
    if json_path:
        print(f"Generated: {json_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
