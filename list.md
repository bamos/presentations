---
layout: singlePage
title: "Presentations"
permalink: /list.html
---

<div data-presentation-content markdown="1">

The slides for my presentations are available [here](https://github.com/bamos/presentations) under a CC-BY license.

<hr>

{% assign presentations = site.presentations | sort: "date" | reverse %}
<ol data-presentation-list>
{% for presentation in presentations %}
{% unless presentation.draft %}
<li>
<span class='cvdate'>{{ presentation.date | date: "%Y" }}</span>
<a href="{{ site.baseurl }}{{ presentation.url }}" target='_blank'>{{ presentation.title }}</a>
</li>
{% endunless %}
{% endfor %}
</ol>

</div>
