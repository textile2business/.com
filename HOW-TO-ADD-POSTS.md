# How to add a new article

1. On GitHub, open the `_posts` folder and click **Add file > Create new file**.
2. Name it like `2026-12-11-my-article-title.md` (date first, then words with dashes).
3. Paste this at the top, then write your article underneath:

```
---
layout: post
title: "Your headline here"
date: 2026-12-11 09:00:00 +0600
category: Industry News
summary: "One sentence that appears under the headline."
---
Your article text. Use ## for a subheading.
```

4. `category` must be one of: Industry News, Sourcing Guides, Bangladesh RMG, UK and EU Market, Sustainability.
5. Click **Commit changes**. The site updates by itself in about a minute.

## Pictures in every post

All pictures are our own illustrations (no news-site photos), stored in `assets/news/topics/`:
agreement, chemicals-compliance, cotton, denim, energy-costs, eu-policy, factory-safety, finance-banking,
garment-factory, market-prices, online-parcels, retail-fashion, shipping-exports, sustainability, technology,
trade-data, trade-tariffs, trucks-logistics, uk-market, wages-pay, workers, yarn-fibre.

- **Header picture:** add `hero_topics: [wages-pay, trade-data, eu-policy]` to the front matter (3 names from the list).
  The "Make social images" GitHub Action then builds the header and adds `hero:` by itself.
  If you leave `hero_topics` out, the Action still makes a header, choosing pictures that suit the post's category.
- **Picture under a story heading:** put this line under the `##` heading:
  `![Illustration: Cotton](/assets/news/topics/cotton.jpg){: .story-img loading="lazy"}`
