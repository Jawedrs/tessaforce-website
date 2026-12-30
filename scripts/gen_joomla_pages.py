#!/usr/bin/env python3
"""Generate the three Joomla service pages for tessaforce-website, matching
the site's existing page template (see wordpress-development.html)."""
import os

HEAD_COMMON = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-CGFY3YBEP4"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-CGFY3YBEP4');</script>
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://tessaforce.com/{slug}.html">
<meta property="og:type" content="website"><meta property="og:site_name" content="TessaForce"><meta property="og:url" content="https://tessaforce.com/{slug}.html"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<meta property="og:image" content="https://tessaforce.com/assets/og-image.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="https://tessaforce.com/assets/og-image.png">
<script type="application/ld+json">{{"@context": "https://schema.org", "@type": "Service", "name": "{service_name}", "description": "{desc}", "url": "https://tessaforce.com/{slug}.html", "serviceType": "{service_name}", "provider": {{"@type": "Organization", "name": "TessaForce", "url": "https://tessaforce.com/"}}}}</script><script type="application/ld+json">{{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{{"@type": "ListItem", "position": 1, "name": "Home", "item": "https://tessaforce.com/"}}, {{"@type": "ListItem", "position": 2, "name": "Engineering", "item": "https://tessaforce.com/services.html"}}, {{"@type": "ListItem", "position": 3, "name": "{crumb}", "item": "https://tessaforce.com/{slug}.html"}}]}}</script><script type="application/ld+json">{{"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{faq_schema}]}}</script>
<link rel="icon" type="image/png" sizes="192x192" href="assets/favicon-192.png">
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;500;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/site.css?v=18">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="util"><div class="wrap"><span>Salesforce, AI and software engineering since 2010</span><span class="sp">Email <a href="mailto:enquiry@tessaforce.com">enquiry@tessaforce.com</a></span></div></div>
<header class="top"><div class="nav">
 <a class="logo" href="index.html" aria-label="TessaForce home"><svg class="mark" viewBox="0 0 64 64" aria-hidden="true"><g stroke="#fff" stroke-width="1.4" stroke-linejoin="round"><polygon points="32,4 56.2,18 32,32" fill="#ff5a7a"/><polygon points="32,4 32,32 7.8,18" fill="#8ea2ff"/><polygon points="7.8,18 32,32 7.8,46" fill="#2f4bff"/><polygon points="7.8,46 32,32 32,60" fill="#2340e0"/><polygon points="32,32 56.2,18 56.2,46" fill="#1a2a8a"/><polygon points="32,32 56.2,46 32,60" fill="#111c66"/></g></svg><span class="wm">Tessa<b>Force</b></span></a>
 <button class="burger" type="button" aria-label="Menu" aria-expanded="false" aria-controls="site-menu">☰</button>
 <ul class="menu" id="site-menu">
  <li class="has-mega"><button type="button" aria-expanded="false" aria-controls="about-menu">About<svg viewBox="0 0 10 10" aria-hidden="true"><path d="M1 3l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.8"/></svg></button><div class="mega sub" id="about-menu"><ul><li><a href="about.html">About us</a></li><li><a href="portfolio.html">Portfolio</a></li><li><a href="team.html">Our team</a></li></ul></div></li>
  <li class="has-mega"><button type="button" aria-expanded="false" aria-controls="mega">Services<svg viewBox="0 0 10 10" aria-hidden="true"><path d="M1 3l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.8"/></svg></button><div class="mega" id="mega"><div><p class="mh"><a href="salesforce.html">Salesforce</a></p><ul><li><a href="salesforce-consulting.html">Salesforce consulting</a></li><li><a href="salesforce-implementation.html">Implementation</a></li><li><a href="salesforce-agentforce.html">Agentforce</a></li><li><a href="salesforce-custom-development.html">Custom development</a></li><li><a href="salesforce.html#clouds">Clouds we work with</a></li><li><a href="salesforce-integrations.html">Integrations</a></li><li><a href="salesforce-appexchange.html">AppExchange apps</a></li><li><a href="salesforce-managed-services.html">Managed services</a></li></ul></div><div><p class="mh"><a href="ai.html">Artificial intelligence</a></p><ul><li><a href="salesforce-agentforce.html">Agentforce agents</a></li><li><a href="ai-assistants-chatbots.html">AI assistants and chatbots</a></li><li><a href="document-ai.html">Document AI</a></li><li><a href="ai-automation.html">AI automation</a></li><li><a href="predictive-analytics.html">Predictive analytics</a></li><li><a href="ai-in-your-product.html">AI in your product</a></li><li><a href="ai-strategy.html">AI strategy</a></li></ul></div><div><p class="mh"><a href="services.html">Engineering</a></p><ul><li><a href="web-development.html">Web development</a></li><li><a href="ecommerce-shopify.html">eCommerce and Shopify</a></li><li><a href="wordpress-development.html">WordPress development</a></li><li><a href="joomla-upgrade.html">Joomla upgrade</a></li><li><a href="joomla-migration.html">Joomla migration</a></li><li><a href="joomla-maintenance.html">Joomla maintenance</a></li><li><a href="mobile-apps.html">Mobile apps</a></li><li><a href="custom-software.html">Custom software and SaaS</a></li><li><a href="ui-ux-design.html">UI and UX design</a></li><li><a href="cloud-devops.html">Cloud and DevOps</a></li><li><a href="qa-testing.html">QA and support</a></li></ul></div><div><p class="mh"><a href="hire-developers.html">Hire developers</a></p><ul><li><a href="hire-developers.html#roles">Salesforce developers</a></li><li><a href="hire-developers.html#roles">AI and Python engineers</a></li><li><a href="hire-developers.html#roles">Full-stack developers</a></li><li><a href="hire-developers.html#roles">Shopify and WordPress</a></li><li><a href="hire-developers.html#roles">Mobile developers</a></li><li><a href="hire-developers.html#models">Engagement models</a></li><li><a href="hire-developers.html#how">How hiring works</a></li></ul></div></div></li>
  <li><a href="hire-developers.html">Hire developers</a></li><li class="has-mega"><button type="button" aria-expanded="false" aria-controls="products-menu">Products<svg viewBox="0 0 10 10" aria-hidden="true"><path d="M1 3l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.8"/></svg></button><div class="mega sub" id="products-menu"><ul><li><a href="retro-discount.html">Retro Discount</a></li><li><a href="koalaforms.html">KoalaForms</a></li><li><a href="products.html">All products</a></li></ul></div></li><li><a href="careers.html">Careers</a></li><li><a href="blog.html">Blog</a></li><li><a href="contact.html">Contact</a></li>
 </ul>
 <a class="btn solid" href="contact.html">Get a quote</a>
</div></header>
<main id="main" tabindex="-1">
"""

FOOTER_COMMON = """</main>
<section class="cta band"><canvas class="globe ctaglobe" data-seed="19" data-detail="2" aria-hidden="true"></canvas><div class="wrap">
 <div><h2>Tell us what you want to build</h2><p>Share your goals and timeline. A senior consultant will reply with next steps and a rough estimate.</p></div>
 <div class="acts"><a class="btn white" href="contact.html">Get a quote</a><a class="btn coral" href="hire-developers.html">Hire developers</a></div>
</div></section><footer class="site band" style="padding-bottom:28px"><div class="wrap">
 <div class="cols">
  <div><a class="logo" href="index.html" aria-label="TessaForce home"><svg class="mark" viewBox="0 0 64 64" aria-hidden="true"><g stroke="#fff" stroke-width="1.4" stroke-linejoin="round"><polygon points="32,4 56.2,18 32,32" fill="#ff5a7a"/><polygon points="32,4 32,32 7.8,18" fill="#8ea2ff"/><polygon points="7.8,18 32,32 7.8,46" fill="#2f4bff"/><polygon points="7.8,46 32,32 32,60" fill="#2340e0"/><polygon points="32,32 56.2,18 56.2,46" fill="#1a2a8a"/><polygon points="32,32 56.2,46 32,60" fill="#111c66"/></g></svg><span class="wm">Tessa<b>Force</b></span></a><p>Salesforce, AI and custom software engineering, plus dedicated developers who join your team. Building since 2010.</p>
   <p style="margin-top:14px">Email <a href="mailto:enquiry@tessaforce.com">enquiry@tessaforce.com</a><br>Office Jaipur, India</p></div>
  <div><h3>Salesforce</h3><ul><li><a href="salesforce-consulting.html">Salesforce consulting</a></li><li><a href="salesforce-implementation.html">Implementation</a></li><li><a href="salesforce-agentforce.html">Agentforce</a></li><li><a href="salesforce-custom-development.html">Custom development</a></li><li><a href="salesforce.html#clouds">Clouds we work with</a></li><li><a href="salesforce-integrations.html">Integrations</a></li></ul></div><div><h3>Artificial intelligence</h3><ul><li><a href="salesforce-agentforce.html">Agentforce agents</a></li><li><a href="ai-assistants-chatbots.html">AI assistants and chatbots</a></li><li><a href="document-ai.html">Document AI</a></li><li><a href="ai-automation.html">AI automation</a></li><li><a href="predictive-analytics.html">Predictive analytics</a></li><li><a href="ai-in-your-product.html">AI in your product</a></li></ul></div><div><h3>Engineering</h3><ul><li><a href="web-development.html">Web development</a></li><li><a href="ecommerce-shopify.html">eCommerce and Shopify</a></li><li><a href="wordpress-development.html">WordPress development</a></li><li><a href="joomla-upgrade.html">Joomla services</a></li><li><a href="mobile-apps.html">Mobile apps</a></li><li><a href="custom-software.html">Custom software and SaaS</a></li></ul></div><div><h3>Hire developers</h3><ul><li><a href="hire-developers.html#roles">Salesforce developers</a></li><li><a href="hire-developers.html#roles">AI and Python engineers</a></li><li><a href="hire-developers.html#roles">Full-stack developers</a></li><li><a href="hire-developers.html#roles">Shopify and WordPress</a></li><li><a href="hire-developers.html#roles">Mobile developers</a></li><li><a href="hire-developers.html#models">Engagement models</a></li></ul></div>
 </div>
 <div class="base"><span>© <span id="yr">2026</span> TessaForce. All rights reserved.</span><span><a href="about.html">About</a> &nbsp; <a href="portfolio.html">Portfolio</a> &nbsp; <a href="products.html">Products</a> &nbsp; <a href="contact.html">Contact</a> &nbsp; <a href="careers.html">Careers</a> &nbsp; <a href="blog.html">Blog</a> &nbsp; <a href="team.html">Team</a> &nbsp; <a href="faq.html">FAQ</a> &nbsp; <a href="refunds-and-cancellation.html">Refunds</a> &nbsp; <a href="privacy.html">Privacy</a></span></div><div class="base" style="margin-top:10px"><span>Reviewed on <a href="https://clutch.co/profile/tessaforce" target="_blank" rel="noopener">Clutch</a> &nbsp; and &nbsp; <a href="https://www.goodfirms.co/company/tessaforce" target="_blank" rel="noopener">GoodFirms</a></span></div>
</div></footer>
<script src="assets/site.js?v=17"></script>
</body>
</html>
"""

TECH_CHIPS = "<span>Joomla</span><span>PHP</span><span>MySQL</span><span>WordPress</span><span>Drupal</span><span>Laravel</span><span>AWS</span><span>Docker</span><span>React</span><span>Node.js</span><span>TypeScript</span><span>Shopify</span><span>Salesforce</span><span>Python</span><span>Next.js</span><span>Google Cloud</span>"

QUOTE_FORM = """<section class="band" id="quote"><div class="wrap"><div class="sec-head"><h2>Get a quote for {svc_lower}</h2><p class="lead">Tell us about your Joomla site and timeline. A senior consultant will reply with next steps and a rough estimate.</p></div><div class="formbox"><form data-form novalidate><input type="hidden" name="form_kind" value="Contact enquiry"><input type="text" name="company_site" value="" tabindex="-1" autocomplete="off" class="hp" aria-hidden="true"><p class="note">Fields marked * are required.</p>
<div class="row2"><label for="c-name"><span>Full name<span aria-hidden="true"> *</span></span><input id="c-name" name="name" autocomplete="name" required></label>
<label for="c-email"><span>Work email<span aria-hidden="true"> *</span></span><input id="c-email" name="email" type="email" autocomplete="email" required></label></div>
<div class="row2"><label for="c-co">Company<input id="c-co" name="company" autocomplete="organization"></label>
<label for="c-ph">Phone<input id="c-ph" name="phone" type="tel" autocomplete="tel"></label></div>
<div class="row2"><label for="c-svc">What do you need?<select id="c-svc" name="service"><option selected>Joomla project</option><option>WordPress project</option><option>Web, eCommerce or mobile</option><option>Custom software</option><option>Salesforce project</option><option>Support and maintenance</option><option>Something else</option></select></label>
<label for="c-budget">Estimated budget<select id="c-budget" name="budget"><option>Not sure yet</option><option>Under $10k</option><option>$10k to $50k</option><option>$50k to $150k</option><option>Over $150k</option></select></label></div>
<label for="c-msg"><span>Details<span aria-hidden="true"> *</span></span><textarea id="c-msg" name="message" required placeholder="Your Joomla version, current issues and timeline"></textarea></label>
<p class="err" id="c-err" role="alert"></p>
<div><button class="btn solid" type="submit">Send enquiry</button></div>
</form>
<div class="done" tabindex="-1" role="status"><h3>Thanks<span class="who"></span>, we have your details.</h3><p style="margin-top:8px">Your message is on its way to our team. We will get back to you soon.</p></div></div></div></section>"""


def inc_grid(items):
    out = []
    for title, desc in items:
        out.append(f'<div class="inc"><span class="inc-mark" aria-hidden="true"></span><div><p>{title}</p><span class="inc-desc">{desc}</span></div></div>')
    return '<div class="inc-grid">' + ''.join(out) + '</div>'


def steps(items):
    out = []
    for title, desc in items:
        out.append(f'<li><div class="card"><h3>{title}</h3><p>{desc}</p></div></li>')
    return '<ol class="steps journey">' + ''.join(out) + '</ol>'


def faq(items):
    out = []
    for q, a in items:
        out.append(f'<details><summary>{q}</summary><p>{a}</p></details>')
    return '<div class="faq">' + ''.join(out) + '</div>'


def faq_schema_json(items):
    import json as _json
    parts = []
    for q, a in items:
        parts.append(_json.dumps({"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}))
    return ', '.join(parts)


def build_page(slug, title, desc, crumb, service_name, h1, lead, chip3d, inc_items, why_extra, journey_items, risk_section, related, faq_items, cross_cta):
    head = HEAD_COMMON.format(title=title, desc=desc, slug=slug, service_name=service_name, crumb=crumb, faq_schema=faq_schema_json(faq_items))
    body = f'<section class="hero3d sub"><div class="floor" aria-hidden="true"></div>\n'
    body += f'<div class="wrap h3in"><div class="htext"><p class="crumb"><a href="index.html">Home</a><span aria-hidden="true"> / </span>Engineering</p><h1>{h1}</h1><p class="lead">{lead}</p><div class="acts"><a class="btn coral" href="#quote">Get a quote</a><a class="btn white" href="hire-developers.html">Hire developers</a></div></div>\n'
    body += f'<button class="motion" type="button" aria-pressed="false">Pause animation</button><div class="stage hex" aria-hidden="true"><canvas class="globe" data-form="hex" data-variant="eng" data-seed="34" data-detail="2"></canvas>'
    for i, c in enumerate(chip3d):
        body += f'<div class="chip3d c{i}"><span class="dot"></span><b>{c}</b></div>'
    body += '</div></div></section>'

    if risk_section:
        rh, ritems = risk_section
        body += f'<section class="band pale"><div class="wrap"><div class="sec-head"><h2>{rh}</h2></div>' + inc_grid(ritems) + '</div></section>'

    body += f'<section class="band"><div class="wrap"><div class="sec-head"><h2>What this includes</h2></div>' + inc_grid(inc_items) + '</div></section>'

    body += f'<section class="band tight"><div class="wrap"><div class="midcta"><div><h3>Ready to start your {service_name.lower()} project?</h3><p>Tell us your Joomla version and timeline. A senior consultant will reply with next steps and a rough estimate.</p></div><a class="btn coral" href="#quote">Get a quote</a></div></div></section>'

    body += f'<section class="band pale tight"><div class="wrap grid2" style="align-items:center"><div><h2>Why TessaForce</h2><p class="lead" style="margin-top:14px">We have been building PHP-based CMS sites, including WordPress and Drupal work, since 2010, with 2,847 projects delivered across the company. {why_extra}</p><div class="acts" style="margin-top:24px"><a class="btn solid" href="#quote">Start a conversation</a></div></div><div class="chips">{TECH_CHIPS}</div></div></section>'

    body += f'<section class="band pale"><div class="wrap"><div class="sec-head"><h2>How we work</h2></div>' + steps(journey_items) + '</div></section>'

    if cross_cta:
        ch3, cp, clabel, chref = cross_cta
        body += f'<section class="band tight"><div class="wrap"><div class="midcta"><div><h3>{ch3}</h3><p>{cp}</p></div><a class="btn coral" href="{chref}">{clabel}</a></div></div></section>'

    body += f'<section class="band deep"><div class="wrap grid2"><div><h2>{service_name} questions</h2></div>' + faq(faq_items) + '</div></section>'

    body += f'<section class="band pale"><div class="wrap"><div class="sec-head"><h2>Related services</h2></div><div class="chips roles-cloud">{related}</div></div></section>'

    body += QUOTE_FORM.format(svc_lower=service_name.lower())

    return head + body + FOOTER_COMMON


# ---------------------------------------------------------------------------
# Page 1: Joomla upgrade
# ---------------------------------------------------------------------------
upgrade_faq = [
    ("Which Joomla versions do you upgrade from and to?", "Mostly Joomla 3 and 4 sites, upgraded to the current Joomla 5 or 6, with PHP and MySQL versions brought up to match."),
    ("Will the upgrade break my template or extensions?", "We audit every template and extension first and flag what needs replacing before touching anything, so you know the scope before we start."),
    ("Do you work on a staging copy or the live site?", "Staging. The upgrade happens on a backup copy first, you review it, and only then does it go live."),
    ("What happens to my content, menus and SEO rankings?", "Content, menu structure and URLs are checked after the upgrade, with redirects added for anything that changes, so rankings and bookmarks keep working."),
    ("How do you price Joomla upgrade work?", "Fixed-price once we've seen the site and its extensions, after a short audit."),
]
upgrade_risk = ("Why this matters", [
    ("Unsupported Joomla versions stop getting security patches", "Joomla 3 reached end of life, so vulnerabilities found after that point are never fixed on it."),
    ("Hosts are dropping old PHP support", "Many hosts no longer offer the PHP versions Joomla 3 and 4 sites were built on, which can take a site offline at renewal."),
    ("Abandoned extensions and templates", "Extensions that stop being updated can themselves become the security hole, even after the core is patched."),
    ("Slower, heavier pages", "Newer Joomla releases are faster by default, and an old build carries years of accumulated overhead."),
])
upgrade_inc = [
    ("Compatibility audit", "A review of your current Joomla version, template and every installed extension, before any work starts."),
    ("Full backup and staging copy", "Nothing touches the live site directly. The upgrade happens on a staging copy you can review first."),
    ("Core Joomla upgrade", "Joomla 3 or 4 brought up to a current, supported Joomla 5 or 6 release."),
    ("PHP and MySQL version fixes", "Server-side versions brought in line with what current Joomla actually needs."),
    ("Template and extension fixes", "Incompatible templates and extensions repaired, or replaced with an equivalent, with your sign-off either way."),
    ("Redirects and SEO checks", "URL structure, menus and search rankings checked after the upgrade, with redirects added where anything changed."),
]
upgrade_journey = [
    ("Compatibility audit", "We review your Joomla version, template and extensions and tell you exactly what the upgrade involves."),
    ("Backup and staging", "A full backup is taken and a staging copy is set up, so the live site stays untouched during the work."),
    ("Core and extension upgrade", "Joomla core, PHP and extensions are upgraded on staging, with fixes for anything that breaks."),
    ("Your review", "You get a link to the staged site to review before anything goes live."),
    ("Launch", "The upgrade goes live with a tested rollback plan in place, not a one-way migration."),
]

build_upgrade = build_page(
    slug="joomla-upgrade",
    title="Joomla Upgrade Services (Joomla 3/4 to 5/6) | TessaForce",
    desc="Joomla upgrade services from TessaForce: move a Joomla 3 or 4 site to a current, supported Joomla 5 or 6 release on staging, with a full audit and rollback plan.",
    crumb="Joomla upgrade",
    service_name="Joomla upgrade",
    h1="Joomla upgrade services",
    lead="Move a Joomla 3 or 4 site to a current, supported Joomla 5 or 6 release &#8212; without losing content, templates or search rankings.",
    chip3d=["Joomla 5 and 6", "PHP 8.2+ ready", "Staging-first"],
    inc_items=upgrade_inc,
    why_extra="That same PHP and MySQL engineering now covers Joomla upgrade, migration and maintenance work too.",
    journey_items=upgrade_journey,
    risk_section=upgrade_risk,
    related='<a href="joomla-migration.html">Joomla migration</a><a href="joomla-maintenance.html">Joomla maintenance</a><a href="wordpress-development.html">WordPress development</a><a href="services.html">All engineering services</a>',
    faq_items=upgrade_faq,
    cross_cta=("Moving off Joomla instead?", "If you're considering a move to WordPress or a custom build rather than staying on Joomla, we can scope that too.", "See Joomla migration", "joomla-migration.html"),
)

# ---------------------------------------------------------------------------
# Page 2: Joomla migration
# ---------------------------------------------------------------------------
migration_faq = [
    ("What can you migrate my Joomla site to?", "Most often WordPress, since it's a platform your team can keep using easily, but we also migrate to a custom-built site when Joomla's structure no longer fits what you need."),
    ("Will I lose content, URLs or rankings in the move?", "No. Articles, categories, menus and media are mapped across, and redirects are set up for every URL that changes, so search rankings and bookmarked links keep working."),
    ("Can you migrate a Joomla site with custom components?", "Yes. Custom Joomla components and templates are reviewed first, and we tell you upfront whether they're rebuilt as-is or replaced with something better suited to the new platform."),
    ("Do you migrate on a staging site first?", "Yes. The full migration is built and checked on staging, and you review it before the live site is switched over."),
    ("How do you price Joomla migration work?", "Fixed-price, scoped after we've reviewed your current site, its content volume and any custom components."),
]
migration_inc = [
    ("Content and structure audit", "Every article, category, menu and custom field mapped out before migration starts."),
    ("Platform recommendation", "A straight answer on whether WordPress, a custom build, or staying on Joomla (and just upgrading) is the better fit for what you actually need."),
    ("Full content migration", "Articles, media, categories and menus moved across, not just a raw database export."),
    ("Custom component handling", "Custom Joomla components and templates rebuilt or replaced on the new platform, scoped upfront."),
    ("URL mapping and redirects", "Every URL that changes gets a redirect, so search rankings and existing links keep working."),
    ("Staging review before launch", "You review the fully migrated site on staging before the live domain is switched over."),
]
migration_journey = [
    ("Audit and recommendation", "We review your Joomla site's content, structure and any custom components, and recommend the right destination platform."),
    ("Content mapping", "Articles, menus, categories and media are mapped from Joomla's structure to the new platform's."),
    ("Build on staging", "The new site is built and populated on a staging URL, with custom components rebuilt where needed."),
    ("Redirects and QA", "Every changed URL gets a redirect, and the staged site is checked against the original for anything missed."),
    ("Launch", "The live domain is switched over once you've reviewed and approved the staged site."),
]

build_migration = build_page(
    slug="joomla-migration",
    title="Joomla Migration Services (to WordPress or Custom) | TessaForce",
    desc="Joomla migration services from TessaForce: move a Joomla site to WordPress or a custom build, with full content mapping, redirects and a staging review before launch.",
    crumb="Joomla migration",
    service_name="Joomla migration",
    h1="Joomla migration services",
    lead="Move off Joomla to WordPress or a custom-built site, with every article, menu and URL mapped across &#8212; and nothing switched live until you've reviewed it.",
    chip3d=["Content mapping", "URL redirects", "Staging review"],
    inc_items=migration_inc,
    why_extra="That same team migrates sites onto WordPress and custom platforms regularly, which is exactly where most Joomla migrations end up.",
    journey_items=migration_journey,
    risk_section=None,
    related='<a href="joomla-upgrade.html">Joomla upgrade</a><a href="joomla-maintenance.html">Joomla maintenance</a><a href="wordpress-development.html">WordPress development</a><a href="services.html">All engineering services</a>',
    faq_items=migration_faq,
    cross_cta=("Want to stay on Joomla instead?", "If an upgrade in place makes more sense than a full migration, we can scope that instead.", "See Joomla upgrade", "joomla-upgrade.html"),
)

# ---------------------------------------------------------------------------
# Page 3: Joomla maintenance
# ---------------------------------------------------------------------------
maintenance_faq = [
    ("What's included in Joomla maintenance?", "Core and extension updates, backups, uptime and security monitoring, and a developer to call on when something breaks, rather than a one-off fix."),
    ("Do you offer ongoing monthly plans or one-off fixes?", "Both. Ongoing care is time-and-materials or a retainer sized to your site, and a one-off fix (a broken extension, a hack cleanup, a specific bug) is scoped and fixed-priced on its own."),
    ("Can you take over a Joomla site someone else built?", "Yes. We regularly take over Joomla sites built or previously maintained by other teams, after a short review of the current setup."),
    ("Do you handle hacked or broken Joomla sites?", "Yes. A compromised or broken site is assessed, cleaned up and locked down, with the underlying cause (usually an outdated core or extension) fixed, not just patched over."),
    ("How do you price Joomla maintenance?", "Time-and-materials or a retainer for ongoing care, and fixed-price for a one-off fix once we've seen the issue."),
]
maintenance_inc = [
    ("Core and extension updates", "Joomla core, templates and extensions kept current, tested on staging before going live."),
    ("Scheduled backups", "Regular backups kept off-server, so a bad update or hack is always recoverable."),
    ("Uptime and security monitoring", "The site watched for downtime and common attack patterns, not just checked when something goes wrong."),
    ("Hacked-site cleanup", "Compromised sites cleaned up and locked down, with the actual cause fixed, not just the symptom."),
    ("Performance tuning", "Caching, database and query tuning for a site that's slowed down over time."),
    ("A developer you can call on", "Small fixes, content issues or questions handled directly, without opening a new ticket queue each time."),
]
maintenance_journey = [
    ("Site review", "We review your current Joomla version, extensions, hosting and backup setup before agreeing on scope."),
    ("Backup and monitoring setup", "Scheduled backups and uptime/security monitoring are put in place first, if not already there."),
    ("Update cadence", "Core and extension updates are tested on staging and applied on a regular schedule, not left to pile up."),
    ("Ongoing support", "A developer is available for fixes, small changes and questions as they come up."),
    ("Monthly check-in", "A short update on what changed, what's being watched, and anything that needs a decision from you."),
]

build_maintenance = build_page(
    slug="joomla-maintenance",
    title="Joomla Maintenance & Support Services | TessaForce",
    desc="Joomla maintenance services from TessaForce: core and extension updates, backups, uptime and security monitoring, and hacked-site cleanup, as an ongoing plan or a one-off fix.",
    crumb="Joomla maintenance",
    service_name="Joomla maintenance",
    h1="Joomla maintenance and support",
    lead="Ongoing care for a Joomla site that's already live &#8212; updates, backups, security monitoring and a developer to call on, so small problems don't become an emergency.",
    chip3d=["Updates and backups", "Security monitoring", "Hacked-site cleanup"],
    inc_items=maintenance_inc,
    why_extra="The same team handles ongoing maintenance for WordPress and Shopify sites, so a Joomla retainer follows the same disciplined update-and-monitor process.",
    journey_items=maintenance_journey,
    risk_section=None,
    related='<a href="joomla-upgrade.html">Joomla upgrade</a><a href="joomla-migration.html">Joomla migration</a><a href="qa-testing.html">QA and support</a><a href="services.html">All engineering services</a>',
    faq_items=maintenance_faq,
    cross_cta=("Site badly out of date?", "If your Joomla version is years behind, an upgrade usually comes before an ongoing maintenance plan.", "See Joomla upgrade", "joomla-upgrade.html"),
)

pages = {
    "joomla-upgrade.html": build_upgrade,
    "joomla-migration.html": build_migration,
    "joomla-maintenance.html": build_maintenance,
}

base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for fname, content in pages.items():
    path = os.path.join(base, fname)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print("wrote", path, len(content), "bytes")
