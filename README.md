# omni-notifier

A centralized, serverless notification gateway for all my personal projects using GitHub Actions.

## Setup

1. In your repository settings on GitHub, go to **Secrets and variables** > **Actions**.
2. Add two repository secrets:
   - `TELEGRAM_BOT_TOKEN`: The token for your Telegram Bot (from BotFather).
   - `TELEGRAM_CHAT_ID`: The chat ID where you want to receive notifications.

## Triggering Notifications

### 1. From other GitHub Actions

You can trigger this notifier from other repositories using a `repository_dispatch` event. It requires a GitHub Personal Access Token (PAT) with `repo` access.

```yaml
- name: Notify Omni-Notifier
  uses: peter-evans/repository-dispatch@v3
  with:
    token: ${{ secrets.PAT_TOKEN }}
    repository: Vuxyn/omni-notifier
    event-type: notify
    client-payload: '{"message": "Hello from another project!"}'
```

### 2. Using cURL (From anywhere)

You can use a simple HTTP POST request to trigger the notification from any machine or script, as long as you have the PAT token:

```bash
curl -L \
  -X POST \
  -H "Accept: application/vnd.github+json" \
  -H "Authorization: Bearer ${{ secrets.PAT_TOKEN }}" \
  -H "X-GitHub-Api-Version: 2022-11-28" \
  https://api.github.com/repos/Vuxyn/omni-notifier/dispatches \
  -d '{"event_type": "notify", "client_payload": {"message": "Hello from cURL!"}}'
```

### 3. Manual Trigger

You can manually send a message by going to the **Actions** tab in this repository, selecting the **Omni Notifier** workflow, and clicking **Run workflow**. Enter your message and click Run.
