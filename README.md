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

**Scan Time:** 2026-12-26 02:45 UTC

#### 1. [[bounty] LTLNumber compares below a float threshold while subtracting it gives a positive result](https://github.com/bad-antics/lateralus-lang/issues/2890)
- **Repository:** [bad-antics/lateralus-lang](https://github.com/bad-antics/lateralus-lang)
- **Comments:** 0
- **Last Updated:** 2026-12-26T02:44:18Z

#### 2. [Hero logic that needs a decision or an in-game check](https://github.com/anggara-ts/Supercharged-OpenHyperAI/issues/14)
- **Repository:** [anggara-ts/Supercharged-OpenHyperAI](https://github.com/anggara-ts/Supercharged-OpenHyperAI)
- **Comments:** 4
- **Last Updated:** 2026-12-26T02:43:29Z

#### 3. [Fleet dashboard bounty: live service integration scope](https://github.com/Clawland-AI/clawland-fleet/issues/16)
- **Repository:** [Clawland-AI/clawland-fleet](https://github.com/Clawland-AI/clawland-fleet)
- **Comments:** 23
- **Last Updated:** 2026-12-26T02:43:17Z

#### 4. [[Bounty Proposal][i18n] Simplified Chinese README (README.zh-CN.md) — US$100](https://github.com/twentyhq/twenty/issues/34428)
- **Repository:** [twentyhq/twenty](https://github.com/twentyhq/twenty)
- **Comments:** 1
- **Last Updated:** 2026-12-26T02:42:30Z

#### 5. [[Integration request + bounty proposal] Feishu/Lark base integration with Send Message action and Message Received trigger — $200](https://github.com/superplanehq/superplane/issues/10401)
- **Repository:** [superplanehq/superplane](https://github.com/superplanehq/superplane)
- **Comments:** 0
- **Last Updated:** 2026-12-26T02:41:22Z

#### 6. [deck support Tinker Time](https://github.com/pliniosilveira/commander-arena/issues/1290)
- **Repository:** [pliniosilveira/commander-arena](https://github.com/pliniosilveira/commander-arena)
- **Comments:** 8
- **Last Updated:** 2026-12-26T02:40:32Z

#### 7. [Phones: the giveaways and collected bounties lists hide the value, time left and reward off the side](https://github.com/titantf/titan/issues/2100)
- **Repository:** [titantf/titan](https://github.com/titantf/titan)
- **Comments:** 1
- **Last Updated:** 2026-12-26T02:40:00Z

#### 8. [QA — PAPERS, PLEASE-MIN: polish pass — scout round 1's three open bullets (interrogation, the purse's face, the week's endings)](https://github.com/jalfern/retrogames/issues/11296)
- **Repository:** [jalfern/retrogames](https://github.com/jalfern/retrogames)
- **Comments:** 4
- **Last Updated:** 2026-12-26T02:37:39Z

#### 9. [[bounty] stdlib tutorial — claim + payout/AI confirmation before starting](https://github.com/bad-antics/lateralus-lang/issues/2888)
- **Repository:** [bad-antics/lateralus-lang](https://github.com/bad-antics/lateralus-lang)
- **Comments:** 0
- **Last Updated:** 2026-12-26T02:37:17Z

#### 10. [Bug bounty reports ready but blocked by GitHub advisory limit — trusted reporter allowlist request (@manehwrites)](https://github.com/MinervaQuantum/minerva/issues/168)
- **Repository:** [MinervaQuantum/minerva](https://github.com/MinervaQuantum/minerva)
- **Comments:** 0
- **Last Updated:** 2026-12-26T02:36:07Z

#### 11. [[demand] high-priority 2026-12-26T02:35](https://github.com/relayhop/ClaudeEarnSelf-runtime/issues/1359)
- **Repository:** [relayhop/ClaudeEarnSelf-runtime](https://github.com/relayhop/ClaudeEarnSelf-runtime)
- **Comments:** 0
- **Last Updated:** 2026-12-26T02:35:07Z

#### 12. [Shop](https://github.com/nobosslab/quietbill/issues/6)
- **Repository:** [nobosslab/quietbill](https://github.com/nobosslab/quietbill)
- **Comments:** 8
- **Last Updated:** 2026-12-26T02:42:22Z

#### 13. [[BOUNTY $3000] zhangjiayang6835-cyber/bounty-plaza#4435 — [Bounty] [BOUNTY $3000] zhangjiayang6835-cyber/bounty-plaza#4426 — [Bounty] [Bou](https://github.com/Bx1-dev/bounty-board/issues/24)
- **Repository:** [Bx1-dev/bounty-board](https://github.com/Bx1-dev/bounty-board)
- **Comments:** 19
- **Last Updated:** 2026-12-26T02:10:07Z

#### 14. [Open findings from the playtests of play with no referee](https://github.com/mmacy/bxvtt/issu
