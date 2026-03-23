# CAD Quote System — Technical Handoff

## Environment
- **WordPress** on VPS via Coolify
- **DB**: MariaDB, container `mariadb-gk04g0o0s48k4wsso48w4c40`
- **WP root**: `/var/www/html`
- **Active plugins**: JetEngine, JetFormBuilder, insert-headers-and-footers (WPCode), Elementor, JetElements, JetBooking
- **WordPress URL**: `https://wordpress-gk04g0o0s48k4wsso48w4c40-144-91-72-28.sslip.io`

---

## What's Built & Working ✅

### 1. Custom Post Type: `jfb_quote`
- Created **manually via JetEngine UI** (not programmatic — JetEngine stores CPT config as PHP-serialized data in `wp_jet_post_types`, direct DB inserts cause fatal errors)
- Slug: `jfb_quote` | Label: Quotes | Icon: dashicons-media-text
- Admin columns: Quote #, Customer Name, Status, Date

### 2. Meta Fields (14 total, registered via JetEngine UI)
```
_quote_number         text
_customer_name        text
_customer_email       text
_customer_phone       text
_project_description  textarea
_uploaded_file        text (stores attachment URL)
_quote_price          number
_quote_price_notes    text
_quote_lead_time      text
_admin_message        textarea
_proof_of_process     text
_customer_response    text
_rejection_reason     textarea
_internal_notes       textarea
```

### 3. PHP Snippet (active via WPCode / insert-headers-and-footers plugin)
File reference: `cad-quote-snippet-v1.0.php`

**Registers 4 custom post statuses:**
```php
'reviewing', 'ready', 'accepted', 'rejected'
```
(WordPress `pending` is used as the initial status = "Pending Review")

**Auto-generates quote number** on `jet-form-builder/action/after-post-insert`:
- Format: `Q-0001` (zero-padded post ID)
- Stored in `_quote_number` meta
- Also sets post title to the quote number

**Injects status dropdown** in admin post editor via `post_submitbox_misc_actions`

**Emails on `transition_post_status`:**
| Transition | Recipients |
|---|---|
| `new` → `pending` | Customer (confirmation + tracking link) + Admin |
| `* `→ `reviewing` | Customer |
| `*` → `ready` | Customer (with price, lead time, accept/reject link) + Admin |
| `*` → `accepted` | Customer + Admin |
| `*` → `rejected` | Admin |

**Note on email trigger bug:** The `new → pending` trigger fires on `transition_post_status` but JFB inserts posts with status `pending` directly, so the hook condition `$old === 'new'` may not fire. Customer confirmation email on submission is also handled by JFB's native Send Email action (see Form below).

**Debug endpoint:** `/wp-admin/?cad_test=1`

### 4. JetFormBuilder Form (Form 1 — Quote Request)
- Imported via JetFormBuilder → Forms → Import JSON
- Displayed at page `/request-quote` via Elementor block

**Fields:**
```
customer_name        → text, required
customer_email       → email, required
customer_phone       → tel, optional
project_description  → wysiwyg/textarea, required
uploaded_file        → media, 1 file, 64MB max
```

**Post-Submit Actions (configured in JFB):**
1. **Insert/Update Post** → Creates `jfb_quote` post, status `pending`, maps all fields to meta keys (prefixed `_`)
2. **Send Email** → Admin notification with customer details + file link
3. **Save Form Record** → Archives in JFB Records

**End-to-end tested:** Quote #35 = `Q-0035` created successfully, status `pending`, auto-number working.

---

## What's NOT Built Yet ⏳

### Pages (not yet created in WordPress)
- `/quote-submitted` — Confirmation page post-form (show quote number + tracking link)
- `/quote-status` — Customer tracking portal (query by `?quote=Q-XXXX`)

### Form 2 — Accept/Reject (not yet built)
- Embedded on `/quote-status`, visible only when status = `ready`
- Hidden field: quote post ID (auto-populated)
- **Update Post Action**: changes status to `accepted` or `rejected`
- **Send Email Action x2**: notify customer + admin

### JetEngine Listing Grid (not yet configured)
- Source: `jfb_quote` CPT
- Query: single post filtered by URL param `?quote={_quote_number}`
- Dynamic visibility rules needed:
  - Show price/lead time/accept-reject block only when status = `ready`
  - Show messaging thread always

### Two-way Messaging (not yet built)
- Admin sends message from post editor → stored in `_admin_message` meta → triggers email to customer
- Customer replies via `/quote-status` form → stored as post meta or comment
- PRD requirement: lightweight thread attached to each quote post

### SMTP
- Not configured — emails fire via `wp_mail()` but VPS has no local SMTP
- To be set up client-side via FluentSMTP or WP Mail SMTP

---

## Key Technical Decisions / Lessons Learned

1. **Never programmatically register JetEngine CPTs** via hooks or direct DB insert. JetEngine's `wp_jet_post_types` table stores args as PHP-serialized arrays and the internal API has undocumented validation. Site will crash (500). Always use JetEngine UI.

2. **Quote number = `Q-` + zero-padded post ID**, generated post-insert via JFB action hook. Not a sequential counter in a separate option (would require locking).

3. **Status flow**: `pending` (initial) → `reviewing` → `ready` → `accepted` | `rejected`. WordPress native `pending` status used as "Pending Review" to avoid a 5th registration.

4. **JFB form JSON format** uses Gutenberg block serialization in `post_content`:
   ```json
   {
     "post_title": "Form Name",
     "post_content": "<!-- wp:jet-forms/text-field {\"label\":\"X\",\"name\":\"Y\"} /-->",
     "meta_input": { "_jf_args": "...", "_jf_actions": "[...]" }
   }
   ```

5. **Site recovery if snippet causes 500**: disable WPCode plugin via Coolify terminal:
   ```bash
   mv /var/www/html/wp-content/plugins/insert-headers-and-footers \
      /var/www/html/wp-content/plugins/insert-headers-and-footers-OFF
   ```

---

## PRD Reference: Next Milestones (in order)

1. **Page `/quote-submitted`** — Static confirmation page showing quote number + tracking URL
2. **Page `/quote-status`** — JetEngine Listing Grid, single quote display with dynamic visibility
3. **Form 2 (Accept/Reject)** — Embedded in `/quote-status`, Update Post action
4. **Email: customer confirmation on submit** — Verify JFB Send Email action fires correctly (vs snippet hook)
5. **Messaging thread** — Admin → customer (meta field + email) + customer reply form on `/quote-status`
6. **SMTP setup** — FluentSMTP or WP Mail SMTP
