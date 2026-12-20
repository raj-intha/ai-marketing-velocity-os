# Velocity OS

**An open-source marketing operating system you can run on your own machine.**

Plan campaigns, coordinate specialist agents, review their work, and turn proven marketing practices into repeatable workflows. Fork it, clone it, or download the ZIP — the launcher is at the root.

[Download ZIP](https://github.com/raj-intha/ai-marketing-velocity-os/archive/refs/heads/main.zip) · [Fork on GitHub](https://github.com/raj-intha/ai-marketing-velocity-os/fork) · [Quick start](#quick-start) · [Full dashboard](#full-dashboard) · [108 skills](marketing-agents/skills/)

![Velocity OS — full marketing dashboard from a verified clean installation](docs/screenshots/dashboard.png)

*Actual full dashboard, captured from the running application in a clean installation.*

## Quick start

**Python 3.11+** is the only prerequisite for the lightweight campaign desk. No API key, paid subscription, Docker, database service, or pip install is needed.

```sh
git clone https://github.com/raj-intha/ai-marketing-velocity-os.git
cd ai-marketing-velocity-os
python3 start.py
```

On Windows, use `py -3 start.py` instead of the last command. You can also [download the ZIP](https://github.com/raj-intha/ai-marketing-velocity-os/archive/refs/heads/main.zip), extract it, and run the same launcher from the extracted folder.

Open **http://127.0.0.1:8787** in your browser.

1. Create a company workspace with your email and a password of at least 12 characters.
2. Enter a goal, an audience, a product or offer, and a USD planning budget (zero works).
3. Click **Start agent run**. Follow the CMO, channel specialist, content and analyst handoffs.
4. Review and edit the draft. Approve it when ready.

The default local mode uses clearly identified templates, not live language-model inference. No post is sent to an external account by default. Your workspace persists on disk in `marketing-agents/private/` (keep this directory private). Press Ctrl+C to stop. Use `python3 start.py --port 8788` if the default port is occupied.

## Product screenshots

Actual product screenshots are captured by [the verification workflow](https://github.com/raj-intha/ai-marketing-velocity-os/actions/workflows/verify.yml), using a fictional company and a real local campaign run. The screenshots below show the setup and campaign workflow; the full dashboard is shown above.

<!-- screenshots:start -->

![Actual Velocity OS setup screen](docs/screenshots/workspace-setup.png)

![Actual campaign brief workspace](docs/screenshots/campaign-brief.png)

![Actual agent campaign review](docs/screenshots/campaign-review.png)

### Full dashboard

![Actual agent skills library](docs/screenshots/skills-library.png)

<!-- screenshots:end -->

## Choose your edition

| | Lightweight campaign desk | Full dashboard |
| --- | --- | --- |
| Start | `python3 start.py` | `python3 start.py --full` |
| Requirements | Python 3.11+ | Python 3.11+, Docker with Compose v2 |
| URL | http://127.0.0.1:8787 | http://127.0.0.1:8080 |
| Campaigns | Brief, agent workflow, drafts, human approval | Workspace, campaign automation, schedules, agent activity, skills and analytics |
| Data | SQLite | MongoDB accounts + SQLite campaign data |
| Publishing | Explicit publishing to a connected Mastodon account | Connected channels, scheduling and optional configured automation |
| AI | Local templates or configured model providers | Local templates or configured providers |

The two editions have separate accounts and data. Both support local template-based campaign work without paid model keys.

## Full dashboard

For the integrated React dashboard, FastAPI API and MongoDB, install Docker Desktop or Docker Engine with the Compose v2 plugin. Allocate enough disk and memory to build the images.

From the root of the repository:

```sh
python3 start.py --full
```

The first launch downloads containers and builds the app. The launcher generates private database and JWT credentials in `.velocity.env` and waits for the services to become healthy. Open **http://127.0.0.1:8080**, select **Set up my workspace**, and register with email/password.

The local stack binds only to loopback. Do not expose it directly to the public internet. Third-party OAuth, analytics, social accounts, paid inference and billing require additional credentials and integration setup; use the local email/password flow for the quick start.

To stop, preserve data, and start again:

```sh
docker compose --env-file .velocity.env down
python3 start.py --full
```

To inspect logs:

```sh
docker compose --env-file .velocity.env logs -f
```

Keep `.velocity.env` with the matching Docker volumes. Deleting the file or volumes can invalidate logins or erase workspaces. For advanced HTTPS hosting, consult [deploy/README.md](deploy/README.md). For integrations, see [marketing metrics](deploy/marketing-integrations.md), [search console](deploy/search-console.md) and [social channels](deploy/social-channels.md).

## What you can do

- **Marketing strategy:** translate a company brief and goal into a campaign plan with explicit handoffs.
- **Campaign collaboration:** review specialist reasoning, drafts and proposed measurements.
- **Search visibility:** use SEO, AEO, GEO and SXO playbooks with supplied evidence.
- **Content and social:** produce and approve channel-ready copy; optionally connect supported publishing accounts.
- **Agent skills:** browse 108 reusable playbooks spanning research, positioning, content, search, campaigns, analytics and growth.
- **Full workspace:** organize team tasks, schedules, campaign activity and supported measurement integrations.

Campaign budgets are planning inputs. Velocity OS does not purchase ads. Publishing, paid providers, and integrations require operator-owned credentials and explicit configuration. Review outputs and claims before using them.

## Bring your own AI model

The lightweight desk supports local templates, OpenAI, Anthropic, Gemini and compatible text chat-completions endpoints (including suitable local model servers). Select roles independently using the options in [marketing-agents/.env.example](marketing-agents/.env.example). Export provider settings before starting the desk. Do not commit credentials. Provider usage may incur separate fees.

For the full dashboard, configure the API container environment through Compose with your own credentials. See the [marketing desk guide](marketing-agents/README.md) for provider configuration, supported outputs, publishing boundaries and operating notes.

## Repository structure

```text
start.py             Root launcher: desk, full dashboard, tests
compose.yaml         Local full stack
frontend/            React dashboard
backend/             FastAPI API
marketing-agents/    Shared campaign engine, standalone UI, 108 skills
deploy/              Advanced HTTPS server deployment
scripts/             Product screenshot capture
.github/workflows/   Automated verification
docs/screenshots/    Verified product screenshots
```

The self-contained components stay in folders so existing imports, deployment scripts and links keep working.

## Test and contribute

```sh
python3 start.py --test
```

The lightweight suite needs no network services or provider keys. The [verification workflow](.github/workflows/verify.yml) also attempts a clean full-stack launch and browser screenshot test. Issues and pull requests are welcome. Add a skill using the structure in [marketing-agents/skills](marketing-agents/skills/).

## Security and licensing

Designed for trusted local pilots. Protect private data directories and backups. Do not expose public signup with shared paid model keys. The lightweight desk has unencrypted social tokens in its SQLite store. Read the [operating boundary](marketing-agents/README.md#operating-boundary) before hosting it.

Original Velocity OS software and playbooks are MIT licensed; third-party materials retain their own terms. See [LICENSE](LICENSE) and [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

---

Built for marketers who want to own their workflow.
