# -*- coding: utf-8 -*-
"""Generates the CFT portal PROTOTYPE pages into portal/ (tenant + admin screens).

Same idea as build.py: edit this file, then run `python build_portal.py`.
The pages are a front-end demo with sample data. See portal/README.md.
"""
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "portal")

TENANT_NAV = [("tenant.html", "Home"), ("pay.html", "Payments"),
              ("contract.html", "Contract"), ("issue.html", "Issues")]
ADMIN_NAV = [("admin.html#rent", "Payments"), ("admin.html#contracts", "Contracts"),
             ("admin.html#issues", "Issues"), ("admin.html#rule", "Late fee rule")]


def shell(title, active, body, nav=TENANT_NAV, label="Tenant portal", wide=False):
    current = ' aria-current="page"'
    links = "".join(
        f'<a href="{href}"{current if href == active else ""}>{text}</a>'
        for href, text in nav)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title} | CFT portal (prototype)</title>
<meta name="robots" content="noindex, nofollow">
<link rel="icon" type="image/png" href="../images/cft-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="../css/styles.css">
<link rel="stylesheet" href="portal.css">
</head>
<body class="portal">
<div class="demo-bar">Prototype with sample data. Sign-in, payments and messages are not live yet.</div>
<header class="p-head"><div class="p-inner">
<a class="p-brand" href="index.html"><div class="brand-mark">CFT</div><span>Apartments &amp; Shops<small>{label}</small></span></a>
<nav class="p-nav" aria-label="Portal">{links}<a href="index.html">Sign out</a></nav>
</div></header>
<main class="p-wrap{" wide" if wide else ""}">
{body}
</main>
<script src="portal.js"></script>
</body>
</html>'''


def write(name, html):
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote portal/" + name)


# ---------------------------------------------------------------- SIGN IN
signin_body = '''<div>
<h1>Sign in</h1>
<p class="p-sub">One place for rent, contracts and repairs at CFT.</p>
</div>
<form class="p-card" action="tenant.html">
<h2>Tenants</h2>
<div class="p-field"><label for="t-phone">Phone number</label><input id="t-phone" type="tel" autocomplete="tel" placeholder="0788 123 456"></div>
<p class="p-sub">In the live version we text you a one-time code, so there is no password to remember.</p>
<button class="btn btn-gold block" type="submit">Continue as sample tenant</button>
</form>
<form class="p-card" action="admin.html">
<h2>CFT team</h2>
<div class="p-field"><label for="a-email">Email</label><input id="a-email" type="email" autocomplete="email" placeholder="you@cftproperty.rw"></div>
<button class="btn btn-ghost block" type="submit">Open the admin demo</button>
</form>
<p class="p-sub"><a class="link" href="../index.html">Back to the CFT website</a></p>'''
write("index.html", shell("Sign in", "index.html", signin_body, nav=[], label="Portal"))

# ---------------------------------------------------------------- TENANT HOME
tenant_body = '''<div>
<h1>Hello, <span data-bind="name">tenant</span></h1>
<p class="p-sub"><span data-bind="unit"></span> · <span data-bind="estate"></span></p>
</div>
<section class="p-card" aria-label="Rent">
<div class="p-row"><h2><span data-bind="month"></span> rent</h2><span class="chip" data-chip data-bind="status"></span></div>
<div class="p-row"><span class="muted">Rent, due on the <span data-bind="dueDay"></span></span><span data-bind="rent"></span></div>
<div class="p-row late" data-fee-row><span>Late fee (<span data-bind="feePct"></span>)</span><span data-bind="fee"></span></div>
<div class="p-row" style="border-top:1px solid var(--sand-deep);padding-top:12px"><span class="muted">Balance</span><span class="p-total" data-bind="total"></span></div>
<a class="btn btn-gold block" href="pay.html" data-unpaid>Pay now</a>
<a class="btn btn-ghost block" href="pay.html" data-paid hidden>View receipt</a>
</section>
<section class="tiles" aria-label="Shortcuts">
<a class="tile" href="contract.html"><strong>My contract</strong><small>Ends 31 Dec <span data-bind="year"></span></small></a>
<a class="tile" href="issue.html"><strong>Report an issue</strong><small>Add photos</small></a>
<a class="tile" href="pay.html"><strong>Receipts</strong><small>All past payments</small></a>
<a class="tile" data-wa-chat href="https://wa.me/250788750184" target="_blank" rel="noopener"><strong>Chat on WhatsApp</strong><small>Talk to the manager</small></a>
</section>
<section class="p-card" aria-label="Recent activity">
<div class="p-row line"><div><div>Last month's rent</div><small class="muted">Paid on the 3rd · MTN MoMo</small></div><span class="chip paid">Paid</span></div>
<div class="p-row line"><div><div>Bedroom light</div><small class="muted">Technician visit booked</small></div><span class="chip">Assigned</span></div>
</section>'''
write("tenant.html", shell("Home", "tenant.html", tenant_body))

# ---------------------------------------------------------------- PAY
pay_body = '''<h1>Pay rent</h1>
<section class="p-card" aria-label="Amount">
<div class="p-row"><span class="muted"><span data-bind="month"></span> rent · <span data-bind="unit"></span></span><span data-bind="rent"></span></div>
<div class="p-row late" data-fee-row><span>Late fee, <span data-bind="feePct"></span> after the <span data-bind="dueDay"></span></span><span data-bind="fee"></span></div>
<div class="p-row" style="border-top:1px solid var(--sand-deep);padding-top:12px"><strong>Total</strong><span class="p-total" data-bind="payTotal"></span></div>
</section>
<form id="pay-form" class="p-card" novalidate>
<fieldset class="p-set"><legend class="p-legend" style="padding-bottom:8px">Pay with</legend>
<label class="p-choice"><input type="radio" name="method" value="momo" checked>MTN Mobile Money</label>
<label class="p-choice"><input type="radio" name="method" value="bank">Bank transfer</label>
</fieldset>
<div class="p-field"><label for="momo">MoMo number</label><input id="momo" type="tel" inputmode="numeric" autocomplete="tel" placeholder="0788 123 456" aria-describedby="pay-error"></div>
<p id="pay-error" class="p-error" role="alert" hidden></p>
<button id="pay-btn" class="btn btn-gold block" type="submit">Pay <span data-bind="payTotal"></span></button>
</form>
<section class="p-card sand" aria-label="What happens next">
<h2>What happens next</h2>
<ol id="pay-steps" class="steps">
<li>CFT asks MTN to collect the payment.</li>
<li>MTN sends a prompt to your phone and you approve it with your MoMo PIN.</li>
<li>MTN confirms to CFT and your balance updates.</li>
<li>Your receipt appears here and on WhatsApp.</li>
</ol>
</section>
<section id="receipt" class="p-card" aria-label="Receipt" hidden>
<div class="p-row"><h2>Payment received</h2><span class="chip paid">Paid</span></div>
<div class="p-row line"><span class="muted">Amount</span><span data-bind="payTotal"></span></div>
<div class="p-row line"><span class="muted">From</span><span data-bind="paidTo"></span></div>
<div class="p-row line"><span class="muted">Receipt no.</span><span data-bind="ref"></span></div>
<p class="p-sub">Demo only: no money moved. In the live version this receipt comes from MTN's confirmation.</p>
<a class="btn btn-ghost block" href="tenant.html">Back to home</a>
</section>'''
write("pay.html", shell("Pay rent", "pay.html", pay_body))

# ---------------------------------------------------------------- CONTRACT
contract_body = '''<div class="p-row"><h1>My contract</h1><span class="chip paid">Active · Signed</span></div>
<section class="p-card" aria-label="Key terms" style="gap:0">
<div class="p-row line"><span class="muted">Tenant</span><span data-bind="name"></span></div>
<div class="p-row line"><span class="muted">Unit</span><span><span data-bind="unit"></span>, <span data-bind="estate"></span></span></div>
<div class="p-row line"><span class="muted">Term</span><span>1 Jan – 31 Dec <span data-bind="year"></span></span></div>
<div class="p-row line"><span class="muted">Monthly rent</span><span data-bind="rent"></span></div>
<div class="p-row line"><span class="muted">Due date</span><span><span data-bind="dueDay"></span> of each month</span></div>
<div class="p-row line"><span class="muted">Deposit held</span><span>[DEPOSIT] RWF</span></div>
</section>
<section class="p-card warn" aria-label="Late payment clause">
<strong>Late payment clause</strong>
<p>If rent is not received by the <span data-bind="dueDay"></span>, a fine of <span data-bind="feePct"></span> of the month's rent is added to the balance.</p>
</section>
<section class="p-card" aria-label="Signed document">
<div><strong>Lease agreement (PDF)</strong><div class="muted">Signed by both parties. Stored privately, visible only to you and CFT.</div></div>
<div class="tiles">
<button class="btn btn-ghost small" type="button" disabled>View</button>
<button class="btn btn-ghost small" type="button" disabled>Download</button>
</div>
<p class="p-sub">Disabled in the prototype: real contracts must never be stored in this public website folder.</p>
</section>
<section class="p-card" aria-label="Renewal">
<p><strong>Ends in <span data-bind="daysLeft"></span> days.</strong> <span class="muted">Tell us early if you want to stay.</span></p>
<a class="btn btn-gold block" data-wa-chat href="https://wa.me/250788750184" target="_blank" rel="noopener">Request renewal on WhatsApp</a>
</section>'''
write("contract.html", shell("My contract", "contract.html", contract_body))

# ---------------------------------------------------------------- ISSUE
issue_body = '''<h1>Report an issue</h1>
<form id="issue-form" class="p-card" novalidate>
<div class="p-field"><label for="category">What is it about?</label>
<select id="category"><option>Plumbing</option><option>Electricity</option><option>Internet</option><option>Security</option><option>Other</option></select></div>
<div class="p-field"><label for="desc">Describe the problem</label><textarea id="desc" rows="3" placeholder="For example: the kitchen tap is leaking under the sink."></textarea></div>
<div class="p-field"><span class="p-legend">Photos</span>
<div id="photo-preview" class="photos">
<label class="photo-add">Add photo<input id="photos" class="sr-only" type="file" accept="image/*" multiple></label>
</div></div>
<button class="btn btn-gold block" type="submit">Send to CFT</button>
<a id="issue-wa" class="btn btn-ghost block" href="https://wa.me/250788750184" target="_blank" rel="noopener">Send on WhatsApp instead</a>
<p class="p-sub">The WhatsApp button already works: it opens a chat with CFT with your description filled in. Attach the photos there.</p>
</form>
<h2>Your issues</h2>
<div id="issue-list" style="display:flex;flex-direction:column;gap:12px">
<div class="p-card">
<div class="p-row"><strong>Electricity: bedroom light not working</strong><span class="chip">Assigned</span></div>
<div class="track"><div class="on">Reported</div><div class="on">Assigned</div><div>Fixed</div></div>
<div class="muted">Technician visit booked. Updates also arrive on WhatsApp.</div>
</div>
</div>'''
write("issue.html", shell("Report an issue", "issue.html", issue_body))

# ---------------------------------------------------------------- ADMIN
admin_body = '''<div>
<h1><span data-bind="month"></span> <span data-bind="year"></span></h1>
<p class="p-sub">Rent, contracts and repairs across apartments and shops.</p>
</div>
<section class="kpis" aria-label="This month">
<div class="kpi"><span>Units occupied</span><b>6 of 7</b><span>Apartments and shops</span></div>
<div class="kpi"><span>Rent collected</span><b data-bind="kCollected"></b><span data-bind="kExpected"></span></div>
<div class="kpi warn"><span>Overdue</span><b data-bind="kOverdue"></b><span data-bind="kFees"></span></div>
<div class="kpi"><span>Open issues</span><b>2</b><span>1 waiting for a technician</span></div>
</section>
<div class="cols">
<section id="rent" class="p-card main" aria-label="Rent this month">
<h2>Rent this month</h2>
<div class="scroll-x">
<table class="p-table">
<thead><tr><th>Unit</th><th>Tenant</th><th class="num">Rent</th><th class="num">Late fee</th><th>Status</th><th>Action</th></tr></thead>
<tbody id="rent-roll"></tbody>
</table>
</div>
<div id="rule" class="p-card sand">
<div><strong>Late fee rule</strong><div class="muted" data-bind="ruleText"></div></div>
<div class="rule">
<div class="p-field"><label for="fee-pct">Fine (% of rent)</label><input id="fee-pct" type="number" min="0" max="100" step="0.5" value="5"></div>
<div class="p-field"><label for="due-day">Rent due on day</label><input id="due-day" type="number" min="1" max="28" value="5"></div>
</div>
<p class="p-sub">Change either number and the table recalculates every fine.</p>
</div>
</section>
<aside class="side">
<section id="issues" class="p-card" aria-label="Issues">
<h2>Issues</h2>
<div class="p-row"><div><div>Apartment 16 · Kitchen tap leak</div><small class="muted">2 photos · reported today</small></div><span class="chip late">New</span></div>
<div class="p-row"><div><div>Apartment 16 · Bedroom light</div><small class="muted">Technician booked</small></div><span class="chip">Assigned</span></div>
</section>
<section id="contracts" class="p-card" aria-label="Contracts">
<h2>Contracts</h2>
<div class="p-row"><div><div>Apartment 16 · Aline U.</div><small class="muted">Ends 31 Dec · renewal not requested</small></div><span class="chip late">Ending</span></div>
<div class="p-row"><div><div>Shop 9 · Jean K.</div><small class="muted">Sent for signature · waiting</small></div><span class="chip">Pending</span></div>
</section>
<section class="p-card" aria-label="Latest MoMo payments">
<h2>Latest MoMo payments</h2>
<div class="p-row"><span>Apartment 19 · Patrick H.</span><strong>400,000</strong></div>
<div class="p-row"><span>Apartment 13 · Eric N.</span><strong>300,000</strong></div>
<p class="p-sub">Live version: matched to tenants automatically by MTN transaction ID.</p>
</section>
</aside>
</div>'''
write("admin.html", shell("Admin", "admin.html", admin_body, nav=ADMIN_NAV, label="Admin", wide=True))
