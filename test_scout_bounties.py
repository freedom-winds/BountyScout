import unittest
from scout_bounties import format_notification_message, format_github_issue_title, is_clean_candidate

class TestScoutBounties(unittest.TestCase):
    def test_pluralization_multiple_bounties(self):
        bounties = [
            {"title": "Bounty 1", "repo": "user/repo1", "comments": 0, "url": "https://github.com/user/repo1/issues/1", "updated_at": "2026-12-20T20:00:00Z"},
            {"title": "Bounty 2", "repo": "user/repo2", "comments": 2, "url": "https://github.com/user/repo2/issues/2", "updated_at": "2026-12-20T20:05:00Z"}
        ]
        now_str = "2026-12-20 20:27 UTC"
        
        issue_title = format_github_issue_title(bounties)
        self.assertEqual(issue_title, "🎯 Bounty Alert: 2 New Opportunities found")
        self.assertNotIn("Opportunityies", issue_title)
        
        notif_msg = format_notification_message(bounties, now_str)
        self.assertIn("Found 2 new opportunities:", notif_msg)
        self.assertNotIn("opportunityies", notif_msg)

    def test_singular_bounty(self):
        bounties = [
            {"title": "Bounty 1", "repo": "user/repo1", "comments": 0, "url": "https://github.com/user/repo1/issues/1", "updated_at": "2026-12-20T20:00:00Z"}
        ]
        now_str = "2026-12-20 20:27 UTC"
        
        issue_title = format_github_issue_title(bounties)
        self.assertEqual(issue_title, "🎯 Bounty Alert: 1 New Opportunity found")
        
        notif_msg = format_notification_message(bounties, now_str)
        self.assertIn("Found 1 new opportunity:", notif_msg)

    def test_is_clean_candidate(self):
        # Valid issue
        valid_item = {
            "title": "Fix bug in authentication",
            "body": "Need help fixing auth bug",
            "comments": 2,
            "assignees": []
        }
        self.assertTrue(is_clean_candidate(valid_item))

        # PR skipped
        pr_item = {**valid_item, "pull_request": {}}
        self.assertFalse(is_clean_candidate(pr_item))

        # Assigned issue skipped
        assigned_item = {**valid_item, "assignees": ["someuser"]}
        self.assertFalse(is_clean_candidate(assigned_item))

        # Overcrowded thread skipped
        overcrowded_item = {**valid_item, "comments": 30}
        self.assertFalse(is_clean_candidate(overcrowded_item))

        # Spam item skipped
        spam_item = {**valid_item, "title": "Crypto Airdrop claim"}
        self.assertFalse(is_clean_candidate(spam_item))

if __name__ == "__main__":
    unittest.main()