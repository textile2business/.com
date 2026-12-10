---
layout: page
title: Social media
permalink: /social/
description: Follow Textile2Business on LinkedIn, Facebook and Instagram, and see our latest social media posts.
---
{% assign s = site.social %}
{% if s.linkedin == "" and s.facebook == "" and s.instagram == "" %}
Our social media pages are coming soon. Meanwhile you can [follow us by RSS]({{ '/feed.xml' | relative_url }}) or join the newsletter.
{% else %}
Every new article on Textile2Business is shared on our social media pages. Follow us there, or see our latest posts below.

{% include social-icons.html %}
{% endif %}

<div class="social-feeds">
{% if s.facebook != "" %}
<section class="sfeed">
  <h2>Facebook</h2>
  <div id="fb-root"></div>
  <div class="fb-page" data-href="{{ s.facebook }}" data-tabs="timeline" data-width="500" data-height="700" data-small-header="false" data-adapt-container-width="true" data-hide-cover="false" data-show-facepile="false"><blockquote cite="{{ s.facebook }}" class="fb-xfbml-parse-ignore"><a href="{{ s.facebook }}">Textile2Business on Facebook</a></blockquote></div>
  <script async defer crossorigin="anonymous" src="https://connect.facebook.net/en_GB/sdk.js#xfbml=1&version=v21.0"></script>
</section>
{% endif %}

{% if s.instagram != "" %}
<section class="sfeed">
  <h2>Instagram</h2>
  {% if site.behold_feed_id != "" %}
  <behold-widget feed-id="{{ site.behold_feed_id }}"></behold-widget>
  <script>(()=>{const d=document,s=d.createElement("script");s.type="module";s.src="https://w.behold.so/widget.js";d.head.append(s);})();</script>
  {% endif %}
  <p><a class="btn" href="{{ s.instagram }}" target="_blank" rel="noopener">Open our Instagram</a></p>
</section>
{% endif %}

{% if s.linkedin != "" %}
<section class="sfeed">
  <h2>LinkedIn</h2>
  <p>We share every new article and the daily top 10 textile news on our LinkedIn page. Follow us there to see them in your LinkedIn feed.</p>
  <p><a class="btn" href="{{ s.linkedin }}" target="_blank" rel="noopener">Follow us on LinkedIn</a></p>
</section>
{% endif %}
</div>
