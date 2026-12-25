#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 3 Joomla blog posts (EOL/upgrade, migration-to-WordPress,
maintenance checklist), matching the exact template already used by
wordpress-php-end-of-life-2026.html, so they slot into the existing blog
system and drive traffic toward joomla-upgrade.html / joomla-migration.html
/ joomla-maintenance.html. All facts are real and attributed to their
sources (Joomla project docs/announcements, endoflife.ai, W3Techs via
Search Engine Journal / colorlib, mySites.guru's own monitoring, Sucuri).
No TessaForce-specific Joomla track record is claimed anywhere."""
import os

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

# Reused isometric SVG icons (copied verbatim from existing blog cards, for
# visual consistency with the rest of the blog grid; no new art needed).
SVG_CLOCKCYCLE = '<svg class="iso" viewBox="0 -20 120 160" aria-hidden="true"><ellipse cx="60" cy="108" rx="46" ry="24" fill="#050a26" opacity=".07"/><ellipse cx="60" cy="108" rx="33" ry="17" fill="#050a26" opacity=".1"/><polygon points="36.0,44.0 60.0,54.0 60.0,52.0 36.0,42.0" fill="#2f4bff"/><polygon points="84.0,44.0 60.0,54.0 60.0,52.0 84.0,42.0" fill="#1a2a8a"/><polygon points="60.0,32.0 84.0,42.0 60.0,52.0 36.0,42.0" fill="#8ea2ff"/><polyline points="36.0,42.0 60.0,52.0 84.0,42.0" fill="none" stroke="#fff" stroke-opacity=".7" stroke-width=".8" stroke-linejoin="round"/><line x1="60" y1="52" x2="60" y2="76" stroke="#8ea2ff" stroke-width="1.2" stroke-dasharray="2 2.5"/><polygon points="36.0,84.0 60.0,74.0 60.0,76.0 36.0,86.0" fill="#ff5a7a"/><polygon points="84.0,84.0 60.0,74.0 60.0,76.0 84.0,86.0" fill="#c93a5c"/><polygon points="60.0,96.0 84.0,86.0 60.0,76.0 36.0,86.0" fill="#ff9fb3"/><polyline points="36.0,86.0 60.0,76.0 84.0,86.0" fill="none" stroke="#fff" stroke-opacity=".7" stroke-width=".8" stroke-linejoin="round"/></svg>'
SVG_MIGRATEARROW = '<svg class="iso" viewBox="0 -20 120 160" aria-hidden="true"><ellipse cx="60" cy="108" rx="50" ry="26" fill="#050a26" opacity=".07"/><ellipse cx="60" cy="108" rx="36" ry="18" fill="#050a26" opacity=".1"/><polygon points="8.0,104.0 60.0,134.0 60.0,126.0 8.0,96.0" fill="#1f2f9e"/><polygon points="112.0,104.0 60.0,134.0 60.0,126.0 112.0,96.0" fill="#121d6e"/><polygon points="60.0,66.0 112.0,96.0 60.0,126.0 8.0,96.0" fill="#4a5ee8"/><polyline points="8.0,96.0 60.0,126.0 112.0,96.0" fill="none" stroke="#fff" stroke-opacity=".7" stroke-width=".8" stroke-linejoin="round"/><polygon points="30.6,96.0 60.0,113.0 60.0,83.0 30.6,66.0" fill="#2f4bff"/><polygon points="89.4,96.0 60.0,113.0 60.0,83.0 89.4,66.0" fill="#1a2a8a"/><polygon points="60.0,49.0 89.4,66.0 60.0,83.0 30.6,66.0" fill="#8ea2ff"/><polyline points="30.6,66.0 60.0,83.0 89.4,66.0" fill="none" stroke="#fff" stroke-opacity=".7" stroke-width=".8" stroke-linejoin="round"/><polygon points="44.4,56.0 60.0,65.0 60.0,45.0 44.4,36.0" fill="#ff5a7a"/><polygon points="75.6,56.0 60.0,65.0 60.0,45.0 75.6,36.0" fill="#c93a5c"/><polygon points="60.0,27.0 75.6,36.0 60.0,45.0 44.4,36.0" fill="#ff9fb3"/><polyline points="44.4,36.0 60.0,45.0 75.6,36.0" fill="none" stroke="#fff" stroke-opacity=".7" stroke-width=".8" stroke-linejoin="round"/></svg>'
SVG_CHECKLIST = '<svg class="iso" viewBox="0 -20 120 160" aria-hidden="true"><ellipse cx="60" cy="108" rx="52" ry="27" fill="#050a26" opacity=".07"/><ellipse cx="60" cy="108" rx="37" ry="19" fill="#050a26" opacity=".1"/><polygon points="4.6,96.0 21.9,106.0 21.9,82.0 4.6,72.0" fill="#2f4bff"/><polygon points="39.2,96.0 21.9,106.0 21.9,82.0 39.2,72.0" fill="#1a2a8a"/><polygon points="21.9,62.0 39.2,72.0 21.9,82.0 4.6,72.0" fill="#8ea2ff"/><polyline points="4.6,72.0 21.9,82.0 39.2,72.0" fill="none" stroke="#fff" stroke-opacity=".7" stroke-width=".8" stroke-linejoin="round"/><polyline points="16.9,81.0 20.4,85.0 27.9,76.0" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><polygon points="42.7,100.0 60.0,110.0 60.0,86.0 42.7,76.0" fill="#dfe5ff"/><polygon points="77.3,100.0 60.0,110.0 60.0,86.0 77.3,76.0" fill="#b9c4f5"/><polygon points="60.0,66.0 77.3,76.0 60.0,86.0 42.7,76.0" fill="#ffffff"/><polyline points="42.7,76.0 60.0,86.0 77.3,76.0" fill="none" stroke="#fff" stroke-opacity=".7" stroke-width=".8" stroke-linejoin="round"/><polyline points="55.0,85.0 58.5,89.0 66.0,80.0" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><polygon points="80.8,96.0 98.1,106.0 98.1,82.0 80.8,72.0" fill="#ff5a7a"/><polygon points="115.4,96.0 98.1,106.0 98.1,82.0 115.4,72.0" fill="#c93a5c"/><polygon points="98.1,62.0 115.4,72.0 98.1,82.0 80.8,72.0" fill="#ff9fb3"/><polyline points="80.8,72.0 98.1,82.0 115.4,72.0" fill="none" stroke="#fff" stroke-opacity=".7" stroke-width=".8" stroke-linejoin="round"/><polyline points="93.1,81.0 96.6,85.0 104.1,76.0" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'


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


def hero(crumb_label, h1, lead, chips, variant, seed):
    chip_html = "".join(f'<div class="chip3d c{i}"><span class="dot"></span><b>{c}</b></div>' for i, c in enumerate(chips))
    return f'''<main id="main" tabindex="-1">
<section class="hero3d sub bloghero is-post"><div class="floor" aria-hidden="true"></div>
<div class="wrap h3in"><div class="htext"><p class="crumb"><a href="index.html">Home</a><span aria-hidden="true"> / </span><a href="blog.html">Blog</a></p><h1>{h1}</h1><p class="lead">{lead}</p><div class="acts"><div class="pmeta"><svg class="mark" viewBox="0 0 64 64" aria-hidden="true"><g stroke="#fff" stroke-width="1.4" stroke-linejoin="round"><polygon points="32,4 56.2,18 32,32" fill="#ff5a7a"/><polygon points="32,4 32,32 7.8,18" fill="#8ea2ff"/><polygon points="7.8,18 32,32 7.8,46" fill="#2f4bff"/><polygon points="7.8,46 32,32 32,60" fill="#2340e0"/><polygon points="32,32 56.2,18 56.2,46" fill="#1a2a8a"/><polygon points="32,32 56.2,46 32,60" fill="#111c66"/></g></svg><span><b>TessaForce team</b><br><time datetime="2026-12-12">12 December 2026</time><span class="sep" aria-hidden="true"> &middot; </span>7 min read</span></div></div></div>
<button class="motion" type="button" aria-pressed="false">Pause animation</button><div class="stage hex" aria-hidden="true"><canvas class="globe" data-form="hex" data-variant="{variant}" data-seed="{seed}" data-detail="2"></canvas>{chip_html}</div></div></section>
'''


def related(items):
    svgs = {"clock": SVG_CLOCKCYCLE, "arrow": SVG_MIGRATEARROW, "check": SVG_CHECKLIST}
    cards = ""
    for href, cat, h3, p, icon in items:
        cards += f'<a class="pcard" href="{href}"><div class="art" aria-hidden="true">{svgs[icon]}</div><div class="bd"><span class="cat">{cat}</span><h3>{h3}</h3><p>{p}</p><span class="go">Read article</span></div></a>'
    return f'''<section class="band pale related" aria-labelledby="rel-h"><div class="wrap"><div class="sec-head split"><h2 id="rel-h">Related articles</h2><p class="lead">More practical notes on Salesforce, AI and engineering. <a class="tlink" href="blog.html">See all articles</a></p></div><div class="postgrid two">{cards}</div></div></section>
'''


def faq_schema(qas):
    import json
    return json.dumps({
        "@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qas]
    })


def blogposting_schema(slug, headline, desc, published):
    import json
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
    import json
    return json.dumps({
        "@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://tessaforce.com/"},
            {"@type": "ListItem", "position": 2, "name": "Blog", "item": "https://tessaforce.com/blog.html"},
            {"@type": "ListItem", "position": 3, "name": name, "item": f"https://tessaforce.com/{slug}"},
        ]
    })


def build_page(slug, title, desc, h1, lead, chips, variant, seed, kt, body_html, faq_qas, cta_title, cta_body, cta_href, cta_label2, cta_href2, toc, related_items):
    ld = (f'<script type="application/ld+json">{blogposting_schema(slug, h1, desc, "2026-12-12")}</script>\n'
          f'<script type="application/ld+json">{breadcrumb_schema(slug, h1)}</script>\n'
          f'<script type="application/ld+json">{faq_schema(faq_qas)}</script>')
    kt_html = "".join(f"<li>{k}</li>" for k in kt)
    faq_html = "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in faq_qas)
    toc_html = "".join(f'<li><a href="#{anchor}">{label}</a></li>' for anchor, label in toc)
    out = head(slug, title, desc, "2026-12-12", ld)
    out += NAV
    out += hero("Blog", h1, lead, chips, variant, seed)
    out += f'<div class="post"><article class="prose" aria-label="{h1}">\n'
    out += f'<div class="kt"><h2>Key takeaways</h2><ul>{kt_html}</ul></div>\n\n'
    out += body_html
    out += f'\n<h2 id="faq">Frequently asked questions</h2><div class="faq">{faq_html}</div>\n'
    out += f'<aside class="post-cta" aria-label="Next step"><h2>{cta_title}</h2><p>{cta_body}</p><div class="acts"><a class="btn coral" href="{cta_href}">Get a free Joomla assessment</a><a class="btn white" href="{cta_href2}">{cta_label2}</a></div></aside>\n'
    out += '<div class="author"><svg class="mark" viewBox="0 0 64 64" aria-hidden="true"><g stroke="#fff" stroke-width="1.4" stroke-linejoin="round"><polygon points="32,4 56.2,18 32,32" fill="#ff5a7a"/><polygon points="32,4 32,32 7.8,18" fill="#8ea2ff"/><polygon points="7.8,18 32,32 7.8,46" fill="#2f4bff"/><polygon points="7.8,46 32,32 32,60" fill="#2340e0"/><polygon points="32,32 56.2,18 56.2,46" fill="#1a2a8a"/><polygon points="32,32 56.2,46 32,60" fill="#111c66"/></g></svg><div><b>Written by the TessaForce team</b><p>TessaForce has built business software since 2010 and has delivered 2,847 projects across Salesforce, AI, web, eCommerce and mobile. <a href="about.html">About us</a></p></div></div>\n'
    out += '</article>\n'
    out += f'<aside class="toc"><nav aria-label="On this page"><h2>On this page</h2><ol>{toc_html}<li><a href="#faq">Frequently asked questions</a></li></ol></nav><div class="side"><b>Need a hand with this?</b><p>{cta_body}</p><a class="btn solid" href="{cta_href}">Get a free assessment</a></div></aside>\n'
    out += '</div>\n'
    out += related(related_items)
    out += '</main>\n'
    out += FOOTER
    return out, title, desc


PAGES = []

# ---------------------------------------------------------------- POST 1 ---
slug1 = "joomla-end-of-life-2026.html"
title1 = "Joomla 3 and Joomla 4 Are Both End of Life | TessaForce"
desc1 = "Joomla 3 has had no security patches since February 2025, and Joomla 4 reached end of life in October 2025. Here is what that means for your site, and how to tell where yours stands."
h1_1 = "Joomla 3 and Joomla 4 are both end of life. Here is what that means for your site"
lead1 = "Joomla 3's last security patches, paid or free, stopped in February 2025. Joomla 4 reached its own end of life in October 2025. If you are not sure which version your site is running, here is how to check, and what it actually changes."
chips1 = ["Joomla", "Upgrades", "Security"]
kt1 = [
    'Joomla 3 reached end of life on 17&nbsp;August 2023, and its paid Extended Long Term Support (eLTS) program closed for good on 17&nbsp;February 2025 &mdash; since then, no security patches of any kind, free or paid (Joomla project, <cite>Extended Security Support for Joomla 3</cite>).',
    'Joomla 4 reached end of life on 14&nbsp;October 2025.',
    'Joomla 5 moves to security-only fixes on 13&nbsp;October 2026 and reaches its own end of life on 12&nbsp;October 2027.',
    "mySites.guru's own monitoring of the live Joomla sites it tracks found Joomla 3 installs showing signs of compromise roughly five times as often as Joomla 6 installs, and unpatched core files on a large share of the Joomla 3 sites it could check.",
]
body1 = '''<h2 id="what-eol-means">What "end of life" actually means for a Joomla release</h2>
<p>Every Joomla major version goes through the same lifecycle: active support (new features and bug fixes), then a security-only period, then end of life. Once a version is end of life, any vulnerability found in it from that point on stays unpatched, indefinitely, on every site still running it. There is no one left watching for new issues in that codebase and no patch coming, whatever the severity.</p>
<p>Joomla 3 crossed that line on 17&nbsp;August 2023. For a while, a paid Extended Long Term Support (eLTS) programme kept a narrower set of critical fixes flowing to Joomla 3 sites willing to pay for it, but that programme itself closed on 17&nbsp;February 2025. From that date, Joomla 3 has had no official patch path of any kind, free or paid. Joomla 4 followed it into end of life on 14&nbsp;October 2025.</p>

<h2 id="where-you-stand">Where your Joomla site probably stands</h2>
<p>Joomla sites tend to get set up once and left alone for years, so there is a real chance yours is further behind than you expect. Here is where each currently supported and recently retired version stands:</p>
<ul class="check">
<li><strong>Joomla 3</strong> &mdash; end of life since August 2023. No patches of any kind, free or paid, since February 2025.</li>
<li><strong>Joomla 4</strong> &mdash; end of life since October 2025. No further patches.</li>
<li><strong>Joomla 5</strong> &mdash; regular bug fixes end 13&nbsp;October 2026; security-only fixes continue until 12&nbsp;October 2027.</li>
<li><strong>Joomla 6</strong> &mdash; actively supported, with bug fixes until October 2028 and security fixes until October 2029. The current target for new work.</li>
</ul>
<p>You can see your installed version at a glance from the Joomla administrator login screen, or under <strong>System &gt; Information</strong> once logged in.</p>

<h2 id="bigger-risk">Why an old Joomla core is a bigger risk than it looks</h2>
<p>An end-of-life CMS core is not, by itself, an active attack. What it means is that your overall exposure only grows from here, with nothing closing the gap. mySites.guru, which monitors Joomla and WordPress sites for agencies, published its own numbers on this after Joomla 3's last day of eLTS support: Joomla 3 sites in its monitored base showed signs of compromise at roughly five times the rate of Joomla 6 sites (4.90% against 0.98%), and a large majority of the Joomla 3 sites it could inspect still had unpatched core files sitting on the server.</p>
<p>Joomla's own install base has also been shrinking for years, which cuts both ways: fewer sites means a smaller target in absolute terms, but it also means fewer eyes finding and reporting problems in extensions and templates that are themselves aging alongside the core.</p>

<h2 id="safe-upgrade">What a safe Joomla upgrade actually looks like</h2>
<p>The risk in any Joomla upgrade is rarely the Joomla core itself &mdash; it is a template or extension that was quietly relying on old behaviour, discovered only after the live site breaks. A safer order looks like this:</p>
<ol class="steps s4 journey"><li><div class="card"><h3>Back up first</h3><p>A full file and database backup before anything else, so there is always a way back to the current state.</p></div></li><li><div class="card"><h3>Audit extensions and template</h3><p>Every installed extension and the template checked against the target Joomla version before anything changes.</p></div></li><li><div class="card"><h3>Upgrade on staging</h3><p>Core, extensions and template updated on a private copy of the site, not the live one.</p></div></li><li><div class="card"><h3>Test, then go live</h3><p>Forms, menus, search and key pages tested on staging, then the change goes live once it is approved.</p></div></li></ol>
'''
faq1 = [
    ("Can I upgrade straight from Joomla 3 to Joomla 6, or do I have to go version by version?",
     "Joomla's own upgrade path expects you to move one major version at a time (3 to 4, 4 to 5, 5 to 6), because each step changes how extensions and templates are built. Skipping straight from 3 to 6 is not a supported path and is likely to break more than it fixes."),
    ("Will my template and extensions still work after an upgrade?",
     "Not automatically. Templates and extensions built for Joomla 3 generally need a rebuilt or updated version to run on Joomla 4 and later, since the underlying framework changed significantly. Checking compatibility before upgrading is what the audit step above is for."),
    ("What happens to my URLs and search rankings during an upgrade?",
     "A version upgrade, done carefully, does not need to change your URL structure, so your search rankings should not be affected. The risk to rankings comes from an unplanned migration to a different platform or URL scheme, not from upgrading within Joomla."),
    ("How long does a Joomla upgrade usually take?",
     "It depends almost entirely on how many extensions and how customised the template are, since those are what need checking and sometimes rebuilding. A simple site can move a version in a few days; a heavily customised one with many third-party extensions can take longer."),
]
cta_title1 = "Not sure which Joomla version your site is on?"
cta_body1 = "Send us your site and we will check your Joomla core, extensions and template, and tell you exactly what a safe upgrade involves. Free, no obligation."
toc1 = [("what-eol-means", 'What "end of life" means'), ("where-you-stand", "Where your site probably stands"), ("bigger-risk", "Why an old core is a bigger risk"), ("safe-upgrade", "What a safe upgrade looks like")]
rel1 = [
    ("joomla-migration-wordpress.html", "Joomla", "Joomla to WordPress migration: what moves cleanly, and what doesn&#39;t", "A practical breakdown of what migrates automatically from Joomla, and what has to be rebuilt by hand.", "arrow"),
    ("joomla-maintenance-checklist.html", "Joomla", "The Joomla maintenance checklist: what a well-maintained site needs every month", "The weekly, monthly and quarterly checks that keep a Joomla site off the list of compromised sites.", "check"),
    ("wordpress-php-end-of-life-2026.html", "WordPress", "PHP 8.1 is end of life. Here is what that means for your WordPress site", "The same end-of-life problem, on the other major open-source CMS &mdash; what an outdated PHP version actually exposes.", "clock"),
]

html1, t1, d1 = build_page(slug1, title1, desc1, h1_1, lead1, chips1, slug1, 71, kt1, body1, faq1, cta_title1, cta_body1, "joomla-upgrade.html#quote", "Our Joomla upgrade service", "joomla-upgrade.html", toc1, rel1)
open(os.path.join(BASE, slug1), "w", encoding="utf-8").write(html1)
PAGES.append({"slug": slug1, "headline": h1_1, "desc": desc1, "cat": "Joomla", "icon": "clock"})
print("wrote", slug1, len(html1), "bytes")

# ---------------------------------------------------------------- POST 2 ---
slug2 = "joomla-migration-wordpress.html"
title2 = "Joomla to WordPress Migration: What Moves and What Doesn't | TessaForce"
desc2 = "A practical breakdown of what migrates cleanly when you move a site from Joomla to WordPress, what has to be rebuilt by hand, and how to protect your search rankings on the way."
h1_2 = "Joomla to WordPress migration: what moves cleanly, and what doesn't"
lead2 = "Joomla now accounts for a small and shrinking share of live websites, and more of its remaining sites are ending up on WordPress every year. Here is what actually carries across in that move, what has to be rebuilt, and how to avoid losing search rankings along the way."
chips2 = ["Joomla", "WordPress", "Migration"]
kt2 = [
    "Joomla's share of websites with a known CMS stood at around 1.6% in November 2026, down from roughly double that a few years earlier (Search Engine Journal, <cite>CMS Market Share Trends</cite>, citing W3Techs).",
    "Core content &mdash; articles, categories and the media library &mdash; usually migrates cleanly with the right import tool; custom components and page-builder layouts generally do not.",
    "URLs almost always change in a Joomla-to-WordPress move, so a redirect map is a required step, not an optional one, if search rankings matter to you.",
    "User accounts and passwords do not carry over in a form WordPress can use directly; plan on new accounts and a password reset for anyone who logs in to manage the site.",
]
body2 = '''<h2 id="why-leave">Why clients ask about leaving Joomla for WordPress</h2>
<p>Three things tend to come together. First, Joomla's own install base has been shrinking for years: Search Engine Journal's November 2026 report on CMS market share, drawing on W3Techs data, put Joomla at about 1.6% of websites with a known CMS, continuing a long decline. Second, a Joomla 3 or Joomla 4 site that has reached end of life (see our <a href="joomla-end-of-life-2026.html">Joomla end-of-life guide</a>) faces the same choice either way &mdash; upgrade within Joomla or move &mdash; and a shrinking ecosystem of templates, extensions and developers makes staying feel riskier over time. Third, WordPress's own plugin and theme marketplace, and the pool of people who can maintain it, is simply much larger, which matters for long-term running costs.</p>
<p>None of that makes migrating automatically the right call for every Joomla site &mdash; see the FAQ below on when upgrading in place still makes more sense &mdash; but it is why the question comes up often enough to be worth a clear answer.</p>

<h2 id="moves-cleanly">What usually migrates cleanly</h2>
<p>With the right import tooling, most of the following transfers with only light cleanup:</p>
<ul class="check">
<li><strong>Articles and their text content</strong> &mdash; Joomla Articles map reasonably well onto WordPress Posts or Pages, depending on how the site is structured.</li>
<li><strong>Categories</strong> &mdash; Joomla Categories map onto WordPress Categories, usually keeping the same hierarchy.</li>
<li><strong>Images and other media</strong> &mdash; the media library itself generally imports without much loss, though file organisation often needs tidying afterward.</li>
<li><strong>Basic metadata</strong> &mdash; page titles and meta descriptions, where they were set, usually carry across.</li>
</ul>

<h2 id="doesnt-move">What doesn't migrate automatically</h2>
<p>This is where most of the real migration work actually happens:</p>
<ul class="check">
<li><strong>Custom content-type components</strong> &mdash; extensions like K2 or VirtueMart store content in their own database structure, outside Joomla's standard Articles, and need a dedicated mapping or a manual rebuild in WordPress's equivalent (custom post types, WooCommerce, and so on).</li>
<li><strong>Page-builder layouts</strong> &mdash; a page built visually in a Joomla page-builder extension does not translate into WordPress's block editor or a WordPress page builder; the layout itself has to be rebuilt.</li>
<li><strong>Custom modules and plugins</strong> &mdash; anything bespoke that was written for Joomla's extension framework has no direct WordPress equivalent and needs new code.</li>
<li><strong>User accounts</strong> &mdash; Joomla and WordPress hash passwords differently, so accounts typically need to be recreated, with a password reset, rather than imported as-is.</li>
<li><strong>SEF URL structure</strong> &mdash; Joomla's URL rewriting rarely matches WordPress's permalink structure exactly, so most URLs change even when the content itself does not.</li>
</ul>

<h2 id="protect-seo">Protecting your search rankings during the move</h2>
<p>Because URLs almost always change, a 301 redirect map from every old Joomla URL to its new WordPress equivalent is the single most important step for keeping search rankings intact. Treating this as optional, or relying on a generic "redirect everything to the homepage" rule, is the most common way a migration quietly costs a site its rankings. After launch, resubmitting an updated sitemap and watching Search Console for crawl errors over the following weeks catches anything the redirect map missed.</p>

<h2 id="what-it-looks-like">What a careful Joomla to WordPress migration looks like</h2>
<ol class="steps s4 journey"><li><div class="card"><h3>Audit the Joomla site</h3><p>Every article, category, custom component and extension catalogued before anything moves.</p></div></li><li><div class="card"><h3>Plan the WordPress structure</h3><p>Target content types, categories and a full old-URL-to-new-URL redirect map, agreed before migration starts.</p></div></li><li><div class="card"><h3>Migrate content on staging</h3><p>Articles, categories and media moved to a private WordPress copy, then checked against the original.</p></div></li><li><div class="card"><h3>Rebuild, test, launch</h3><p>Custom layouts and components rebuilt, redirects verified one by one, then the new site goes live with monitoring.</p></div></li></ol>
'''
faq2 = [
    ("Do I have to migrate to WordPress, or can I just upgrade Joomla instead?",
     "Migrating is not the only option. If your main concern is an end-of-life Joomla version, upgrading within Joomla (see our Joomla end-of-life guide) is usually the faster, lower-risk path, and keeps your URLs unchanged. Migration makes more sense when you specifically want WordPress's larger plugin ecosystem or a different editing experience, not purely to fix an outdated version."),
    ("Will I lose my Google rankings when I migrate?",
     "Not if the migration is planned properly. The main risk to rankings is changed URLs without matching redirects; a complete 301 redirect map from every old URL to its new one is what protects the rankings you already have."),
    ("What happens to my existing Joomla extensions?",
     "Joomla extensions have no direct WordPress equivalent, since the two platforms use different extension frameworks entirely. Anything a given extension did &mdash; a contact form, a product catalogue, a custom listing &mdash; needs to be rebuilt using a WordPress plugin or custom development that does the same job."),
    ("How long does a Joomla-to-WordPress migration usually take?",
     "It depends on how much of the site is standard content versus custom components and page-builder layouts, since the latter has to be rebuilt rather than migrated. A content-only site can move in a couple of weeks; a site with several custom components or an online store takes longer."),
]
cta_title2 = "Considering a move from Joomla to WordPress?"
cta_body2 = "Send us your site and we will tell you plainly what migrates cleanly, what needs rebuilding, and a realistic estimate before you commit to anything."
toc2 = [("why-leave", "Why clients consider leaving Joomla"), ("moves-cleanly", "What usually migrates cleanly"), ("doesnt-move", "What doesn't migrate automatically"), ("protect-seo", "Protecting your search rankings"), ("what-it-looks-like", "What a careful migration looks like")]
rel2 = [
    ("joomla-end-of-life-2026.html", "Joomla", "Joomla 3 and Joomla 4 are both end of life. Here is what that means for your site", "Where each Joomla version currently stands, and what a safe in-place upgrade looks like as an alternative to migrating.", "clock"),
    ("joomla-maintenance-checklist.html", "Joomla", "The Joomla maintenance checklist: what a well-maintained site needs every month", "The weekly, monthly and quarterly checks that keep a Joomla site off the list of compromised sites.", "check"),
    ("gutenberg-vs-page-builders.html", "WordPress", "Gutenberg vs. shortcodes vs. page builders: what's actually native in 2026", "What the WordPress block editor now does on its own, useful context once your content lands on WordPress.", "arrow"),
]

html2, t2, d2 = build_page(slug2, title2, desc2, h1_2, lead2, chips2, slug2, 83, kt2, body2, faq2, cta_title2, cta_body2, "joomla-migration.html#quote", "Our Joomla migration service", "joomla-migration.html", toc2, rel2)
open(os.path.join(BASE, slug2), "w", encoding="utf-8").write(html2)
PAGES.append({"slug": slug2, "headline": h1_2, "desc": desc2, "cat": "Joomla", "icon": "arrow"})
print("wrote", slug2, len(html2), "bytes")

# ---------------------------------------------------------------- POST 3 ---
slug3 = "joomla-maintenance-checklist.html"
title3 = "The Joomla Maintenance Checklist | TessaForce"
desc3 = "The weekly, monthly and quarterly checks that keep a Joomla site patched, backed up and off the list of compromised sites, based on Joomla's own security guidance."
h1_3 = "The Joomla maintenance checklist: what a well-maintained site needs every month"
lead3 = "Most hacked Joomla sites share the same few causes: an unpatched core or extension, a weak admin password, and no backup that was ever actually tested. Here is the maintenance rhythm that closes those gaps, week by week."
chips3 = ["Joomla", "Backups", "Security"]
kt3 = [
    "Joomla's own official security checklist names strong, unique passwords and a maintained backup process as the two most important things a site owner can do.",
    "A backup kept only on the same server as the site does not protect you if that server has a problem &mdash; at least one copy needs to live somewhere else entirely.",
    "Removing unused extensions and templates shrinks your attack surface even when the one you remove was never the one that would have been exploited.",
    "A backup that has never been restored is not a backup you can rely on; testing a restore occasionally is what actually proves it works.",
]
body3 = '''<h2 id="why-skipped">Why Joomla maintenance keeps getting skipped</h2>
<p>Joomla, like any content management system, is usually budgeted for once: design, build, launch, done. The ongoing work &mdash; applying updates, checking backups, reviewing who still has admin access &mdash; rarely gets the same attention, because nothing visibly breaks until the day something does. By then the choices are worse and more expensive than a routine check would have been.</p>

<h2 id="weekly">What to check every week</h2>
<ul class="check">
<li><strong>Available updates</strong> &mdash; Joomla's dashboard flags core and extension updates under the Maintenance section; a quick look catches anything that needs attention before it sits for weeks.</li>
<li><strong>Uptime and basic scan results</strong> &mdash; if you run any uptime or malware-scanning service, a weekly glance is enough to catch an issue early.</li>
</ul>

<h2 id="monthly">What to check every month</h2>
<ul class="check">
<li><strong>A verified, restorable backup</strong> &mdash; not just a backup that ran, but one you have confirmed can actually be restored, with at least one copy stored off the site's own server.</li>
<li><strong>Admin user accounts</strong> &mdash; remove anyone who no longer needs access, and confirm every remaining admin account uses a strong, unique password.</li>
<li><strong>Unused extensions and templates</strong> &mdash; anything installed but not active is still a potential entry point; removing it (not just disabling it) closes that door.</li>
<li><strong>SSL certificate status</strong> &mdash; most hosts auto-renew, but it is worth a glance so an expired certificate is never the first thing a visitor notices.</li>
</ul>

<h2 id="quarterly">What to check every quarter</h2>
<ul class="check">
<li><strong>Core and extension versions against the Joomla support schedule</strong> &mdash; confirming you are still on a supported Joomla series, not drifting toward end of life unnoticed (see our <a href="joomla-end-of-life-2026.html">Joomla end-of-life guide</a> for current dates).</li>
<li><strong>Password rotation and two-factor authentication</strong> &mdash; a quarterly review of who has access and whether 2FA is actually turned on for every admin account.</li>
<li><strong>Hosting PHP version</strong> &mdash; Joomla's own compatibility with newer PHP versions changes with each release, so this is worth checking alongside the Joomla version itself.</li>
</ul>

<h2 id="signs-hacked">Signs your Joomla site may already be compromised</h2>
<p>A handful of symptoms show up repeatedly in compromised Joomla sites, drawn from the patterns security firms like Sucuri and Astra describe in their Joomla cleanup guides:</p>
<ul class="check">
<li>A Google search result or browser warning flagging the site as potentially harmful.</li>
<li>Unexpected redirects to spam, ads or an unrelated site.</li>
<li>Admin users in the User Manager that nobody on your team created.</li>
<li>Unfamiliar files appearing in the Joomla installation that were not part of the original build.</li>
<li>A sudden, unexplained spike in traffic that does not match any marketing activity.</li>
</ul>
<p>If any of these look familiar, the priority is confirming it before doing anything else, since cleanup and prevention are different jobs done in a different order.</p>

<h2 id="managed-plan">What a managed Joomla maintenance plan covers</h2>
<p>The checks above are the ones worth doing regardless of who does them. A managed plan mainly changes who is responsible for doing them on schedule &mdash; see our <a href="joomla-maintenance.html">Joomla maintenance and support</a> page for exactly what is included.</p>
'''
faq3 = [
    ("How often should I really be backing up a Joomla site?",
     "Daily is the safer default for an actively updated site, since that limits how much you could lose to a single day's changes. A site that rarely changes can reasonably stretch to weekly, as long as backups are still checked and, occasionally, test-restored."),
    ("Is it safe to turn on automatic updates for Joomla?",
     "For security-only patches, generally yes, since the risk of an unpatched known vulnerability is usually higher than the risk of a small update causing a problem. For major version updates, a manual, staged process (see our Joomla end-of-life guide) is still the safer route, because those carry a higher chance of breaking a template or extension."),
    ("What's the single highest-impact thing I can do today?",
     "Confirm you have a backup that you have actually tested restoring, somewhere other than the site's own server. It is the one check that limits the damage from almost every other failure, security-related or not."),
    ("How do I know if my Joomla site has already been hacked?",
     "Watch for the signs listed above: browser or search warnings, unexpected redirects, admin accounts you did not create, or unfamiliar files. If you see any of them, the next step is confirming the scope of the problem before attempting a cleanup, since cleaning up in the wrong order can make recovery harder."),
]
cta_title3 = "Want someone else keeping this on schedule?"
cta_body3 = "Tell us about your Joomla site and we will set out exactly what a maintenance plan would cover and cost for it. Free, no obligation."
toc3 = [("why-skipped", "Why maintenance keeps getting skipped"), ("weekly", "What to check every week"), ("monthly", "What to check every month"), ("quarterly", "What to check every quarter"), ("signs-hacked", "Signs your site may be compromised"), ("managed-plan", "What a managed plan covers")]
rel3 = [
    ("joomla-end-of-life-2026.html", "Joomla", "Joomla 3 and Joomla 4 are both end of life. Here is what that means for your site", "Where each Joomla version currently stands, and what a safe upgrade looks like if yours has fallen behind.", "clock"),
    ("joomla-migration-wordpress.html", "Joomla", "Joomla to WordPress migration: what moves cleanly, and what doesn't", "A practical breakdown of what migrates automatically from Joomla, and what has to be rebuilt by hand.", "arrow"),
    ("wordpress-php-end-of-life-2026.html", "WordPress", "PHP 8.1 is end of life. Here is what that means for your WordPress site", "The same maintenance discipline matters just as much on WordPress &mdash; what an outdated PHP version exposes.", "clock"),
]

html3, t3, d3 = build_page(slug3, title3, desc3, h1_3, lead3, chips3, slug3, 94, kt3, body3, faq3, cta_title3, cta_body3, "joomla-maintenance.html#quote", "Our Joomla maintenance service", "joomla-maintenance.html", toc3, rel3)
open(os.path.join(BASE, slug3), "w", encoding="utf-8").write(html3)
PAGES.append({"slug": slug3, "headline": h1_3, "desc": desc3, "cat": "Joomla", "icon": "check"})
print("wrote", slug3, len(html3), "bytes")

import json
print("PAGES_JSON_START")
print(json.dumps(PAGES))
print("PAGES_JSON_END")
