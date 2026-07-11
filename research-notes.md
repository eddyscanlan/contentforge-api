# Market Research Notes - Content Repurposing API

## Date: 2026-07-11
## Simulation: sim-content-repurposing-api-001

## Market Size
- White-label AI software market: $244B (2025), growing to $42.7B by 2030 for platforms
- Agencies charge clients $300-$1,500/mo for AI services
- Reseller profit margins: 100-300%
- Implementation time: 1-7 days (vs 6-24 months custom dev)

## Competitive Landscape
### Direct competitors (content repurposing SaaS)
- Tofu: All-in-one B2B content generation + repurposing (enterprise)
- Copy.ai: Has automated repurposing workflows ($49/mo+)
- Repurpose.io: Content distribution automation ($25/mo+)

### On RapidAPI (API marketplace)
- ContentAI.net: Basic text generation
- Paraphrasing APIs: Simple text rewriting
- Article Spinner APIs: Synonym-based spintax
- NO comprehensive "URL -> 10+ content pieces" API exists on RapidAPI

### White-label AI platforms
- Stammer, GoHighLevel, Vendasta, Pickaxe: Full agency platforms
- None specifically focused on content repurposing as an API
- Pickaxe: $300-$1,500/mo per client, agencies resell

## GAP IDENTIFIED
No API on RapidAPI or elsewhere takes a URL (blog post, article, video transcript)
and generates 10+ derivative content pieces (tweets, LinkedIn posts, email sequences,
social captions, thread outlines, etc.) in a single call. This is the wedge.

## Pricing Strategy (RapidAPI freemium)
- Free tier: 10 requests/month (test drive)
- Starter: $9/mo - 100 requests/month
- Pro: $29/mo - 500 requests/month
- Business: $99/mo - 2000 requests/month + white-label rights

## Revenue Target: $10
- Just need 1-2 paying subscribers at Starter ($9) or Pro ($29) tier
- Or a few pay-per-use requests at $0.10/request
- RapidAPI handles billing, we just provide the API

## Distribution Strategy
1. RapidAPI marketplace (primary - organic discovery by 4M developers)
2. Landing page with Stripe (direct sales)
3. Agency outreach (white-label tier)
4. Product Hunt launch (if time permits)

## Technical Stack
- FastAPI (Python) - fast, async, auto-docs
- Render free tier - hosting
- OpenAI/Groq API - LLM for content generation (use free Groq tier if available)
- Newspaper3k - article extraction from URLs
- No database needed for MVP (stateless API)
