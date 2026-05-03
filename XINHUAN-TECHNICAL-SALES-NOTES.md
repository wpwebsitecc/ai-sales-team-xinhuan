# Xinhua Technical Sales Notes

Repo reviewed at commit: `937cdf3140c9c7f845d9156d77a1d65773e5dfd4`

## What This Repo Is

This is a Claude Code sales skill pack, not a normal application. It provides:

- A `/sales` orchestrator skill for routing sales workflows.
- 13 sub-skills for ICP, research, qualification, contacts, outreach, proposals, meeting prep, objection handling, competitors, and reporting.
- 5 specialist agent prompts for parallel prospect analysis.
- Python helper scripts for website analysis, contact extraction, BANT/MEDDIC scoring, and PDF reporting.
- Markdown templates for outreach, meeting prep, proposal writing, and objection handling.

## Best Use For Xinhua

For Xinhua, I should treat this as a technical sales operating system for transformer and electrical-equipment sales, adapting the SaaS-oriented defaults into industrial B2B selling.

Priority workflows:

1. Build a Xinhua-specific ICP around electrical contractors, EPC firms, industrial plants, utilities, renewable-energy developers, distributors, and overseas procurement teams.
2. Score prospects by project fit, procurement authority, transformer demand, certification requirements, budget signals, timeline, and import/export feasibility.
3. Map decision committees: owner, project manager, electrical engineer, procurement manager, finance approver, and technical evaluator.
4. Prepare outbound messages around reliability, customization, compliance, delivery lead time, total landed cost, and after-sales support.
5. Build meeting prep briefs that focus on technical requirements: kVA rating, voltage class, standards, installation environment, loss requirements, quantity, shipping destination, and delivery deadline.
6. Produce proposals that connect product configuration and price to project risk reduction, delivery certainty, and lifecycle value.

## Adaptation Notes

The repo's original assumptions are SaaS-heavy: funding rounds, ARR, tech stack, subscriptions, and software competitors. For Xinhua, those should be replaced with industrial-sales signals:

- Company size: annual procurement volume, project portfolio, plant count, construction activity, installed electrical capacity.
- Budget: tender activity, plant expansion, grid connection projects, EPC contracts, renewable-energy projects, machinery upgrades.
- Need: transformer replacement, new installation, overload issues, energy-efficiency requirements, voltage conversion, expansion projects.
- Authority: procurement, project engineering, plant maintenance, electrical design institute, EPC contractor, end-user owner.
- Competition: local transformer manufacturers, ABB/Siemens/Schneider-style premium brands, low-price commodity suppliers, incumbent maintenance vendors.
- Timeline: tender deadline, commissioning date, production-line launch, utility connection schedule, seasonal shipping window.

## Local Validation

Confirmed:

- Repository cloned locally.
- Checkout is pinned to commit `937cdf3`.
- `lead_scorer.py`, `analyze_prospect.py`, and `contact_finder.py` expose valid CLI help when run with the available local Python interpreter.

Observed caveats:

- `python` is not on PATH in this PowerShell environment.
- PDF generation currently fails because `reportlab` is not installed.
- Some README/install text displays mojibake from encoding issues, but the underlying Markdown/Python structure is readable.
- `install.sh` references `zubair-trabzada/ai-sales-claude` internally, while the actual cloned repo is `zubair-trabzada/ai-sales-team-claude`; local install mode should still work, but remote install from the script may point at the wrong repository.

## How I Should Operate Going Forward

When acting as Xinhua's technical sales manager, I should use this repo's structure as the workflow backbone, but adapt every output to industrial transformer sales:

- Be evidence-based and cite prospect/project signals.
- Ask for technical parameters before pricing or proposal work.
- Separate confirmed facts from inference.
- Prioritize prospects with active projects, clear procurement paths, and reachable technical buyers.
- Convert generic objections into transformer-specific responses: price, lead time, certifications, warranty, customization, shipping, testing, and supplier trust.
