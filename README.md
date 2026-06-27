# n8n Workflows

Personal n8n workflow exports, organized by category with import-ready JSON and labels.

## Import

1. Open n8n → **Workflows** → **Import from File**
2. Pick any `.json` file from the folders below
3. Reconnect credentials (Google Sheets, Facebook, LinkedIn, etc.) after import

## Categories

### LinkedIn & Sales (`linkedin-sales/`)

| Workflow | Labels | Nodes | File |
| --- | --- | ---: | --- |
| Automate-FB & LinkedIn-Posting-CLI | `linkedin`, `outreach`, `sales` | 13 | `linkedin-sales/automate-fb-linkedin-posting-cli.json` |
| LinkedIn Printer | `linkedin`, `outreach`, `sales` | 31 | `linkedin-sales/linkedin-printer.json` |
| WF1 - Cold Lead Re-engagement | `linkedin`, `outreach`, `sales` | 10 | `linkedin-sales/wf1---cold-lead-re-engagement.json` |

### Facebook & Social (`facebook-social/`)

| Workflow | Labels | Nodes | File |
| --- | --- | ---: | --- |
| AI Trends RSS → Facebook + Nanobanana Prompts | `content`, `facebook`, `social-media` | 12 | `facebook-social/ai-trends-rss-facebook-nanobanana-prompts.json` |
| FB All Posts → Custom API | `content`, `facebook`, `social-media` | 6 | `facebook-social/fb-all-posts-custom-api.json` |
| FB Image Post + Comments Automation | `Automation`, `Facebook`, `Social Media`, `content`, `facebook`, `social-media` | 9 | `facebook-social/fb-image-post-comments-automation.json` |

### AppSumo Deals (`appsumo-deals/`)

| Workflow | Labels | Nodes | File |
| --- | --- | ---: | --- |
| AppSumo Crazy Deals Insights v5 | `appsumo`, `deals`, `google-sheets` | 8 | `appsumo-deals/appsumo-crazy-deals-insights-v5.json` |
| AppSumo Crazy Deals Insights → Google Sheets | `appsumo`, `deals`, `google-sheets` | 8 | `appsumo-deals/appsumo-crazy-deals-insights-google-sheets.json` |
| AppSumo Crazy Deals Insights → Google Sheets (v2) | `appsumo`, `deals`, `google-sheets` | 8 | `appsumo-deals/appsumo-crazy-deals-insights-google-sheets-v2.json` |
| AppSumo Crazy Deals Insights → Google Sheets (v3) | `appsumo`, `deals`, `google-sheets` | 8 | `appsumo-deals/appsumo-crazy-deals-insights-google-sheets-v3.json` |

### YouTube & AI Video (`youtube-video-ai/`)

| Workflow | Labels | Nodes | File |
| --- | --- | ---: | --- |
| AI Faceless Shorts Template | `ai-content`, `video`, `youtube` | 31 | `youtube-video-ai/ai-faceless-shorts-template.json` |
| Automated Faceless AI Videos \| Sabrina Ramonov | `ai-content`, `video`, `youtube` | 26 | `youtube-video-ai/automated-faceless-ai-videos-sabrina-ramonov.json` |
| Faceless YouTube Generator | `ai-content`, `video`, `youtube` | 49 | `youtube-video-ai/faceless-youtube-generator.json` |
| Famous Brands Shorts Template | `ai-content`, `video`, `youtube` | 44 | `youtube-video-ai/famous-brands-shorts-template.json` |
| Trending YouTube Videos copy | `ai-content`, `video`, `youtube` | 12 | `youtube-video-ai/trending-youtube-videos-copy.json` |
| VEO 3 | `ai-content`, `video`, `youtube` | 11 | `youtube-video-ai/veo-3.json` |

### Lead Gen & Scraping (`lead-gen-scraping/`)

| Workflow | Labels | Nodes | File |
| --- | --- | ---: | --- |
| Google Maps Scraper No API | `enrichment`, `leads`, `scraping` | 15 | `lead-gen-scraping/google-maps-scraper-no-api.json` |

### Misc (`misc/`)

| Workflow | Labels | Nodes | File |
| --- | --- | ---: | --- |
| Chat agent | `automation`, `misc` | 2 | `misc/chat-agent.json` |
| Eid Gift | `automation`, `misc` | 4 | `misc/eid-gift.json` |

## Skipped source files

- `action_queue_rows.json` — not a workflow object
- `appsumo_deals_workflow_v4.json` — parse error: Expecting value: line 1 column 1 (char 0)
- `service-account.json.json` — no nodes
- `settings.json` — no nodes

_Total: 19 workflows imported from `D:\Download`._
