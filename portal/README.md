# CFT portal (prototype)

Tenant and admin screens for the planned CFT management platform, in the same
colours and fonts as the website (they reuse the tokens in `css/styles.css`).

**This is a front-end demo with sample data.** Nothing is saved, nobody is signed in,
and no money moves. All names, rents and the 5% late fee are placeholders.

| Page | What it shows |
|---|---|
| `index.html` | Sign-in for tenants (phone + one-time code) and the CFT team |
| `tenant.html` | Rent for the month, late fee as its own line, balance, shortcuts |
| `pay.html` | Paying with MTN Mobile Money: the approval steps and the receipt (simulated) |
| `contract.html` | Key contract terms, the late-payment clause, the signed PDF, renewal |
| `issue.html` | Reporting a problem with photos, and tracking it |
| `admin.html` | Rent roll with automatic fines, WhatsApp reminders, issues, contracts, MoMo payments |

## What already works

- **Late-fee calculation.** `portal.js` adds a flat percentage of the month's rent once the
  due day has passed. On the admin page, change the percentage or the due day and every
  fine recalculates.
- **WhatsApp links.** "Chat on WhatsApp", "Send on WhatsApp instead" and "Remind on WhatsApp"
  open WhatsApp with the message already written. No API needed.
- **Photo previews** on the issue form (kept in the browser only).

## Editing

Edit `build_portal.py` (page content) or `portal.js` (sample data and the fee rule), then run:

```bash
python build_portal.py
```

The existing GitHub Action only rebuilds `build.py`, so commit the regenerated `portal/*.html` yourself.

## What a live version needs

GitHub Pages serves static files only, and this repository is public. A real portal needs:

1. **A backend and database** in a **private** repository (accounts, units, contracts,
   payments, issues). Tenant records and signed contracts must never be committed here.
2. **Sign-in**: one-time code by SMS or WhatsApp for tenants, email + password for the team.
3. **MTN MoMo collections**: a merchant account and the MoMo API. The server asks MTN to
   collect, the tenant approves on their phone, MTN confirms back, the balance updates.
4. **WhatsApp Business API** (through a provider) for automatic reminders, late-fee notices
   and receipts. Until then the prefilled links above cover the manual version.
5. **Private file storage** for contract PDFs and issue photos.

Suggested order: admin rent roll and fines first, then tenant sign-in with balances and
receipts, then MoMo collection, then automated WhatsApp messages.
