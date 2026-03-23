# CAD Quote System

> A fully custom WordPress quote management platform for CNC machining & fabrication businesses — built with JetEngine, JetFormBuilder, and Elementor.

[![Live Demo](https://img.shields.io/badge/Live%20Demo-cad.tobiasagossou.website-06b6d4?style=flat-square)](https://cad.tobiasagossou.website)
[![Stack](https://img.shields.io/badge/Stack-WordPress%20%2B%20Crocoblock-black?style=flat-square)](https://crocoblock.com)

---

## Overview

A production-ready quote workflow system replacing generic contact forms and email threads. Customers submit CAD files, admins review and price them, and both parties communicate through a dedicated portal — fully automated.

**No WooCommerce. No third-party SaaS. Built entirely on WordPress.**

---

## Screenshots

| Quote Form | Admin List | Admin Editor |
|-----------|-----------|-------------|
| ![Quote Form](screenshots/01-quote-form.png) | ![Admin List](screenshots/02-admin-list.png) | ![Admin Editor](screenshots/03-admin-editor.png) |

| Customer Dashboard | Confirmation Page |
|-------------------|------------------|
| ![Dashboard](screenshots/04-customer-dashboard.png) | ![Confirmation](screenshots/05-quote-confirmation.png) |

---

## Features

### Customer Side
- **Quote submission form** — name, email, phone, project description, CAD file upload
- **Auto account creation** — WordPress user registered on form submit, email with password setup link
- **Personal dashboard** (`/my-account/`) — lists all quotes filtered by logged-in user
- **Quote status tracker** — horizontal timeline (Submitted → Reviewing → Quote Ready)
- **Messaging thread** — real-time admin ↔ customer communication per quote
- **One-click Approve / Reject** — AJAX, no page reload

### Admin Side
- **Custom post type** `jfb_quote` with 14 meta fields
- **Custom status dropdown** in post editor (Pending → Reviewing → Ready → Accepted → Rejected → In Production)
- **Production start date** — datepicker, visible to customer
- **Quote number generation** — random 6-char alphanumeric (`Q-XXXXXX`), no ambiguous characters (0/O, 1/I)
- **Automated emails** on every status transition
- **Messaging** — admin writes in meta field, customer sees in portal

### Technical
- Custom post statuses registered via WordPress `register_post_status()`
- `wp_insert_post_data` filter forces correct `post_title` and `post_author` regardless of JFB action timing
- `user_register` hook links newly created users to their existing quotes by email
- JetEngine Query Builder with dynamic "Current User ID" for dashboard filtering
- JetEngine Dynamic Visibility for conditional Approve button (only when status = `ready`)
- Transient-based email timing fix for `ready` status (fires after meta is saved)

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| CMS | WordPress 6.9 |
| Custom Fields & CPT | JetEngine 3.8 (Crocoblock) |
| Forms & User Registration | JetFormBuilder 3.5 (Crocoblock) |
| Page Builder | Elementor |
| Custom Code | WPCode (insert-headers-and-footers) |
| Email | FluentSMTP |
| Hosting | VPS via Coolify + Traefik |

---

## Status Flow

```
pending (initial)
    └── reviewing
            └── ready
                    ├── accepted
                    │       └── in_production
                    └── rejected
```

---

## Project Structure

```
snippets/          WPCode PHP/CSS snippets (custom logic)
screenshots/       UI screenshots
docs/              User guide & handoff documentation
HANDOFF_CAD_QUOTE_SYSTEM.md   Full technical handoff
```

---

## Key Technical Decisions

- **JetEngine CPT created via UI only** — programmatic registration causes 500 errors (JetEngine stores config in `wp_jet_post_types` as serialized PHP)
- **`shutdown` hook avoided** — JFB uses `wp_redirect() + exit()` which bypasses WordPress shutdown, making the hook unreliable. Solution: `wp_insert_post_data` filter (synchronous, intercepts before DB write)
- **`after-send` hook doesn't exist** in this JFB version — correct hook is `jet-form-builder/actions/after-actions`

---

## Author

**Tobias Agossou** — WordPress Developer
[Portfolio](https://tobiags.github.io/cad-quote-system) · [GitHub](https://github.com/tobiags)
