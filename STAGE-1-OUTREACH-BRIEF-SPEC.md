# Stage 1 Outreach Brief Specification

Status: planning only. No implementation started.

## 1. Purpose

Stage 1 should turn one prospect company URL into a practical cold outreach brief for Xinhua salespeople.

The brief must answer:

- Who is this company?
- Why might they be relevant to Xinhua?
- Who should we contact?
- Why contact them now?
- What should we say in a cold email?
- What should we say in a cold call?
- What facts support the outreach angle?
- What information is missing?

The goal is not a long research report. The goal is a useful sales prep document.

## 2. Command Concept

Future command:

```text
xinhuan-sales outreach-brief <company_url>
```

Example:

```text
xinhuan-sales outreach-brief https://example-epc-company.com
```

Output:

```text
OUTREACH-BRIEF-[company-name].md
```

Optional JSON output later:

```text
OUTREACH-BRIEF-[company-name].json
```

## 3. Required Inputs

Minimum input:

- Company website URL.

Optional inputs:

- Company name.
- Country.
- Target product category.
- Target buyer type.
- Salesperson name.
- Sender company profile.
- Preferred language.

Defaults:

- Language: English.
- Sender: Xinhua Transformer.
- Output format: Markdown.

## 4. Output Structure

The Markdown brief should use this structure.

```markdown
# Xinhua Cold Outreach Brief: [Company Name]

Generated: [Date]
Website: [URL]
Confidence: [High / Medium / Low]

## 1. Executive Snapshot

| Field | Detail |
|---|---|
| Company | [Company Name] |
| Website | [URL] |
| Country / Region | [Country or Unknown] |
| Buyer Type | [EPC / Distributor / Utility / Factory / Contractor / Unknown] |
| Likely Xinhua Fit | [High / Medium / Low] |
| Best First Contact Role | [Role] |
| Best Outreach Channel | [Email / Phone / LinkedIn / Website Form / Unknown] |

## 2. Why This Company May Matter

- [Reason 1 with source]
- [Reason 2 with source]
- [Reason 3 with source]

## 3. Relevance To Xinhua

| Signal | Finding | Confidence | Source |
|---|---|---|---|
| Product / Service Match | [Finding] | [High/Medium/Low] | [URL] |
| Project Signal | [Finding] | [High/Medium/Low] | [URL] |
| Procurement Potential | [Finding] | [High/Medium/Low] | [URL] |
| Country / Logistics Fit | [Finding] | [High/Medium/Low] | [URL] |

## 4. Contact Intelligence

### Contacts Found

| Name | Title | Email / Phone | Likely Buying Role | Source | Confidence |
|---|---|---|---|---|---|
| [Name or Unknown] | [Title] | [Contact] | [Role] | [URL] | [High/Medium/Low] |

### Best Role To Ask For

[Recommended role and why]

## 5. Personalization Hooks

- [Hook 1: specific fact from website/project/news]
- [Hook 2]
- [Hook 3]

## 6. Cold Email Draft

**Subject:** [Subject line]

[Email body]

## 7. Cold Call Opener

[Short call opener script]

### First Qualifying Questions

1. [Question]
2. [Question]
3. [Question]

## 8. Follow-Up Message

[Short follow-up email or WhatsApp/LinkedIn message]

## 9. Likely Objections

| Objection | Suggested Response |
|---|---|
| [Objection] | [Response] |

## 10. Missing Information

- [Missing item 1]
- [Missing item 2]
- [Missing item 3]

## 11. Recommended Next Action

[One clear next action for the salesperson]

## 12. Sources Reviewed

- [URL 1]
- [URL 2]
- [URL 3]
```

## 5. Quality Rules

The brief must be:

- Short enough for a salesperson to read before a call.
- Evidence-based.
- Specific to the company.
- Clear about unknowns.
- Practical for cold email and cold calls.

Do not:

- Invent contacts.
- Invent projects.
- Claim certification or technical capability unless Xinhua has confirmed it.
- Write generic outreach.
- Use spammy language.
- Overstate confidence.

## 6. Confidence Levels

### High

Use when the fact is directly visible from a reliable source.

Examples:

- Company website lists "EPC contractor."
- Contact page shows email.
- Project page shows substation construction.

### Medium

Use when the fact is strongly inferred from several signals.

Examples:

- Company works in power infrastructure but does not explicitly mention transformers.
- Distributor sells related electrical equipment but not transformers.

### Low

Use when the fact is weak, incomplete, or based on limited evidence.

Examples:

- Company industry appears relevant but website has little detail.
- Contact role is guessed from generic department email.

## 7. Cold Email Rules

The email should:

- Be under 140 words.
- Mention one real personalization hook.
- State Xinhua clearly.
- Ask a low-friction question.
- Avoid exaggerated claims.
- Avoid generic openings like "I hope this email finds you well."

Preferred CTA examples:

- "Do you currently source distribution transformers for projects like this?"
- "May I send our transformer range and test/certification documents?"
- "Is procurement for transformers handled by your team or another department?"
- "Are you open to adding a China factory supplier for upcoming requirements?"

## 8. Cold Call Rules

The cold call opener should:

- Be under 30 seconds.
- Quickly say who Xinhua is.
- Mention why the call is relevant.
- Ask for the right role or confirm whether they handle sourcing.

Example structure:

```text
Hi, this is [Name] from Xinhua Transformer in China.
I saw that [Company] works on [specific project/industry signal].
I’m calling to ask whether your team sources distribution or power transformers for these projects,
or if procurement is handled by another department.
```

## 9. Missing Information Checklist

Always flag missing information that would improve outreach:

- No named procurement contact.
- No direct email.
- No phone number.
- No project evidence.
- No country or market focus.
- No transformer-specific signal.
- No evidence of import or international sourcing.
- No clear company size.
- No clear decision maker.

## 10. Stage 1 Success Criteria

Stage 1 is successful when a salesperson can use the brief to:

- Decide whether the company is worth contacting.
- Know who or which department to ask for.
- Send a first cold email.
- Make a first cold call.
- Understand what facts support the outreach.
- Know what to research next if the lead looks promising.

## 11. Out Of Scope For Stage 1

Do not include yet:

- Full CRM.
- Automatic email sending.
- Large-scale scraping.
- Login-based scraping.
- Paid contact enrichment.
- PDF reports.
- Dashboard UI.
- Complex AI agent orchestration.

Those belong in later stages.
