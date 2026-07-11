# ContentForge API - RapidAPI Listing Guide

## How to list on RapidAPI

### Step 1: Create a RapidAPI Provider Account
1. Go to https://rapidapi.com/auth/sign-up
2. Sign up with email
3. Go to https://rapidapi.com/developer/api/define to create a new API

### Step 2: API Definition
- **API Name:** ContentForge API
- **Short Description:** Turn any URL into 10+ ready-to-publish content pieces in under 1 second
- **Category:** Data, Marketing, Social Media
- **Base URL:** `https://be41151e922c69d1-174-166-188-202.serveousercontent.com`
  (Note: This is a Serveo tunnel URL. For production, deploy to Vercel/Render and update)

### Step 3: Endpoints to Define

#### POST /api/v1/repurpose
- **Summary:** Generate 10+ content pieces from any URL
- **Description:** Takes a blog post URL and generates tweets, LinkedIn posts, email sequences, Instagram captions, YouTube scripts, and more.
- **Parameters:**
  - Body (JSON):
    - `url` (string, required): Article URL to repurpose
    - `tone` (string, optional): "professional", "casual", "witty", "authoritative"
    - `audience` (string, optional): Target audience description
    - `format` (string, optional): "all" or specific type
- **Headers:**
  - `Content-Type: application/json`
  - `X-API-Key: {your_api_key}` (for paid tiers)

#### GET /api/v1/repurpose
- **Summary:** Same as POST, via GET for easy testing
- **Parameters:**
  - Query: `url`, `tone`, `audience`, `format`

#### GET /health
- **Summary:** Health check

### Step 4: Pricing Plans
| Tier | Price | Requests/month |
|------|-------|----------------|
| Free | $0 | 10 |
| Starter | $9/mo | 100 |
| Pro | $29/mo | 500 |
| Business | $99/mo | 2,000 + white-label |

### Step 5: RapidAPI Marketplace Fee
- RapidAPI takes 25% of all payments
- At $9/mo Starter: you receive $6.75 per subscriber
- At $29/mo Pro: you receive $21.75 per subscriber
- Need 2 Starter subscribers ($13.50 net) or 1 Pro subscriber ($21.75 net) to hit $10 revenue

### Step 6: Revenue Tracking
- RapidAPI pays out via PayPal monthly
- Revenue is tracked in the RapidAPI Provider Dashboard
- For the simulation, revenue is manually logged in the kill switch

## Alternative: Direct Sales via Stripe Payment Links

### Step 1: Create Stripe Account
1. Go to https://dashboard.stripe.com/register
2. Sign up with email

### Step 2: Create Payment Link
1. Go to https://dashboard.stripe.com/payment-links
2. Create a new payment link for "ContentForge API - Starter ($9/mo)"
3. Set as recurring subscription
4. Share the link on the landing page

### Step 3: After Payment
- Generate an API key for the customer
- Send them the API key and documentation
- Add their key to the CONTENTFORGE_API_KEY environment variable

## Alternative: Gumroad

### Step 1: Create Gumroad Account
1. Go to https://gumroad.com
2. Sign up

### Step 2: Create Product
- Product name: "ContentForge API - Monthly Subscription"
- Price: $9/mo
- Description: API access to turn any URL into 10+ content pieces
- Deliver: API key + documentation URL

## Current Status
- [x] API built and tested (11 content pieces, <1s response)
- [x] API deployed publicly (Serveo tunnel)
- [x] Landing page deployed (GitHub Pages)
- [x] GitHub repo created (eddyscanlan/contentforge-api)
- [x] API key auth + freemium tracking added
- [ ] RapidAPI listing (needs account creation)
- [ ] Stripe/Gumroad payment link (needs account creation)
- [ ] First paying customer
- [ ] $10 revenue achieved
