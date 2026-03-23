# SMTP Setup Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Configure FluentSMTP on the WordPress CAD Quote System to send emails via LWS SMTP using `contact@tobiasagossou.website`.

**Architecture:** Install FluentSMTP plugin → configure with LWS SMTP credentials → verify delivery. No code changes needed — this is pure plugin configuration.

**Tech Stack:** WordPress, FluentSMTP plugin, LWS SMTP (`mail.tobiasagossou.website:587`)

---

### Task 1: Install FluentSMTP Plugin

**Files:** None (WP Admin UI only)

**Step 1: Navigate to plugin installer**

WP Admin → Plugins → Add New → search `FluentSMTP`

**Step 2: Install and activate**

Click **Install Now** on "FluentSMTP - WP Mail SMTP, SES, Sendgrid, MailGun and More" by WPManageNinja.
Click **Activate**.

**Step 3: Verify activation**

WP Admin → Settings → FluentSMTP should appear in the menu.

---

### Task 2: Configure SMTP Connection

**Files:** None (WP Admin UI only)

**Step 1: Open FluentSMTP settings**

WP Admin → Settings → **FluentSMTP** → **Settings** tab

**Step 2: Add a sender**

Click **+ Add Sender** → choose **Other SMTP**

**Step 3: Fill in SMTP credentials**

| Field | Value |
|---|---|
| From Email | `contact@tobiasagossou.website` |
| From Name | `CAD Quote System` |
| SMTP Host | `mail.tobiasagossou.website` |
| SMTP Port | `587` |
| Encryption | `TLS` (STARTTLS) |
| Auto TLS | `Yes` |
| Authentication | `Yes` |
| SMTP Username | `contact@tobiasagossou.website` |
| SMTP Password | *(mot de passe LWS de contact@tobiasagossou.website)* |

**Step 4: Save**

Click **Save Connection Settings**.

---

### Task 3: Send Test Email

**Files:** None (WP Admin UI only)

**Step 1: Open Email Test tab**

FluentSMTP → **Email Test** tab

**Step 2: Send test**

- To: ton adresse email personnelle
- Subject: `Test SMTP CAD Quote`
- Click **Send Test Email**

**Step 3: Verify receipt**

Check inbox (and spam folder). Email should arrive from `contact@tobiasagossou.website`.

**Expected:** Email received ✅

**If connection error:** Verify password, try port `465` with `SSL` encryption instead of `587`/TLS.

---

### Task 4: Verify Quote Flow Emails

**Step 1: Submit a test quote via the form**

Go to `https://cad.tobiasagossou.website` → fill the quote form → submit

**Step 2: Check admin email**

Admin notification should arrive at the admin email configured in the main WPCode snippet.

**Step 3: Check /quote-submitted redirect**

Should land on `/quote-submitted?pid=XXX` with the quote number displayed.

**Expected:** Admin email received + redirect works ✅

---

### Notes

- LWS Mail Standard: 1200 envois/heure, 30 000/mois — largement suffisant
- SPF/DKIM/DMARC déjà configurés sur LWS → bonne délivrabilité
- Si le mot de passe `contact@tobiasagossou.website` est inconnu: LWS Panel → Gestion Mails → Actions → **Changer le mot de passe**
