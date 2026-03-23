# Client User Manual — Design Spec (v2)

**Date:** 2026-03-14
**Format:** Word (.docx), A4, portrait, 1–2 pages
**Language:** English
**Audience:** Non-technical end users

---

## Purpose

A Quick Reference Card that gives clients everything they need to use the CAD Quote System — without any technical knowledge. Visual, scannable, printable.

---

## Document Structure

### Header
- Title: **"CAD Quote System — Quick Reference Guide"**
- URL: `cad.tobiasagossou.website`
- Subtitle: "How to request and manage your machining quotes"

---

### Steps (main body)

#### Step 1 — Submit Your Quote
**Icon:** 📋 | **URL:** `cad.tobiasagossou.website`

- Go to the website
- Fill in: your name, email address, and phone number
- Describe your project in the "Project Description" field
- Upload your CAD file — accepted formats: `.STEP`, `.STP`, `.STL`, `.DXF`, `.IGES`, `.OBJ` (max 64 MB)
- Click **"Submit Quote Request"**
- ⚠️ Wait for the confirmation screen before clicking again
- 📌 *If an error appears or the confirmation screen does not load, do not click Submit again — contact support at [admin email].*

---

#### Step 2 — Save Your Quote Reference
**Icon:** 📬

- A confirmation screen appears immediately after submitting
- Your quote reference is displayed in large text (e.g. **Q-0042**)
- **Write it down — you need it to track your quote**
- A confirmation email is sent to your inbox
- 📌 *No email? Check your spam/junk folder. Still missing? Use the tracking page — see Step 3.*

---

#### Step 3 — Track Your Quote
**Icon:** 🔍 | **URL:** `cad.tobiasagossou.website/quote-status`

- Click **"Track my quote →"** in the top-right corner of the site header
- A text box appears — enter your quote reference (e.g. `Q-0042`) and click **"Track Quote →"**
- Your current status is shown on a visual progress bar
- 💡 *Lost your reference number? Check your confirmation email.*
- 📌 *Reference not found? Double-check the number — it must match exactly (e.g. Q-0042, not q-42)*

**→ See the Status Guide below to understand what each status means.**

**Screenshot placeholder:** Tracking page with filled reference number and status timeline — approx. 10 cm wide, after this step.

---

#### Status Guide
*(Appears immediately after Step 3, as a reference box)*

| Status | Color | What it means |
|--------|-------|---------------|
| **Pending Review** | 🟡 Amber | Your quote was received — the team will review it shortly |
| **Under Review** | 🔵 Blue | The team is actively evaluating your project |
| **Quote Ready** | 🟣 Purple | A price and production time are ready — your action is needed |
| **Accepted** | 🟢 Green | You have confirmed the quote |
| **Rejected** | 🔴 Red | The quote was declined |

*Note: "Lead time" = estimated production and delivery time.*

---

#### Step 4 — Accept or Reject Your Quote
**Icon:** ✅
*(This section only appears on the tracking page when your status is "Quote Ready")*

- Review the **price** and **lead time** shown on your tracking page
- 💡 *Have a question before deciding? Use the message box (see below) before clicking Accept or Reject.*
- To confirm: click **"✓ Accept Quote"** → you'll receive a confirmation and the team will proceed
- To decline: click **"✗ Reject Quote"** → you can optionally explain why → your status updates to "Rejected"
- *Want to submit a new request after rejecting? Go back to the homepage and fill in a new quote.*

---

#### 💬 Send a Message — Available at any time
*(Presented as a callout box, NOT a numbered step — to make clear it's always available)*

A message box is visible at the bottom of your quote tracking page **at any stage of the process.**

- Type your question or comment in the box
- Click **"Send Message →"**
- The team will reply in the same conversation — refresh the page to see new replies

*Use this before, during, or after your quote to ask questions or share additional details.*

---

### Footer
- **Website:** cad.tobiasagossou.website
- **Support:** [admin contact — to be filled in]
- Tear-off note: `My Quote Reference: Q-_______`

---

## Visual Design Specifications

### Colors
- Background: White (`#FFFFFF`)
- Page headings: Dark charcoal (`#1A1A1A`)
- Step number accent / left border stripe: Cyan (`#06B6D4`)
- Step block background: Light gray (`#F5F5F5`)
- Status badge colors:
  - Pending Review: `#F59E0B` (amber)
  - Under Review: `#3B82F6` (blue)
  - Quote Ready: `#8B5CF6` (purple)
  - Accepted: `#22C55E` (green)
  - Rejected: `#EF4444` (red)

### Fonts (Word-compatible)
- Body text: Calibri 10pt, color `#1A1A1A`
- Step titles: Calibri Bold 12pt, color `#1A1A1A`
- Step numbers: Calibri Bold 20pt, color `#06B6D4`
- Quote reference examples (e.g. Q-0042): Courier New Bold 11pt, color `#06B6D4`
- Section header: Calibri Bold 14pt, color `#FFFFFF` on `#1A1A1A` background

### Step Blocks
- Each step: light gray (`#F5F5F5`) rounded rectangle, 4px left border in cyan (`#06B6D4`)
- Word fallback: Table cell with left border set to 3pt solid cyan, cell shading `#F5F5F5`

### Status Badges (Word fallback)
- Colored table cells (1 row, 3 columns: Badge | Color swatch | Description)
- Color swatch cell: filled with badge color, 1 cm wide
- Word cannot reliably render pill shapes — use table cells instead

### Screenshot Placeholders
- 2 placeholders total:
  1. **Placeholder 1** — Position: below Step 2 (confirmation screen), centered. Size: 10 cm wide × 5 cm tall. Gray fill (`#E5E5E5`). Caption below: *"Example: confirmation screen showing your Quote Reference after submitting."*
  2. **Placeholder 2** — Position: below Step 3 (tracking page), centered. Size: 10 cm wide × 6 cm tall. Gray fill (`#E5E5E5`). Caption below: *"Example: tracking page showing your current status and progress timeline."*

---

## Tone Guidelines
- Short, imperative sentences: "Go to…", "Click…", "Enter…"
- No jargon. Define any industry terms inline (e.g. "lead time")
- Reassuring callout notes (📌) for recovery paths
- Active voice throughout
