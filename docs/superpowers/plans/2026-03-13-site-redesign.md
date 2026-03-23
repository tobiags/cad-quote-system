# Site Redesign Implementation Plan

> **For agentic workers:** REQUIRED: Use superpowers:executing-plans to implement this plan. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Transform the 3 customer-facing WordPress pages into a cohesive Industrial/Dark themed interface using WPCode CSS/PHP snippets.

**Architecture:** Two new WPCode snippets handle global concerns (dark CSS + header/footer injection); two existing PHP shortcode snippets are reskinned with new design tokens. No Elementor structural editing required beyond one title widget addition.

**Tech Stack:** WordPress 6.9, WPCode, JetFormBuilder, PHP 8, CSS3, Google Fonts (Space Grotesk, Inter, JetBrains Mono)

**Spec:** `docs/superpowers/specs/2026-03-13-site-redesign-design.md`

---

## Chunk 1: Global Header, Footer & Fonts

### Task 1: Verify prerequisites (already done by user)

- [ ] **Step 1.1:** Visit `https://cad.tobiasagossou.website/` — confirm the quote request form is the homepage (not a blog/archive page)
- [ ] **Step 1.2:** Skip Elementor Site Settings body background step — the CSS snippet handles it with `!important`

---

### Task 2: Create `CAD - Global Header & Footer` PHP snippet

**WPCode → Add New → PHP → Auto Insert → All Pages**

- [ ] **Step 2.1:** WPCode → Add New → Type: **PHP** → Name: `CAD - Global Header & Footer`

- [ ] **Step 2.2:** Paste this code:

```php
<?php
/**
 * CAD - Global Header & Footer
 * Injects dark header + footer. Enqueues Google Fonts.
 */

// Google Fonts
add_action( 'wp_enqueue_scripts', function () {
    wp_enqueue_style(
        'cad-fonts',
        'https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@700&family=Inter:wght@400;500&family=JetBrains+Mono:wght@700&display=swap',
        [], null
    );
} );

// Header (injected right after <body>)
add_action( 'wp_body_open', function () {
    $home_url     = home_url( '/' );
    $tracking_url = home_url( '/quote-status' );
    echo '<header id="cad-header">
        <a href="' . esc_url( $home_url ) . '" class="cad-logo">
            <span class="cad-logo-diamond">◆</span>
            <span class="cad-logo-text">CAD Quote System</span>
        </a>
        <a href="' . esc_url( $tracking_url ) . '" class="cad-header-link">Track my quote →</a>
    </header>';
} );

// Footer
add_action( 'wp_footer', function () {
    echo '<footer id="cad-footer"><p>© ' . date( 'Y' ) . ' CAD Quote System</p></footer>';
}, 100 );
```

- [ ] **Step 2.3:** Set Auto Insert → **All Pages** → Activate → **Save**

- [ ] **Step 2.4: Verify** — Visit the site, inspect page source: `<header id="cad-header">` must appear immediately after `<body>`.
  > **If not found:** the theme doesn't call `wp_body_open()`. Change the hook to `wp_head` and add `#cad-header { position: fixed; top: 0; width: 100%; }` in the CSS snippet.

---

## Chunk 2: Global Dark Theme CSS

### Task 3: Create `CAD - Global Dark Theme CSS` CSS snippet

**WPCode → Add New → CSS → Auto Insert → Header → All Pages**

- [ ] **Step 3.1:** WPCode → Add New → Type: **CSS** → Name: `CAD - Global Dark Theme CSS`
  Set: Auto Insert → Location: **Header**

- [ ] **Step 3.2:** Paste this complete CSS:

```css
/* ============================================================
   CAD Quote System — Global Dark Theme
   Spec: docs/superpowers/specs/2026-03-13-site-redesign-design.md
   ============================================================ */

/* 1. PREVENT WHITE FLASH — MUST BE FIRST */
body { background-color: #0d0d0d !important; }

/* 2. CSS CUSTOM PROPERTIES */
:root {
    --bg-base:             #0d0d0d;
    --bg-surface:          #1a1a1a;
    --bg-elevated:         #242424;
    --border:              #2e2e2e;
    --text-primary:        #f2f2f2;
    --text-muted:          #71717a;
    --accent:              #06b6d4;
    --accent-hover:        #0891b2;
    --info:                #3b82f6;
    --ready:               #8b5cf6;
    --success:             #22c55e;
    --warning:             #f59e0b;
    --error:               #ef4444;
    --msg-admin-bg:        #1e3a4a;
    --msg-admin-border:    rgba(6,182,212,0.2);
    --msg-customer-bg:     #1a2e1a;
    --msg-customer-border: rgba(34,197,94,0.2);
}

/* 3. GLOBAL RESETS */
*, *::before, *::after { box-sizing: border-box; }

html, body,
.site, #page, #content,
.site-content, .site-inner,
.elementor-section-wrap,
.elementor-section,
.elementor-container,
.elementor-row,
.e-container,
.e-con,
.e-con-inner {
    background-color: var(--bg-base) !important;
    color: var(--text-primary) !important;
}

/* Hide native WP/theme header + footer */
#masthead, .site-header,
.elementor-location-header,
.site-footer, #colophon,
.elementor-location-footer,
footer.entry-footer { display: none !important; }

/* 4. HEADER */
#cad-header {
    position: sticky;
    top: 0;
    z-index: 9999;
    height: 56px;
    background: #111111;
    border-bottom: 1px solid var(--border);
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 0 24px;
}
.cad-logo {
    display: flex;
    align-items: center;
    gap: 8px;
    text-decoration: none !important;
}
.cad-logo-diamond { color: var(--accent); font-size: 18px; line-height: 1; }
.cad-logo-text {
    font-family: 'Space Grotesk', sans-serif !important;
    font-weight: 700 !important;
    font-size: 16px !important;
    color: var(--text-primary) !important;
    letter-spacing: -0.01em;
}
.cad-header-link {
    color: var(--text-muted) !important;
    text-decoration: none !important;
    font-size: 14px;
    font-family: 'Inter', sans-serif;
    transition: color 0.15s ease;
}
.cad-header-link:hover { color: var(--accent) !important; }
@media (max-width: 480px) {
    .cad-header-link { font-size: 0; }
    .cad-header-link::after { content: '⟳'; font-size: 20px; color: var(--text-muted); }
}

/* 5. FOOTER */
#cad-footer {
    border-top: 1px solid var(--border);
    padding: 24px;
    text-align: center;
    background: var(--bg-base);
}
#cad-footer p {
    color: var(--text-muted) !important;
    font-size: 13px;
    font-family: 'Inter', sans-serif;
    margin: 0;
}

/* 6. TRANSPARENT WRAPPERS */
.elementor-widget-container,
.entry-content, .page-content {
    background-color: transparent !important;
}

/* 7. TYPOGRAPHY */
h1, h2, h3, h4, h5, h6 {
    font-family: 'Space Grotesk', sans-serif !important;
    color: var(--text-primary) !important;
}
body, p, li, span { font-family: 'Inter', sans-serif; color: var(--text-primary); }
a { color: var(--accent); }

/* 8. PAGE CONTENT WRAPPER */
.cad-page-wrap {
    max-width: 640px;
    margin: 0 auto;
    padding: 48px 24px;
}
@media (max-width: 640px) { .cad-page-wrap { padding: 32px 16px; } }

/* 9. CARD */
.cad-card {
    background: var(--bg-surface);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 24px;
    margin-bottom: 20px;
}

/* 10. BUTTONS */
.cad-btn {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    padding: 0 20px;
    height: 44px;
    border-radius: 6px;
    font-family: 'Inter', sans-serif;
    font-size: 14px;
    font-weight: 600;
    cursor: pointer;
    transition: background 0.15s ease, transform 0.15s ease, border-color 0.15s ease;
    text-decoration: none !important;
    border: 1px solid transparent;
    line-height: 1;
}
.cad-btn-primary {
    background: var(--accent) !important;
    color: #0d0d0d !important;
    border-color: var(--accent) !important;
    width: 100%;
}
.cad-btn-primary:hover {
    background: var(--accent-hover) !important;
    border-color: var(--accent-hover) !important;
    transform: translateY(-1px);
    color: #0d0d0d !important;
}
.cad-btn-success {
    background: var(--success) !important;
    color: #0d0d0d !important;
    border-color: var(--success) !important;
}
.cad-btn-success:hover { background: #16a34a !important; transform: translateY(-1px); }
.cad-btn-danger {
    background: transparent !important;
    color: var(--error) !important;
    border: 1px solid var(--error) !important;
}
.cad-btn-danger:hover { background: rgba(239,68,68,0.08) !important; }

/* 11. SHARED INPUTS */
.cad-input {
    width: 100%;
    background: var(--bg-base);
    border: 1px solid var(--border);
    border-radius: 6px;
    color: var(--text-primary);
    font-family: 'Inter', sans-serif;
    font-size: 14px;
    padding: 10px 12px;
    transition: border-color 0.15s, box-shadow 0.15s;
    outline: none;
}
.cad-input:focus {
    border-color: var(--accent);
    box-shadow: 0 0 0 2px rgba(6,182,212,0.2);
}
.cad-label {
    display: block;
    font-size: 12px;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: #a1a1aa;
    margin-bottom: 6px;
    font-family: 'Inter', sans-serif;
}

/* 12. STATUS BADGES */
.cad-badge {
    display: inline-flex;
    align-items: center;
    border-radius: 20px;
    padding: 3px 10px;
    font-size: 12px;
    font-weight: 600;
    font-family: 'Inter', sans-serif;
    letter-spacing: 0.03em;
}

/* 13. MESSAGE THREAD */
.cad-thread {
    display: flex;
    flex-direction: column;
    gap: 10px;
}
.cad-msg {
    padding: 10px 14px;
    border-radius: 8px;
    max-width: 85%;
    font-size: 14px;
    line-height: 1.5;
}
.cad-msg-admin {
    background: var(--msg-admin-bg);
    border: 1px solid var(--msg-admin-border);
    align-self: flex-start;
}
.cad-msg-customer {
    background: var(--msg-customer-bg);
    border: 1px solid var(--msg-customer-border);
    align-self: flex-end;
}
.cad-msg-meta {
    font-size: 11px;
    color: var(--text-muted);
    margin-bottom: 4px;
    font-family: 'Inter', sans-serif;
}
.cad-msg-meta strong { color: var(--text-primary); }
.cad-msg-body { color: var(--text-primary); }
.cad-no-msg { color: var(--text-muted); font-style: italic; font-size: 14px; }

/* 14. JFB FORM OVERRIDES */
.jet-form-builder { background: transparent !important; }
.jet-form-builder .jet-form-builder__fields-layout { background: transparent !important; }

/* Labels */
.jet-form-builder label,
.jet-form-builder .field-type-text label,
.jet-form-builder .field-type-email label,
.jet-form-builder .field-type-tel label,
.jet-form-builder .field-type-wysiwyg label,
.jet-form-builder .field-type-media-field label {
    color: #a1a1aa !important;
    font-size: 12px !important;
    text-transform: uppercase !important;
    letter-spacing: 0.05em !important;
    font-family: 'Inter', sans-serif !important;
    margin-bottom: 6px !important;
    display: block !important;
    font-weight: 500 !important;
}

/* Text inputs */
.jet-form-builder input[type="text"],
.jet-form-builder input[type="email"],
.jet-form-builder input[type="tel"],
.jet-form-builder input[type="number"],
.jet-form-builder input[type="url"] {
    background-color: var(--bg-base) !important;
    border: 1px solid var(--border) !important;
    border-radius: 6px !important;
    color: var(--text-primary) !important;
    height: 44px !important;
    padding: 0 12px !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 14px !important;
    width: 100% !important;
    transition: border-color 0.15s, box-shadow 0.15s !important;
    outline: none !important;
}
.jet-form-builder input[type="text"]:focus,
.jet-form-builder input[type="email"]:focus,
.jet-form-builder input[type="tel"]:focus {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 2px rgba(6,182,212,0.2) !important;
}

/* Placeholders */
.jet-form-builder input::placeholder,
.jet-form-builder textarea::placeholder { color: var(--text-muted) !important; opacity: 1 !important; }

/* Textarea */
.jet-form-builder textarea {
    background-color: var(--bg-base) !important;
    border: 1px solid var(--border) !important;
    border-radius: 6px !important;
    color: var(--text-primary) !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 14px !important;
    min-height: 120px !important;
    padding: 10px 12px !important;
    resize: vertical !important;
    width: 100% !important;
}
.jet-form-builder textarea:focus {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 2px rgba(6,182,212,0.2) !important;
    outline: none !important;
}

/* WYSIWYG toolbar */
.mce-panel, .mce-top-part, .mce-toolbar, .mce-container, .mce-stack-layout, .mce-btn-group {
    background-color: var(--bg-surface) !important;
    border-color: var(--border) !important;
}
.mce-btn, .mce-btn button {
    background-color: var(--bg-surface) !important;
    border-color: var(--border) !important;
    color: var(--text-primary) !important;
}
.mce-ico { color: var(--text-primary) !important; filter: invert(1); }
.mce-edit-area { border-color: var(--border) !important; }
.wp-editor-tools, #ed_toolbar, .quicktags-toolbar {
    background: var(--bg-surface) !important;
    border-color: var(--border) !important;
}
.qt-dfw, .ed_button {
    background: var(--bg-elevated) !important;
    color: var(--text-primary) !important;
    border-color: var(--border) !important;
}
.wp-editor-tabs button {
    background: var(--bg-elevated) !important;
    color: var(--text-muted) !important;
    border-color: var(--border) !important;
}
.wp-editor-tabs button.active, .wp-editor-tabs button:hover {
    background: var(--bg-surface) !important;
    color: var(--text-primary) !important;
}

/* File upload zone */
.jet-form-builder .field-type-media-field,
.jet-form-builder .field-type-media-field .jet-form-builder__field-wrap {
    border: 2px dashed rgba(6,182,212,0.35) !important;
    border-radius: 8px !important;
    background: #111111 !important;
    padding: 24px !important;
    text-align: center !important;
    cursor: pointer !important;
    transition: border-color 0.15s, background 0.15s !important;
    color: var(--text-primary) !important;
}
.jet-form-builder .field-type-media-field:hover,
.jet-form-builder .field-type-media-field .jet-form-builder__field-wrap:hover {
    border-color: var(--accent) !important;
    background: rgba(6,182,212,0.04) !important;
}
.jet-form-builder input[type="file"] { color: var(--text-muted) !important; }

/* Submit button */
.jet-form-builder button[type="submit"],
.jet-form-builder .submit-field button,
.jet-form-builder .jet-form-builder__action-button,
.jet-form-builder .action-button {
    width: 100% !important;
    background-color: var(--accent) !important;
    color: #0d0d0d !important;
    font-weight: 700 !important;
    font-size: 15px !important;
    height: 48px !important;
    border-radius: 6px !important;
    border: none !important;
    cursor: pointer !important;
    font-family: 'Inter', sans-serif !important;
    transition: background 0.15s, transform 0.15s !important;
    margin-top: 8px !important;
    letter-spacing: 0.01em !important;
}
.jet-form-builder button[type="submit"]:hover {
    background-color: var(--accent-hover) !important;
    transform: translateY(-1px) !important;
}

/* Error messages */
.jet-form-builder .jet-form-builder__field-message { color: var(--error) !important; font-size: 12px !important; margin-top: 4px !important; }

/* Field spacing */
.jet-form-builder .jet-form-builder__fields-layout > * { margin-bottom: 20px !important; }

/* Form card wrap */
.jet-form-builder .jet-form-builder__form {
    background: var(--bg-surface) !important;
    border: 1px solid var(--border) !important;
    border-radius: 12px !important;
    padding: 32px !important;
}

/* 15. ANIMATIONS */
@keyframes fadeInScale {
    from { opacity: 0; transform: scale(0.7); }
    to   { opacity: 1; transform: scale(1); }
}
@keyframes pulse-dot {
    0%, 100% { box-shadow: 0 0 0 0 rgba(6,182,212,0.4); }
    50%       { box-shadow: 0 0 0 6px rgba(6,182,212,0); }
}

/* 16. RESPONSIVE */
@media (max-width: 640px) {
    .cad-card { padding: 16px; }
    .cad-btn  { height: 40px; font-size: 13px; }
}
```

- [ ] **Step 3.3:** Auto Insert → Location: **Header** → All Pages → Activate → **Save**

- [ ] **Step 3.4: Verify** — Visit the site:
  - Background is dark `#0d0d0d` ✓
  - `◆ CAD Quote System` header visible and sticky ✓
  - No white flash on load ✓
  - Form inputs styled dark with cyan focus ✓

---

## Chunk 3: Form Page Title

### Task 4: Add "Get a Quote" title to form page in Elementor

The form page needs a title and subtitle above the JFB form.

- [ ] **Step 4.1:** WP Admin → Pages → `cad-quote-request` → **Edit with Elementor**

- [ ] **Step 4.2:** In Elementor, above the JFB Form widget, add a **Heading** widget:
  - Title: `Get a Quote`
  - Tag: H1
  - Style → Typography → Font: `Space Grotesk`, Size: `32px`, Weight: `700`
  - Style → Text Color: `#f2f2f2`

- [ ] **Step 4.3:** Below the heading (still above the form), add a **Text Editor** widget:
  - Content: `Upload your CAD file and we'll get back to you within 24h.`
  - Style → Typography: Inter, 15px
  - Style → Text Color: `#71717a`
  - Advanced → Margin Bottom: `8px`

- [ ] **Step 4.4:** Update (Publish) the page

- [ ] **Step 4.5: Verify** — Visit `https://cad.tobiasagossou.website/` — "Get a Quote" heading appears above the dark-styled form ✓

---

## Chunk 4: Quote Submitted Page Reskin

### Task 5: Update `CAD - Page Quote Submitted`

- [ ] **Step 5.1:** WPCode → find `CAD - Page Quote Submitted` → Edit

- [ ] **Step 5.2:** Replace the entire content with:

```php
<?php
/**
 * CAD - Page Quote Submitted
 * URL: /quote-submitted?pid={post_id}
 * Spec: docs/superpowers/specs/2026-03-13-site-redesign-design.md
 */
add_shortcode( 'cad_quote_submitted', function () {
    $pid = isset( $_GET['pid'] ) ? intval( $_GET['pid'] ) : 0;

    // Security: verify valid jfb_quote post
    if ( ! $pid || get_post_type( $pid ) !== 'jfb_quote' ) {
        return '<div class="cad-page-wrap"><div class="cad-card" style="text-align:center;">
            <p style="color:var(--text-muted);">Invalid or missing quote reference.</p>
            <a href="' . esc_url( home_url( '/' ) ) . '" class="cad-btn cad-btn-primary" style="display:inline-flex;margin-top:12px;width:auto;padding:0 20px;">← Submit a new quote</a>
        </div></div>';
    }

    $quote_number = get_post_meta( $pid, '_quote_number', true );
    $tracking_url = home_url( '/quote-status?quote=' . urlencode( $quote_number ) );

    $steps = [
        'We review your CAD file within 24 hours',
        'We send you a price and estimated lead time',
        'You accept or reject the quote online',
    ];

    ob_start(); ?>
    <div class="cad-page-wrap" style="display:flex;flex-direction:column;align-items:center;text-align:center;">

        <div style="font-size:48px;color:var(--accent);line-height:1;margin-bottom:16px;animation:fadeInScale 0.4s cubic-bezier(0.34,1.56,0.64,1) both;">✦</div>

        <h1 style="font-family:'Space Grotesk',sans-serif;font-size:28px;font-weight:700;color:var(--text-primary);margin:0 0 8px;">Quote Submitted!</h1>
        <p style="color:var(--text-muted);font-size:15px;margin:0 0 32px;max-width:360px;">We've received your request and will review it shortly.</p>

        <div class="cad-card" style="width:100%;max-width:480px;text-align:left;">

            <p class="cad-label">Your Quote Reference</p>
            <p style="font-family:'JetBrains Mono',monospace;font-size:32px;font-weight:700;color:var(--accent);margin:0 0 20px;letter-spacing:0.02em;">
                <?= esc_html( $quote_number ) ?>
            </p>

            <hr style="border:none;border-top:1px solid var(--border);margin:0 0 20px;">

            <p style="font-size:13px;font-weight:600;color:var(--text-primary);text-transform:uppercase;letter-spacing:0.05em;margin:0 0 14px;">What happens next?</p>

            <?php foreach ( $steps as $i => $step ) : ?>
            <div style="display:flex;align-items:flex-start;gap:12px;margin-bottom:10px;">
                <span style="min-width:22px;height:22px;background:rgba(6,182,212,0.15);border:1px solid rgba(6,182,212,0.3);border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:11px;font-weight:700;color:var(--accent);font-family:'Inter',sans-serif;">
                    <?= $i + 1 ?>
                </span>
                <span style="color:var(--text-muted);font-size:14px;line-height:1.5;"><?= esc_html( $step ) ?></span>
            </div>
            <?php endforeach; ?>

            <a href="<?= esc_url( $tracking_url ) ?>" class="cad-btn cad-btn-primary" style="display:flex;margin-top:24px;height:48px;font-size:15px;">
                Track your quote status →
            </a>

        </div>
    </div>
    <?php return ob_get_clean();
} );
```

- [ ] **Step 5.3:** Save → Activate

- [ ] **Step 5.4: Verify** — Navigate to `/quote-submitted?pid={valid_post_id}` (use a real post ID from WP Admin → Quotes):
  - `✦` animates in with `fadeInScale` ✓
  - Quote number renders in JetBrains Mono cyan 32px ✓
  - 3 numbered steps with cyan circles ✓
  - "Track your quote status →" cyan button ✓

---

## Chunk 5: Quote Status Page Reskin

### Task 6: Update `CAD - Page Quote Status`

- [ ] **Step 6.1:** WPCode → find `CAD - Page Quote Status` → Edit

- [ ] **Step 6.2:** Replace the entire content with:

```php
<?php
/**
 * CAD - Page Quote Status
 * URL: /quote-status?quote=Q-XXXX
 * Spec: docs/superpowers/specs/2026-03-13-site-redesign-design.md
 */
add_shortcode( 'cad_quote_status', function () {
    $quote_number = isset( $_GET['quote'] ) ? sanitize_text_field( $_GET['quote'] ) : '';

    // --- EMPTY STATE ---
    if ( ! $quote_number ) {
        ob_start(); ?>
        <div class="cad-page-wrap">
            <h1 style="font-size:28px;margin-bottom:8px;">Track Your Quote</h1>
            <p style="color:var(--text-muted);margin-bottom:28px;">Enter your quote number to check the status of your request.</p>
            <form method="get" action="" style="display:flex;gap:10px;flex-wrap:wrap;">
                <input type="text" name="quote" class="cad-input" placeholder="e.g. Q-0001" required style="flex:1;min-width:180px;">
                <button type="submit" class="cad-btn cad-btn-primary" style="width:auto;padding:0 24px;">Track Quote →</button>
            </form>
        </div>
        <?php return ob_get_clean();
    }

    // --- FIND QUOTE ---
    $posts = get_posts( [
        'post_type'      => 'jfb_quote',
        'post_status'    => [ 'pending', 'reviewing', 'ready', 'accepted', 'rejected' ],
        'meta_key'       => '_quote_number',
        'meta_value'     => $quote_number,
        'posts_per_page' => 1,
        'no_found_rows'  => true,
    ] );

    if ( empty( $posts ) ) {
        return '<div class="cad-page-wrap"><div class="cad-card" style="text-align:center;">
            <p>Quote <strong>' . esc_html( $quote_number ) . '</strong> not found.</p>
            <a href="' . esc_url( remove_query_arg( 'quote' ) ) . '" class="cad-btn cad-btn-primary" style="display:inline-flex;margin-top:12px;width:auto;padding:0 20px;">← Search again</a>
        </div></div>';
    }

    $post   = $posts[0];
    $pid    = $post->ID;
    $status = get_post_status( $pid );

    $price       = get_post_meta( $pid, '_quote_price', true );
    $price_notes = get_post_meta( $pid, '_quote_price_notes', true );
    $lead_time   = get_post_meta( $pid, '_quote_lead_time', true );
    $proof       = get_post_meta( $pid, '_proof_of_process', true );

    // Status config: label, hex color, rgb values
    $status_cfg = [
        'pending'   => [ 'Pending Review', '#f59e0b', '245,158,11' ],
        'reviewing' => [ 'Under Review',   '#3b82f6', '59,130,246' ],
        'ready'     => [ 'Quote Ready',    '#8b5cf6', '139,92,246' ],
        'accepted'  => [ 'Accepted',       '#22c55e', '34,197,94' ],
        'rejected'  => [ 'Rejected',       '#ef4444', '239,68,68' ],
    ];
    $s_label = $status_cfg[ $status ][0] ?? ucfirst( $status );
    $s_color = $status_cfg[ $status ][1] ?? '#71717a';
    $s_rgb   = $status_cfg[ $status ][2] ?? '113,113,122';

    // Timeline
    $all_steps  = [ 'pending' => 'Submitted', 'reviewing' => 'Reviewing', 'ready' => 'Quote Ready' ];
    if ( $status === 'accepted' ) $all_steps['accepted'] = 'Accepted';
    if ( $status === 'rejected' ) $all_steps['rejected'] = 'Rejected';
    $step_keys  = array_keys( $all_steps );
    $status_idx = (int) array_search( $status, $step_keys );
    $step_count = count( $step_keys );

    $nonce_dec  = wp_create_nonce( 'cad_decision' );
    $nonce_rep  = wp_create_nonce( 'cad_reply' );
    $ajax_url   = admin_url( 'admin-ajax.php' );

    ob_start();
    ?>
    <div class="cad-page-wrap">

        <!-- ① QUOTE NUMBER + BADGE -->
        <div style="display:flex;align-items:center;gap:14px;flex-wrap:wrap;margin-bottom:28px;">
            <h1 style="font-family:'JetBrains Mono',monospace;font-size:28px;font-weight:700;color:var(--text-primary);margin:0;letter-spacing:0.02em;">
                <?= esc_html( $quote_number ) ?>
            </h1>
            <span class="cad-badge" style="background:rgba(<?= $s_rgb ?>,0.15);border:1px solid rgba(<?= $s_rgb ?>,0.4);color:<?= esc_attr($s_color) ?>;">
                <?= esc_html( $s_label ) ?>
            </span>
        </div>

        <!-- ② HORIZONTAL TIMELINE -->
        <div style="margin-bottom:28px;padding:0 8px;">
            <div style="position:relative;display:flex;align-items:flex-start;justify-content:space-between;">

                <?php
                // Draw connecting lines between dots
                for ( $i = 0; $i < $step_count - 1; $i++ ) :
                    $line_color = $i < $status_idx ? 'var(--accent)' : 'var(--border)';
                    $left_pct   = ( 100 / $step_count ) * ( $i + 0.5 );
                    $width_pct  = 100 / $step_count;
                ?>
                <div style="position:absolute;top:8px;left:<?= $left_pct ?>%;width:<?= $width_pct ?>%;height:2px;background:<?= $line_color ?>;z-index:0;"></div>
                <?php endfor; ?>

                <?php foreach ( $step_keys as $i => $s ) :
                    $is_done   = $i < $status_idx;
                    $is_active = $i === $status_idx;
                    $dot_bg    = ( $is_done || $is_active ) ? 'var(--accent)' : 'var(--bg-base)';
                    $dot_brd   = ( $is_done || $is_active ) ? 'var(--accent)' : 'var(--border)';
                    $dot_anim  = $is_active ? 'animation:pulse-dot 2s infinite;' : '';
                    $lbl_color = ( $is_done || $is_active ) ? 'var(--text-primary)' : 'var(--text-muted)';
                ?>
                <div style="display:flex;flex-direction:column;align-items:center;gap:8px;position:relative;z-index:1;flex:1;">
                    <div style="width:18px;height:18px;border-radius:50%;background:<?= $dot_bg ?>;border:2px solid <?= $dot_brd ?>;<?= $dot_anim ?>"></div>
                    <span style="font-size:11px;color:<?= $lbl_color ?>;text-align:center;font-family:'Inter',sans-serif;line-height:1.3;">
                        <?= esc_html( $all_steps[ $s ] ) ?>
                    </span>
                </div>
                <?php endforeach; ?>
            </div>
        </div>

        <!-- ③ QUOTE DETAILS (ready/accepted/rejected) -->
        <?php if ( in_array( $status, [ 'ready', 'accepted', 'rejected' ] ) && ( $price || $lead_time || $price_notes || $proof ) ) : ?>
        <div class="cad-card">
            <?php if ( $price ) : ?>
            <div style="display:flex;justify-content:space-between;padding:8px 0;border-bottom:1px solid var(--border);">
                <span style="color:var(--text-muted);font-size:14px;">Price</span>
                <span style="font-weight:700;color:var(--text-primary);font-size:14px;">$<?= esc_html( number_format( (float) $price, 2 ) ) ?></span>
            </div>
            <?php endif; ?>
            <?php if ( $lead_time ) : ?>
            <div style="display:flex;justify-content:space-between;padding:8px 0;<?= $price_notes ? 'border-bottom:1px solid var(--border);' : '' ?>">
                <span style="color:var(--text-muted);font-size:14px;">Lead Time</span>
                <span style="font-weight:700;color:var(--text-primary);font-size:14px;"><?= esc_html( $lead_time ) ?></span>
            </div>
            <?php endif; ?>
            <?php if ( $price_notes ) : ?>
            <div style="padding:8px 0;">
                <span style="color:var(--text-muted);font-size:13px;display:block;margin-bottom:4px;">Notes</span>
                <span style="color:var(--text-primary);font-size:14px;"><?= nl2br( esc_html( $price_notes ) ) ?></span>
            </div>
            <?php endif; ?>
            <?php if ( $proof ) : ?>
            <div style="display:flex;justify-content:space-between;padding:8px 0;border-top:1px solid var(--border);">
                <span style="color:var(--text-muted);font-size:14px;">Proof of Process</span>
                <a href="<?= esc_url( $proof ) ?>" target="_blank" style="color:var(--accent);font-size:14px;">View file →</a>
            </div>
            <?php endif; ?>
        </div>
        <?php endif; ?>

        <!-- ④ ACCEPT / REJECT -->
        <?php if ( $status === 'ready' ) : ?>
        <div class="cad-card" id="cad-decision-box">
            <p style="font-size:15px;font-weight:600;color:var(--text-primary);margin:0 0 6px;">Your quote is ready!</p>
            <p style="color:var(--text-muted);font-size:14px;margin:0 0 18px;">Please review the details above and let us know your decision.</p>
            <div style="display:flex;gap:12px;flex-wrap:wrap;">
                <button id="cad-btn-accept" class="cad-btn cad-btn-success" style="flex:1;min-width:140px;">✓ Accept Quote</button>
                <button id="cad-btn-reject" class="cad-btn cad-btn-danger" style="flex:1;min-width:140px;">✖ Reject Quote</button>
            </div>
            <div id="cad-reject-reason" style="margin-top:14px;display:none;">
                <p style="color:var(--text-muted);font-size:14px;margin:0 0 8px;">Tell us why (optional):</p>
                <textarea id="cad-reject-text" class="cad-input" rows="3" placeholder="Reason for rejection…" style="resize:vertical;"></textarea>
                <button id="cad-confirm-reject" class="cad-btn" style="margin-top:10px;background:var(--error);color:#fff;border-color:var(--error);width:auto;padding:0 20px;">Confirm Rejection</button>
            </div>
            <div id="cad-decision-status" style="margin-top:10px;font-size:14px;color:var(--text-muted);"></div>
        </div>
        <script>
        (function(){
            var btnA=document.getElementById('cad-btn-accept'),btnR=document.getElementById('cad-btn-reject'),
                rBox=document.getElementById('cad-reject-reason'),btnCR=document.getElementById('cad-confirm-reject'),
                msg=document.getElementById('cad-decision-status');
            function send(decision,reason){
                msg.textContent='Processing…';btnA.disabled=btnR.disabled=true;
                var fd=new FormData();
                fd.append('action','cad_customer_decision');fd.append('nonce','<?= esc_js($nonce_dec) ?>');
                fd.append('post_id',<?= (int)$pid ?>);fd.append('decision',decision);
                if(reason)fd.append('reason',reason);
                fetch('<?= esc_url($ajax_url) ?>',{method:'POST',body:fd})
                    .then(r=>r.json()).then(res=>{
                        if(res.success)window.location.href=res.data.redirect;
                        else{msg.textContent='Error: '+(res.data||'Try again.');btnA.disabled=btnR.disabled=false;}
                    }).catch(()=>{msg.textContent='Network error. Try again.';btnA.disabled=btnR.disabled=false;});
            }
            btnA.addEventListener('click',()=>{if(confirm('Accept this quote?'))send('accepted','');});
            btnR.addEventListener('click',()=>{rBox.style.display=rBox.style.display==='block'?'none':'block';});
            btnCR.addEventListener('click',()=>send('rejected',document.getElementById('cad-reject-text').value));
        })();
        </script>
        <?php endif; ?>

        <!-- ⑤ MESSAGE THREAD -->
        <div class="cad-card">
            <h3 style="font-family:'Space Grotesk',sans-serif;font-size:16px;font-weight:700;color:var(--text-primary);margin:0 0 16px;display:flex;align-items:center;gap:8px;">
                💬 Messages
            </h3>
            <div id="cad-thread-container" style="display:flex;flex-direction:column;gap:10px;max-height:320px;overflow-y:auto;margin-bottom:16px;padding-right:4px;">
                <?php
                if ( function_exists( 'cad_render_thread_html' ) ) {
                    echo cad_render_thread_html( $pid, 'frontend' );
                } else {
                    echo '<p class="cad-no-msg">No messages yet.</p>';
                }
                ?>
            </div>

            <?php if ( ! in_array( $status, [ 'accepted', 'rejected' ] ) ) : ?>
            <div>
                <textarea id="cad-reply-text" class="cad-input" rows="3" placeholder="Type your message here…" style="resize:vertical;margin-bottom:8px;"></textarea>
                <button id="cad-reply-btn" class="cad-btn cad-btn-primary" style="width:auto;padding:0 20px;">Send Message →</button>
                <div id="cad-reply-status" style="font-size:13px;color:var(--text-muted);margin-top:6px;"></div>
            </div>
            <script>
            (function(){
                var btn=document.getElementById('cad-reply-btn'),area=document.getElementById('cad-reply-text'),msg=document.getElementById('cad-reply-status');
                if(!btn)return;
                btn.addEventListener('click',function(){
                    var text=area.value.trim();
                    if(!text){msg.textContent='Please enter a message.';return;}
                    btn.disabled=true;msg.textContent='Sending…';
                    var fd=new FormData();
                    fd.append('action','cad_customer_reply');fd.append('nonce','<?= esc_js($nonce_rep) ?>');
                    fd.append('post_id',<?= (int)$pid ?>);fd.append('reply',text);
                    fetch('<?= esc_url($ajax_url) ?>',{method:'POST',body:fd})
                        .then(r=>r.json()).then(res=>{
                            if(res.success){area.value='';msg.textContent='Message sent!';location.reload();}
                            else{msg.textContent='Error: '+(res.data||'Try again.');btn.disabled=false;}
                        }).catch(()=>{msg.textContent='Network error. Try again.';btn.disabled=false;});
                });
            })();
            </script>
            <?php endif; ?>
        </div>

    </div>
    <?php return ob_get_clean();
} );
```

- [ ] **Step 6.3:** Save → Activate

- [ ] **Step 6.4: Full verification checklist** at `https://cad.tobiasagossou.website/quote-status`:

  **Empty state:**
  - [ ] Dark search form renders correctly
  - [ ] Cyan "Track Quote →" button visible

  **With `?quote=Q-0055` (use a real quote number):**
  - [ ] Quote number in JetBrains Mono white
  - [ ] Status badge correct color per status
  - [ ] Horizontal timeline with connected dots
  - [ ] Active step dot has pulse animation
  - [ ] Quote details card (price, lead time) visible for ready/accepted/rejected
  - [ ] Accept/Reject buttons visible ONLY when status = ready
  - [ ] Message thread shows admin/customer bubbles left/right
  - [ ] Reply form visible (hidden when accepted/rejected)

---

## Final Verification Checklist

- [ ] Homepage (`/`) → dark form with "Get a Quote" heading + styled inputs
- [ ] Header sticky on all 3 pages — `◆ CAD Quote System` + `Track my quote →` link
- [ ] `/quote-submitted?pid=XX` → animated ✦ icon + cyan quote number + 3 steps
- [ ] `/quote-status` → horizontal timeline + messages + accept/reject
- [ ] Mobile 375px → layout not broken, header link collapses
- [ ] Google Fonts loaded (Space Grotesk, Inter, JetBrains Mono visible)
- [ ] No white flash on any page load
