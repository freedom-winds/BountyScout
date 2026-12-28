# 🎯 Bounty Scout: Hourly Notification System

A lightweight, state-tracking GitHub bounty scanner that runs **hourly**, searches for new open bounties, filters out competitive/crypto spam, and alerts you instantly.

Since it tracks seen bounty URLs, **it will only notify you once per bounty** (no spam).

---

## 🚀 How It Works

1. **GitHub Action Scheduled Trigger:** Runs automatically at minute `0` of every hour.
2. **Scouts GitHub:** Queries active bounty search keywords using the GitHub Search API.
3. **Triages Candidates:** Skips pull requests, already-assigned issues, overcrowded threads (>25 comments), and crypto-related spam.
4. **State Machine Comparison:** Composed against `seen_bounties.json` to extract strictly **new** opportunities.
5. **Instant Notifications:** Dispatches updates through your preferred channel (GitHub Issues, Telegram, or Discord).
6. **Persists State:** Saves the updated seen list back to the repository so you don't receive duplicate alerts on the next run.

---

## 🛠️ Step-by-Step Setup

### 1. Repository File Structure
```text
BountyScout/
├── .github/
│   └── workflows/
│       └── bounty-scout.yml      # GitHub Actions workflow (hourly schedule)
├── scout_bounties.py              # Core scout + notification script
├── seen_bounties.json             # Auto-created on first run (state persistence)
└── README.md
```

### 2. Choose Your Notification Method

#### 📬 Option A: Native GitHub Issues (Zero Setup - Recommended)
The script will automatically open a structured issue labeled `bounty-alert` in your own repository containing links to the new opportunities.
- **Why it's great:** Zero setup! You will get an email and/or mobile push notification directly from the GitHub app if you are watching your repository.
- **Setup:** None required. The built-in `GITHUB_TOKEN` handles everything.

---

#### 💬 Option B: Telegram Channel/Chat Alerts
The scout will send markdown alerts directly to your Telegram chat or channel.

1. **Create a Bot:** Message `@BotFather` on Telegram, send `/newbot`, and copy the **API Token**.
2. **Get your Chat ID:** Send a message to your new bot, then open `https://api.telegram.org/botYOUR_BOT_TOKEN/getUpdates` in your browser. Look for `"chat":{"id":123456789}`. Copy that numeric ID.
3. **Add Secrets to GitHub:**
   - Go to your repository **Settings** > **Secrets and variables** > **Actions**.
   - Create a repository secret named `TELEGRAM_BOT_TOKEN` with your bot's token.
   - Create a repository secret named `TELEGRAM_CHAT_ID` with your numeric chat ID.

---

#### 🎮 Option C: Discord Channel Alerts
The scout will push formatted alerts directly to a channel in your Discord server.

1. **Create Webhook:** Go to your Discord server, click channel settings (gear icon) > **Integrations** > **Webhooks** > **Create Webhook**. Copy the Webhook URL.
2. **Add Secrets to GitHub:**
   - Go to your repository **Settings** > **Secrets and variables** > **Actions**.
   - Create a repository secret named `DISCORD_WEBHOOK_URL` with your webhook URL.

---

## 🧪 Triggering Manually
You can test the setup immediately without waiting for the next hour:
1. Go to your repository on GitHub.
2. Click on the **Actions** tab.
3. Select **Scout Active Bounties Hourly** from the sidebar.
4. Click the **Run workflow** dropdown and select **Run workflow**.

Happy bounty hunting! 🚀

### Active Bounty Scan Results

**Scan Time:** 2026-12-26 20:38 UTC

#### 1. [[Integration request + bounty proposal] Mattermost base integration with Send Message action and Message Received trigger — $200](https://github.com/superplanehq/superplane/issues/10409)
- **Repository:** [superplanehq/superplane](https://github.com/superplanehq/superplane)
- **Comments:** 0
- **Last Updated:** 2026-12-26T20:36:45Z

#### 2. [Proposal: Persian getting-started guide](https://github.com/akash-network/website/issues/1503)
- **Repository:** [akash-network/website](https://github.com/akash-network/website)
- **Comments:** 0
- **Last Updated:** 2026-12-26T20:35:37Z

#### 3. [Proposal: Arabic, Turkish and Urdu FAQ + Getting Started bundle](https://github.com/NoFxAiOS/nofx/issues/1822)
- **Repository:** [NoFxAiOS/nofx](https://github.com/NoFxAiOS/nofx)
- **Comments:** 0
- **Last Updated:** 2026-12-26T20:34:44Z

#### 4. [Feedback: Slaves Issue](https://github.com/VlcekM/MeitouClient/issues/3911)
- **Repository:** [VlcekM/MeitouClient](https://github.com/VlcekM/MeitouClient)
- **Comments:** 0
- **Last Updated:** 2026-12-26T20:34:25Z

#### 5. [[Imperial × Crust bounty] IMP-02: Fictional market-record normalization (0.25 SOL)](https://github.com/Solizardking/Crust/issues/765)
- **Repository:** [Solizardking/Crust](https://github.com/Solizardking/Crust)
- **Comments:** 16
- **Last Updated:** 2026-12-26T20:34:22Z

#### 6. [Proposal: Persian getting-started guide (docs bounty)](https://github.com/hashgraph/guardian/issues/7728)
- **Repository:** [hashgraph/guardian](https://github.com/hashgraph/guardian)
- **Comments:** 0
- **Last Updated:** 2026-12-26T20:33:12Z

#### 7. [client-2.1.0.tgz: 14 vulnerabilities (highest severity is: 8.8)](https://github.com/KOSASIH/lalamall/issues/22)
- **Repository:** [KOSASIH/lalamall](https://github.com/KOSASIH/lalamall)
- **Comments:** 0
- **Last Updated:** 2026-12-26T20:32:14Z

#### 8. [[bounty] Python port of a knitted sleeve shaping planner](https://github.com/bad-antics/lateralus-lang/issues/2987)
- **Repository:** [bad-antics/lateralus-lang](https://github.com/bad-antics/lateralus-lang)
- **Comments:** 0
- **Last Updated:** 2026-12-26T20:27:19Z

#### 9. [lint-staged-7.0.0.tgz: 21 vulnerabilities (highest severity is: 9.8)](https://github.com/yydso/vue/issues/16)
- **Repository:** [yydso/vue](https://github.com/yydso/vue)
- **Comments:** 0
- **Last Updated:** 2026-12-26T20:25:10Z

#### 10. [[BOUNTY CLAIM] Proposal: Persian (Farsi) translation of main documentation and FAQ](https://github.com/NoFxAiOS/nofx/issues/1821)
- **Repository:** [NoFxAiOS/nofx](https://github.com/NoFxAiOS/nofx)
- **Comments:** 0
- **Last Updated:** 2026-12-26T20:25:09Z

#### 11. [Proposal: Bahasa Indonesia translation of Using_Zcash/Wallets.md (last non-archive ID gap, 258/262)](https://github.com/ZecHub/zechub/issues/3234)
- **Repository:** [ZecHub/zechub](https://github.com/ZecHub/zechub)
- **Comments:** 0
- **Last Updated:** 2026-12-26T20:24:16Z

#### 12. [Proposal: Persian introduction and network basics](https://github.com/D2-Xode/xode-wiki-site/issues/18)
- **Repository:** [D2-Xode/xode-wiki-site](https://github.com/D2-Xode/xode-wiki-site)
- **Comments:** 0
- **Last Updated:** 2026-12-26T20:23:23Z

#### 13. [Shop](https://github.com/nobosslab/quietbill/issues/16)
- **Repository:** [nobosslab/quietbill](https://github.com/nobosslab/quietbill)
- **Comments:** 1
- **Last Updated:** 2026-12-26T20:17:01Z

#### 14. [[Bounty] BUILD-07: Bounded byte-record parser (0.25 SOL)](https://github.com/Solizardking/Crust/issues/731)
- **Repository:** [Solizardking/Crust](https://github.com/Solizardking/Crust)
- **Comments:** 8
- **Last Updated:** 2026-12-26T20:13:40Z

#### 15. [[BOUNTY][Docs] Indonesian (id) self-host guide (SELF_HOST.id.md) — US$50 proposal](https://github.com/firecrawl/firecrawl/issues/6696)
- **Repository:** [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl)
- **Comments:** 0
- **Last Updated:** 2026-12-26T20:19:01Z
