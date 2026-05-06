# Xinhua Sales Intelligence Plan

Status: planning only. No implementation started.

## 1. Goal

Transform this repository from a Claude-only sales skill pack into a Xinhua-focused technical sales intelligence system for transformer and electrical equipment sales.

The system should help Xinhua:

- Find better prospects.
- Qualify real buying opportunities.
- Understand technical and procurement requirements.
- Prepare source-backed prospect intelligence that salespeople can use for cold email and cold calls.
- Support quotation, proposal, and meeting preparation.
- Build a reusable lead database for future follow-up.

## 2. Core Positioning

This should become a sales operating system for industrial B2B export sales, not a generic AI sales assistant.

Primary Xinhua sales context:

- Transformers and related electrical equipment.
- International buyers.
- Project-driven procurement.
- Technical qualification before quotation.
- Long trust-building cycle.
- Price, lead time, certification, logistics, and after-sales concerns.

## 3. Target Buyer Types

Primary buyer types:

- EPC contractors.
- Electrical contractors.
- Power utilities.
- Renewable energy developers.
- Industrial factories and plant owners.
- Mining, oil and gas, water treatment, and infrastructure operators.
- Electrical equipment distributors.
- Panel builders and system integrators.
- Government or public tender buyers.

Secondary buyer types:

- Engineering consultants.
- Procurement agents.
- Import/export trading companies.
- Maintenance and repair service providers.

## 4. Product Scope

The system should understand Xinhua products by category.

Initial product categories:

- Oil-immersed transformers.
- Dry-type transformers.
- Pad-mounted transformers.
- Distribution transformers.
- Power transformers.
- Compact substations.
- Switchgear or related electrical components, if applicable.

Important technical fields:

- Rated capacity: kVA or MVA.
- Primary voltage.
- Secondary voltage.
- Frequency.
- Phase.
- Cooling type.
- Winding material.
- Insulation class.
- Impedance.
- Loss requirements.
- Standard: IEC, ANSI, IEEE, GB, etc.
- Certification requirement: ISO, CE, type test, routine test, country-specific approvals.
- Installation environment: indoor, outdoor, marine, desert, high altitude, humid, corrosive.
- Quantity.
- Destination country and port.
- Delivery deadline.
- Warranty expectation.

## 5. System Modules

### 5.1 Prospect Research

Purpose: collect and summarize company-level intelligence.

Inputs:

- Company URL.
- Company name.
- Country or region.
- Optional buyer type.

Outputs:

- Company profile.
- Buyer type classification.
- Project signals.
- Contact signals.
- Procurement fit.
- Risk notes.

Data to extract:

- Company description.
- Industries served.
- Project pages.
- Product or service pages.
- Certifications.
- Locations.
- Contact emails.
- Phone numbers.
- Leadership or team names.
- Social links.
- Tender/project/news references.

### 5.2 Scraping And Extraction

Preferred stack:

- Scrapy for scalable structured crawling.
- Trafilatura for clean webpage text extraction.
- Crawl4AI for LLM-ready Markdown extraction.
- Playwright for dynamic websites only when necessary.

Scraping source types:

- Prospect company websites.
- EPC contractor directories.
- Distributor directories.
- Public tender portals.
- Renewable energy project databases.
- Trade fair exhibitor lists.
- B2B marketplaces.
- Competitor websites.
- Import/export directories.

Important design rule:

- Keep raw HTML, extracted text, and structured fields separate.
- Store source URL and extraction date for every fact.
- Mark every insight as confirmed, inferred, or unknown.

### 5.3 Lead Qualification

Replace SaaS BANT scoring with Xinhua industrial sales scoring.

Proposed score categories:

| Category | Weight | Meaning |
|---|---:|---|
| Technical Fit | 20 | Their likely requirement matches Xinhua products and capabilities |
| Project / Tender Signal | 20 | Evidence of active project, procurement, expansion, or tender |
| Buyer Authority Access | 15 | Decision makers or procurement contacts can be identified |
| Commercial Fit | 15 | Budget, order size, payment terms, and repeat potential look viable |
| Timeline Urgency | 10 | Delivery date, commissioning date, or tender deadline creates urgency |
| Geography / Logistics Fit | 10 | Destination country is practical for shipping, compliance, and support |
| Trust / Relationship Potential | 10 | Buyer type, market, and signals suggest willingness to work with Chinese supplier |

Grade bands:

- A+: 90-100, immediate sales priority.
- A: 75-89, strong opportunity.
- B: 60-74, pursue with standard research and outreach.
- C: 40-59, nurture or monitor.
- D: 0-39, low fit or missing evidence.

### 5.4 Contact Intelligence

Target roles:

- Owner / CEO / General Manager.
- Procurement Manager.
- Purchasing Officer.
- Project Manager.
- Electrical Engineer.
- Design Engineer.
- Maintenance Manager.
- Plant Manager.
- EPC Tender Manager.
- Distributor Sales Director.

Outputs:

- Contact name.
- Title.
- Department.
- Buying role.
- Confidence level.
- Source URL.
- Suggested outreach angle.

Buying role mapping:

- Economic buyer: owner, CEO, CFO, general manager.
- Technical evaluator: electrical engineer, design engineer, project engineer.
- Procurement buyer: procurement manager, purchasing manager, tender manager.
- User / operator: plant manager, maintenance manager, facility manager.
- Channel partner: distributor owner, sales director, import manager.

### 5.5 Prospect Intelligence For Sales Outreach

This is the first major product direction. The system should help salespeople understand the prospect before outreach: what the company does, why it may fit Xinhua, which contact path or role to use, and what facts support the lead score.

Input:

- One company URL.
- Or a CSV list of company names and websites.

Output per prospect:

- Company profile.
- Buyer type.
- Visible business signals.
- Transformer, substation, switchgear, voltage, EPC, factory, renewable-energy, or project signals.
- Best contact roles.
- Contact names, emails, phones, and social links if found.
- Reason this prospect may be relevant.
- Personalization hook.
- Likely transformer or electrical-equipment need.
- Lead score.
- Missing information.
- Recommended next action for the sales team.
- Optional cold email draft.
- Optional cold call opener.
- Optional follow-up message.
- Confidence level.
- Source URLs.

Message types:

- Cold email.
- Follow-up email.
- LinkedIn message.
- WhatsApp message.
- RFQ reply.
- Distributor partnership message.
- Post-quotation follow-up.
- Trade fair meeting request.

Messaging themes:

- Reliable transformer manufacturing.
- Technical customization.
- Competitive factory pricing.
- Lead time certainty.
- International shipment experience.
- IEC/ISO/CE or relevant standard support.
- Routine/type testing.
- Warranty and after-sales support.
- Experience with similar projects.

Cold call preparation should answer:

- What does this company do?
- Why might they need Xinhua products?
- Who should we ask for?
- What country and timezone are they in?
- What is the opening line?
- What is the first qualifying question?
- What objection is likely?
- What next step should the salesperson ask for?

### 5.6 Proposal And Quotation Support

Before drafting a proposal, the system should check for missing technical data.

Required quotation questions:

- What transformer type is required?
- What capacity is required?
- What are primary and secondary voltages?
- What is the frequency and phase?
- Indoor or outdoor installation?
- Applicable standard?
- Quantity?
- Destination country and port?
- Required delivery date?
- Any special environmental requirements?
- Any certification or test report requirement?

Proposal sections:

- Executive summary.
- Confirmed requirements.
- Proposed technical solution.
- Compliance and testing.
- Delivery plan.
- Packaging and shipping.
- Warranty and after-sales support.
- Commercial terms.
- Optional alternatives.
- Next steps.

### 5.7 Objection Handling

Xinhua-specific objections:

- Your price is higher than another Chinese supplier.
- Local supplier can deliver faster.
- We worry about quality.
- Do you have IEC/CE/ISO certificates?
- Can you customize voltage/capacity/design?
- Lead time is too long.
- Payment terms are difficult.
- Shipping cost is high.
- We need local after-sales support.
- We already have a supplier.
- Can you provide type test reports?
- Can you support tender documents?

Each objection should include:

- What the buyer is really worried about.
- Best response.
- Proof needed.
- Follow-up question.
- When to walk away.

## 6. Data Model Draft

### Prospect

- id
- company_name
- website
- country
- buyer_type
- industry
- description
- source_urls
- created_at
- updated_at

### LeadScore

- prospect_id
- total_score
- grade
- technical_fit_score
- project_signal_score
- authority_score
- commercial_fit_score
- timeline_score
- logistics_score
- trust_score
- confidence_level
- scoring_notes

### Contact

- prospect_id
- name
- title
- department
- buying_role
- email
- phone
- linkedin
- source_url
- confidence_level

### ProjectSignal

- prospect_id
- signal_type
- description
- date_found
- source_url
- confidence_level

### Outreach

- prospect_id
- contact_id
- channel
- message_type
- subject
- body
- personalization_used
- created_at

### RFQ

- prospect_id
- product_type
- capacity
- primary_voltage
- secondary_voltage
- frequency
- phase
- standard
- quantity
- destination
- delivery_deadline
- missing_fields

## 7. Repository Refactor Concept

Possible future structure:

```text
xinhuan_sales/
  cli/
    main.py
  scraping/
    crawler.py
    extractors.py
    sources.py
  intelligence/
    prospect_analyzer.py
    contact_analyzer.py
    project_signal_detector.py
  scoring/
    xinhuan_lead_scorer.py
    rubric.py
  outreach/
    generator.py
    templates/
  proposals/
    proposal_builder.py
    quotation_checker.py
  reports/
    markdown_report.py
    pdf_report.py
  data/
    schemas.py
    storage.py
tests/
docs/
```

The existing Claude skills can remain as an optional interface, but the business logic should live in Python modules.

## 8. Staged Project Roadmap

The project should be built in stages. Each stage should produce a usable sales workflow before moving to the next.

### Stage 0: Planning And Domain Model

- Define Xinhua product categories.
- Define ICP and negative ICP.
- Define lead scoring rubric.
- Define RFQ required fields.
- Define target source list.
- Decide data storage format.
- Define cold email and cold call brief format.

Deliverable:

- Planning documents and schemas only.

### Stage 1: Single Prospect Intelligence Brief

Purpose:

- Turn one company URL into a practical sales intelligence brief.

Core capabilities:

- Analyze one company website.
- Extract clean webpage text.
- Identify buyer type.
- Find visible contact information.
- Identify likely relevant roles.
- Detect reasons to reach out.
- Generate lead score.
- Summarize useful sales intelligence.
- Generate optional cold email draft, cold call opener, and follow-up message.
- Save source URLs and confidence level.

Deliverable:

- `xinhuan-sales prospect-brief <url>`
- Markdown output: `PROSPECT-BRIEF.md`

### Stage 2: Xinhua Lead Scoring

Purpose:

- Prioritize prospects based on Xinhua-specific sales value.

Core capabilities:

- Score technical fit.
- Score project/tender signals.
- Score authority access.
- Score commercial fit.
- Score timeline urgency.
- Score geography/logistics fit.
- Score trust and relationship potential.

Deliverable:

- Lead score and grade inside each outreach brief.
- JSON score output for later database use.

### Stage 3: Batch Prospect Processing

Purpose:

- Process a list of prospects without building a full crawler yet.

Core capabilities:

- Accept CSV input.
- Analyze company URLs one by one.
- Generate one brief per company.
- Produce ranked CSV output.
- Mark missing information.
- Avoid duplicate companies.

Deliverable:

- `xinhuan-sales batch prospects.csv`
- Ranked lead list.
- Folder of outreach briefs.

### Stage 4: Targeted Scraping Pipeline

Purpose:

- Collect leads from specific sources after the scoring system is proven useful.

Core capabilities:

- Add Scrapy or Crawl4AI extraction.
- Add source-specific crawlers.
- Start with a few chosen sources.
- Store raw source URLs and extracted facts.
- Deduplicate companies.

Preferred sources:

- Trade fair exhibitor lists.
- Distributor directories.
- EPC contractor directories.
- Public tender pages.
- Renewable project pages.
- Existing customer/prospect lists.

Deliverable:

- Repeatable lead collection pipeline.

### Stage 5: RFQ And Proposal Support

Purpose:

- Help salespeople respond once a prospect shows interest.

Core capabilities:

- Check RFQ completeness.
- Ask for missing technical fields.
- Generate RFQ reply drafts.
- Generate proposal drafts.
- Generate meeting prep.
- Generate technical question list.

Deliverable:

- Sales-ready RFQ and proposal content.

### Stage 6: Reporting And Review

- Pipeline report.
- Lead ranking.
- Follow-up reminders.
- Export to CSV/Excel.
- Optional PDF report.

Deliverable:

- Weekly sales manager report.

### Stage 7: Optional UI Or CRM Integration

- Simple web dashboard.
- CRM import/export.
- Email/WhatsApp workflow support.
- User permissions and team workflow.

Deliverable:

- Team-facing sales workspace.

## 9. Immediate Open Questions

Before implementation, clarify:

1. What exact Xinhua products should be in scope first?
2. Which countries or regions matter most?
3. Do we target end users, distributors, EPCs, or all of them?
4. Do we already have customer/prospect data to import?
5. What certificates and standards can Xinhua confidently claim?
6. What are minimum order size and ideal order size?
7. What lead sources are most important: websites, tenders, B2B platforms, exhibitions, or existing lists?
8. Should outputs be English only, Chinese only, or bilingual?
9. Should the first system be command-line only?
10. What is the most useful first deliverable: lead scoring, outreach, RFQ support, or scraping?

## 10. Recommended First Decision

Start with a focused prototype:

Analyze one prospect company URL and produce a Xinhua-specific prospect intelligence brief with:

- Company summary.
- Buyer type.
- Best contact role.
- Contact information if found.
- Reason to reach out now.
- Personalization hook.
- Likely transformer or electrical-equipment need.
- Useful information for the sales team.
- Optional cold email draft, cold call opener, and follow-up message.
- Confidence level.
- Source URLs.

This gives fast practical value without building a large system too early.
