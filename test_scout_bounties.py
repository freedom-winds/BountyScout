"""Unit tests for the bounty scout triage and alert formatting logic."""

import unittest

from scout_bounties import build_alert_title, is_clean_candidate, pluralize_opportunity


def make_issue(**overrides):
    """Build a minimal GitHub search issue payload for testing."""
    issue = {
        "title": "Fix the documentation typo",
        "body": "There is a small typo in the README.",
        "comments": 0,
        "assignees": [],
        "labels": [],
    }
    issue.update(overrides)
    return issue


class PluralizationTests(unittest.TestCase):
    def test_singular(self):
        self.assertEqual(pluralize_opportunity(1), "opportunity")

    def test_plural(self):
        self.assertEqual(pluralize_opportunity(2), "opportunities")
        self.assertEqual(pluralize_opportunity(16), "opportunities")

    def test_alert_title_singular(self):
        self.assertEqual(
            build_alert_title(1),
            "🎯 Bounty Alert: 1 New Opportunity found",
        )

    def test_alert_title_plural_is_correctly_spelled(self):
        title = build_alert_title(16)
        self.assertEqual(title, "🎯 Bounty Alert: 16 New Opportunities found")
        self.assertNotIn("Opportunityies", title)


class TriageTests(unittest.TestCase):
    def test_accepts_normal_bounty_issue(self):
        self.assertTrue(is_clean_candidate(make_issue(title="[BOUNTY] $50 fix docs")))

    def test_rejects_own_alert_issue_by_title(self):
        issue = make_issue(title="🎯 Bounty Alert: 16 New Opportunityies found")
        self.assertFalse(is_clean_candidate(issue))

    def test_rejects_own_alert_issue_without_emoji(self):
        issue = make_issue(title="Bounty Alert: 5 New Opportunities found")
        self.assertFalse(is_clean_candidate(issue))

    def test_rejects_own_alert_issue_by_label(self):
        issue = make_issue(title="Weekly report", labels=[{"name": "bounty-alert"}])
        self.assertFalse(is_clean_candidate(issue))

    def test_rejects_pull_requests(self):
        self.assertFalse(is_clean_candidate(make_issue(pull_request={})))

    def test_rejects_assigned_issues(self):
        self.assertFalse(is_clean_candidate(make_issue(assignees=[{"login": "someone"}])))

    def test_rejects_overcrowded_threads(self):
        self.assertFalse(is_clean_candidate(make_issue(comments=26)))


if __name__ == "__main__":
    unittest.main()
