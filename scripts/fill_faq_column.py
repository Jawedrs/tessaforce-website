#!/usr/bin/env python3
"""Fill the empty left column of each page's FAQ section (<div class="wrap
grid2"><div><h2>...questions</h2></div><div class="faq">...) with a short
lead line and a CTA, so it isn't just a heading floating over blank space
next to the taller FAQ accordion on the right."""
import re, os

ENTRIES = {
    "ai-assistants-chatbots.html": ("Still deciding between a simple chatbot and a fuller AI assistant? Tell us what you're trying to automate and we'll point you to the right one.", "Get a quote", "#quote"),
    "ai-automation.html": ("Not sure which process to automate first? Tell us what's eating your team's time and we'll scope the highest-impact place to start.", "Get a quote", "#quote"),
    "ai-in-your-product.html": ("Thinking about where AI fits inside your own product, not just your internal tools? Tell us what you're building.", "Get a quote", "#quote"),
    "ai-strategy.html": ("Need a second opinion before committing budget to an AI roadmap? Tell us where you are today.", "Get a quote", "#quote"),
    "ai.html": ("Not sure which AI service fits your goals? Tell us what you're trying to solve and we'll point you to the right one.", "Get a quote", "#quote"),
    "cloud-devops.html": ("Dealing with a specific infrastructure or deployment problem? Tell us what's going on and we'll scope it.", "Get a quote", "#quote"),
    "custom-software.html": ("Have a process or workflow that nothing off-the-shelf quite fits? Tell us what it needs to do.", "Get a quote", "#quote"),
    "document-ai.html": ("Buried in a specific document type you'd like automated? Tell us what it is.", "Get a quote", "#quote"),
    "ecommerce-shopify.html": ("Got a Shopify problem more specific than these? Tell us what's going on with your store.", "Get a quote", "#quote"),
    "joomla-maintenance.html": ("Site acting up in a way these don't quite cover? Tell us what's happening and we'll take a look.", "Get a quote", "#quote"),
    "joomla-migration.html": ("Have a Joomla site with a more unusual setup? Tell us what it looks like and we'll scope the move.", "Get a quote", "#quote"),
    "joomla-upgrade.html": ("Running an older or heavily customised Joomla version? Tell us what you're on and we'll scope the upgrade.", "Get a quote", "#quote"),
    "koalaforms.html": ("Have a question about KoalaForms that's not covered here? Ask us directly.", "Get a quote", "#quote"),
    "mobile-apps.html": ("Have a specific platform or feature in mind? Tell us what you're building.", "Get a quote", "#quote"),
    "predictive-analytics.html": ("Have a specific dataset or prediction in mind? Tell us what you're trying to forecast.", "Get a quote", "#quote"),
    "qa-testing.html": ("Dealing with a specific quality or reliability problem? Tell us what's going on.", "Get a quote", "#quote"),
    "retro-discount.html": ("Have a question about Retro Discount that's not covered here? Ask us directly.", "Get a quote", "#quote"),
    "salesforce-agentforce.html": ("Not sure yet if Agentforce is the right fit? Tell us what you're trying to automate.", "Get a quote", "#quote"),
    "salesforce-appexchange.html": ("Have an AppExchange app idea more specific than this? Tell us about it.", "Get a quote", "#quote"),
    "salesforce-consulting.html": ("Have a question specific to your org that these don't cover? Tell us where things stand.", "Get a quote", "#quote"),
    "salesforce-custom-development.html": ("Already know exactly what you want built? Tell us the spec and we'll scope it.", "Get a quote", "#quote"),
    "salesforce-data-migration.html": ("Migrating from a specific system? Tell us what you're moving from and to.", "Get a quote", "#quote"),
    "salesforce-implementation.html": ("Rolling out a specific cloud or team? Tell us what you're implementing.", "Get a quote", "#quote"),
    "salesforce-integrations.html": ("Need to connect a specific tool to Salesforce? Tell us which one.", "Get a quote", "#quote"),
    "salesforce-managed-services.html": ("Already have an org that needs ongoing care? Tell us its current state.", "Get a quote", "#quote"),
    "salesforce.html": ("Not sure which Salesforce service you need? Tell us where you are and we'll point you to the right one.", "Get a quote", "#quote"),
    "ui-ux-design.html": ("Have a specific screen or flow you're stuck on? Tell us about it.", "Get a quote", "#quote"),
    "web-development.html": ("Building something that doesn't fit neatly into WordPress or Shopify? Tell us what it is.", "Get a quote", "#quote"),
    "wordpress-development.html": ("Have a WordPress problem more specific than these? Tell us what's going on.", "Get a quote", "#quote"),
    "contact.html": ("Prefer to skip the form? Call or email us directly and a consultant will get back to you the same way.", "Email us", "mailto:enquiry@tessaforce.com"),
}

base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
changed = []
for fname, (lead, cta_label, cta_href) in ENTRIES.items():
    path = os.path.join(base, fname)
    s = open(path, encoding="utf-8").read()
    m = re.search(r'<div class="wrap grid2"><div><h2>([^<]*)</h2></div><div class="faq">', s)
    if not m:
        print("SKIP (pattern not found):", fname)
        continue
    h2 = m.group(1)
    old = f'<div class="wrap grid2"><div><h2>{h2}</h2></div><div class="faq">'
    new = (f'<div class="wrap grid2"><div><h2>{h2}</h2>'
           f'<p class="lead" style="margin-top:14px">{lead}</p>'
           f'<div class="acts" style="margin-top:24px"><a class="btn white" href="{cta_href}">{cta_label}</a></div>'
           f'</div><div class="faq">')
    if old not in s:
        print("SKIP (no exact match):", fname)
        continue
    s2 = s.replace(old, new, 1)
    open(path, "w", encoding="utf-8").write(s2)
    changed.append(fname)

print(len(changed), "files updated")
