<p align="center">
  <img src="assets/tibot.webp" alt="tibot icon" width="128">
</p>

<h1 align="center">tibot</h1>

<p align="center">Follow Codex usage reset announcements from @thsottiaux in Discord channels and DMs.</p>

<p align="center">
  <a href="#quick-start">Quick start</a> · <a href="#commands">Commands</a> · <a href="#self-hosting">Self-hosting</a> · <a href="#configuration">Configuration</a> · <a href="#development">Development</a>
</p>

<p align="center">
  <a href="https://discord.com/oauth2/authorize?client_id=1577923406010261615">Add tibot to Discord</a> · <a href="SETUP.ja.md">日本語セットアップガイド</a>
</p>

## Quick start

Choose **Add to My Apps** for private commands or **Add to Server** for channel alerts. Adding the bot to a server requires **Manage Server**.

| Where you want alerts | What to do |
| --- | --- |
| Server channel | A channel or server manager runs `/tibot channel on` in each destination. Run `/tibot mention add` to receive mentions there. |
| Direct message | Run `/tibot dm on`. Your subscription starts when Discord delivers the confirmation DM. If it fails, check that you share a server with tibot and allow DMs there. |

Run `/tibot test` to preview the latest available post without changing the live feed position. A channel manager who has joined the mention list can use `/tibot test ping_me:true` to test their own mention.

Use `/tibot help` for instructions or `/tibot language value:ja` to switch your personal replies and alerts to Japanese.

The free [Codex Reset feed](https://codex-reset.com/) includes selected posts from [@thsottiaux](https://x.com/thsottiaux). It can omit posts or replies. Alerts describe public announcements. They cannot confirm your account’s remaining quota.

## Commands

| Command | Description |
| --- | --- |
| `/tibot channel on` | Enable alerts in the current server text channel. Requires management permission. |
| `/tibot channel off` | Stop channel alerts, cancel pending deliveries, and clear its mention list. Requires management permission. |
| `/tibot mention add [user]` | Subscribe yourself to channel mentions. Management permission is required to select another member. |
| `/tibot mention remove [user]` | Unsubscribe yourself from channel mentions. Management permission is required to select another member. |
| `/tibot mention list` | Show the current channel's configured users privately. |
| `/tibot dm on` | Subscribe yourself to DM alerts after receiving a confirmation DM. |
| `/tibot dm off` | Unsubscribe yourself from DM alerts. |
| `/tibot language value:<language> [scope:<me\|channel\|server>]` | Set your personal language, channel language, or server default. |
| `/tibot status` | Show source health, language settings, channel settings, and your DM status. |
| `/tibot help` | Show the command guide in your preferred language. |
| `/tibot test [dm] [ping_me]` | Preview the latest available post. With a personal install, the preview is private unless you run it as a channel manager where Tibot is server-installed. Use `dm:true` to send it to your DMs. For a channel test, `ping_me:true` mentions you if you are registered. |

The **View on X** button opens the source post. **Translate** opens a private language picker. It uses the original stored post and does not modify the shared message. The English option shows the original. Translation uses the configured provider, and failures retain the original text. New notification buttons remain usable after restarts when the data directory is retained.

Configuration replies are visible only to the person running the command. A DM subscription is global per user and can coexist with channel subscriptions. Channel mentions support up to 50 individual users. Only registered users appear in the spoiler text. Roles, `@everyone`, and `@here` are excluded.

### Language settings

| Language | Value | Display name |
| --- | --- | --- |
| English (default) | `en` | English |
| Japanese | `ja` | 日本語 |
| Korean | `ko` | 한국어 |
| Simplified Chinese | `zh-CN` | 简体中文 |
| Traditional Chinese | `zh-TW` | 繁體中文 |

Choose a language for your DMs and replies, a channel, or the server default.

| Setting | Command | Applies to |
| --- | --- | --- |
| Personal Japanese | `/tibot language value:ja scope:me` | Your private command responses and DM notifications. |
| Personal Korean | `/tibot language value:ko scope:me` | Your private command responses and DM notifications. |
| Personal English | `/tibot language value:en scope:me` | Your private command responses and DM notifications. |
| Channel Japanese | `/tibot language value:ja scope:channel` | Notifications in the current registered server text channel. |
| Channel Simplified Chinese | `/tibot language value:zh-CN scope:channel` | Notifications in the current registered server text channel. |
| Channel Traditional Chinese | `/tibot language value:zh-TW scope:channel` | Notifications in the current registered server text channel. |
| Channel English | `/tibot language value:en scope:channel` | Notifications in the current registered server text channel. |
| Server Japanese | `/tibot language value:ja scope:server` | Alerts in server channels without a channel-specific language. Requires Manage Server. |

`scope` defaults to `me`. Changing a channel's language requires channel/server management permission. Personal preferences can be saved before enabling DMs. Channel and personal language choices are independent, persist across restarts, and remain saved when a subscription is disabled and enabled again.

A channel uses its own language setting first, then the server default, then `DEFAULT_LANGUAGE` (`en` by default). DMs and private replies use the personal preference or `DEFAULT_LANGUAGE`.

Command descriptions in Discord's command picker follow the Discord client's language, with English as the default. Command names and option identifiers remain English so examples such as `/tibot channel on` work consistently. Command replies and notifications follow the saved settings described above.

#### Interface language and post translation

Interface strings are translated locally from bundled catalogs. They need no translation API. English notifications show the original source text. Non-English notifications try to add a translation in the selected language when a provider is enabled, while keeping the original text and link. Simplified and Traditional Chinese are separate targets. Cached translations are reused only for the same post, provider, and target language.

MyMemory is an optional anonymous service with usage and request-size limits. Posts that are too long or unsuitable for a request, quota errors, and service failures fall back to the original. The bot does not automatically switch to a paid provider.

Set `TRANSLATION_PROVIDER=none` to disable post translation entirely. This does **not** disable localized menus, replies, or embed labels. Optional DeepL and local Ollama adapters also support the selected target language. See [Configuration](#configuration).

### Reset types and progress

Notifications show a reset type based on the original English post.

| Label | Meaning |
| --- | --- |
| **Global reset** | An automatic reset of the eligible usage allowances. |
| **Banked reset** | A reset saved to an account for later use. Receiving it does not itself refresh usage. |
| **Global + Banked reset** | The post describes both an automatic reset and a separate banked reset. |
| **Not specified** | Neither the original evidence nor the completion default below resolves the type. |

Each reset action retains its own type and state.

| State | Meaning in the post |
| --- | --- |
| **Announced** | A future reset or grant is promised. |
| **In progress** | The reset or grant is being applied or is still propagating. |
| **Completed** | A direct or unspecified reset is reported complete. |
| **Available to use** | A banked grant is reported delivered for later redemption. |

A Global completion and a Banked promise in the same post appear as separate **Reset updates**. Historical banked balances do not establish a new grant. Questions, hints, and uncertain wording can remain unclassified while their original text is retained.

<details>
<summary>How tibot classifies announcements and linked replies</summary>

The classifier runs locally using rules developed from reviewed announcement examples, with no API key, model download, or inference service. Replenishing current usage allowances is a Global action. Adding a stored reset for later use is a Banked grant. Redeeming a saved reset is a Banked use. The words `global` and `banked` are not required. It also checks tense, negation, uncertainty, and propagation qualifiers.

Classification uses the original text, so translation does not change its category. Feed editorial labels, `scope`, and nearby timestamps are not classification evidence. The default `reset` monitor also accepts supported usage-replenishment statements without that literal word. Explicit password, database, device, and conversation resets are excluded from this default monitor. Questions and uncertain reset-related posts retain neutral notifications. Other configured keywords keep literal substring matching.

For `@thsottiaux`, a completed reset without a specified type, such as **the reset is done**, defaults to **Global · Automatic / Completed**. Explicit Banked wording and verified Banked reply/quote context take priority. Ambiguous mixed announcements and possible same-post Banked references block this default. A clearly separate future Banked grant keeps its own state. This is a notification policy for the monitored author, not a claim that the word *done* itself identifies a Global reset. It does not apply to other authors, unspecified future plans, or standalone **Done** without a reset referent.

Short updates can use explicit reply or quote links to observed posts by the same author. The bot follows at most two links, keeps up to 512 observations per source for 14 days, and shows a **Context** link when that evidence changes the classification. It never copies a parent's completion state. A parent mentioning both types cannot make a bare confirmation mean that both completed. The default `reset` keyword also permits unambiguous short reset updates. Other configured keywords keep literal substring matching.

A short completion report can also use an observed direct explanation reply from the same author. The original must state completion itself, and the reply must identify the completed usage reset or delivered stored grant. Conflicting explanations remain unresolved. This can refine a pending notification without retranslating its body. Already sent messages are not edited or replayed.

Context requires the source to supply the relationship and the parent to have been observed. The free feed may omit quoted-post IDs or entire posts, so some short confirmations remain unknown or are not delivered. Context is cached during the initial baseline without replaying historical notifications.

Completion reflects what the post reports. The bot does not verify an individual account's usage. “Global” refers to the accounts and allowances covered by the offer. See OpenAI's [How resets work in Codex](https://help.openai.com/en/articles/20001498-how-resets-work-in-codex) for the official definitions.

The [historical-post research](docs/research/reset-history-2026-12-03.md) records the collection method, source-quality problems, per-post interpretations, regression coverage, and remaining limits.

</details>

## Self-hosting

### Requirements

Choose Python 3.11 or later for a local installation, or use Docker Compose. Both options need a Discord bot token and an internet connection. The default feed and translation service require no API keys. Keep the host running to receive alerts.

### 1. Set up Discord

Create a dedicated application in the [Discord Developer Portal](https://discord.com/developers/applications), then obtain its bot token.

On **Installation**, enable **Guild Install** for server alerts and **User Install** for personal commands. Select **Discord Provided Link** and set defaults for the installation types you enable.

| Installation | Scopes | Bot permissions |
| --- | --- | --- |
| Guild Install | `bot`, `applications.commands` | View Channel, Send Messages, Embed Links |
| User Install | `applications.commands` | |

To share the link with other server managers, enable **Public Bot** on the **Bot** page. Destination text channels must allow the listed bot permissions. Members need permission to use application commands.

tibot synchronizes its global commands at startup. Discord uses the installation types enabled in the Developer Portal.

### 2. Install and configure

```bash
git clone https://github.com/Riyoway/tibot.git
cd tibot
```

Copy `.env.example` to `.env`, then set the token locally.

```dotenv
DISCORD_BOT_TOKEN=your_bot_token
```

Keep `.env` private. The bot obtains its application ID after login and reads channel and user IDs from Discord interactions. Use slash commands to register notification destinations. No IDs are required in `.env`.

### 3. Start the bot

#### Windows PowerShell

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m tibot run
```

#### Linux or macOS

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m tibot run
```

#### Docker Compose

After configuring `.env`, run the following command.

```bash
docker compose up -d --build
```

The Compose configuration stores application data in a named volume.

## Configuration

Only `DISCORD_BOT_TOKEN` is required for the default setup. Add optional variables to `.env` only when overriding the built-in defaults. Environment variables override `.env`. Restart the bot after changing environment configuration. Slash-command settings take effect without restarting.

| Variable | Default | Purpose |
| --- | --- | --- |
| `DISCORD_BOT_TOKEN` | Required | Discord bot authentication. |
| `SOURCE` | `tracker` | Public curated feed. Optional `x` uses the official X API and requires credentials. |
| `X_USERNAME` | `thsottiaux` | Monitored author. The free feed supports this account only. |
| `DEFAULT_LANGUAGE` | `en` | Language for destinations and users without a saved choice. Choose `en`, `ja`, `ko`, `zh-CN`, or `zh-TW`. |
| `TRANSLATION_PROVIDER` | `mymemory` | For non-English destinations, choose `mymemory`, `none`, `deepl`, or `ollama`. |
| `POLL_SECONDS` | `60` | Source polling interval, minimum 60 seconds. |
| `KEYWORDS` | `reset` | Comma-separated, case-insensitive substring matches. `reset` enables usage-reset interpretation, linked updates, and exclusion of explicitly unrelated resets. |
| `DATA_DIR` | `./data` | Persistent SQLite data directory. |

For optional provider overrides, set `SOURCE=x` with `X_BEARER_TOKEN` (the official X API may incur charges). The X user ID is looked up automatically unless `X_USER_ID` is explicitly supplied. For translation, set `TRANSLATION_PROVIDER=deepl` with `DEEPL_API_KEY` or `TRANSLATION_PROVIDER=ollama` with `OLLAMA_MODEL` (and `OLLAMA_URL` if not local). The DeepL API endpoint is inferred from the key unless `DEEPL_API_URL` is supplied.

Existing installations can still import legacy `DISCORD_CHANNEL_ID` and `MENTION_USER_IDS` settings once. Use slash commands for new subscriptions. Role IDs are not used for channel mentions.

## Data and operation

- Keep `.env` and `data/tracker.sqlite3` across restarts and updates. The database stores subscriptions, language choices, user IDs, and delivery state. Do not commit these files. Run only one instance per data directory.
- Newly registered destinations receive posts created after registration. The initial source baseline does not replay earlier posts.
- The feed can publish after the original post, and its delay can exceed the polling interval. This bot cannot guarantee complete coverage or immediate alerts.
- Server alerts retain their spoiler-formatted mentions and embeds in one message. Discord notification settings determine whether recipients receive a sound or push notification.
- Permanent forbidden or missing-destination responses remove DM subscriptions. Users can subscribe again with `/tibot dm on`. Disabling a route cancels pending alerts, but an already in-flight message may still arrive.
- When enabled for a non-English destination, an external translation provider receives the public post text. Original-only English destinations do not make translation requests. Optional paid providers are used only when explicitly configured.

## Development

For development, install `requirements-dev.txt` in your virtual environment, then run the formatter check, lint, and tests.

```bash
python -m pip install -r requirements-dev.txt
python -m ruff check .
python -m ruff format --check .
python -m unittest discover -s tests -v
```

Use the same environment to inspect sample notifications and operating status.

```bash
python -m tibot preview
python -m tibot preview --language ja
python -m tibot preview --language ko
python -m tibot preview --language zh-CN
python -m tibot preview --language zh-TW
python -m tibot check
python -m tibot status
```

`preview` renders a sample embed payload offline without reading `.env`, using credentials, or sending a message. Its default language is English. `--language` is available only for `preview`.

`check` reads the configured source without sending messages or advancing the live cursor. `status` reads the local heartbeat and route status. Use `/tibot test` in Discord. The CLI `test-alert` command requires `DISCORD_CHANNEL_ID` and sends no mentions.

Automated tests cover message rendering, settings persistence, feed processing, delivery retries, and localization. Live Discord command registration, DM delivery, and push notification behavior still require verification with a real bot and test server before deployment.

See [CONTRIBUTING.md](CONTRIBUTING.md) for the project layout and translation workflow, and [PROJECT-STANDARDS.md](PROJECT-STANDARDS.md) for code conventions and compatibility requirements.

## License

No license has been selected for tibot.
