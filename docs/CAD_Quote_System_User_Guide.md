# CAD Quote System — Complete User Guide

**Version:** 1.0
**Site:** https://cad.tobiasagossou.website
**Last updated:** March 2026

---

## Table of Contents

1. [What Is This System?](#1-what-is-this-system)
2. [How the Quote Process Works (Overview)](#2-how-the-quote-process-works-overview)
3. [Accessing the Admin Panel](#3-accessing-the-admin-panel)
4. [Understanding the WordPress Dashboard](#4-understanding-the-wordpress-dashboard)
5. [The Quotes Section — Your Main Workspace](#5-the-quotes-section--your-main-workspace)
6. [Opening and Reading a Quote](#6-opening-and-reading-a-quote)
7. [The Quote Edit Page — Field by Field](#7-the-quote-edit-page--field-by-field)
8. [Changing the Quote Status](#8-changing-the-quote-status)
9. [Sending a Price Estimate to the Customer](#9-sending-a-price-estimate-to-the-customer)
10. [What the Customer Sees](#10-what-the-customer-sees)
11. [Email Notifications — Complete Reference](#11-email-notifications--complete-reference)
12. [The Five Quote Statuses Explained](#12-the-five-quote-statuses-explained)
13. [Step-by-Step: Processing a Quote from Start to Finish](#13-step-by-step-processing-a-quote-from-start-to-finish)
14. [The Customer-Facing Pages](#14-the-customer-facing-pages)
15. [WPCode Snippets — What They Are and Why Not to Touch Them](#15-wpcode-snippets--what-they-are-and-why-not-to-touch-them)
16. [Frequently Asked Questions](#16-frequently-asked-questions)
17. [Troubleshooting](#17-troubleshooting)

---

## 1. What Is This System?

The **CAD Quote System** is a web application built on WordPress that lets your customers request machining/CAD quotes online — and lets you manage, price, and respond to those quotes entirely through a web interface.

**You do not need to know how to code.** Everything is managed through simple forms and buttons.

### What the system does for you:
- Receives quote requests from customers (with their files and project description)
- Automatically assigns a unique reference number to each quote (e.g. `Q-0073`)
- Sends automatic emails at every stage of the process
- Lets you review the request, set a price, and send it to the customer
- Lets the customer accept or reject your offer — directly from their email

### What the customer experiences:
1. They fill out a form on your website
2. They receive an email confirmation with their quote reference number
3. They can track their quote status at any time via a link
4. When your estimate is ready, they receive it by email and can accept or decline

---

## 2. How the Quote Process Works (Overview)

Every quote follows this exact path:

```
Customer submits form
        ↓
   [Pending Review]  ← You receive an email notification
        ↓
   [Reviewing]       ← You start working on it (customer is notified)
        ↓
   [Ready]           ← You enter price + details, customer receives the offer
        ↓
[Accepted] or [Rejected]  ← Customer responds, you are notified
```

Each arrow represents a **status change** that you make manually in the admin panel. Each status change triggers an automatic email to the customer.

---

## 3. Accessing the Admin Panel

The admin panel is the "back office" of your website — the part customers never see, where you manage everything.

### How to log in:

1. Open your web browser (Chrome, Firefox, Edge, etc.)
2. Go to this address: **https://cad.tobiasagossou.website/wp-admin/**
3. You will see the WordPress login screen:

```
┌─────────────────────────────────┐
│           WordPress             │
│                                 │
│  Username: [________________]   │
│  Password: [________________]   │
│                                 │
│  [  Log In  ]                   │
└─────────────────────────────────┘
```

4. Enter your **username** (Tatl) and your **password**
5. Click **Log In**

> **Tip:** Bookmark this URL so you can find it quickly:
> `https://cad.tobiasagossou.website/wp-admin/`

> **If you forget your password:** Click "Lost your password?" on the login page. Enter your email address and WordPress will send you a reset link.

---

## 4. Understanding the WordPress Dashboard

After logging in, you will land on the **Dashboard** — the homepage of your admin panel.

```
┌──────────────────────────────────────────────────────────┐
│  🏠 CAD Quote System   [+ New]  [WPCode]        Howdy, Tatl │
├───────────┬──────────────────────────────────────────────┤
│ Dashboard │                                              │
│ ─────────  │   Welcome to WordPress!                    │
│ Quotes    │                                              │
│ Posts     │                                              │
│ Pages     │                                              │
│ Plugins   │                                              │
│ Settings  │                                              │
└───────────┴──────────────────────────────────────────────┘
  ↑
  LEFT SIDEBAR = Navigation menu
```

### The left sidebar — what each item means:

| Menu Item | What It Does |
|-----------|--------------|
| **Dashboard** | The homepage you see after login. Shows a summary. |
| **Quotes** | ⭐ **Your main workspace.** All customer quote requests live here. |
| **Posts** | Blog posts — you will not use this. |
| **Pages** | The pages of your website (Quote Status, Quote Submitted, etc.) |
| **Plugins** | Installed tools that power the system — do not modify. |
| **Settings** | General site settings. |
| **WPCode** | Custom code snippets that power the quote system — do not modify. |

> **Important:** For your daily work, you will spend 99% of your time in the **Quotes** section. Everything else can be ignored.

---

## 5. The Quotes Section — Your Main Workspace

### How to get there:
In the left sidebar, click **Quotes**.

You will see the **Quotes List** — a table showing all quote requests received:

```
┌────────────────────────────────────────────────────────────────────┐
│ Quotes  [Add New Quote]                                            │
├──────────────┬──────────────────┬───────────┬──────────────────────┤
│ Title        │ Status           │ Date      │ Quote #              │
├──────────────┼──────────────────┼───────────┼──────────────────────┤
│ Q-0073       │ Ready            │ Mar 3     │ Q-0073               │
│ Q-0055       │ Accepted         │ Feb 28    │ Q-0055               │
│ Q-0042       │ Reviewing        │ Feb 25    │ Q-0042               │
│ Q-0038       │ Pending Review   │ Feb 20    │ Q-0038               │
└──────────────┴──────────────────┴───────────┴──────────────────────┘
```

### Reading the list:

- **Title** — The quote reference number (e.g. Q-0073). Click it to open the quote.
- **Status** — Where this quote currently is in the process.
- **Date** — When the customer submitted the request.

### How to find a specific quote:
- **Most recent first** — quotes are sorted newest at the top.
- **Search** — Use the search box at the top right to search by quote number or customer name.
- **Filter by status** — Click a status label above the table to show only quotes with that status.

---

## 6. Opening and Reading a Quote

Click on any quote title (e.g. **Q-0073**) to open it.

You will see the **Quote Edit Page** — this is where you read the customer's request and take action.

The page has two main areas:

```
┌──────────────────────────────────┬─────────────────────┐
│                                  │                     │
│  Q-0073                          │   STATUS PANEL      │
│  Tobias AGOSSOU • email@...      │   ⏳ Pending Review  │
│  ─────────────────────────────── │   🔍 Reviewing      │
│                                  │   ✅ Ready          │
│  👤 CUSTOMER INFO                │   👍 Accepted       │
│  ─────────────────────────────── │   ❌ Rejected       │
│  Quote Number    Q-0073          │                     │
│  Customer Name   Tobias AGOSSOU  │   [💾 Save Changes] │
│  Customer Email  email@...       │                     │
│  Customer Phone  (empty)         │   ─────────────────  │
│                                  │   [Save as Pending] │
│  💰 ADMIN RESPONSE               │   [Preview]         │
│  ─────────────────────────────── │                     │
│  Quote Price     (fill this)     │                     │
│  Price Notes     (fill this)     │                     │
│  Lead Time       (fill this)     │                     │
│  Admin Message   (fill this)     │                     │
│                                  │                     │
│  ✅ CUSTOMER DECISION            │                     │
│  ─────────────────────────────── │                     │
│  Customer Response  (auto-filled)│                     │
│  Rejection Reason   (auto-filled)│                     │
│                                  │                     │
│  🔒 INTERNAL                     │                     │
│  ─────────────────────────────── │                     │
│  Internal Notes  (your notes)    │                     │
└──────────────────────────────────┴─────────────────────┘
```

---

## 7. The Quote Edit Page — Field by Field

Here is a complete explanation of every field you will see:

### 👤 Customer Info *(filled automatically by the customer)*

| Field | What It Contains |
|-------|-----------------|
| **Quote Number** | Auto-generated reference (e.g. Q-0073). Never change this. |
| **Customer Name** | The customer's full name as entered in the form. |
| **Customer Email** | The email address where all notifications are sent. |
| **Customer Phone** | The customer's phone number (may be empty if not provided). |
| **Project Description** | The customer's description of their project and requirements. Read this carefully. |
| **Uploaded File** | A button to view/download the CAD file the customer attached. |

> **How to view the uploaded file:** Click the **"Choose Media"** button next to "Uploaded File" to see the file. Alternatively, look at the URL in the field if it shows as a link.

---

### 💰 Admin Response *(you fill these in)*

These are the fields **you fill in** when you are ready to send your estimate.

| Field | What to Enter |
|-------|--------------|
| **Quote Price** | The price in euros. Enter numbers only, no symbols. Example: `1500` |
| **Price Notes** | Optional extra notes about the price. Example: `"Includes VAT"` or `"Price valid for 30 days"` |
| **Lead Time** | How long the job will take. Example: `5 business days` or `2 weeks` |
| **Message to Customer** | A personal message to include in the "Ready" email. Example: `"Thank you for your request. We are happy to offer you the following..."` |
| **Proof of Process** | Optional: attach an image or document showing your process/work. |

> **Important:** Only fill these in when you are ready to send the estimate. When you change the status to **Ready** and save, these values are included in the email automatically.

---

### ✅ Customer Decision *(filled automatically)*

| Field | What It Shows |
|-------|--------------|
| **Customer Response** | Automatically filled when the customer clicks Accept or Reject. Shows `accepted` or `rejected`. |
| **Rejection Reason** | If the customer rejected, their reason appears here (if they provided one). |

> You do not need to fill these fields. They are updated automatically.

---

### 🔒 Internal *(only visible to you)*

| Field | What to Enter |
|-------|--------------|
| **Internal Notes** | Your private notes about this quote. The customer never sees this. Use it for: production notes, supplier contacts, reminders, etc. |

---

## 8. Changing the Quote Status

The **status** is the most important action you take. It controls what the customer is told and what happens next.

### The Status Panel (right side of the screen)

On the right side of every quote edit page, you will see the status panel:

```
┌─────────────────────────┐
│  ⏳ Pending Review      │  ← highlighted = current status
│  🔍 Reviewing           │
│  ✅ Ready               │
│  👍 Accepted            │
│  ❌ Rejected            │
│                         │
│  [💾 Save Changes]      │
└─────────────────────────┘
```

### How to change the status:

1. **Click** on the status you want to move to (e.g. click "🔍 Reviewing")
2. The button becomes **highlighted** to show it is selected
3. Click **💾 Save Changes**
4. The page reloads with the new status applied
5. The customer receives an automatic email notification

> **It's that simple.** One click + Save. The system handles the email automatically.

### Rules — which transitions make sense:

| From | To | When to do it |
|------|----|---------------|
| Pending Review | Reviewing | When you open the file and start working on it |
| Reviewing | Ready | When you have calculated the price and are ready to send |
| Ready | (Accepted or Rejected) | These are set automatically by the customer, not by you |

> **Note:** You can technically set any status at any time. But follow the flow above for best results.

---

## 9. Sending a Price Estimate to the Customer

When you have reviewed the project and calculated your price, here is the exact sequence to follow:

### Step 1 — Fill in the price fields

With the quote open, scroll to the **💰 Admin Response** section and fill in:

- **Quote Price** → e.g. `2500`
- **Lead Time** → e.g. `7 business days`
- **Message to Customer** → e.g. `Hello, thank you for your request. We have reviewed your CAD files and are pleased to offer the following estimate.`
- *(Optional)* **Price Notes** → e.g. `Price includes material and finishing`

### Step 2 — Change status to Ready

In the status panel on the right:
1. Click **✅ Ready**
2. Click **💾 Save Changes**

### Step 3 — What happens automatically

The system immediately:
- Saves all the fields you filled in
- Sends the customer an email with the price, lead time, and your message
- Includes a direct link for the customer to accept or reject
- Notifies you (admin) by email that the estimate was sent

The customer email looks like this:

```
Subject: [CAD Quote System] Your Quote Q-0073 is Ready! 🎉

Hello Tobias AGOSSOU,

Your quote is ready. Here are the details:

  Quote #   : Q-0073
  Price     : €2500
  Lead Time : 7 business days

Message from us:
Hello, thank you for your request...

Please accept or reject your quote here:
https://cad.tobiasagossou.website/quote-status/?quote=Q-0073

CAD Quote System
```

---

## 10. What the Customer Sees

### After submitting the form

The customer lands on the **Quote Submitted** confirmation page:

```
┌──────────────────────────────────────────┐
│              ✓                           │
│   Quote Submitted Successfully           │
│                                          │
│  Our engineering team has received       │
│  your CAD files and will begin the       │
│  analysis process shortly.               │
│                                          │
│  QUOTE REFERENCE ID    CURRENT STATUS    │
│  ┌─────────┐           • Pending Review  │
│  │ Q-0073  │                             │
│  └─────────┘                             │
│                                          │
│  [← Back to Home]  [Go to Quote Status→] │
│                                          │
│  Estimated turnaround: ~24 hours         │
└──────────────────────────────────────────┘
```

### The Quote Status page

The customer can track their quote at any time by visiting:
`https://cad.tobiasagossou.website/quote-status?quote=Q-0073`

This page shows:

**When status is Reviewing:**
```
Q-0073                              [Under Review]

  ● ──────────── ●
Submitted     Under Review
```

**When status is Ready:**
```
Q-0073                         [Ready for Your Response]

  ● ──────────── ● ──────────── ●
Submitted    Under Review    Quote Ready

QUOTE DETAILS
Customer      Tobias AGOSSOU
Project       [their description]
Lead Time     7 business days

OUR OFFER
Price         €2,500.00
Message       Hello, thank you for your request...

YOUR RESPONSE
Please review the quote above and let us know your decision.

[✅ Accept Quote]   [❌ Decline Quote]
```

**When accepted:**
```
✅ You have accepted this quote. We will be in touch shortly.

  ● ──────────── ● ──────────── ● ──────────── ●
Submitted    Under Review    Quote Ready     Accepted
```

---

## 11. Email Notifications — Complete Reference

The system sends emails automatically. Here is every email that gets sent and when:

### Emails sent to the CUSTOMER

| Trigger | Subject | Content |
|---------|---------|---------|
| Quote submitted | `Quote Q-XXXX received — we'll be in touch!` | Confirmation + quote number + tracking link |
| Status → Reviewing | `We're reviewing your file — Q-XXXX` | Notification that work has started |
| Status → Ready | `Your Quote Q-XXXX is Ready! 🎉` | Price, lead time, message + accept/reject link |
| Customer accepts | `Quote Q-XXXX Confirmed — Thank You!` | Acceptance confirmation |

### Emails sent to YOU (admin)

| Trigger | Subject | Content |
|---------|---------|---------|
| New quote submitted | `📥 New Quote Request — Q-XXXX` | Customer name, email, link to admin edit page |
| Status → Ready | `Quote Q-XXXX — estimate sent to [Name]` | Confirmation that the estimate email was sent |
| Customer accepts | `✅ Q-XXXX ACCEPTED by [Name]` | Acceptance notification + link to admin |
| Customer rejects | `❌ Q-XXXX REJECTED by [Name]` | Rejection notification |

> **Where do admin emails go?**
> To the address configured in **Settings → General → Administration Email Address**.
> Make sure this is set to an address you check regularly.

---

## 12. The Five Quote Statuses Explained

| Status | Color | Meaning | What triggered it |
|--------|-------|---------|------------------|
| **Pending Review** | 🟡 Yellow | New quote received, not yet opened | Customer submitted the form |
| **Reviewing** | 🔵 Blue | You are actively working on the estimate | You changed the status |
| **Ready** | 🟣 Purple | Estimate sent to customer, awaiting response | You changed the status after filling in the price |
| **Accepted** | 🟢 Green | Customer accepted your offer | Customer clicked "Accept Quote" |
| **Rejected** | 🔴 Red | Customer declined your offer | Customer clicked "Decline Quote" |

---

## 13. Step-by-Step: Processing a Quote from Start to Finish

This is the complete workflow you will follow for every quote.

---

### 📥 Step 1 — A new quote arrives

**What happens automatically:**
- The system creates a new quote with a reference number (Q-XXXX)
- You receive an email: `📥 New Quote Request — Q-XXXX`
- The customer receives a confirmation email

**What you do:**
1. Click the link in your email, or go to **WP Admin → Quotes**
2. You will see the new quote at the top of the list with status **Pending Review**

---

### 🔍 Step 2 — Start reviewing

1. Click on the quote to open it
2. Read the **Project Description** carefully
3. Download and open the **Uploaded File** (the CAD file)
4. In the status panel on the right, click **🔍 Reviewing**
5. Click **💾 Save Changes**

**What happens automatically:**
- The customer receives an email telling them you have started reviewing their file

---

### 💰 Step 3 — Calculate and enter your estimate

Once you have reviewed the files and calculated your price:

1. Scroll to the **💰 Admin Response** section
2. Fill in:
   - **Quote Price** (numbers only, e.g. `1500`)
   - **Lead Time** (e.g. `5 business days`)
   - **Message to Customer** (optional but recommended — a personal touch)
   - **Price Notes** (optional, e.g. `Price includes VAT`)
3. **Do not save yet** — wait until the next step

---

### ✅ Step 4 — Send the estimate

1. In the status panel, click **✅ Ready**
2. Click **💾 Save Changes**

**What happens automatically:**
- The customer receives an email with the full estimate (price, lead time, message)
- The email includes a direct link to Accept or Reject
- You receive a confirmation email

---

### 👍 or ❌ Step 5 — Customer responds

The customer clicks "Accept Quote" or "Decline Quote" on the quote status page.

**If ACCEPTED:**
- The quote status automatically changes to **Accepted**
- You receive an email: `✅ Q-XXXX ACCEPTED by [Name]`
- The customer receives a confirmation email
- **Action required from you:** Contact the customer to confirm next steps and production timeline

**If REJECTED:**
- The quote status automatically changes to **Rejected**
- You receive an email: `❌ Q-XXXX REJECTED by [Name]`
- **Action required from you (optional):** Consider reaching out to offer an alternative

---

### 📋 Step 6 — Post-acceptance

After the customer accepts:

1. Open the quote in WP Admin
2. Use the **🔒 Internal Notes** field to add production notes
3. You can optionally upload a **Proof of Process** (photo, document) for your records

---

## 14. The Customer-Facing Pages

These are the pages customers see. You do not need to edit them — they work automatically.

### `/quote-submitted` — Confirmation Page

**URL:** `https://cad.tobiasagossou.website/quote-submitted`
**When it appears:** Immediately after the customer submits the quote request form
**What it shows:** Success message, quote reference number, current status, buttons to track or go home

### `/quote-status` — Tracking Page

**URL:** `https://cad.tobiasagossou.website/quote-status?quote=Q-XXXX`
**When it appears:** Customer clicks tracking link from any email, or from the confirmation page
**What it shows:**
- Quote reference number and current status badge
- Visual timeline of progress (Submitted → Under Review → Quote Ready → Accepted/Rejected)
- Quote details (project description, lead time)
- The offer section (price, notes, message) — only visible when status is Ready or later
- Accept/Reject buttons — only visible when status is Ready

> **The customer's tracking link is always:**
> `https://cad.tobiasagossou.website/quote-status?quote=Q-XXXX`
> (where XXXX is their quote number)

### The Quote Request Form

**This is the form customers fill out to request a quote.**
It collects: name, email, phone, project description, and file upload.
The URL for this form is on your homepage or a dedicated page you set up.

---

## 15. WPCode Snippets — What They Are and Why Not to Touch Them

**WPCode** is a plugin that stores custom PHP code which powers the entire quote system.

### Where to find them:
**WP Admin → WPCode** (or "Code Snippets" in the left sidebar)

### The snippets that power the system:

| Snippet Name | What It Does |
|-------------|--------------|
| `CAD - Custom Statuses + Quote Numbering + Emails` | Registers the 5 custom statuses, generates Q-XXXX numbers, sends all status-change emails |
| `CAD - JFB Redirect Fix` | Redirects customers to the confirmation page after form submission |
| `CAD - Page Quote Status` | Powers the customer-facing `/quote-status` page |
| `CAD - Customer Confirmation Email` | Sends the initial confirmation email after form submission |
| `CAD - Page Quote Submitted` | Powers the `/quote-submitted` confirmation page |
| `CAD - Admin Quote Edit UI` | Makes the quote edit page look clean and adds the status selector |

### ⚠️ Important rules:
- **Never deactivate** any of these snippets unless troubleshooting
- **Never delete** them
- **Do not edit** the code unless you are a developer
- If the site breaks, see [Troubleshooting](#17-troubleshooting)

---

## 16. Frequently Asked Questions

**Q: Can I change the price after sending it to the customer?**
A: Technically yes — you can edit the Quote Price field and save again. However, the customer will not automatically receive a new email. You would need to contact them manually. Best practice: get the price right before changing to "Ready".

**Q: What if the customer never responds (accepts or rejects)?**
A: The quote stays in "Ready" status indefinitely. There is no automatic expiry. You can follow up manually using the customer email shown on the quote edit page.

**Q: Can I have multiple quotes for the same customer?**
A: Yes. Each form submission creates a new, separate quote with its own reference number. There is no limit.

**Q: What if a customer loses their tracking link?**
A: Find their quote in WP Admin, copy the quote reference number (e.g. Q-0073), and send them this URL:
`https://cad.tobiasagossou.website/quote-status?quote=Q-0073`

**Q: Can I add a note for the customer without changing the status?**
A: The "Message to Customer" field is only sent in the "Ready" email. For other communication, use your regular email client to contact the customer directly using their email address shown on the quote.

**Q: What does "Internal Notes" do?**
A: It is a private field — only visible to you in the admin. Customers never see it. Use it for anything: production notes, supplier contacts, material specs, etc.

**Q: Can I delete old test quotes?**
A: Yes. In the Quotes list, hover over a quote row and click "Move to Trash". Then go to **Quotes → Trash** and permanently delete them. This is safe to do for old test entries.

**Q: The customer says they didn't receive the email. What do I do?**
A: Ask them to check their spam/junk folder first. Emails are sent from `contact@tobiasagossou.website`. They should add this address to their contacts. If emails are consistently going to spam, SMTP/deliverability improvements may be needed.

---

## 17. Troubleshooting

### Problem: I cannot log in to the admin panel

1. Make sure you are going to the correct URL: `https://cad.tobiasagossou.website/wp-admin/`
2. Double-check your username (case-sensitive) and password
3. Try "Lost your password?" to reset
4. If the site shows "Internal Server Error", contact your developer

---

### Problem: A quote is not appearing in the list

- Make sure you are on the correct page: **WP Admin → Quotes**
- Check if there is a filter applied (e.g. you are viewing only "Pending" quotes). Click **All** to see all statuses.
- The quote might have been moved to Trash accidentally. Check **Quotes → Trash**.

---

### Problem: Customer did not receive their email

1. Check the email address shown on the quote edit page — is it correct?
2. Ask the customer to check their spam/junk folder
3. Verify SMTP is working: go to **WP Admin → FluentSMTP** and run a test email
4. Check that the customer email field was filled in on the form (it should be required)

---

### Problem: The price shows empty in the "Ready" email

This happens if the price was not filled in before changing the status to Ready.
**Fix:**
1. Change the status back to **Reviewing** and save
2. Fill in all the price fields (Quote Price, Lead Time, Message)
3. Change the status to **Ready** and save again

---

### Problem: I accidentally changed the status to "Accepted" or "Rejected"

You can change the status back manually:
1. Open the quote
2. Click the correct status in the panel
3. Click **💾 Save Changes**

Note: The customer will **not** receive an extra email for this manual correction.

---

### Problem: The site shows a blank page or error after saving a quote

1. Wait 30 seconds and try refreshing the page
2. If the error persists, contact your developer
3. Do not try to fix it by editing plugins or snippets

---

### Emergency: The entire site is down

If `https://cad.tobiasagossou.website` returns an error:
1. Log into **Coolify** at `http://144.91.72.28:8000`
2. Find the WordPress container and check its status
3. If it is stopped, restart it
4. Contact your developer if the issue persists

---

## Quick Reference Card

*(Print this and keep it at your desk)*

```
┌────────────────────────────────────────────────────────┐
│              CAD QUOTE SYSTEM — QUICK REFERENCE        │
├────────────────────────────────────────────────────────┤
│  Admin Login:  cad.tobiasagossou.website/wp-admin/     │
│  Your Quotes:  WP Admin → Quotes (left sidebar)        │
├────────────────────────────────────────────────────────┤
│  WORKFLOW                                              │
│  1. New quote arrives → email notification             │
│  2. Open quote → click Reviewing → Save                │
│  3. Review files → fill price + lead time + message    │
│  4. Click Ready → Save → customer gets the offer       │
│  5. Customer accepts/rejects → you get notified        │
├────────────────────────────────────────────────────────┤
│  STATUSES                                              │
│  ⏳ Pending Review  → new, not yet opened              │
│  🔍 Reviewing       → you are working on it           │
│  ✅ Ready           → estimate sent to customer        │
│  👍 Accepted        → customer said yes               │
│  ❌ Rejected        → customer said no                │
├────────────────────────────────────────────────────────┤
│  KEY FIELDS TO FILL (before setting Ready)             │
│  • Quote Price   (numbers only, e.g. 1500)             │
│  • Lead Time     (e.g. 5 business days)                │
│  • Message to Customer (personal note)                 │
├────────────────────────────────────────────────────────┤
│  CUSTOMER TRACKING LINK                                │
│  cad.tobiasagossou.website/quote-status?quote=Q-XXXX  │
└────────────────────────────────────────────────────────┘
```

---

*End of documentation — CAD Quote System v1.0*
*For technical issues, contact your developer.*
