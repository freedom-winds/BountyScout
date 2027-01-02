import unittest

import scout_bounties


class TestOpportunityPluralization(unittest.TestCase):
    def test_singular(self):
        self.assertEqual(scout_bounties.pluralize_opportunity(1), "opportunity")
        self.assertEqual(
            scout_bounties.pluralize_opportunity(1, capitalize=True),
            "Opportunity",
        )

    def test_plural(self):
        self.assertEqual(scout_bounties.pluralize_opportunity(0), "opportunities")
        self.assertEqual(scout_bounties.pluralize_opportunity(2), "opportunities")
        self.assertEqual(scout_bounties.pluralize_opportunity(17), "opportunities")
        self.assertEqual(
            scout_bounties.pluralize_opportunity(17, capitalize=True),
            "Opportunities",
        )

    def test_build_issue_title(self):
        self.assertEqual(
            scout_bounties.build_issue_title(1),
            "🎯 Bounty Alert: 1 New Opportunity found",
        )
        self.assertEqual(
            scout_bounties.build_issue_title(17),
            "🎯 Bounty Alert: 17 New Opportunities found",
        )


if __name__ == "__main__":
    unittest.main()