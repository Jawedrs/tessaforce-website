#!/usr/bin/env python3
"""Add a real-numbers trust strip (reusing the same proven .stats component
and figures already used on the homepage) right under the hero on every
service page, so there's a visible trust signal before 'What this includes'."""
import re, os

PAGES = [
    "ai-assistants-chatbots.html", "ai-automation.html", "ai-in-your-product.html",
    "ai-strategy.html", "ai.html", "cloud-devops.html", "custom-software.html",
    "document-ai.html", "ecommerce-shopify.html", "joomla-maintenance.html",
    "joomla-migration.html", "joomla-upgrade.html", "koalaforms.html",
    "mobile-apps.html", "predictive-analytics.html", "qa-testing.html",
    "retro-discount.html", "salesforce-agentforce.html", "salesforce-appexchange.html",
    "salesforce-consulting.html", "salesforce-custom-development.html",
    "salesforce-data-migration.html", "salesforce-implementation.html",
    "salesforce-integrations.html", "salesforce-managed-services.html",
    "salesforce.html", "ui-ux-design.html", "web-development.html",
    "wordpress-development.html",
]

STATS_BLOCK = ('<section class="wrap"><div class="stats">\n'
               '<div><b>2010</b><span>Year we started building software</span></div>\n'
               '<div><b>2,847</b><span>Projects delivered</span></div>\n'
               '<div><b>16</b><span>Specialist developer roles you can hire</span></div>\n'
               '<div><b>2</b><span>Independent profiles: Clutch and GoodFirms</span></div>\n'
               '</div></section>')

base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
changed, skipped = [], []
for fname in PAGES:
    path = os.path.join(base, fname)
    s = open(path, encoding="utf-8").read()
    if 'class="stats"' in s:
        skipped.append((fname, "already has .stats"))
        continue
    m = re.search(r'<section class="hero3d sub">.*?</section>', s, re.S)
    if not m:
        skipped.append((fname, "hero3d.sub not found"))
        continue
    insert_at = m.end()
    s2 = s[:insert_at] + STATS_BLOCK + s[insert_at:]
    open(path, "w", encoding="utf-8").write(s2)
    changed.append(fname)

print(len(changed), "updated:", changed)
print(len(skipped), "skipped:", skipped)
