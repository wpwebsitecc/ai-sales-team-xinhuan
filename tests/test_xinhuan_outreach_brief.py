import importlib.util
import unittest
from pathlib import Path


MODULE_PATH = Path(__file__).resolve().parents[1] / "scripts" / "xinhuan_outreach_brief.py"
SPEC = importlib.util.spec_from_file_location("xinhuan_outreach_brief", MODULE_PATH)
brief = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(brief)


def sample_pages():
    return [
        {
            "url": "https://example-epc.com",
            "status": 200,
            "title": "Example EPC",
            "meta": {"description": "Example EPC delivers electromechanical contracting and substation projects."},
            "text": (
                "Example EPC is an electromechanical contracting company. "
                "We design, install, and commission 11kV and 33kV substations for industrial projects. "
                "Our teams support solar, oil and gas, factory, and warehouse customers in Abu Dhabi. "
                "Contact info@example-epc.com or +971 2 555 1234."
            ),
            "links": [],
            "html": "Contact info@example-epc.com or +971 2 555 1234.",
        }
    ]


class XinhuaOutreachBriefTests(unittest.TestCase):
    def test_classifies_priority_buyer_type(self):
        buyer_type, confidence, evidence = brief.classify_buyer_type(sample_pages())

        self.assertIn(buyer_type, {"EPC contractor", "Electrical contractor"})
        self.assertIn(confidence, {"High", "Medium"})
        self.assertTrue(evidence)

    def test_scores_good_transformer_relevance(self):
        pages = sample_pages()
        contacts = brief.extract_contacts(pages)
        buyer_type, _, _ = brief.classify_buyer_type(pages)
        fit_rows = brief.assess_fit(pages)
        score = brief.score_lead(buyer_type, contacts, fit_rows)

        self.assertGreaterEqual(score["score"], 70)
        self.assertIn(score["grade"], {"A+", "A", "B"})

    def test_renders_required_sections(self):
        pages = sample_pages()
        contacts = brief.extract_contacts(pages)
        buyer_type, buyer_confidence, buyer_evidence = brief.classify_buyer_type(pages)
        fit_rows = brief.assess_fit(pages)
        score = brief.score_lead(buyer_type, contacts, fit_rows)
        hooks = brief.pick_personalization_hooks(fit_rows, buyer_evidence)
        data = {
            "company_name": "Example EPC",
            "url": "https://example-epc.com",
            "generated": "2026-05-06",
            "description": "Example EPC delivers electromechanical contracting and substation projects.",
            "buyer_type": buyer_type,
            "buyer_confidence": buyer_confidence,
            "best_role": brief.ROLE_HINTS[buyer_type],
            "best_channel": "Email",
            "fit_rows": fit_rows,
            "contacts": contacts,
            "score": score,
            "hooks": hooks,
            "email": brief.generate_email("Example EPC", buyer_type, brief.ROLE_HINTS[buyer_type], hooks),
            "call_script": brief.generate_call_script("Example EPC", buyer_type, brief.ROLE_HINTS[buyer_type], hooks),
            "questions": ["Question one?"],
            "followup": brief.generate_followup("Example EPC", brief.ROLE_HINTS[buyer_type]),
            "objections": brief.likely_objections(),
            "missing": brief.missing_info(contacts, fit_rows),
            "action": brief.recommended_action(score, brief.ROLE_HINTS[buyer_type], contacts),
            "sources": ["https://example-epc.com"],
        }

        rendered = brief.render_markdown(data)

        self.assertIn("## 6. Cold Email Draft", rendered)
        self.assertIn("## 7. Cold Call Opener", rendered)
        self.assertIn("Xinhua", rendered)


if __name__ == "__main__":
    unittest.main()
