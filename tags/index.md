---
layout: page
title: 标签
permalink: /tags/
description: 愚千一站点文章标签目录：教义解析、修行、经典导读、论典笔记、学习方法、生活随笔、唯识、宗派比较、社会观察、社群公告、佛教史、佛教。
---

按标签浏览文章。标签与首页筛选使用同一组名称。

<div id="d_tags_cn" style="display: flex; flex-wrap: wrap; gap: 6px; margin: 12px 0 20px;">
{% for t in site.data.tags %}
  {% assign tag_count = 0 %}
  {% for post in site.posts %}
    {% unless post.url contains "zh-tw" %}
      {% if post.tags contains t.name %}
        {% assign tag_count = tag_count | plus: 1 %}
      {% endif %}
    {% endunless %}
  {% endfor %}
  <a href="{{ site.baseurl }}/tags/{{ t.slug }}/" class="tag-toggle" style="font-size: smaller; padding: 4px 10px; border: 1px solid #a4c8ff; border-radius: 16px; background: #f3f7ff; color: #1d4ed8; text-decoration: none;">{{ t.name }} ({{ tag_count }})</a>
{% endfor %}
</div>

{% for t in site.data.tags %}
### [{{ t.name }}]({{ site.baseurl }}/tags/{{ t.slug }}/)

{{ t.description }}

{% endfor %}
