# CAD Quote System — Site Redesign Design Spec
**Date:** 2026-03-13
**Status:** Approved
**Scope:** Full frontend redesign of all 3 customer-facing pages

---

## 1. Overview

Redesign the 3 frontend pages of the CAD Quote System WordPress site from a bare unstyled state to a cohesive Industrial/Dark aesthetic. Implementation uses CSS injection via WPCode (Approach A) combined with enhanced PHP shortcode HTML (Approach C) for the status and submitted pages.

**Pages in scope:**
1. `/cad-quote-request/` — Quote request form (becomes homepage)
2. `/quote-submitted/` — Confirmation page
3. `/quote-status/` — Quote tracking page

**Out of scope:** WordPress admin UI (already redesigned), email templates.

---

## 2. Design System

### 2.1 Color Palette

| Token | Value | Usage |
|-------|-------|-------|
| `--bg-base` | `#0d0d0d` | Page background |
| `--bg-surface` | `#1a1a1a` | Cards, inputs, sections |
| `--bg-elevated` | `#242424` | Hover states |
| `--border` | `#2e2e2e` | Borders, dividers |
| `--text-primary` | `#f2f2f2` | Headings, body text |
| `--text-muted` | `#71717a` | Placeholders, subtitles |
| `--accent` | `#06b6d4` | CTA buttons, active badges, focus rings, quote numbers |
| `--accent-hover` | `#0891b2` | Hover state on accent elements |
| `--info` | `#3b82f6` | "Reviewing" status badge only |
| `--ready` | `#8b5cf6` | "Ready" status badge only |
| `--success` | `#22c55e` | Accepted status, done steps |
| `--warning` | `#f59e0b` | Pending, reviewing status |
| `--error` | `#ef4444` | Rejected status |
| `--msg-admin-bg` | `#1e3a4a` | Admin message bubble background |
| `--msg-admin-border` | `rgba(6,182,212,0.2)` | Admin message bubble border |
| `--msg-customer-bg` | `#1a2e1a` | Customer message bubble background |
| `--msg-customer-border` | `rgba(34,197,94,0.2)` | Customer message bubble border |

> **Color migration note:** The existing shortcode PHP files use legacy inline hex values (`#0d59f2`, `#101622`, `#1e293b`, `#334155`). When reskinning these shortcodes, ALL inline color references must be replaced with the new token values above. Specifically: `#0d59f2` → `#06b6d4`, dark surface colors → `#1a1a1a`, page background → `#0d0d0d`.

### 2.2 Typography

| Use | Font | Weight | Size |
|-----|------|--------|------|
| Headings (h1–h3) | Space Grotesk | 700 | 28–32px |
| Body, labels, UI | Inter | 400/500 | 13–15px |
| Quote numbers (Q-0001) | JetBrains Mono | 700 | 28–32px |
| Captions, muted text | Inter | 400 | 12–13px |

Fonts are enqueued via `wp_enqueue_style` in a PHP WPCode snippet (not `@import` in CSS, which blocks rendering):
```php
add_action('wp_enqueue_scripts', function() {
    wp_enqueue_style('cad-fonts',
        'https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@700&family=Inter:wght@400;500&family=JetBrains+Mono:wght@700&display=swap',
        [], null
    );
});
```

### 2.3 Component Tokens

- **Border radius:** `6px` for inputs/buttons, `12px` for cards
- **Input focus:** `border-color: #06b6d4` + `box-shadow: 0 0 0 2px rgba(6,182,212,0.2)`
- **Button hover:** `background: #0891b2` + `transform: translateY(-1px)`
- **Card:** `background: #1a1a1a`, `border: 1px solid #2e2e2e`, `border-radius: 12px`, `padding: 32px`

### 2.4 Animations

**`fadeInScale` keyframe** (used on quote-submitted check icon):
```css
@keyframes fadeInScale {
    from { opacity: 0; transform: scale(0.7); }
    to   { opacity: 1; transform: scale(1); }
}
.cad-check-icon {
    animation: fadeInScale 0.4s cubic-bezier(0.34, 1.56, 0.64, 1) both;
}
```

---

## 3. Global Layout

### 3.1 Header (all pages)

- Height: 56px, `position: sticky; top: 0; z-index: 1000`
- Background: `#111111`, border-bottom: `1px solid #2e2e2e`
- Left: `◆ CAD Quote System` — `◆` in cyan `#06b6d4`, text in Space Grotesk 600 white
- Right: `Track my quote →` — muted text, hover → cyan `#06b6d4`
- Mobile (≤480px): right link collapses to icon `⟳` only, tooltip on hover

**Injection method:** `wp_body_open` hook in a WPCode PHP snippet.

> **Dependency note:** `wp_body_open` requires the active theme to call `wp_body_open()` in its template. If the hook does not fire, fallback: add the header via `wp_head` with `position: fixed` CSS, or use the Elementor Global Widget. Verify by inspecting page source for `<div id="cad-header">` immediately after `<body>`.

### 3.2 Page Content

- Background: `#0d0d0d`
- Max-width: `640px`, centered via `margin: 0 auto`
- Padding: `48px 24px` desktop, `32px 16px` mobile (breakpoint: 640px)

> **White flash prevention:** Set `body { background-color: #0d0d0d !important; }` as the very first rule in the CSS snippet, and ensure the snippet loads in `<head>` (WPCode setting: "Auto Insert" → "Header"). Additionally set the body background in Elementor Site Settings → Body Style to `#0d0d0d` to prevent flash before WPCode loads.

> **Elementor override:** Set all 3 pages to Elementor page template **"Canvas"** (Page Settings → Page Layout → Canvas). This removes Elementor's own header/footer/sidebar wrappers and prevents layout conflicts with the WPCode-injected header and the `max-width: 640px` content rule.

### 3.3 Footer

- Single line: `© 2026 CAD Quote System`
- Color: `#71717a`, padding: `24px`, border-top: `1px solid #2e2e2e`
- Native WordPress footer hidden (`#colophon, .site-footer { display: none; }`), replaced via WPCode `wp_footer` hook

---

## 4. Page Designs

### 4.1 Quote Request Form (`/cad-quote-request/` — Homepage)

**Data source:** JetFormBuilder form (existing). No changes to form fields or JFB actions.

**Layout:**
- Page title: "Get a Quote" — Space Grotesk 32px bold white, `margin-bottom: 4px`
- Subtitle: "Upload your CAD file and we'll get back to you within 24h." — Inter 15px muted, `margin-bottom: 32px`
- Form wrapped in card (bg `#1a1a1a`, border `#2e2e2e`, radius `12px`, padding `32px`)

**Form fields:**
- Labels: Inter 13px uppercase letter-spacing 0.05em, color `#a1a1aa`
- Inputs: background `#0d0d0d`, border `1px solid #2e2e2e`, text `#f2f2f2`, radius `6px`, height `44px`, padding `0 12px`
- Textarea (Project Description): same, min-height `120px`, resize vertical
- JFB rich text toolbar: dark bg `#1a1a1a`, white icons, border-bottom `#2e2e2e`

**File upload zone:**
- Container: `border: 2px dashed rgba(6,182,212,0.35)`, background `#111111`, border-radius `8px`, padding `32px`, text-align center
- Content: upload icon `↑` (24px cyan), "Drop your CAD file or click to browse" (white 14px), "Max 64 MB" (muted 12px)
- Hover state: `border-color: #06b6d4` (full opacity), background `rgba(6,182,212,0.04)`

**Submit button:**
- Full width, background `#06b6d4`, color `#0d0d0d`, font-weight 700, height `48px`, radius `6px`
- Text: "Submit Quote Request →"
- Hover: `background: #0891b2`, `transform: translateY(-1px)`, `transition: all 0.15s ease`

---

### 4.2 Quote Submitted (`/quote-submitted/`)

**Data source:** URL parameter `?pid={post_id}` (integer). Shortcode reads `get_post_meta($pid, '_quote_number', true)` to get the quote number. If `$pid` is missing or invalid, show an error message.

CTA button links to: `/quote-status?quote={_quote_number}`

**Layout (centered card, max-width 480px):**

1. **Check icon** — `✦` character, 48px, color `#06b6d4`, with `fadeInScale` animation (see Section 2.4), `margin-bottom: 16px`
2. **h1** — "Quote Submitted!" — Space Grotesk 28px bold white
3. **Subtitle** — "We've received your request and will review it shortly." — Inter 15px muted
4. **Card** containing:
   - Label: "Your Quote Reference" — Inter 12px uppercase muted
   - Quote number: JetBrains Mono 32px `#06b6d4` — the first moment the customer sees their number
   - Divider `#2e2e2e`
   - **"What happens next?"** section:
     - ① We review your CAD file within 24 hours
     - ② We send you a price and estimated lead time
     - ③ You accept or reject the quote online
     - Step numbers styled in cyan `#06b6d4`, text in muted Inter 14px
   - Full-width CTA button: "Track your quote status →" (same cyan button style)

---

### 4.3 Quote Status (`/quote-status/`)

**Data source:** URL parameter `?quote={quote_number}` (string, e.g. `Q-0055`). Shortcode queries `get_posts()` filtering by `_quote_number` meta across statuses `['pending','reviewing','ready','accepted','rejected']`.

#### Empty state (no `?quote=` param)

Plain HTML `<form method="GET" action="">`:
- Label: "Enter your quote number" (muted, 13px uppercase)
- `<input type="text" name="quote" placeholder="e.g. Q-0001" required>`
- Submit button: "Track Quote →" (cyan, inline with input)
- Empty submit error: "Please enter a quote number." (shown via HTML5 `required`)

#### Quote found — components

**1. Quote number + status badge**
- Number: JetBrains Mono 28px bold white
- Badge (pill): per-status background + border color:
  - `pending` → warning amber `#f59e0b`
  - `reviewing` → info blue `#3b82f6`
  - `ready` → purple `#8b5cf6`
  - `accepted` → success green `#22c55e`
  - `rejected` → error red `#ef4444`
- Badge style: `background: rgba({color},0.15)`, `border: 1px solid rgba({color},0.4)`, `color: {color}`, `border-radius: 20px`, `padding: 3px 10px`, `font-size: 12px`

**2. Timeline (horizontal)**

> **Note:** This is a structural change from the existing vertical list. New markup required.

Horizontal bar with 4 connected dots:
- Completed steps: cyan filled dot `●` + solid cyan connecting line
- Active step: cyan filled dot + `box-shadow: 0 0 8px #06b6d4` pulse animation
- Future steps: `#2e2e2e` empty dot + dashed line
- Step labels below each dot in Inter 11px

CSS pulse animation:
```css
@keyframes pulse-dot {
    0%, 100% { box-shadow: 0 0 0 0 rgba(6,182,212,0.4); }
    50%       { box-shadow: 0 0 0 6px rgba(6,182,212,0); }
}
```

**3. Quote details card** (shown for `ready`, `accepted`, `rejected`)
- Rows: Price, Lead Time, Notes — label left muted, value right bold white
- Separated by `border-bottom: 1px solid #2e2e2e`

**4. Accept / Reject section** (shown only when status = `ready`)
- Accept: full cyan button "✓ Accept Quote" → AJAX `cad_customer_decision` action, decision=`accepted`
- Reject: transparent button, border `1px solid #ef4444`, color `#ef4444`, text "✖ Reject Quote"
- On Reject click: textarea slides down (`max-height` CSS transition) — "Tell us why (optional)"
- Rejection reason textarea: same dark input style, `name="reason"`
- Confirm Rejection button: red background `#ef4444`, text white
- **Data wiring:** rejection reason value POSTed to AJAX handler → saved to `_rejection_reason` meta via `update_post_meta()`

**5. Message Thread** (shown on all statuses)

Data source: `_message_thread` meta (JSON array). Structure per message:
```json
{ "from": "admin|customer", "text": "...", "date": "2026-03-13 15:57:00" }
```
Rendered via `cad_render_thread_html($post_id, 'frontend')` (function defined in `CAD - Messaging Thread` WPCode snippet).

- Admin bubbles: left-aligned, bg `#1e3a4a`, border `rgba(6,182,212,0.2)`, label "Support Team"
- Customer bubbles: right-aligned, bg `#1a2e1a`, border `rgba(34,197,94,0.2)`, label "You"
- Sender label + formatted date above each bubble in muted 11px

Reply form (hidden when status = `accepted` or `rejected`):
- Textarea: dark input style, placeholder "Type your message here…"
- Button: "Send Message →" (cyan)
- AJAX: `cad_customer_reply` action, nonce `cad_reply`, `post_id`, `reply`
- On success: page reloads to show updated thread

---

## 5. Implementation Plan

### 5.1 WordPress Settings (do first)

1. **Settings → Reading:** "Your homepage displays" → "A static page" → Homepage: `cad-quote-request` page
2. **All 3 pages in Elementor:** Page Settings → Page Layout → **Canvas** (removes Elementor wrapper, prevents style conflicts)
3. **Elementor Site Settings → Body Style:** Background color `#0d0d0d`

### 5.2 WPCode Snippets

| Snippet name | Type | Action | Notes |
|---|---|---|---|
| `CAD - Global Dark Theme CSS` | CSS (Auto Insert: Header) | **NEW** | All CSS variables, resets, global dark styles, input/button overrides |
| `CAD - Global Header & Footer` | PHP | **NEW** | `wp_body_open` header injection, `wp_footer` footer replacement, Google Fonts enqueue |
| `CAD - Messaging Thread` | PHP | **EXISTING** | Already contains `wp_ajax_nopriv_cad_customer_reply`, `wp_ajax_cad_customer_reply`, `wp_ajax_nopriv_cad_customer_decision`, `wp_ajax_cad_customer_decision` handlers. No changes needed. |
| `CAD - Page Quote Submitted` | PHP | **UPDATE** | Reskin HTML — replace all legacy inline colors with new tokens. Verify post type is `jfb_quote` before rendering data (security: prevents exposure on non-quote post IDs). |
| `CAD - Page Quote Status` | PHP | **UPDATE** | Reskin HTML — replace legacy colors, implement horizontal timeline, add thread + accept/reject with full styling. AJAX nonces: `cad_reply` (messaging), `cad_decision` (accept/reject). |

> All existing inline hex colors in shortcode PHP files must be migrated to new token values during the reskin.

### 5.3 CSS Snippet Loading Order

The `CAD - Global Dark Theme CSS` snippet must load in `<head>` (WPCode → Auto Insert → Header) with `body { background-color: #0d0d0d !important; }` as the first rule to prevent white flash before fonts/Elementor load.

---

## 6. Success Criteria

- [ ] All 3 pages render with dark background `#0d0d0d` and no white flash on load
- [ ] Header visible and sticky on all 3 pages, "Track my quote →" links to `/quote-status`
- [ ] Homepage set to `/cad-quote-request/` in WordPress Settings → Reading
- [ ] Form inputs show cyan focus ring (`#06b6d4` + glow) on focus
- [ ] File upload zone shows dashed cyan border, solid cyan on hover
- [ ] Submit button is full-width cyan with dark text
- [ ] Quote submitted page: quote number renders in JetBrains Mono cyan, "What happens next?" shows 3 steps
- [ ] Quote submitted page: `✦` icon animates with `fadeInScale` on page load
- [ ] Quote status page: horizontal timeline shows correct dot colors and connecting lines per status
- [ ] Quote status page: status badge renders with correct per-status color
- [ ] Quote status page: message bubbles left/right aligned with themed colors
- [ ] Quote status page: Accept/Reject buttons visible only when status = `ready`
- [ ] Quote status page: rejection reason textarea slides down on Reject click
- [ ] Quote status page: rejection reason saved to `_rejection_reason` meta on submit
- [ ] Site fully responsive on mobile (320px minimum width)
- [ ] No Elementor layout styles conflict (Canvas template set on all 3 pages)
- [ ] Google Fonts (Space Grotesk, Inter, JetBrains Mono) load correctly
