#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 3 new WordPress 'top 10' roundup blog posts (form plugins,
events/calendar plugins, themes), matching the existing blog template.
Facts (install counts, pricing, positioning) are drawn from real,
currently-published comparison sources and attributed; KoalaForms is
included in the forms post with the same honest conflict-of-interest
disclosure already used in wordpress-form-plugins-2026.html. The other
two posts are purely third-party roundups with no TessaForce product."""
import os, json

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

NAV = '''<a class="skip" href="#main">Skip to content</a>
<div class="util"><div class="wrap"><span>Salesforce, AI and software engineering since 2010</span><span class="sp">Email <a href="mailto:enquiry@tessaforce.com">enquiry@tessaforce.com</a></span></div></div>
<header class="top"><div class="nav">
 <a class="logo" href="index.html" aria-label="TessaForce home"><svg class="mark" viewBox="0 0 64 64" aria-hidden="true"><g stroke="#fff" stroke-width="1.4" stroke-linejoin="round"><polygon points="32,4 56.2,18 32,32" fill="#ff5a7a"/><polygon points="32,4 32,32 7.8,18" fill="#8ea2ff"/><polygon points="7.8,18 32,32 7.8,46" fill="#2f4bff"/><polygon points="7.8,46 32,32 32,60" fill="#2340e0"/><polygon points="32,32 56.2,18 56.2,46" fill="#1a2a8a"/><polygon points="32,32 56.2,46 32,60" fill="#111c66"/></g></svg><span class="wm">Tessa<b>Force</b></span></a>
 <button class="burger" type="button" aria-label="Menu" aria-expanded="false" aria-controls="site-menu">☰</button>
 <ul class="menu" id="site-menu">
  <li class="has-mega"><button type="button" aria-expanded="false" aria-controls="about-menu">About<svg viewBox="0 0 10 10" aria-hidden="true"><path d="M1 3l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.8"/></svg></button><div class="mega sub" id="about-menu"><ul><li><a href="about.html">About us</a></li><li><a href="portfolio.html">Portfolio</a></li><li><a href="team.html">Our team</a></li></ul></div></li>
  <li class="has-mega"><button type="button" aria-expanded="false" aria-controls="mega">Services<svg viewBox="0 0 10 10" aria-hidden="true"><path d="M1 3l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.8"/></svg></button><div class="mega" id="mega"><div><p class="mh"><a href="salesforce.html">Salesforce</a></p><ul><li><a href="salesforce-consulting.html">Salesforce consulting</a></li><li><a href="salesforce-implementation.html">Implementation</a></li><li><a href="salesforce-agentforce.html">Agentforce</a></li><li><a href="salesforce-custom-development.html">Custom development</a></li><li><a href="salesforce.html#clouds">Clouds we work with</a></li><li><a href="salesforce-integrations.html">Integrations</a></li><li><a href="salesforce-appexchange.html">AppExchange apps</a></li><li><a href="salesforce-managed-services.html">Managed services</a></li></ul></div><div><p class="mh"><a href="ai.html">Artificial intelligence</a></p><ul><li><a href="salesforce-agentforce.html">Agentforce agents</a></li><li><a href="ai-assistants-chatbots.html">AI assistants and chatbots</a></li><li><a href="document-ai.html">Document AI</a></li><li><a href="ai-automation.html">AI automation</a></li><li><a href="predictive-analytics.html">Predictive analytics</a></li><li><a href="ai-in-your-product.html">AI in your product</a></li></ul></div><div><p class="mh"><a href="services.html">Engineering</a></p><ul><li><a href="web-development.html">Web development</a></li><li><a href="ecommerce-shopify.html">eCommerce and Shopify</a></li><li><a href="wordpress-development.html">WordPress development</a></li><li><a href="joomla-upgrade.html">Joomla upgrade</a></li><li><a href="joomla-migration.html">Joomla migration</a></li><li><a href="joomla-maintenance.html">Joomla maintenance</a></li><li><a href="mobile-apps.html">Mobile apps</a></li><li><a href="custom-software.html">Custom software and SaaS</a></li><li><a href="ui-ux-design.html">UI and UX design</a></li><li><a href="cloud-devops.html">Cloud and DevOps</a></li><li><a href="qa-testing.html">QA and support</a></li></ul></div><div><p class="mh"><a href="hire-developers.html">Hire developers</a></p><ul><li><a href="hire-developers.html#roles">Salesforce developers</a></li><li><a href="hire-developers.html#roles">AI and Python engineers</a></li><li><a href="hire-developers.html#roles">Full-stack developers</a></li><li><a href="hire-developers.html#roles">Shopify and WordPress</a></li><li><a href="hire-developers.html#roles">Mobile developers</a></li><li><a href="hire-developers.html#models">Engagement models</a></li><li><a href="hire-developers.html#how">How hiring works</a></li></ul></div></div></li>
  <li><a href="hire-developers.html">Hire developers</a></li><li class="has-mega"><button type="button" aria-expanded="false" aria-controls="products-menu">Products<svg viewBox="0 0 10 10" aria-hidden="true"><path d="M1 3l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.8"/></svg></button><div class="mega sub" id="products-menu"><ul><li><a href="retro-discount.html">Retro Discount</a></li><li><a href="koalaforms.html">KoalaForms</a></li><li><a href="products.html">All products</a></li></ul></div></li><li><a href="careers.html">Careers</a></li><li><a href="blog.html" aria-current=page>Blog</a></li><li><a href="contact.html">Contact</a></li>
 </ul>
 <a class="btn solid" href="contact.html">Get a quote</a>
</div></header>
'''

FOOTER = '''<section class="cta band"><canvas class="globe ctaglobe" data-seed="19" data-detail="2" aria-hidden="true"></canvas><div class="wrap">
 <div><h2>Tell us what you want to build</h2><p>Share your goals and timeline. A senior consultant will reply with next steps and a rough estimate.</p></div>
 <div class="acts"><a class="btn white" href="contact.html">Get a quote</a><a class="btn coral" href="hire-developers.html">Hire developers</a></div>
</div></section><footer class="site band" style="padding-bottom:28px"><div class="wrap">
 <div class="cols">
  <div><a class="logo" href="index.html" aria-label="TessaForce home"><svg class="mark" viewBox="0 0 64 64" aria-hidden="true"><g stroke="#fff" stroke-width="1.4" stroke-linejoin="round"><polygon points="32,4 56.2,18 32,32" fill="#ff5a7a"/><polygon points="32,4 32,32 7.8,18" fill="#8ea2ff"/><polygon points="7.8,18 32,32 7.8,46" fill="#2f4bff"/><polygon points="7.8,46 32,32 32,60" fill="#2340e0"/><polygon points="32,32 56.2,18 56.2,46" fill="#1a2a8a"/><polygon points="32,32 56.2,46 32,60" fill="#111c66"/></g></svg><span class="wm">Tessa<b>Force</b></span></a><p>Salesforce, AI and custom software engineering, plus dedicated developers who join your team. Building since 2010.</p>
   <p style="margin-top:14px">Email <a href="mailto:enquiry@tessaforce.com">enquiry@tessaforce.com</a><br>Office Jaipur, India</p></div>
  <div><h3>Salesforce</h3><ul><li><a href="salesforce-consulting.html">Salesforce consulting</a></li><li><a href="salesforce-implementation.html">Implementation</a></li><li><a href="salesforce-agentforce.html">Agentforce</a></li><li><a href="salesforce-custom-development.html">Custom development</a></li><li><a href="salesforce.html#clouds">Clouds we work with</a></li><li><a href="salesforce-integrations.html">Integrations</a></li></ul></div><div><h3>Artificial intelligence</h3><ul><li><a href="salesforce-agentforce.html">Agentforce agents</a></li><li><a href="ai-assistants-chatbots.html">AI assistants and chatbots</a></li><li><a href="document-ai.html">Document AI</a></li><li><a href="ai-automation.html">AI automation</a></li><li><a href="predictive-analytics.html">Predictive analytics</a></li><li><a href="ai-in-your-product.html">AI in your product</a></li></ul></div><div><h3>Engineering</h3><ul><li><a href="web-development.html">Web development</a></li><li><a href="ecommerce-shopify.html">eCommerce and Shopify</a></li><li><a href="wordpress-development.html">WordPress development</a></li><li><a href="joomla-upgrade.html">Joomla upgrade</a></li><li><a href="joomla-migration.html">Joomla migration</a></li><li><a href="joomla-maintenance.html">Joomla maintenance</a></li><li><a href="mobile-apps.html">Mobile apps</a></li><li><a href="custom-software.html">Custom software and SaaS</a></li><li><a href="ui-ux-design.html">UI and UX design</a></li></ul></div><div><h3>Hire developers</h3><ul><li><a href="hire-developers.html#roles">Salesforce developers</a></li><li><a href="hire-developers.html#roles">AI and Python engineers</a></li><li><a href="hire-developers.html#roles">Full-stack developers</a></li><li><a href="hire-developers.html#roles">Shopify and WordPress</a></li><li><a href="hire-developers.html#roles">Mobile developers</a></li><li><a href="hire-developers.html#models">Engagement models</a></li></ul></div>
 </div>
 <div class="base"><span>&copy; <span id="yr">2026</span> TessaForce. All rights reserved.</span><span><a href="about.html">About</a> &nbsp; <a href="portfolio.html">Portfolio</a> &nbsp; <a href="products.html">Products</a> &nbsp; <a href="contact.html">Contact</a> &nbsp; <a href="careers.html">Careers</a> &nbsp; <a href="blog.html">Blog</a> &nbsp; <a href="team.html">Team</a> &nbsp; <a href="faq.html">FAQ</a> &nbsp; <a href="refunds-and-cancellation.html">Refunds</a> &nbsp; <a href="privacy.html">Privacy</a></span></div><div class="base" style="margin-top:10px"><span>Reviewed on <a href="https://clutch.co/profile/tessaforce" target="_blank" rel="noopener">Clutch</a> &nbsp; and &nbsp; <a href="https://www.goodfirms.co/company/tessaforce" target="_blank" rel="noopener">GoodFirms</a></span></div>
</div></footer>
<script src="assets/site.js?v=17"></script>

</body>
</html>
'''

SVG_FORMS = '<svg class="iso" viewBox="0 -20 120 160" aria-hidden="true"><ellipse cx="60" cy="108" rx="50" ry="26" fill="#050a26" opacity=".07"/><ellipse cx="60" cy="108" rx="36" ry="18" fill="#050a26" opacity=".1"/><polygon points="34.0,101.0 60.0,114.0 60.0,88.0 34.0,75.0" fill="#2f4bff"/><polygon points="86.0,101.0 60.0,114.0 60.0,88.0 86.0,75.0" fill="#1a2a8a"/><polygon points="60.0,62.0 86.0,75.0 60.0,88.0 34.0,75.0" fill="#8ea2ff"/><polyline points="34.0,75.0 60.0,88.0 86.0,75.0" fill="none" stroke="#fff" stroke-opacity=".7" stroke-width=".8" stroke-linejoin="round"/><line x1="46.0" y1="80.0" x2="74.0" y2="80.0" stroke="#fff" stroke-opacity=".7" stroke-width="1.4" stroke-linecap="round"/><line x1="46.0" y1="86.0" x2="74.0" y2="86.0" stroke="#fff" stroke-opacity=".7" stroke-width="1.4" stroke-linecap="round"/><line x1="46.0" y1="92.0" x2="74.0" y2="92.0" stroke="#fff" stroke-opacity=".7" stroke-width="1.4" stroke-linecap="round"/></svg>'
SVG_EVENTS = '<svg class="iso" viewBox="0 -20 120 160" aria-hidden="true"><ellipse cx="60" cy="108" rx="52" ry="27" fill="#050a26" opacity=".07"/><ellipse cx="60" cy="108" rx="37" ry="19" fill="#050a26" opacity=".1"/><polygon points="4.6,96.0 21.9,106.0 21.9,82.0 4.6,72.0" fill="#2f4bff"/><polygon points="39.2,96.0 21.9,106.0 21.9,82.0 39.2,72.0" fill="#1a2a8a"/><polygon points="21.9,62.0 39.2,72.0 21.9,82.0 4.6,72.0" fill="#8ea2ff"/><polyline points="4.6,72.0 21.9,82.0 39.2,72.0" fill="none" stroke="#fff" stroke-opacity=".7" stroke-width=".8" stroke-linejoin="round"/><polyline points="16.9,81.0 20.4,85.0 27.9,76.0" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><polygon points="42.7,100.0 60.0,110.0 60.0,86.0 42.7,76.0" fill="#dfe5ff"/><polygon points="77.3,100.0 60.0,110.0 60.0,86.0 77.3,76.0" fill="#b9c4f5"/><polygon points="60.0,66.0 77.3,76.0 60.0,86.0 42.7,76.0" fill="#ffffff"/><polyline points="42.7,76.0 60.0,86.0 77.3,76.0" fill="none" stroke="#fff" stroke-opacity=".7" stroke-width=".8" stroke-linejoin="round"/><polyline points="55.0,85.0 58.5,89.0 66.0,80.0" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><polygon points="80.8,96.0 98.1,106.0 98.1,82.0 80.8,72.0" fill="#ff5a7a"/><polygon points="115.4,96.0 98.1,106.0 98.1,82.0 115.4,72.0" fill="#c93a5c"/><polygon points="98.1,62.0 115.4,72.0 98.1,82.0 80.8,72.0" fill="#ff9fb3"/><polyline points="80.8,72.0 98.1,82.0 115.4,72.0" fill="none" stroke="#fff" stroke-opacity=".7" stroke-width=".8" stroke-linejoin="round"/><polyline points="93.1,81.0 96.6,85.0 104.1,76.0" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
SVG_THEMES = '<svg class="iso" viewBox="0 -20 120 160" aria-hidden="true"><ellipse cx="60" cy="108" rx="48" ry="25" fill="#050a26" opacity=".07"/><ellipse cx="60" cy="108" rx="35" ry="17" fill="#050a26" opacity=".1"/><polygon points="15.0,104.0 60.0,130.0 60.0,120.0 15.0,94.0" fill="#2f4bff"/><polygon points="105.0,104.0 60.0,130.0 60.0,120.0 105.0,94.0" fill="#1a2a8a"/><polygon points="60.0,68.0 105.0,94.0 60.0,120.0 15.0,94.0" fill="#8ea2ff"/><polyline points="15.0,94.0 60.0,120.0 105.0,94.0" fill="none" stroke="#fff" stroke-opacity=".7" stroke-width=".8" stroke-linejoin="round"/><polygon points="15.0,86.0 60.0,112.0 60.0,102.0 15.0,76.0" fill="#dfe5ff"/><polygon points="105.0,86.0 60.0,112.0 60.0,102.0 105.0,76.0" fill="#b9c4f5"/><polygon points="60.0,50.0 105.0,76.0 60.0,102.0 15.0,76.0" fill="#ffffff"/><polyline points="15.0,76.0 60.0,102.0 105.0,76.0" fill="none" stroke="#fff" stroke-opacity=".7" stroke-width=".8" stroke-linejoin="round"/><polygon points="15.0,68.0 60.0,94.0 60.0,84.0 15.0,58.0" fill="#ff5a7a"/><polygon points="105.0,68.0 60.0,94.0 60.0,84.0 105.0,58.0" fill="#c93a5c"/><polygon points="60.0,32.0 105.0,58.0 60.0,84.0 15.0,58.0" fill="#ff9fb3"/><polyline points="15.0,58.0 60.0,84.0 105.0,58.0" fill="none" stroke="#fff" stroke-opacity=".7" stroke-width=".8" stroke-linejoin="round"/></svg>'


def head(slug, title, desc, published, ld_blocks):
    url = f"https://tessaforce.com/{slug}"
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-CGFY3YBEP4"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-CGFY3YBEP4');</script>
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article"><meta property="og:site_name" content="TessaForce"><meta property="og:url" content="{url}"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<meta property="og:image" content="https://tessaforce.com/assets/og-image.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="https://tessaforce.com/assets/og-image.png">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="robots" content="index,follow">
<meta property="article:published_time" content="{published}">
<meta property="article:author" content="TessaForce">
<link rel="icon" type="image/png" sizes="192x192" href="assets/favicon-192.png">
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;500;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/site.css?v=19">
<link rel="stylesheet" href="assets/blog.css?v=3">
{ld_blocks}
</head>
<body>
'''


def hero(h1, lead, chips, variant, seed):
    chip_html = "".join(f'<div class="chip3d c{i}"><span class="dot"></span><b>{c}</b></div>' for i, c in enumerate(chips))
    return f'''<main id="main" tabindex="-1">
<section class="hero3d sub bloghero is-post"><div class="floor" aria-hidden="true"></div>
<div class="wrap h3in"><div class="htext"><p class="crumb"><a href="index.html">Home</a><span aria-hidden="true"> / </span><a href="blog.html">Blog</a></p><h1>{h1}</h1><p class="lead">{lead}</p><div class="acts"><div class="pmeta"><svg class="mark" viewBox="0 0 64 64" aria-hidden="true"><g stroke="#fff" stroke-width="1.4" stroke-linejoin="round"><polygon points="32,4 56.2,18 32,32" fill="#ff5a7a"/><polygon points="32,4 32,32 7.8,18" fill="#8ea2ff"/><polygon points="7.8,18 32,32 7.8,46" fill="#2f4bff"/><polygon points="7.8,46 32,32 32,60" fill="#2340e0"/><polygon points="32,32 56.2,18 56.2,46" fill="#1a2a8a"/><polygon points="32,32 56.2,46 32,60" fill="#111c66"/></g></svg><span><b>TessaForce team</b><br><time datetime="2026-12-12">12 December 2026</time><span class="sep" aria-hidden="true"> &middot; </span>8 min read</span></div></div></div>
<button class="motion" type="button" aria-pressed="false">Pause animation</button><div class="stage hex" aria-hidden="true"><canvas class="globe" data-form="hex" data-variant="{variant}" data-seed="{seed}" data-detail="2"></canvas>{chip_html}</div></div></section>
'''


def related(items):
    svgs = {"forms": SVG_FORMS, "events": SVG_EVENTS, "themes": SVG_THEMES}
    cards = ""
    for href, cat, h3, p, icon in items:
        cards += f'<a class="pcard" href="{href}"><div class="art" aria-hidden="true">{svgs[icon]}</div><div class="bd"><span class="cat">{cat}</span><h3>{h3}</h3><p>{p}</p><span class="go">Read article</span></div></a>'
    return f'''<section class="band pale related" aria-labelledby="rel-h"><div class="wrap"><div class="sec-head split"><h2 id="rel-h">Related articles</h2><p class="lead">More practical notes on Salesforce, AI and engineering. <a class="tlink" href="blog.html">See all articles</a></p></div><div class="postgrid two">{cards}</div></div></section>
'''


def blogposting_schema(slug, headline, desc, published):
    url = f"https://tessaforce.com/{slug}"
    return json.dumps({
        "@context": "https://schema.org", "@type": "BlogPosting", "headline": headline, "description": desc,
        "datePublished": published, "dateModified": published,
        "author": {"@type": "Organization", "name": "TessaForce", "url": "https://tessaforce.com/"},
        "publisher": {"@type": "Organization", "name": "TessaForce", "url": "https://tessaforce.com/"},
        "mainEntityOfPage": {"@type": "WebPage", "@id": url}, "url": url, "inLanguage": "en",
        "isPartOf": {"@type": "Blog", "@id": "https://tessaforce.com/blog.html", "name": "TessaForce Blog"}
    })


def breadcrumb_schema(slug, name):
    return json.dumps({
        "@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://tessaforce.com/"},
            {"@type": "ListItem", "position": 2, "name": "Blog", "item": "https://tessaforce.com/blog.html"},
            {"@type": "ListItem", "position": 3, "name": name, "item": f"https://tessaforce.com/{slug}"},
        ]
    })


def faq_schema(qas):
    return json.dumps({
        "@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qas]
    })


def itemlist_schema(items):
    # items: list of (name, url)
    return json.dumps({
        "@context": "https://schema.org", "@type": "ItemList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": name, **({"url": url} if url else {})}
            for i, (name, url) in enumerate(items)
        ]
    })


def build_page(slug, title, desc, h1, lead, chips, variant, seed, kt, body_html, faq_qas, list_items,
               cta_title, cta_body, cta_primary_label, cta_href, cta_label2, cta_href2, toc, related_items):
    ld = (f'<script type="application/ld+json">{blogposting_schema(slug, h1, desc, "2026-12-12")}</script>\n'
          f'<script type="application/ld+json">{breadcrumb_schema(slug, h1)}</script>\n'
          f'<script type="application/ld+json">{faq_schema(faq_qas)}</script>\n'
          f'<script type="application/ld+json">{itemlist_schema(list_items)}</script>')
    kt_html = "".join(f"<li>{k}</li>" for k in kt)
    faq_html = "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in faq_qas)
    toc_html = "".join(f'<li><a href="#{anchor}">{label}</a></li>' for anchor, label in toc)
    out = head(slug, title, desc, "2026-12-12", ld)
    out += NAV
    out += hero(h1, lead, chips, variant, seed)
    out += f'<div class="post"><article class="prose" aria-label="{h1}">\n'
    out += f'<div class="kt"><h2>Key takeaways</h2><ul>{kt_html}</ul></div>\n\n'
    out += body_html
    out += f'\n<h2 id="faq">Frequently asked questions</h2><div class="faq">{faq_html}</div>\n'
    out += f'<aside class="post-cta" aria-label="Next step"><h2>{cta_title}</h2><p>{cta_body}</p><div class="acts"><a class="btn coral" href="{cta_href}">{cta_primary_label}</a><a class="btn white" href="{cta_href2}">Our WordPress development service</a></div></aside>\n'
    out += '<div class="author"><svg class="mark" viewBox="0 0 64 64" aria-hidden="true"><g stroke="#fff" stroke-width="1.4" stroke-linejoin="round"><polygon points="32,4 56.2,18 32,32" fill="#ff5a7a"/><polygon points="32,4 32,32 7.8,18" fill="#8ea2ff"/><polygon points="7.8,18 32,32 7.8,46" fill="#2f4bff"/><polygon points="7.8,46 32,32 32,60" fill="#2340e0"/><polygon points="32,32 56.2,18 56.2,46" fill="#1a2a8a"/><polygon points="32,32 56.2,46 32,60" fill="#111c66"/></g></svg><div><b>Written by the TessaForce team</b><p>TessaForce has built business software since 2010 and has delivered 2,847 projects across Salesforce, AI, web, eCommerce and mobile. <a href="about.html">About us</a></p></div></div>\n'
    out += '</article>\n'
    out += f'<aside class="toc"><nav aria-label="On this page"><h2>On this page</h2><ol>{toc_html}<li><a href="#faq">Frequently asked questions</a></li></ol></nav><div class="side"><b>Need a hand with this?</b><p>{cta_body}</p><a class="btn solid" href="{cta_href}">{cta_primary_label}</a></div></aside>\n'
    out += '</div>\n'
    out += related(related_items)
    out += '</main>\n'
    out += FOOTER
    return out


PAGES = []

# ---------------------------------------------------------------- POST 1: FORMS ---
slug1 = "top-10-wordpress-form-plugins-2026.html"
title1 = "Top 10 WordPress Form Plugins in 2026 | TessaForce"
desc1 = "WPForms, Gravity Forms, Fluent Forms and seven others, compared on active installs, free-vs-paid limits and what each is actually best for, plus our own KoalaForms with a plain disclosure."
h1_1 = "Top 10 WordPress form plugins in 2026"
lead1 = "KoalaForms is our own plugin, and it is first on this list, disclosed plainly rather than hidden. The other nine are described as accurately as we could manage from their own listings and recent independent comparisons."
chips1 = ["WordPress", "Forms", "Plugins"]
kt1 = [
    "KoalaForms is ours. We are disclosing that upfront rather than pretending this is an independent ranking; the other nine are ordered by how they are generally positioned, not against each other.",
    "WPForms remains the most installed third-party option, with 5+ million active installs and a free Lite version (themeisle.com, wbcomdesigns.com).",
    "Gravity Forms is the one major plugin on this list with no free version at all, priced from $59/year, and is generally positioned for complex, multi-step workflows.",
    "Free versus paid add-on matters more than raw feature count across this whole list. Check what is actually behind a paywall before committing to one.",
]
body1 = '''<h2 id="disclosure">A quick disclosure</h2>
<p>KoalaForms is our plugin. We are a software development company, we built it, and we are putting it first on our own blog. That is a conflict of interest, and the honest way to handle it is to say so plainly rather than pretend this is an independent ranking. The other nine plugins below are described as accurately as we could manage from their own listings and recent third-party comparisons, in no particular rank order relative to each other.</p>

<h2 id="the-list">The ten plugins</h2>
<div class="plainlist"><h3>1. KoalaForms (ours)</h3><p>Our own WordPress form plugin, built around describing a form in plain language and generating it from that description. See the <a href="koalaforms.html">KoalaForms product page</a> for what it actually does.</p><h3><a href="https://wordpress.org/plugins/wpforms-lite/" target="_blank" rel="noopener nofollow">2. WPForms</a></h3><p>The most installed third-party form plugin in this list at 5+ million active installs, with a free Lite version and a large template library.</p><h3><a href="https://www.gravityforms.com/" target="_blank" rel="noopener nofollow">3. Gravity Forms</a></h3><p>Premium only, with no free version, priced from $59/year. Generally positioned for complex, multi-step forms and a wide add-on ecosystem.</p><h3><a href="https://wordpress.org/plugins/fluentform/" target="_blank" rel="noopener nofollow">4. Fluent Forms</a></h3><p>800,000+ active installs with a free version, generally positioned around speed and a large set of built-in templates.</p></div>
<div class="plainlist"><h3><a href="https://wordpress.org/plugins/formidable/" target="_blank" rel="noopener nofollow">5. Formidable Forms</a></h3><p>300,000+ active installs with a free version, generally positioned for data-driven forms, calculators and front-end applications.</p><h3><a href="https://wordpress.org/plugins/forminator/" target="_blank" rel="noopener nofollow">6. Forminator</a></h3><p>600,000+ active installs with a free version, built by WPMU DEV, covering contact, quiz and poll forms in one plugin.</p><h3><a href="https://wordpress.org/plugins/ninja-forms/" target="_blank" rel="noopener nofollow">7. Ninja Forms</a></h3><p>Long-established, with a free core and paid add-ons for the more advanced integrations and payment options.</p><h3><a href="https://wordpress.org/plugins/contact-form-7/" target="_blank" rel="noopener nofollow">8. Contact Form 7</a></h3><p>One of the longest-running WordPress form plugins, entirely free, and still a common lightweight baseline for a simple contact form.</p></div>
<div class="plainlist"><h3><a href="https://wordpress.org/plugins/jetformbuilder/" target="_blank" rel="noopener nofollow">9. JetFormBuilder</a></h3><p>80,000+ active installs with a free version, part of the Crocoblock JetPlugins ecosystem, built around Gutenberg blocks.</p><h3><a href="https://wordpress.org/plugins/metform/" target="_blank" rel="noopener nofollow">10. MetForm</a></h3><p>500,000+ active installs with a free version, built specifically for Elementor sites.</p></div>
<p>Install counts and version-checked dates above are from wbcomdesigns.com's comparison, current as of 6&nbsp;November 2026.</p>

<h2 id="how-to-pick">How to actually pick one</h2>
<p>Match the plugin to the job, not the install count. A simple contact form needs none of the above beyond Contact Form 7 or a free tier. A multi-step application or quote form with conditional logic is where Gravity Forms, Fluent Forms or Formidable Forms earn their paid tiers. If you want to describe a form in plain language and have it built for you, that is specifically what we built KoalaForms to do.</p>
'''
faq1 = [
    ("Is KoalaForms actually free to try?",
     "See the KoalaForms product page for current pricing and what's included free versus paid. We're not going to repeat marketing claims here beyond what the product page itself states, since that page is kept current and this article isn't."),
    ("Which of these is the easiest for a non-technical user?",
     "WPForms and Fluent Forms are both generally positioned around ease of use for non-developers, with drag-and-drop builders and large template libraries. Contact Form 7 is simpler still but expects a bit more comfort with manual configuration."),
    ("Do I need a paid form plugin, or is a free one enough?",
     "For a basic contact form, a free plugin is enough. Once you need conditional logic, payment collection, multi-step forms or detailed submission reporting, that is usually where the paid tiers across this list start to matter."),
    ("Can I switch form plugins later without losing existing form data?",
     "Usually yes for the form design itself, since most plugins let you export and recreate forms, but previously submitted entries typically do not transfer automatically between different plugins. Worth checking before committing to one if you already have forms live."),
]
list_items1 = [("KoalaForms", "https://tessaforce.com/koalaforms.html"), ("WPForms", "https://wordpress.org/plugins/wpforms-lite/"), ("Gravity Forms", "https://www.gravityforms.com/"), ("Fluent Forms", "https://wordpress.org/plugins/fluentform/"), ("Formidable Forms", "https://wordpress.org/plugins/formidable/"), ("Forminator", "https://wordpress.org/plugins/forminator/"), ("Ninja Forms", "https://wordpress.org/plugins/ninja-forms/"), ("Contact Form 7", "https://wordpress.org/plugins/contact-form-7/"), ("JetFormBuilder", "https://wordpress.org/plugins/jetformbuilder/"), ("MetForm", "https://wordpress.org/plugins/metform/")]
toc1 = [("disclosure", "A quick disclosure"), ("the-list", "The ten plugins"), ("how-to-pick", "How to actually pick one")]
rel1 = [
    ("wordpress-form-plugins-2026.html", "WordPress", "8 WordPress form plugins that launched in 2026", "A narrower list: plugins that genuinely launched or had their first stable release in 2026, including KoalaForms.", "forms"),
    ("custom-wordpress-plugin-vs-off-the-shelf.html", "WordPress", "Custom WordPress plugin or off-the-shelf? When building your own earns its cost", "If none of these ten quite fit your workflow, here is how to think about building something custom instead.", "themes"),
    ("wordpress-security-checklist-2026.html", "WordPress", "The WordPress security checklist: what to check every week, month and quarter", "Whichever form plugin you choose, this is the maintenance routine that keeps it (and the rest of the site) safe.", "events"),
]
html1 = build_page(slug1, title1, desc1, h1_1, lead1, chips1, slug1, 41, kt1, body1, faq1, list_items1,
                    "Want a form built exactly to your spec?", "Tell us what the form needs to do and we will tell you whether an existing plugin fits, or build it for you with KoalaForms or a custom solution.",
                    "Try KoalaForms", "koalaforms.html", "Our WordPress development service", "wordpress-development.html", toc1, rel1)
open(os.path.join(BASE, slug1), "w", encoding="utf-8").write(html1)
PAGES.append({"slug": slug1, "headline": h1_1, "desc": desc1, "cat": "WordPress", "icon": "forms"})
print("wrote", slug1, len(html1), "bytes")

# ---------------------------------------------------------------- POST 2: EVENTS ---
slug2 = "top-10-wordpress-events-calendar-plugins-2026.html"
title2 = "Top 10 WordPress Events and Calendar Plugins in 2026 | TessaForce"
desc2 = "Sugar Calendar, The Events Calendar, Modern Events Calendar and seven others, compared on what each is actually built for: listing events, selling tickets, or managing bookings."
h1_2 = "Top 10 WordPress events and calendar plugins in 2026"
lead2 = "There are four different jobs an events plugin can do &mdash; show a calendar, sell tickets, manage bookings, or run recurring class schedules &mdash; and the right pick depends entirely on which one you actually need. Here are ten worth knowing about."
chips2 = ["WordPress", "Events", "Plugins"]
kt2 = [
    "Sugar Calendar is the most frequently recommended all-in-one pick across independent comparisons (WPBeginner, Bluehost, Hostinger), combining a calendar, ticket sales and attendee tracking in one plugin.",
    "The Events Calendar is generally described as the most widely installed option, with the largest add-on ecosystem for larger event sites (Colorlib, Elementor).",
    "Not every 'events plugin' does the same job &mdash; some are pure calendars, some add ticketing, and some are really booking/appointment systems repurposed for events.",
    "Matching the plugin to the specific job (display, ticketing or booking) matters more than picking the single most popular name on the list.",
]
body2 = '''<h2 id="four-jobs">The four different jobs an events plugin can do</h2>
<p>"Events plugin" covers more ground than it sounds like. Before comparing specific plugins, it helps to know which of these you actually need: showing what's coming up on a calendar, selling tickets to a paid event, managing bookings or appointments, or running a recurring class or workshop schedule. Several plugins below do more than one of these, but they each have a clear strength.</p>

<h2 id="the-list">The ten plugins</h2>
<div class="plainlist"><h3><a href="https://wordpress.org/plugins/sugar-calendar-lite/" target="_blank" rel="noopener nofollow">1. Sugar Calendar</a></h3><p>The most frequently recommended all-in-one pick across independent comparisons, combining calendar display, ticket sales and attendee tracking without stitching together separate plugins.</p><h3><a href="https://wordpress.org/plugins/the-events-calendar/" target="_blank" rel="noopener nofollow">2. The Events Calendar</a></h3><p>Generally described as the most widely installed option, with the largest ecosystem of official add-ons (Events Calendar Pro, Event Tickets) for larger, more complex event sites.</p><h3><a href="https://wordpress.org/plugins/modern-events-calendar-lite/" target="_blank" rel="noopener nofollow">3. Modern Events Calendar</a></h3><p>A versatile, design-flexible option combining layout customisation with booking and ticketing features in one plugin.</p><h3><a href="https://wordpress.org/plugins/events-manager/" target="_blank" rel="noopener nofollow">4. Events Manager</a></h3><p>An established, long-running plugin with a capable free core and built-in bookings, popular for venues that need recurring event listings.</p></div>
<div class="plainlist"><h3><a href="https://wordpress.org/plugins/eventon-lite/" target="_blank" rel="noopener nofollow">5. EventON</a></h3><p>Known for its native-feeling calendar display and visual event cards, generally positioned around design over heavy ticketing features.</p><h3><a href="https://wordpress.org/plugins/my-calendar/" target="_blank" rel="noopener nofollow">6. My Calendar</a></h3><p>Built with accessibility as a core focus, a solid pick where WCAG compliance matters as much as the calendar itself.</p><h3><a href="https://wordpress.org/plugins/charitable/" target="_blank" rel="noopener nofollow">7. Charitable Events</a></h3><p>Purpose-built for nonprofit event listings and fundraising, pairing event management with donation and campaign tools.</p><h3><a href="https://eventespresso.com/" target="_blank" rel="noopener nofollow">8. Event Espresso</a></h3><p>An established registration-and-ticketing plugin, generally suited to sites running multiple paid events with different ticket tiers.</p></div>
<div class="plainlist"><h3><a href="https://fooevents.com/" target="_blank" rel="noopener nofollow">9. FooEvents</a></h3><p>Built specifically on top of WooCommerce, turning event tickets into WooCommerce products for stores that already sell other things.</p><h3><a href="https://wordpress.org/plugins/wp-simple-booking-calendar/" target="_blank" rel="noopener nofollow">10. WP Simple Booking Calendar</a></h3><p>A straightforward availability calendar, better suited to showing open dates for bookings than to listing a programme of events.</p></div>

<h2 id="how-to-pick">How to actually pick one</h2>
<p>Start from the job, not the name recognition. A simple "here's what's coming up" calendar needs far less than a full ticketing platform. A nonprofit running fundraising events has different needs from a WooCommerce store adding event tickets as one more product type. If you already run WooCommerce, that alone narrows the field considerably before feature lists matter.</p>
'''
faq2 = [
    ("Do I need a dedicated events plugin, or can I just use a regular calendar block?",
     "A basic schedule of dates with no ticketing or RSVP can often get by with a simple calendar display. Once you need registration, payment, or recurring event management, a dedicated events plugin earns its place."),
    ("Which of these works best alongside WooCommerce?",
     "FooEvents is purpose-built around WooCommerce, turning tickets into standard WooCommerce products. The Events Calendar's Event Tickets add-on and Modern Events Calendar both also offer WooCommerce integration as an option."),
    ("Can I run ticket sales without a separate payment plugin?",
     "Most of the ticketing-focused options on this list (Sugar Calendar, The Events Calendar with Event Tickets, Modern Events Calendar, Event Espresso) include their own payment gateway integrations, so a separate payment plugin usually isn't required."),
    ("What if I need recurring class schedules rather than one-off events?",
     "Events Manager and Modern Events Calendar both handle recurring event series well. For a studio or class-based business specifically, it's worth checking each plugin's recurrence rules against your actual schedule pattern before committing."),
]
list_items2 = [("Sugar Calendar", "https://wordpress.org/plugins/sugar-calendar-lite/"), ("The Events Calendar", "https://wordpress.org/plugins/the-events-calendar/"), ("Modern Events Calendar", "https://wordpress.org/plugins/modern-events-calendar-lite/"), ("Events Manager", "https://wordpress.org/plugins/events-manager/"), ("EventON", "https://wordpress.org/plugins/eventon-lite/"), ("My Calendar", "https://wordpress.org/plugins/my-calendar/"), ("Charitable Events", "https://wordpress.org/plugins/charitable/"), ("Event Espresso", "https://eventespresso.com/"), ("FooEvents", "https://fooevents.com/"), ("WP Simple Booking Calendar", "https://wordpress.org/plugins/wp-simple-booking-calendar/")]
toc2 = [("four-jobs", "The four different jobs an events plugin can do"), ("the-list", "The ten plugins"), ("how-to-pick", "How to actually pick one")]
rel2 = [
    ("top-10-wordpress-form-plugins-2026.html", "WordPress", "Top 10 WordPress form plugins in 2026", "Registration often means a form as well as a calendar &mdash; here's how the form side compares.", "forms"),
    ("top-10-wordpress-themes-2026.html", "WordPress", "Top 10 WordPress themes in 2026", "Whatever plugin you pick, it needs to look right on your site &mdash; our current theme roundup.", "themes"),
    ("custom-wordpress-plugin-vs-off-the-shelf.html", "WordPress", "Custom WordPress plugin or off-the-shelf? When building your own earns its cost", "If none of these ten fit a specific booking workflow you run, here is how to think about building one instead.", "events"),
]
html2 = build_page(slug2, title2, desc2, h1_2, lead2, chips2, slug2, 57, kt2, body2, faq2, list_items2,
                    "Need an events setup built around your actual workflow?", "Tell us how your events, tickets or bookings actually work and we will tell you whether an existing plugin fits, or build something custom.",
                    "Get a free scoping call", "contact.html", "Our WordPress development service", "wordpress-development.html", toc2, rel2)
open(os.path.join(BASE, slug2), "w", encoding="utf-8").write(html2)
PAGES.append({"slug": slug2, "headline": h1_2, "desc": desc2, "cat": "WordPress", "icon": "events"})
print("wrote", slug2, len(html2), "bytes")

# ---------------------------------------------------------------- POST 3: THEMES ---
slug3 = "top-10-wordpress-themes-2026.html"
title3 = "Top 10 WordPress Themes in 2026 | TessaForce"
desc3 = "Astra, GeneratePress, Kadence, Blocksy and six others, compared on active installs, speed positioning and what each is actually built for."
h1_3 = "Top 10 WordPress themes in 2026"
lead3 = "Most new WordPress sites are well served by one of a small handful of themes, and the choice usually comes down to speed, block-editor support and how much design control you want out of the box. Here are ten worth knowing about."
chips3 = ["WordPress", "Themes", "Design"]
kt3 = [
    "Astra remains the highest-installed third-party WordPress theme, with over 1 million active installs and a 4.9/5 average rating on WordPress.org as of May 2026.",
    "GeneratePress is generally positioned as the speed and SEO favourite, intentionally minimal out of the box in exchange for the cleanest performance.",
    "Kadence has grown to 500,000+ active installs with a 4.9/5 rating, generally praised for the most generous free tier among the block-based themes.",
    "For most new sites, the choice among the top few genuinely comes down to taste rather than a clear winner: GeneratePress for the leanest build, Kadence or Blocksy for richer block-based design controls, Astra for the widest template library.",
]
body3 = '''<h2 id="the-list">The ten themes</h2>
<div class="plainlist"><h3><a href="https://wordpress.org/themes/astra/" target="_blank" rel="noopener nofollow">1. Astra</a></h3><p>The highest-installed third-party theme in the WordPress directory, over 1 million active installs and a 4.9/5 rating, with the widest starter-template library of this list.</p><h3><a href="https://wordpress.org/themes/generatepress/" target="_blank" rel="noopener nofollow">2. GeneratePress</a></h3><p>Intentionally minimal and fast out of the box, generally considered the speed and SEO favourite among developers and performance-focused builds.</p><h3><a href="https://wordpress.org/themes/kadence/" target="_blank" rel="noopener nofollow">3. Kadence</a></h3><p>500,000+ active installs with a 4.9/5 rating, praised for the most generous free tier and strong block-editor integration with a built-in header builder.</p><h3><a href="https://wordpress.org/themes/blocksy/" target="_blank" rel="noopener nofollow">4. Blocksy</a></h3><p>300,000+ active installs with a 5/5 rating, a modern hybrid theme that blends classic customiser controls with block-editor flexibility.</p></div>
<div class="plainlist"><h3><a href="https://wordpress.org/themes/oceanwp/" target="_blank" rel="noopener nofollow">5. OceanWP</a></h3><p>Built with deep WooCommerce integration as its focus, a common pick for stores that want theme-level control over the shopping experience.</p><h3><a href="https://wordpress.org/themes/neve/" target="_blank" rel="noopener nofollow">6. Neve</a></h3><p>Lightweight and free-first, popular for blogs and starter sites where a fast, no-frills foundation matters more than built-in design extras.</p><h3><a href="https://www.elegantthemes.com/gallery/divi/" target="_blank" rel="noopener nofollow">7. Divi 5</a></h3><p>Priced at $89/year, built around its own visual builder for maximum design freedom without code, at the cost of needing stronger hosting to keep load times competitive.</p><h3><a href="https://wordpress.org/themes/hello-elementor/" target="_blank" rel="noopener nofollow">8. Hello Elementor / Hello Biz</a></h3><p>A deliberately minimal base theme meant to pair with the Elementor page builder, free, with almost no built-in styling of its own.</p></div>
<div class="plainlist"><h3><a href="https://flatsome.com/" target="_blank" rel="noopener nofollow">9. Flatsome</a></h3><p>A premium theme built specifically for WooCommerce stores, commonly positioned as the specialised alternative to a general-purpose theme plus a store plugin.</p><h3><a href="https://wordpress.org/themes/twentytwentyfive/" target="_blank" rel="noopener nofollow">10. Twenty Twenty-Five</a></h3><p>WordPress's own default theme: always free, zero configuration, and a reasonable baseline when you want nothing beyond what core WordPress ships with.</p></div>

<h2 id="how-to-pick">How to actually pick one</h2>
<p>If in doubt, Astra, GeneratePress, Kadence or Blocksy will serve almost any new site well, and the choice among them really is mostly taste: GeneratePress for the leanest, fastest build; Kadence or Blocksy for richer block-based design controls out of the box; Astra for the widest library of ready-made starter templates. Specialise only once you have a specific need a general-purpose theme doesn't cover well &mdash; WooCommerce at scale (OceanWP, Flatsome), a visual-builder-first workflow (Divi), or an Elementor-first build (Hello Elementor).</p>
'''
faq3 = [
    ("Does the theme I choose affect my site's speed?",
     "Yes, meaningfully. A theme that loads more CSS, JavaScript and built-in design extras than your site actually uses adds weight on every page load. GeneratePress and Neve are generally the lightest of this list; feature-rich builder themes like Divi carry more by default."),
    ("Can I switch themes later without losing my content?",
     "Your posts and pages themselves generally survive a theme switch, but anything built using a specific theme's own page-builder blocks or shortcodes usually does not transfer cleanly and needs rebuilding in the new theme's system."),
    ("Do I need a premium theme, or is a free one enough?",
     "For most content and small business sites, a well-built free theme (GeneratePress, Neve, Astra's free tier) is genuinely enough. Premium tiers mainly add more starter templates, more granular design controls, and dedicated support."),
    ("Which theme works best for a WooCommerce store?",
     "OceanWP and Flatsome are both built specifically with WooCommerce in mind, offering more store-specific layout controls than a general-purpose theme. Astra and Kadence also support WooCommerce well if you'd rather keep one consistent theme family across a mixed content-and-store site."),
]
list_items3 = [("Astra", "https://wordpress.org/themes/astra/"), ("GeneratePress", "https://wordpress.org/themes/generatepress/"), ("Kadence", "https://wordpress.org/themes/kadence/"), ("Blocksy", "https://wordpress.org/themes/blocksy/"), ("OceanWP", "https://wordpress.org/themes/oceanwp/"), ("Neve", "https://wordpress.org/themes/neve/"), ("Divi 5", "https://www.elegantthemes.com/gallery/divi/"), ("Hello Elementor", "https://wordpress.org/themes/hello-elementor/"), ("Flatsome", "https://flatsome.com/"), ("Twenty Twenty-Five", "https://wordpress.org/themes/twentytwentyfive/")]
toc3 = [("the-list", "The ten themes"), ("how-to-pick", "How to actually pick one")]
rel3 = [
    ("gutenberg-vs-page-builders.html", "WordPress", "Gutenberg vs. shortcodes vs. page builders: what's actually native in 2026", "What the block editor now does on its own, useful context once you've picked a block-friendly theme from this list.", "themes"),
    ("top-10-wordpress-form-plugins-2026.html", "WordPress", "Top 10 WordPress form plugins in 2026", "Once the theme is sorted, the form plugin is usually the next build-vs-buy decision on a new site.", "forms"),
    ("custom-wordpress-plugin-vs-off-the-shelf.html", "WordPress", "Custom WordPress plugin or off-the-shelf? When building your own earns its cost", "If a theme's page builder can't do what your design needs, here's how to think about custom work instead.", "events"),
]
html3 = build_page(slug3, title3, desc3, h1_3, lead3, chips3, slug3, 29, kt3, body3, faq3, list_items3,
                    "Not sure which theme fits your project?", "Tell us what you're building and we will recommend a theme and build approach that fits your design and budget.",
                    "Get a free consultation", "contact.html", "Our WordPress development service", "wordpress-development.html", toc3, rel3)
open(os.path.join(BASE, slug3), "w", encoding="utf-8").write(html3)
PAGES.append({"slug": slug3, "headline": h1_3, "desc": desc3, "cat": "WordPress", "icon": "themes"})
print("wrote", slug3, len(html3), "bytes")

print("PAGES_JSON_START")
print(json.dumps(PAGES))
print("PAGES_JSON_END")
