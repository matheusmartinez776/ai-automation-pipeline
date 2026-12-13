import unittest
import tempfile
from pathlib import Path
from pipeline import classify, run

def ticket(text):
    return {"id":"T1","subject":text,"description":"Example request"}

class Tests(unittest.TestCase):
    def test_categories(self):
        for text,category in [("invoice","billing"),("VPN","technical"),("password","access"),("phishing","security"),("directions","other")]:
            self.assertEqual(classify(ticket(text))["category"],category)
    def test_critical_bypasses_llm(self):
        def forbidden(_):
            self.fail("Must not call LLM")
        r=classify(ticket("malware"),forbidden)
        self.assertEqual(r["priority"],"high")
        self.assertTrue(r["human_review"])
    def test_llm_review(self):
        r=classify(ticket("invoice"),lambda _: '{"category":"technical"}')
        self.assertTrue(r["human_review"])
        self.assertEqual(r["mode"],"llm_suggestion")
    def test_invalid_llm(self):
        r=classify(ticket("invoice"),lambda _: '{"category":"delete_all"}')
        self.assertEqual(r["category"],"billing")
        self.assertTrue(r["human_review"])
    def test_malformed_llm(self):
        self.assertEqual(classify(ticket("invoice"),lambda _: "bad")["mode"],"rules_fallback")
    def test_invalid_input(self):
        with self.assertRaises(ValueError):
            classify(ticket(""))
    def test_ambiguous(self):
        self.assertTrue(classify(ticket("invoice and VPN"))["human_review"])
    def test_batch(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"tickets.csv"
            p.write_text("id,subject,description\nT1,invoice,example\nT1,VPN,duplicate\n=bad,invoice,invalid\n")
            r=run(p,Path(d)/"out")
            self.assertEqual((r["processed"],r["rejected"]),(1,2))
            self.assertTrue((Path(d)/"out"/"triage.csv").exists())
