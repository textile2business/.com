# Social media setup (Textile2Business)

Two parts:

1. **Website → social media.** Every new article is posted automatically to your LinkedIn page, Facebook page and Instagram, using the free plan of **Make.com**.
2. **Social media → website.** Your social links appear in the footer and sidebar, and the page **textile2business.com/social/** shows your latest Facebook and Instagram posts.

Every article now gets its own square picture automatically (in `assets/social/`). Instagram needs a picture for every post, and Facebook and LinkedIn use the same picture for link previews.

---

## Step 1: Create the pages (only you can do this)

- **LinkedIn company page:** linkedin.com → *For Business* → *Create a Company Page*.
- **Facebook page:** facebook.com → *Pages* → *Create new Page*.
- **Instagram:** make an account, then change it to a **Business** account (Settings → *Account type and tools* → *Switch to professional account* → Business) and **link it to your Facebook page**. Auto-posting does not work with personal Instagram accounts.

Use the T2B logo (`assets/img/logo-512.png`) as the profile picture on all three.

## Step 2: Put your page links on the website

In `_config.yml`, paste each full link between the quotes:

```yaml
social:
  linkedin: "https://www.linkedin.com/company/..."
  facebook: "https://www.facebook.com/..."
  instagram: "https://www.instagram.com/..."
```

Or just send the links to Claude. Icons, the *Follow* box and the Social page appear automatically.

## Step 3: Auto-post new articles (Make.com, free)

1. Sign up free at make.com.
2. Create a new **Scenario**.
3. First module: **RSS → Watch RSS feed items**
   - URL: `https://textile2business.com/feed.xml`
   - When asked where to start, choose **From now on**, so old articles are not posted all at once.
4. Add a **Router** with three routes:
   - **LinkedIn → create a company/organization post**: text = article title + link.
   - **Facebook Pages → Create a post**: message = title + summary, link = article URL.
   - **Instagram for Business → Create a photo post**: photo URL = the item's image URL, caption = title + summary + "Read more at textile2business.com" (links in Instagram captions can't be clicked).
5. Schedule: **once a day at 9:30 (UK time)**, just after the daily top 10 news goes live. Turn the scenario **ON**.

The free plan gives 1,000 credits a month. One article posted to three networks uses about 5, so this comfortably covers 1 to 3 articles a day.

Claude can do steps 2 to 5 for you in the built-in browser once you have signed in to Make and connected the three accounts (sign-ins must be done by you).

## X (Twitter)

Put your X profile link in `_config.yml` (`x: "https://x.com/..."`) and the X icon appears on the site.

Automatic posting to X is **not free**: Make removed its X app in 2025, and X now charges about $0.20 for each post that contains a link (about $6 a month for one post a day), and it needs a technical developer setup. The free way: open any article and press the **X** button under it ("Share this article"). It opens X with the title and link filled in, so you only press Post.

## Step 4: Instagram feed on the website (optional, free)

Facebook posts show on `/social/` automatically. For Instagram:

1. Sign up free at behold.so and connect your Instagram.
2. Create a feed and copy its **Feed ID**.
3. Paste it in `_config.yml`: `behold_feed_id: "..."`.

The free Behold plan shows your latest 6 posts, updates once a day, and allows 1,200 views a month.

LinkedIn does not offer a free way to show a page's posts on another website, so the Social page shows a *Follow us on LinkedIn* button instead.
