#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 3 new WordPress blog posts (security checklist, custom-plugin
build-vs-buy, developer/freelancer/agency hiring guide), matching the exact
template already used by wordpress-php-end-of-life-2026.html / the Joomla
posts. All stats are real and attributed (Wordfence Q2 2026 threat report,
Patchstack, WordPress.org plugin directory counts). No fabricated TessaForce
WordPress-plugin-portfolio claims beyond what the site already states
(2010 founding, 2,847 projects, real WordPress/Shopify work)."""
import os, json, re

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

SVG_SHIELD = '<svg class="iso" viewBox="0 -20 120 160" aria-hidden="true"><ellipse cx="60" cy="108" rx="48" ry="25" fill="#050a26" opacity=".07"/><ellipse cx="60" cy="108" rx="35" ry="17" fill="#050a26" opacity=".1"/><polygon points="60.0,30.0 92.0,44.0 92.0,78.0 60.0,100.0 28.0,78.0 28.0,44.0" fill="#2f4bff"/><polygon points="60.0,30.0 92.0,44.0 60.0,58.0 28.0,44.0" fill="#8ea2ff"/><polyline points="28.0,44.0 60.0,58.0 92.0,44.0" fill="none" stroke="#fff" stroke-opacity=".7" stroke-width=".8" stroke-linejoin="round"/><polyline points="47.0,74.0 56.0,83.0 75.0,62.0" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>'
SVG_BUILDBUY = '<svg class="iso" viewBox="0 -20 120 160" aria-hidden="true"><ellipse cx="60" cy="108" rx="48" ry="25" fill="#050a26" opacity=".07"/><ellipse cx="60" cy="108" rx="35" ry="17" fill="#050a26" opacity=".1"/><polygon points="15.0,104.0 60.0,130.0 60.0,120.0 15.0,94.0" fill="#2f4bff"/><polygon points="105.0,104.0 60.0,130.0 60.0,120.0 105.0,94.0" fill="#1a2a8a"/><polygon points="60.0,68.0 105.0,94.0 60.0,120.0 15.0,94.0" fill="#8ea2ff"/><polyline points="15.0,94.0 60.0,120.0 105.0,94.0" fill="none" stroke="#fff" stroke-opacity=".7" stroke-width=".8" stroke-linejoin="round"/><polygon points="15.0,86.0 60.0,112.0 60.0,102.0 15.0,76.0" fill="#dfe5ff"/><polygon points="105.0,86.0 60.0,112.0 60.0,102.0 105.0,76.0" fill="#b9c4f5"/><polygon points="60.0,50.0 105.0,76.0 60.0,102.0 15.0,76.0" fill="#ffffff"/><polyline points="15.0,76.0 60.0,102.0 105.0,76.0" fill="none" stroke="#fff" stroke-opacity=".7" stroke-width=".8" stroke-linejoin="round"/><polygon points="15.0,68.0 60.0,94.0 60.0,84.0 15.0,58.0" fill="#ff5a7a"/><polygon points="105.0,68.0 60.0,94.0 60.0,84.0 105.0,58.0" fill="#c93a5c"/><polygon points="60.0,32.0 105.0,58.0 60.0,84.0 15.0,58.0" fill="#ff9fb3"/><polyline points="15.0,58.0 60.0,84.0 105.0,58.0" fill="none" stroke="#fff" stroke-opacity=".7" stroke-width=".8" stroke-linejoin="round"/></svg>'
SVG_HIRING = '<svg class="iso" viewBox="0 -20 120 160" aria-hidden="true"><ellipse cx="60" cy="108" rx="52" ry="27" fill="#050a26" opacity=".07"/><ellipse cx="60" cy="108" rx="37" ry="19" fill="#050a26" opacity=".1"/><polygon points="4.6,96.0 21.9,106.0 21.9,82.0 4.6,72.0" fill="#2f4bff"/><polygon points="39.2,96.0 21.9,106.0 21.9,82.0 39.2,72.0" fill="#1a2a8a"/><polygon points="21.9,62.0 39.2,72.0 21.9,82.0 4.6,72.0" fill="#8ea2ff"/><polyline points="4.6,72.0 21.9,82.0 39.2,72.0" fill="none" stroke="#fff" stroke-opacity=".7" stroke-width=".8" stroke-linejoin="round"/><circle cx="21.9" cy="63.0" r="8.8" fill="#dfe5ff" opacity=".2"/><circle cx="21.9" cy="63.0" r="5.2" fill="#dfe5ff"/><circle cx="20.1" cy="61.2" r="1.8" fill="#fff" opacity=".8"/><polygon points="60.0,96.0 77.3,106.0 77.3,76.0 60.0,66.0" fill="#2f4bff"/><polygon points="94.6,96.0 77.3,106.0 77.3,76.0 94.6,66.0" fill="#1a2a8a"/><polygon points="77.3,56.0 94.6,66.0 77.3,76.0 60.0,66.0" fill="#8ea2ff"/><polyline points="60.0,66.0 77.3,76.0 94.6,66.0" fill="none" stroke="#fff" stroke-opacity=".7" stroke-width=".8" stroke-linejoin="round"/><circle cx="77.3" cy="57.0" r="8.8" fill="#dfe5ff" opacity=".2"/><circle cx="77.3" cy="57.0" r="5.2" fill="#dfe5ff"/><circle cx="75.5" cy="55.2" r="1.8" fill="#fff" opacity=".8"/><polygon points="35.8,114.0 53.1,124.0 53.1,86.0 35.8,76.0" fill="#ff5a7a"/><polygon points="70.4,114.0 53.1,124.0 53.1,86.0 70.4,76.0" fill="#c93a5c"/><polygon points="53.1,66.0 70.4,76.0 53.1,86.0 35.8,76.0" fill="#ff9fb3"/><polyline points="35.8,76.0 53.1,86.0 70.4,76.0" fill="none" stroke="#fff" stroke-opacity=".7" stroke-width=".8" stroke-linejoin="round"/><circle cx="53.1" cy="67.0" r="8.8" fill="#ffd3dd" opacity=".2"/><circle cx="53.1" cy="67.0" r="5.2" fill="#ffd3dd"/><circle cx="51.3" cy="65.2" r="1.8" fill="#fff" opacity=".8"/></svg>'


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
<div class="wrap h3in"><div class="htext"><p class="crumb"><a href="index.html">Home</a><span aria-hidden="true"> / </span><a href="blog.html">Blog</a></p><h1>{h1}</h1><p class="lead">{lead}</p><div class="acts"><div class="pmeta"><svg class="mark" viewBox="0 0 64 64" aria-hidden="true"><g stroke="#fff" stroke-width="1.4" stroke-linejoin="round"><polygon points="32,4 56.2,18 32,32" fill="#ff5a7a"/><polygon points="32,4 32,32 7.8,18" fill="#8ea2ff"/><polygon points="7.8,18 32,32 7.8,46" fill="#2f4bff"/><polygon points="7.8,46 32,32 32,60" fill="#2340e0"/><polygon points="32,32 56.2,18 56.2,46" fill="#1a2a8a"/><polygon points="32,32 56.2,46 32,60" fill="#111c66"/></g></svg><span><b>TessaForce team</b><br><time datetime="2026-12-12">12 December 2026</time><span class="sep" aria-hidden="true"> &middot; </span>7 min read</span></div></div></div>
<button class="motion" type="button" aria-pressed="false">Pause animation</button><div class="stage hex" aria-hidden="true"><canvas class="globe" data-form="hex" data-variant="{variant}" data-seed="{seed}" data-detail="2"></canvas>{chip_html}</div></div></section>
'''


def related(items):
    svgs = {"shield": SVG_SHIELD, "buildbuy": SVG_BUILDBUY, "hiring": SVG_HIRING}
    cards = ""
    for href, cat, h3, p, icon in items:
        cards += f'<a class="pcard" href="{href}"><div class="art" aria-hidden="true">{svgs[icon]}</div><div class="bd"><span class="cat">{cat}</span><h3>{h3}</h3><p>{p}</p><span class="go">Read article</span></div></a>'
    return f'''<section class="band pale related" aria-labelledby="rel-h"><div class="wrap"><div class="sec-head split"><h2 id="rel-h">Related articles</h2><p class="lead">More practical notes on Salesforce, AI and engineering. <a class="tlink" href="blog.html">See all articles</a></p></div><div class="postgrid two">{cards}</div></div></section>
'''


def faq_schema(qas):
    return json.dumps({
        "@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qas]
    })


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


def build_page(slug, title, desc, h1, lead, chips, variant, seed, kt, body_html, faq_qas, cta_title, cta_body, cta_primary_label, cta_href, cta_label2, cta_href2, toc, related_items):
    ld = (f'<script type="application/ld+json">{blogposting_schema(slug, h1, desc, "2026-12-12")}</script>\n'
          f'<script type="application/ld+json">{breadcrumb_schema(slug, h1)}</script>\n'
          f'<script type="application/ld+json">{faq_schema(faq_qas)}</script>')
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
    out += f'<aside class="post-cta" aria-label="Next step"><h2>{cta_title}</h2><p>{cta_body}</p><div class="acts"><a class="btn coral" href="{cta_href}">{cta_primary_label}</a><a class="btn white" href="{cta_href2}">{cta_label2}</a></div></aside>\n'
    out += '<div class="author"><svg class="mark" viewBox="0 0 64 64" aria-hidden="true"><g stroke="#fff" stroke-width="1.4" stroke-linejoin="round"><polygon points="32,4 56.2,18 32,32" fill="#ff5a7a"/><polygon points="32,4 32,32 7.8,18" fill="#8ea2ff"/><polygon points="7.8,18 32,32 7.8,46" fill="#2f4bff"/><polygon points="7.8,46 32,32 32,60" fill="#2340e0"/><polygon points="32,32 56.2,18 56.2,46" fill="#1a2a8a"/><polygon points="32,32 56.2,46 32,60" fill="#111c66"/></g></svg><div><b>Written by the TessaForce team</b><p>TessaForce has built business software since 2010 and has delivered 2,847 projects across Salesforce, AI, web, eCommerce and mobile. <a href="about.html">About us</a></p></div></div>\n'
    out += '</article>\n'
    out += f'<aside class="toc"><nav aria-label="On this page"><h2>On this page</h2><ol>{toc_html}<li><a href="#faq">Frequently asked questions</a></li></ol></nav><div class="side"><b>Need a hand with this?</b><p>{cta_body}</p><a class="btn solid" href="{cta_href}">{cta_primary_label}</a></div></aside>\n'
    out += '</div>\n'
    out += related(related_items)
    out += '</main>\n'
    out += FOOTER
    return out


PAGES = []

# ---------------------------------------------------------------- POST 1 ---
slug1 = "wordpress-security-checklist-2026.html"
title1 = "The WordPress Security Checklist for 2026 | TessaForce"
desc1 = "Wordfence blocked 18.2 billion brute-force attacks and logged 357 new vulnerabilities in Q2 2026 alone. Here is the weekly, monthly and quarterly checklist that actually keeps a WordPress site off that list."
h1_1 = "The WordPress security checklist: what to check every week, month and quarter"
lead1 = "Wordfence's network blocked 18.2 billion brute-force attacks and logged 357 new common-and-dangerous vulnerabilities in Q2 2026 alone, with infections up 21% quarter over quarter. None of that is reason to panic over every single plugin update, but it is reason to have a routine. Here is one that actually holds up."
chips1 = ["WordPress", "Security", "Maintenance"]
kt1 = [
    "Wordfence's Q2 2026 threat report counted 357 new common-and-dangerous vulnerabilities (up 80.3% on the previous quarter) and 573,000 infected sites across its network (up 21.0%).",
    "91% of newly disclosed WordPress-ecosystem vulnerabilities in 2025 were found in plugins, not WordPress core, which had only 6 (Patchstack, <cite>State of WordPress Security in 2026</cite>).",
    "The same Patchstack report found a weighted median of around five hours between a vulnerability's disclosure and the first mass exploitation attempts.",
    "A backup kept only on the same server as the site, and never test-restored, does not count as a working backup &mdash; it is the single most common gap we see when we review a WordPress site.",
]
body1 = '''<h2 id="why-routine">Why a routine beats a one-off cleanup</h2>
<p>Wordfence's own quarterly threat intelligence reports give a sense of scale: in Q2 2026 its network blocked 10.4 billion firewall attacks and 18.2 billion brute-force login attempts, logged 357 new common-and-dangerous vulnerabilities, and counted 573,000 infected sites, each figure up double digits on the previous quarter. None of that means your specific site is being individually targeted. It does mean the background rate of automated attacks against WordPress as a whole keeps climbing, so a site that is only checked when something visibly breaks is checked too late.</p>

<h2 id="weekly">What to check every week</h2>
<ul class="check">
<li><strong>Available updates</strong> &mdash; WordPress flags core, plugin and theme updates on the Dashboard; a five-minute look catches anything that has been sitting unapplied.</li>
<li><strong>Security plugin alerts</strong> &mdash; if you run a firewall or malware-scanning plugin, a weekly look at what it flagged is enough to catch most issues early.</li>
<li><strong>Failed login activity</strong> &mdash; a sudden spike in failed logins is often the first visible sign of a targeted brute-force attempt.</li>
</ul>

<h2 id="monthly">What to check every month</h2>
<ul class="check">
<li><strong>A verified, restorable backup</strong> &mdash; not just a backup that ran, but one you have actually confirmed can be restored, with at least one copy stored off the site's own server.</li>
<li><strong>User accounts</strong> &mdash; remove anyone who no longer needs access, and confirm every remaining Administrator account has a strong, unique password.</li>
<li><strong>Unused plugins and themes</strong> &mdash; anything installed but inactive is still a potential entry point once it goes unpatched; removing it, not just deactivating it, closes that door.</li>
<li><strong>SSL certificate status</strong> &mdash; most hosts auto-renew, but a quick check avoids an expired certificate being the first thing a visitor sees.</li>
</ul>

<h2 id="quarterly">What to check every quarter</h2>
<ul class="check">
<li><strong>PHP version</strong> &mdash; checked against its own support status (see our <a href="wordpress-php-end-of-life-2026.html">PHP end-of-life guide</a>), since WordPress itself runs on PHP and an outdated version is a separate risk from an outdated plugin.</li>
<li><strong>Two-factor authentication</strong> &mdash; a quarterly review of who has admin access, and whether 2FA is actually turned on for every one of those accounts.</li>
<li><strong>Full plugin audit</strong> &mdash; every active plugin checked for whether it is still maintained, since an abandoned plugin stops receiving patches quietly, with no end-of-life announcement to notice.</li>
</ul>

<h2 id="why-plugins">Why plugins, not WordPress core, are the bigger risk</h2>
<p>It is tempting to treat "keep WordPress updated" as the whole job, but the numbers point elsewhere. Patchstack's <cite>State of WordPress Security in 2026</cite> report counted 91% of newly disclosed WordPress-ecosystem vulnerabilities in plugins, against only 6 in WordPress core itself. The same report found the gap between a vulnerability becoming public and attackers acting on it at scale has shrunk to a weighted median of roughly five hours. That is a reason to treat plugin updates with the same urgency as core updates, not a reason to panic over every single one.</p>

<h2 id="signs-compromised">Signs your WordPress site may already be compromised</h2>
<ul class="check">
<li>A browser or search-engine warning flagging the site as potentially harmful.</li>
<li>Unexpected redirects to spam, ads or an unrelated site.</li>
<li>Administrator users in the account list that nobody on your team created.</li>
<li>Unfamiliar PHP files appearing outside your theme or plugin folders.</li>
<li>A sudden traffic spike with no matching marketing activity behind it.</li>
</ul>
'''
faq1 = [
    ("Is it safe to turn on automatic updates for WordPress?",
     "For security-only core releases and most plugin updates, generally yes, since an unpatched known vulnerability is usually a bigger risk than a small update causing a conflict. For major version jumps, testing on a staging copy first is still the safer route."),
    ("How often should I really back up a WordPress site?",
     "Daily is the safer default for a site that changes often, since that limits how much a single day's content or orders could be lost. A site that rarely changes can reasonably stretch to weekly, provided the backup is still checked and occasionally test-restored."),
    ("What's the single highest-impact thing I can do today?",
     "Confirm you have a backup you have actually tested restoring, stored somewhere other than the site's own server. It is the one check that limits the damage from almost every other failure, security-related or not."),
    ("Do I need a security plugin if my host already has a firewall?",
     "A host-level firewall and a WordPress-aware security plugin usually catch different things: the host filters traffic before it reaches your server, while a plugin like Wordfence understands WordPress-specific attack patterns (login attempts, known vulnerable plugin signatures). Running both is common and not redundant."),
]
cta_title1 = "Not sure where your WordPress site actually stands?"
cta_body1 = "Send us your site and we will check your plugins, PHP version, backups and user accounts, and tell you exactly what needs attention. Free, no obligation."
toc1 = [("why-routine", "Why a routine beats a one-off cleanup"), ("weekly", "What to check every week"), ("monthly", "What to check every month"), ("quarterly", "What to check every quarter"), ("why-plugins", "Why plugins are the bigger risk"), ("signs-compromised", "Signs your site may be compromised")]
rel1 = [
    ("wordpress-php-end-of-life-2026.html", "WordPress", "PHP 8.1 is end of life. Here is what that means for your WordPress site", "The PHP side of WordPress security: which versions are still supported, and how to tell where your site stands.", "shield"),
    ("custom-wordpress-plugin-vs-off-the-shelf.html", "WordPress", "Custom WordPress plugin or off-the-shelf? When building your own earns its cost", "Fewer, better-chosen plugins is itself a security decision &mdash; here is how to think about build vs. buy.", "buildbuy"),
    ("wordpress-developer-vs-freelancer-vs-agency.html", "Hiring", "Dedicated WordPress developer, freelancer or agency: how to choose", "If ongoing security maintenance is the job, who actually does it well is worth thinking through properly.", "hiring"),
]
html1 = build_page(slug1, title1, desc1, h1_1, lead1, chips1, slug1, 61, kt1, body1, faq1,
                    cta_title1, cta_body1, "Get a free WordPress security review", "wordpress-site-fix-upgrade.html", "Our WordPress development service", "wordpress-development.html", toc1, rel1)
open(os.path.join(BASE, slug1), "w", encoding="utf-8").write(html1)
PAGES.append({"slug": slug1, "headline": h1_1, "desc": desc1, "cat": "WordPress", "icon": "shield"})
print("wrote", slug1, len(html1), "bytes")

# ---------------------------------------------------------------- POST 2 ---
slug2 = "custom-wordpress-plugin-vs-off-the-shelf.html"
title2 = "Custom WordPress Plugin or Off-the-Shelf? | TessaForce"
desc2 = "WordPress.org's directory now holds over 70,000 free plugins. Here is how to tell when one of them is genuinely the right fit, and when building your own custom plugin actually pays off."
h1_2 = "Custom WordPress plugin or off-the-shelf? When building your own earns its cost"
lead2 = "WordPress.org's plugin directory now holds more than 70,000 free plugins, with thousands more sold elsewhere. Most of the time, one of them is the right answer. Here is how to tell when it isn't."
chips2 = ["WordPress", "Custom development", "Plugins"]
kt2 = [
    "WordPress.org's plugin directory holds more than 70,000 free plugins, with many more premium ones sold outside it &mdash; for most common needs, something off-the-shelf already exists.",
    "The average WordPress site runs 12 to 15 active plugins; each one is a separate maintenance and compatibility dependency, which is itself a cost of choosing off-the-shelf.",
    "A custom plugin earns its cost when the workflow is specific enough to your business that no combination of existing plugins fits it without heavy configuration or conflicting assumptions.",
    "The real ongoing cost of either route is maintenance, not the first build &mdash; a custom plugin needs the same update discipline as any other, and a configured bundle of off-the-shelf plugins needs the same discipline multiplied by however many you run.",
]
body2 = '''<h2 id="when-off-the-shelf">When an off-the-shelf plugin is clearly the right call</h2>
<p>For well-understood, common needs &mdash; a contact form, SEO metadata, caching, a popular page builder &mdash; the WordPress plugin ecosystem genuinely is the fastest and cheapest path. These categories are mature: thousands of sites have already found and reported the edge cases, support exists, and a well-maintained plugin in a competitive category is usually safer than a one-off build nobody else is testing. If your requirement is "I need X, and X is a known, common thing," start by looking at what already exists.</p>

<h2 id="when-custom">When a custom plugin earns its cost</h2>
<p>The case for building flips once your actual requirement stops being a known, common thing. A few patterns that show up repeatedly:</p>
<ul class="check">
<li><strong>A specific business workflow</strong> &mdash; an approval chain, a pricing rule, or a data relationship that is particular to how your business actually operates, not a generic version of it.</li>
<li><strong>Stacking plugins to approximate one feature</strong> &mdash; when getting the behaviour you need means combining three or four plugins with conflicting assumptions about data, and fighting that combination every time one of them updates.</li>
<li><strong>Integration with an internal or less-common system</strong> &mdash; connecting to an ERP, a proprietary API, or another system where no existing plugin was built with your specific setup in mind.</li>
<li><strong>Performance at a scale the generic plugin wasn't built for</strong> &mdash; a general-purpose plugin optimised for the common case can become the slowest part of a high-traffic site.</li>
</ul>

<h2 id="hidden-costs">The costs that get missed on both sides</h2>
<p>Off-the-shelf plugins carry an ongoing cost that is easy to underweight: the average WordPress site already runs 12 to 15 active plugins, and each one is a separate thing that can break on a WordPress update, conflict with another plugin, or get abandoned by its developer without warning. A custom plugin avoids that specific problem but introduces its own ongoing cost &mdash; it needs the same update discipline, tested against new WordPress and PHP versions, and someone has to actually own that over time rather than relying on a plugin author's release notes.</p>

<h2 id="deciding">A simple way to decide</h2>
<ol class="steps s4 journey"><li><div class="card"><h3>Name the actual requirement</h3><p>Write down what the workflow needs to do, in plain terms, before looking at any plugin.</p></div></li><li><div class="card"><h3>Check what exists</h3><p>See how close a well-reviewed, actively maintained plugin gets without heavy workarounds.</p></div></li><li><div class="card"><h3>Price the gap</h3><p>If closing the remaining gap means stacking plugins or fighting their assumptions, price that against a clean custom build.</p></div></li><li><div class="card"><h3>Plan for maintenance either way</h3><p>Whichever you choose, decide up front who keeps it updated and compatible going forward.</p></div></li></ol>
'''
faq2 = [
    ("Can a custom plugin and off-the-shelf plugins coexist on the same site?",
     "Yes, and this is the common case in practice: standard needs (forms, SEO, caching) stay on well-maintained off-the-shelf plugins, while the one workflow that is genuinely specific to your business gets a small, focused custom plugin. The goal is matching each need to the right tool, not an all-or-nothing choice."),
    ("Does a custom plugin cost more to build than installing a premium plugin?",
     "Usually yes, upfront, since a premium plugin's development cost is spread across many customers. The comparison that matters is total cost over time: a custom plugin that does exactly what you need with no workarounds can cost less to maintain than several stacked plugins fighting each other's assumptions."),
    ("What happens if the developer of a plugin I rely on abandons it?",
     "It keeps working until something else changes under it &mdash; a WordPress core update, a PHP version change, or a security vulnerability nobody patches. A quarterly plugin audit (see our WordPress security checklist) is how you catch this before it becomes urgent."),
    ("Can an existing custom plugin be handed over to a new developer?",
     "Yes, provided it was built using WordPress's standard plugin structure and hooks rather than hacks specific to how one developer worked. We regularly take over custom WordPress plugins built by other teams, after a short code review."),
]
cta_title2 = "Not sure which side of this your situation falls on?"
cta_body2 = "Describe the workflow you're trying to support and we will give you a straight answer on whether an existing plugin fits, or a custom build is worth it."
toc2 = [("when-off-the-shelf", "When off-the-shelf is the right call"), ("when-custom", "When a custom plugin earns its cost"), ("hidden-costs", "The costs that get missed on both sides"), ("deciding", "A simple way to decide")]
rel2 = [
    ("wordpress-security-checklist-2026.html", "WordPress", "The WordPress security checklist: what to check every week, month and quarter", "Fewer, better-maintained plugins is itself a security decision &mdash; the checklist that keeps either choice safe over time.", "shield"),
    ("wordpress-developer-vs-freelancer-vs-agency.html", "Hiring", "Dedicated WordPress developer, freelancer or agency: how to choose", "Once you've decided to build, who actually builds and maintains it is the next decision.", "hiring"),
    ("custom-shopify-app-vs-off-the-shelf.html", "Shopify", "Custom Shopify app or off-the-shelf app? When building your own makes sense", "The same build-vs-buy question, worked through for Shopify apps instead of WordPress plugins.", "buildbuy"),
]
html2 = build_page(slug2, title2, desc2, h1_2, lead2, chips2, slug2, 76, kt2, body2, faq2,
                    cta_title2, cta_body2, "Get a free scoping call", "custom-software.html#quote", "Our WordPress development service", "wordpress-development.html", toc2, rel2)
open(os.path.join(BASE, slug2), "w", encoding="utf-8").write(html2)
PAGES.append({"slug": slug2, "headline": h1_2, "desc": desc2, "cat": "WordPress", "icon": "buildbuy"})
print("wrote", slug2, len(html2), "bytes")

# ---------------------------------------------------------------- POST 3 ---
slug3 = "wordpress-developer-vs-freelancer-vs-agency.html"
title3 = "Dedicated WordPress Developer, Freelancer or Agency? | TessaForce"
desc3 = "Three common ways to get WordPress development done, what each is actually good at, and the questions that expose a bad fit before you commit to anything."
h1_3 = "Dedicated WordPress developer, freelancer or agency: how to choose"
lead3 = "A dedicated developer, a freelancer and an agency solve different problems, not the same problem at different prices. Here is what each is actually good at, and how to tell which one fits your situation."
chips3 = ["WordPress", "Hiring", "Teams"]
kt3 = [
    "A dedicated developer fits ongoing, varied work where continuity matters more than specialised breadth &mdash; someone who learns your specific site over months, not a single project.",
    "A freelancer fits a well-scoped, finite project with a clear deliverable, where you can specify the outcome precisely upfront.",
    "An agency fits work that needs several specialities at once (design, development, QA), or that must keep moving even if one individual is unavailable.",
    "The question that exposes a bad fit fastest: what happens on the day the person or people currently doing this work are unavailable for a week?",
]
body3 = '''<h2 id="dedicated-developer">When a dedicated developer is the right fit</h2>
<p>A dedicated developer works best when the work is ongoing and varied rather than a single, bounded project &mdash; a mix of small fixes, feature requests, content changes and the occasional larger build, arriving in no predictable order. The value here is continuity: someone who already knows your site's history, your plugins' quirks, and why a past decision was made the way it was, instead of re-explaining context every time. The trade-off is that you are paying for availability and context, not just output, so it works best when there is genuinely enough ongoing work to justify it.</p>

<h2 id="freelancer">When a freelancer is the right fit</h2>
<p>A freelancer fits a project you can specify precisely: a defined scope, a clear deliverable, and an end date. "Build this specific feature" or "fix this specific set of bugs" are freelancer-shaped requests. The risk shows up when the scope is vague or likely to expand &mdash; a freelancer's economics depend on the original estimate holding, so an open-ended or frequently changing scope tends to create friction, delay or scope-creep pricing that a clearer engagement model would avoid.</p>

<h2 id="agency">When an agency is the right fit</h2>
<p>An agency fits work that needs more than one specialism at once &mdash; design, development, QA and project management together &mdash; or where business continuity matters more than any individual: if one person is unavailable, the work still moves. The trade-off is usually cost and a layer of project management between you and the people actually writing code, which matters less for a larger, longer engagement and more for a small, simple one.</p>

<h2 id="questions">Questions that expose a bad fit before you commit</h2>
<ul class="check">
<li><strong>What happens if the person doing this work is unavailable for a week?</strong> A freelancer or solo developer with no backup plan is a real risk for anything business-critical.</li>
<li><strong>How is a change in scope handled?</strong> Fixed-price freelance work and open-ended agency retainers handle scope changes very differently; know which one you're agreeing to.</li>
<li><strong>Who actually owns the code and credentials when the engagement ends?</strong> This should be unambiguous before work starts, not negotiated afterward.</li>
<li><strong>Can they show WordPress-specific work, not just general web development?</strong> WordPress has its own conventions (hooks, the plugin API, theme structure); general web experience does not automatically transfer.</li>
</ul>

<h2 id="mixed">Why many teams end up using more than one</h2>
<p>These aren't mutually exclusive. A common, pragmatic pattern is a dedicated developer or small agency team for ongoing site health and maintenance, with freelancers brought in for occasional, well-scoped projects outside that core scope &mdash; a redesign, a one-off integration, a seasonal campaign page. The engagement model should follow the shape of the work, not the other way around.</p>
'''
faq3 = [
    ("Is a dedicated developer cheaper than hiring full-time?",
     "Usually yes, since you are not carrying the overhead of a full-time employee (benefits, equipment, idle time between tasks) while still getting continuity on your specific site. It costs more per hour than a one-off freelance project, in exchange for that continuity."),
    ("How do I know if a WordPress developer is actually any good?",
     "Ask to see real WordPress-specific work, not just a general portfolio, and ask what they'd check first on an unfamiliar site &mdash; a strong answer usually mentions plugin conflicts, PHP version, and backup status before anything else. A vague answer is a warning sign."),
    ("What's a reasonable first engagement if I'm not sure which model fits?",
     "A small, well-scoped project is a low-risk way to evaluate a freelancer or agency before committing to anything ongoing. For a dedicated developer, a short trial period with clear, limited scope serves the same purpose."),
    ("Does it matter if the developer is local or remote?",
     "Less than it used to, for most WordPress work, since the work itself (code, content, testing) happens asynchronously either way. Time zone overlap for calls and support windows matters more than physical location."),
]
cta_title3 = "Not sure which model fits your situation?"
cta_body3 = "Tell us what the work actually looks like and we will tell you plainly whether a dedicated developer, a project engagement, or a team fits best."
toc3 = [("dedicated-developer", "When a dedicated developer fits"), ("freelancer", "When a freelancer fits"), ("agency", "When an agency fits"), ("questions", "Questions that expose a bad fit"), ("mixed", "Why many teams use more than one")]
rel3 = [
    ("custom-wordpress-plugin-vs-off-the-shelf.html", "WordPress", "Custom WordPress plugin or off-the-shelf? When building your own earns its cost", "Once you know who's doing the work, this is the next decision: build custom, or configure what already exists.", "buildbuy"),
    ("wordpress-security-checklist-2026.html", "WordPress", "The WordPress security checklist: what to check every week, month and quarter", "Whoever maintains your site, this is the routine that should be happening on schedule.", "shield"),
    ("salesforce-developer-vs-freelancer-vs-agency.html", "Hiring", "Dedicated Salesforce developer, freelancer or agency: how to choose", "The same hiring decision, worked through for Salesforce development instead of WordPress.", "hiring"),
]
html3 = build_page(slug3, title3, desc3, h1_3, lead3, chips3, slug3, 88, kt3, body3, faq3,
                    cta_title3, cta_body3, "Talk to us about hiring", "hire-developers.html#hire", "Our WordPress development service", "wordpress-development.html", toc3, rel3)
open(os.path.join(BASE, slug3), "w", encoding="utf-8").write(html3)
PAGES.append({"slug": slug3, "headline": h1_3, "desc": desc3, "cat": "Hiring", "icon": "hiring"})
print("wrote", slug3, len(html3), "bytes")

print("PAGES_JSON_START")
print(json.dumps(PAGES))
print("PAGES_JSON_END")
