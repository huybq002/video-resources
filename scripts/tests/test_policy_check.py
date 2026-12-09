import importlib.util
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "policy_check.py"
ORGS = {"Harvard", "Stanford", "Oxford", "Cambridge University", "NASA", "WHO", "CDC"}


def load():
    """Fresh module per test: policy_check keeps its findings and allow-list in module globals."""
    spec = importlib.util.spec_from_file_location("policy_check_under_test", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def findings(text, orgs=ORGS):
    pc = load()
    pc.CITE_ORGS.update(orgs)
    pc.scan(text, "t")
    return pc.problems


class CitedSourceTests(unittest.TestCase):
    def test_credited_institutions_are_allowed(self):
        for text in (
            "According to Harvard, the effect fades within weeks.",
            "A study at Stanford found people overspend on cards.",
            "Researchers at Oxford measured how prices are remembered.",
            "Data from the CDC shows how sleep changes with age.",
            "A Harvard study found the same pattern.",
            "Theo nghiên cứu của Oxford, thói quen này khá phổ biến.",
        ):
            with self.subTest(text=text):
                self.assertEqual(findings(text), [])

    def test_name_outside_a_citation_is_still_rejected(self):
        for text in (
            "Our hero works at Harvard and loses his savings.",
            "She walks into the Stanford bank to open an account.",
        ):
            with self.subTest(text=text):
                self.assertTrue(findings(text))

    def test_unlisted_names_are_never_allowed_as_sources(self):
        for text in (
            "According to Google, prices will rise.",
            "A study by Bitcoin researchers found a pattern.",
            "According to the FBI, the scheme ran for years.",
            "Data from Enron shows how it worked.",
        ):
            with self.subTest(text=text):
                self.assertTrue(findings(text))

    def test_default_config_keeps_the_strict_rule(self):
        self.assertTrue(findings("According to Harvard, the effect fades.", orgs=set()))

    def test_other_rules_are_unchanged(self):
        self.assertTrue(findings("According to Harvard you should invest in Acme."))
        self.assertTrue(findings("Based on a true story, according to Harvard."))


if __name__ == "__main__":
    unittest.main()
