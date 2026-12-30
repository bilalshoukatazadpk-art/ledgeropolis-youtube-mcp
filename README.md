# Ledgeropolis YouTube MCP

A safety-first [Model Context Protocol](https://modelcontextprotocol.io)
server for YouTube creators: read-only channel analytics and
**private-only** uploads. There is no way to publish, delete, or comment
from this tool — a human reviews every upload in YouTube Studio and
publishes it manually.

Built for the Ledgeropolis documentary channel. The reference repo
[`shoaibghulam/youtube-studio-mcp`](https://github.com/shoaibghulam/youtube-studio-mcp)
(MIT) was audited read-only; this is a fresh, smaller, hardened
implementation — the third-party code itself was never installed or run.

## Audit findings on the reference repo

- 11 tools: channel_summary, list_videos, compare_videos, video_report,
  list_comments, reply_to_comment, post_comment, check_short_folder,
  upload_short, update_video_details, quota_status.
- No subprocess/eval/exec/pickle/dynamic loading found in source.
- Network only via Google client libraries; OAuth scopes force-ssl +
  upload + yt-analytics.readonly; token stored under `~/.youtube-studio-mcp`.
- Risks for us: `upload_short` allowed **public/unlisted/scheduled**
  publishing; comment reply/post and metadata update writes existed;
  dependencies were unpinned ranges; category hardcoded Science & Tech.

## What we removed / changed, and why

| Change | Why |
|---|---|
| Uploads **forced private**; no privacy/publish_at parameters at all | Nothing goes public without a human reviewing it in Studio first |
| Removed reply_to_comment, post_comment | No speaking as the channel from an agent tool |
| Removed update_video_details | Metadata is set at private upload; edits happen in Studio |
| No delete/moderation tools (kept that way) | Nothing destructive exists to misuse |
| Credentials only from env-named local file paths (`LEDGEROPOLIS_YT_CLIENT_SECRET`, `LEDGEROPOLIS_YT_TOKEN`, `LEDGEROPOLIS_YT_HOME`); token saved 0600; secrets never logged/returned; client file is never copied | Least exposure; no secret in chat, logs, or tool output |
| Category Education (27), English defaults | Ledgeropolis channel settings |
| Retention hook point at 30s (was 3s Shorts hook) | Long-form documentary hook standard |
| Exact dependency pins + `requirements.lock.txt` | Reproducible, no surprise upgrades |
| No telemetry; network only to googleapis.com via Google libraries | Nothing phones home |

Tools (8): `channel_summary`, `list_videos`, `compare_videos`,
`video_report`, `list_comments` (read-only), `check_upload_folder`
(local only), `upload_private`, `quota_status`.

Upload folder format: `upload.md` with `## Title`, `## Description`,
`## Tags` code blocks, one `.mp4`, optional one `.srt`. Duplicate
folders/titles are refused; a receipt `uploaded.json` is written.

## Install / run

```bash
git clone https://github.com/bilalshoukatazadpk-art/ledgeropolis-youtube-mcp.git
cd ledgeropolis-youtube-mcp
python3 -m venv .venv
.venv/bin/pip install .
.venv/bin/ledgeropolis-youtube-mcp --list-tools   # no credentials needed
.venv/bin/ledgeropolis-youtube-mcp                # stdio MCP server
```

## One-time OAuth setup (~10 min, free)

1. console.cloud.google.com → create a project (any name).
2. APIs & Services → Library → enable **YouTube Data API v3** and
   **YouTube Analytics API**.
3. OAuth consent screen → External → add your own account as test user
   → **Publish** the app (stops 7-day sign-in expiry).
4. Clients → Create client → **Desktop app** → download the JSON.
5. Save the JSON at `~/.ledgeropolis-youtube-mcp/client_secret.json`
   (or point `LEDGEROPOLIS_YT_CLIENT_SECRET` at it). Never commit or
   share this file.
6. Run `.venv/bin/ledgeropolis-youtube-auth`, sign in, and pick your
   channel identity. The token is saved locally (0600).

Note: API uploads may be locked private until Google audits the project;
that matches our flow anyway — publish manually in Studio after review.

## Licence

MIT. See [LICENSE](LICENSE). Original concept audited from
`shoaibghulam/youtube-studio-mcp` (MIT, Shoaib Ghulam); this hardened
implementation is by Bilal Shoukat Azad.
