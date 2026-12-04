---
permalink: /en/
title: ""
layout: archive
author_profile: true
---

<p class="page__lead">Notes on methods in clinical genomics and biomedical AI, model validation, and discussions at conferences.</p>

{% assign featured = site.posts | where: "lang", "en" | where: "featured", true %}
{% if featured.size > 0 %}
<h3 class="archive__subtitle">⭐ Featured</h3>
{% for post in featured %}
  {% include archive-single.html %}
{% endfor %}
{% endif %}

<h3 class="archive__subtitle">Latest posts</h3>

{% assign posts = site.posts | where: "lang", "en" %}
{% for post in posts %}
  {% unless post.featured %}{% include archive-single.html %}{% endunless %}
{% endfor %}
