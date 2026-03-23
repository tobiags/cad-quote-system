# Quote Pages Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Build `/quote-submitted` (confirmation post-soumission) et `/quote-status` (suivi client avec Accept/Reject) comme shortcodes PHP via WPCode.

**Architecture:** Deux shortcodes PHP (`[cad_quote_submitted]` et `[cad_quote_status]`) enregistrés dans WPCode. Chaque page WP contient uniquement le shortcode. Les données viennent du CPT `jfb_quote` via `get_post_meta()`. Accept/Reject = plain PHP avec nonce (pas JFB). Styles injectés inline via `wp_head`.

**Tech Stack:** WordPress, WPCode (insert-headers-and-footers), PHP, JetFormBuilder (Form 1 redirect uniquement), CPT `jfb_quote`

**Site URL:** `https://wordpress-gk04g0o0s48k4wsso48w4c40-144-91-72-28.sslip.io`
**WP Admin:** `/wp-admin` | **WPCode:** WP Admin → Code Snippets

---

## PRÉ-REQUIS — Vérifications avant de commencer

- [ ] WPCode plugin actif (insert-headers-and-footers)
- [ ] CPT `jfb_quote` existe avec les meta fields
- [ ] Form 1 fonctionne et crée bien des posts `jfb_quote`
- [ ] Un quote de test existe (ex: Q-0035, post ID connu)

---

## Task 1 — Configurer le Redirect de Form 1

**Où:** WP Admin → JetFormBuilder → Forms → Form 1 (Quote Request) → Modifier

**Step 1: Ajouter l'action Redirect**

Dans la liste des Post-Submit Actions de Form 1, ajouter une action **"Redirect to Page"** (ou "Redirect") après l'action Insert/Update Post.

URL de redirect :
```
/quote-submitted?pid=%inserted_post_id%
```

> **Note:** Le macro `%inserted_post_id%` est le macro JFB standard pour l'ID du post inséré.
> Si ce macro ne fonctionne pas, fallback dans Task 1b ci-dessous.

**Step 2: Sauvegarder le formulaire**

Cliquer "Update" / "Save".

**Step 3: Vérification rapide**

Soumettre un test via `/request-quote`. Observer l'URL après soumission.
- ✅ Attendu : `/quote-submitted?pid=123` (un ID numérique)
- ❌ Si URL ne change pas ou `pid` est vide → appliquer Task 1b

---

## Task 1b (Fallback) — Forcer le redirect via hook PHP

> N'exécuter que si Task 1 Step 3 échoue.

**Où:** WPCode → New Snippet → PHP Snippet

**Nom:** `CAD - JFB Redirect Fix`

```php
<?php
// Force redirect to /quote-submitted after JFB form insert
add_action(
    'jet-form-builder/action/after-post-insert',
    function( $action, $handler ) {
        $post_id = $handler->get_inserted_post_id( $action->_id );
        if ( ! $post_id ) return;

        // Only for jfb_quote posts
        if ( get_post_type( $post_id ) !== 'jfb_quote' ) return;

        $redirect = home_url( '/quote-submitted?pid=' . $post_id );
        wp_redirect( $redirect );
        exit;
    },
    10,
    2
);
```

Activer le snippet. Tester à nouveau.

---

## Task 2 — Créer la page `/quote-submitted` dans WP

**Où:** WP Admin → Pages → Add New

**Step 1: Créer la page**

- Title : `Quote Submitted`
- Slug : `quote-submitted`
- Contenu (bloc HTML ou Classic Editor) :
  ```
  [cad_quote_submitted]
  ```
- Status : Published
- Template : Default (ou Full Width si dispo)

**Step 2: Vérifier l'URL**

Aller sur `https://[site]/quote-submitted`. Doit afficher "Invalid quote reference." (normal — pas de `?pid=`).

---

## Task 3 — Snippet PHP : `[cad_quote_submitted]`

**Où:** WPCode → New Snippet → PHP Snippet

**Nom:** `CAD - Page Quote Submitted`

**Run on:** `Front End`

```php
<?php
/**
 * Shortcode [cad_quote_submitted]
 * Page de confirmation après soumission du formulaire quote.
 * URL attendue : /quote-submitted?pid=POST_ID
 */
function cad_quote_submitted_shortcode() {
    $pid = isset( $_GET['pid'] ) ? intval( $_GET['pid'] ) : 0;

    if ( ! $pid || get_post_type( $pid ) !== 'jfb_quote' ) {
        return '<p style="text-align:center;color:#9ca3af;padding:2rem;">Invalid quote reference.</p>';
    }

    $quote_number = get_post_meta( $pid, '_quote_number', true );
    $post_status  = get_post_status( $pid );

    if ( ! $quote_number ) {
        return '<p style="text-align:center;color:#9ca3af;padding:2rem;">Quote not found.</p>';
    }

    $status_labels = array(
        'pending'   => 'Pending Review',
        'reviewing' => 'Under Review',
        'ready'     => 'Ready for Review',
        'accepted'  => 'Accepted',
        'rejected'  => 'Rejected',
    );
    $status_label = isset( $status_labels[ $post_status ] ) ? $status_labels[ $post_status ] : ucfirst( $post_status );
    $status_color = ( $post_status === 'pending' ) ? '#eab308' : '#22c55e';

    $status_url = home_url( '/quote-status?quote=' . urlencode( $quote_number ) );
    $home_url   = home_url( '/' );

    ob_start();
    ?>
    <style>
        .cad-submitted-wrap {
            max-width: 640px;
            margin: 3rem auto;
            padding: 1rem;
            font-family: -apple-system, BlinkMacSystemFont, 'Inter', sans-serif;
            text-align: center;
            color: #f1f5f9;
        }
        .cad-submitted-wrap .cad-icon {
            width: 80px;
            height: 80px;
            background: #1e293b;
            border: 2px solid #334155;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            margin: 0 auto 1.5rem;
            font-size: 2rem;
        }
        .cad-submitted-wrap h1 {
            font-size: 1.875rem;
            font-weight: 800;
            color: #f8fafc;
            margin-bottom: 0.75rem;
        }
        .cad-submitted-wrap .cad-subtitle {
            color: #94a3b8;
            font-size: 1rem;
            margin-bottom: 2rem;
            line-height: 1.6;
        }
        .cad-quote-card {
            background: #1e293b;
            border: 1px solid #334155;
            border-radius: 12px;
            padding: 1.5rem 2rem;
            display: flex;
            justify-content: space-between;
            align-items: center;
            gap: 1rem;
            margin-bottom: 2rem;
            flex-wrap: wrap;
        }
        .cad-quote-card .cad-field-label {
            font-size: 0.7rem;
            text-transform: uppercase;
            letter-spacing: 0.1em;
            color: #64748b;
            font-weight: 600;
            margin-bottom: 0.4rem;
        }
        .cad-quote-number {
            background: rgba(13, 89, 242, 0.1);
            border: 1px solid rgba(13, 89, 242, 0.3);
            color: #3b82f6;
            font-family: monospace;
            font-size: 1.25rem;
            font-weight: 700;
            padding: 0.4rem 1rem;
            border-radius: 8px;
            display: inline-block;
        }
        .cad-status-badge {
            display: inline-flex;
            align-items: center;
            gap: 0.4rem;
            padding: 0.35rem 0.85rem;
            border-radius: 999px;
            font-size: 0.85rem;
            font-weight: 600;
            border: 1px solid;
        }
        .cad-status-dot {
            width: 8px;
            height: 8px;
            border-radius: 50%;
            display: inline-block;
        }
        .cad-actions {
            display: flex;
            gap: 1rem;
            justify-content: center;
            flex-wrap: wrap;
            margin-bottom: 1.5rem;
        }
        .cad-btn {
            display: inline-flex;
            align-items: center;
            gap: 0.4rem;
            padding: 0.75rem 1.5rem;
            border-radius: 8px;
            font-size: 0.95rem;
            font-weight: 600;
            text-decoration: none;
            transition: all 0.15s;
            min-width: 180px;
            justify-content: center;
        }
        .cad-btn-secondary {
            background: #1e293b;
            border: 1px solid #334155;
            color: #e2e8f0;
        }
        .cad-btn-secondary:hover { background: #293548; color: #f8fafc; }
        .cad-btn-primary {
            background: #0d59f2;
            border: 1px solid #0d59f2;
            color: #fff;
            box-shadow: 0 4px 14px rgba(13,89,242,0.3);
        }
        .cad-btn-primary:hover { background: #0d4fd0; color: #fff; }
        .cad-hint { color: #64748b; font-size: 0.85rem; }
        .cad-hint strong { color: #94a3b8; }
    </style>

    <div class="cad-submitted-wrap">
        <div class="cad-icon">✓</div>
        <h1>Quote Submitted Successfully</h1>
        <p class="cad-subtitle">Our engineering team has received your CAD files and will begin the analysis process shortly.</p>

        <div class="cad-quote-card">
            <div style="text-align:left;">
                <div class="cad-field-label">Quote Reference ID</div>
                <span class="cad-quote-number"><?php echo esc_html( $quote_number ); ?></span>
            </div>
            <div style="text-align:right;">
                <div class="cad-field-label">Current Status</div>
                <span class="cad-status-badge" style="color:<?php echo esc_attr( $status_color ); ?>;border-color:<?php echo esc_attr( $status_color ); ?>33;background:<?php echo esc_attr( $status_color ); ?>11;">
                    <span class="cad-status-dot" style="background:<?php echo esc_attr( $status_color ); ?>;"></span>
                    <?php echo esc_html( $status_label ); ?>
                </span>
            </div>
        </div>

        <div class="cad-actions">
            <a href="<?php echo esc_url( $home_url ); ?>" class="cad-btn cad-btn-secondary">← Back to Home</a>
            <a href="<?php echo esc_url( $status_url ); ?>" class="cad-btn cad-btn-primary">Go to Quote Status →</a>
        </div>

        <p class="cad-hint">Estimated turnaround for initial review: <strong>~24 hours</strong></p>
    </div>
    <?php
    return ob_get_clean();
}
add_shortcode( 'cad_quote_submitted', 'cad_quote_submitted_shortcode' );
```

**Step 1: Activer le snippet**

**Step 2: Vérification**

Aller sur `/quote-submitted?pid=POST_ID_DUN_QUOTE_EXISTANT` (ex: le post ID du Q-0035).
- ✅ Attendu : page avec le numéro Q-XXXX, badge "Pending Review", deux boutons
- ❌ Si erreur PHP → vérifier WPCode est actif, shortcode bien dans la page

**Step 3: Tester le flow complet**

Soumettre Form 1 → vérifier redirect vers `/quote-submitted?pid=XXX` → vérifier affichage du bon numéro.

---

## Task 4 — Créer la page `/quote-status` dans WP

**Où:** WP Admin → Pages → Add New

**Step 1: Créer la page**

- Title : `Quote Status`
- Slug : `quote-status`
- Contenu :
  ```
  [cad_quote_status]
  ```
- Status : Published

**Step 2: Vérifier l'URL**

Aller sur `https://[site]/quote-status`. Doit afficher "Please provide a quote number." (normal).

---

## Task 5 — Snippet PHP : `[cad_quote_status]` (lecture seule d'abord)

**Où:** WPCode → New Snippet → PHP Snippet

**Nom:** `CAD - Page Quote Status`

**Run on:** `Front End`

```php
<?php
/**
 * Handler Accept/Reject — doit s'exécuter tôt (avant output)
 */
add_action( 'template_redirect', 'cad_handle_quote_action' );
function cad_handle_quote_action() {
    if ( ! isset( $_POST['cad_quote_action'] ) ) return;
    if ( ! wp_verify_nonce( $_POST['cad_nonce'] ?? '', 'cad_quote_action' ) ) {
        wp_die( 'Security check failed.' );
    }

    $post_id = intval( $_POST['cad_post_id'] ?? 0 );
    $action  = sanitize_text_field( $_POST['cad_quote_action'] );

    if ( ! $post_id || ! in_array( $action, array( 'accepted', 'rejected' ), true ) ) return;
    if ( get_post_type( $post_id ) !== 'jfb_quote' ) return;

    // Vérifier que le quote est bien en statut "ready"
    if ( get_post_status( $post_id ) !== 'ready' ) {
        wp_die( 'This quote is not ready for a response.' );
    }

    wp_update_post( array( 'ID' => $post_id, 'post_status' => $action ) );
    update_post_meta( $post_id, '_customer_response', $action );

    $quote_number = get_post_meta( $post_id, '_quote_number', true );
    wp_redirect( home_url( '/quote-status?quote=' . urlencode( $quote_number ) ) );
    exit;
}

/**
 * Shortcode [cad_quote_status]
 * Page de suivi client. URL attendue : /quote-status?quote=Q-XXXX
 */
function cad_quote_status_shortcode() {
    $quote_ref = isset( $_GET['quote'] ) ? sanitize_text_field( $_GET['quote'] ) : '';

    if ( ! $quote_ref ) {
        return '<p style="text-align:center;color:#9ca3af;padding:2rem;">Please provide a quote number.</p>';
    }

    // Trouver le post par _quote_number
    $posts = get_posts( array(
        'post_type'   => 'jfb_quote',
        'post_status' => array( 'pending', 'reviewing', 'ready', 'accepted', 'rejected' ),
        'meta_query'  => array(
            array(
                'key'   => '_quote_number',
                'value' => $quote_ref,
            ),
        ),
        'numberposts' => 1,
    ) );

    if ( empty( $posts ) ) {
        return '<p style="text-align:center;color:#9ca3af;padding:2rem;">Quote not found: <strong>' . esc_html( $quote_ref ) . '</strong></p>';
    }

    $post        = $posts[0];
    $post_id     = $post->ID;
    $post_status = get_post_status( $post_id );

    // Meta fields
    $quote_number   = get_post_meta( $post_id, '_quote_number', true );
    $customer_name  = get_post_meta( $post_id, '_customer_name', true );
    $description    = get_post_meta( $post_id, '_project_description', true );
    $price          = get_post_meta( $post_id, '_quote_price', true );
    $price_notes    = get_post_meta( $post_id, '_quote_price_notes', true );
    $lead_time      = get_post_meta( $post_id, '_quote_lead_time', true );
    $admin_message  = get_post_meta( $post_id, '_admin_message', true );
    $uploaded_file  = get_post_meta( $post_id, '_uploaded_file', true );

    // Labels & couleurs de statut
    $status_config = array(
        'pending'   => array( 'label' => 'Pending Review',    'color' => '#eab308' ),
        'reviewing' => array( 'label' => 'Under Review',      'color' => '#3b82f6' ),
        'ready'     => array( 'label' => 'Ready for Review',  'color' => '#22c55e' ),
        'accepted'  => array( 'label' => 'Accepted',          'color' => '#22c55e' ),
        'rejected'  => array( 'label' => 'Rejected',          'color' => '#ef4444' ),
    );
    $sc      = isset( $status_config[ $post_status ] ) ? $status_config[ $post_status ] : array( 'label' => ucfirst( $post_status ), 'color' => '#94a3b8' );
    $slabel  = $sc['label'];
    $scolor  = $sc['color'];

    ob_start();
    ?>
    <style>
        .cad-status-page {
            max-width: 860px;
            margin: 2rem auto;
            padding: 1rem;
            font-family: -apple-system, BlinkMacSystemFont, 'Inter', sans-serif;
            color: #f1f5f9;
        }
        .cad-status-header {
            display: flex;
            justify-content: space-between;
            align-items: flex-start;
            flex-wrap: wrap;
            gap: 1rem;
            border-bottom: 1px solid #1e293b;
            padding-bottom: 1.5rem;
            margin-bottom: 2rem;
        }
        .cad-status-header h1 { font-size: 2rem; font-weight: 900; color: #f8fafc; margin: 0 0 0.5rem; }
        .cad-status-badge-lg {
            display: inline-flex; align-items: center; gap: 0.4rem;
            padding: 0.25rem 0.75rem; border-radius: 999px;
            font-size: 0.8rem; font-weight: 700; border: 1px solid;
        }
        .cad-status-dot-sm {
            width: 7px; height: 7px; border-radius: 50%; display: inline-block;
        }
        .cad-cards {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
            gap: 1rem;
            margin-bottom: 2rem;
        }
        .cad-card {
            background: #1e293b;
            border: 1px solid #334155;
            border-radius: 12px;
            padding: 1.25rem;
        }
        .cad-card-label {
            font-size: 0.7rem; text-transform: uppercase;
            letter-spacing: 0.1em; color: #64748b; font-weight: 600;
            margin-bottom: 0.5rem;
        }
        .cad-card-value { font-size: 1.5rem; font-weight: 700; color: #f8fafc; }
        .cad-card-sub { font-size: 0.8rem; color: #64748b; margin-top: 0.25rem; }
        .cad-section {
            background: #1e293b;
            border: 1px solid #334155;
            border-radius: 12px;
            margin-bottom: 1.5rem;
        }
        .cad-section-header {
            padding: 1rem 1.25rem;
            border-bottom: 1px solid #334155;
            font-weight: 700; color: #f8fafc; font-size: 0.95rem;
        }
        .cad-section-body { padding: 1.25rem; }
        .cad-section-body p { color: #94a3b8; line-height: 1.7; margin: 0; }
        .cad-file-link {
            display: inline-flex; align-items: center; gap: 0.5rem;
            color: #3b82f6; text-decoration: none; font-size: 0.9rem;
            padding: 0.4rem 0.75rem; background: rgba(59,130,246,0.1);
            border: 1px solid rgba(59,130,246,0.2); border-radius: 6px;
        }
        .cad-file-link:hover { background: rgba(59,130,246,0.2); color: #60a5fa; }
        .cad-action-zone {
            display: flex; gap: 1rem; flex-wrap: wrap; padding-top: 1rem;
        }
        .cad-btn-lg {
            flex: 1; min-width: 180px; padding: 1rem; border-radius: 10px;
            font-size: 1rem; font-weight: 700; text-align: center;
            cursor: pointer; border: none; transition: all 0.15s;
        }
        .cad-btn-accept {
            background: #0d59f2; color: #fff;
            box-shadow: 0 4px 20px rgba(13,89,242,0.35);
        }
        .cad-btn-accept:hover { background: #0d4fd0; transform: translateY(-1px); }
        .cad-btn-decline {
            background: transparent; color: #94a3b8;
            border: 1px solid #334155 !important;
        }
        .cad-btn-decline:hover { border-color: #ef4444 !important; color: #ef4444; }
        .cad-response-banner {
            padding: 1.25rem; border-radius: 12px; text-align: center;
            font-weight: 700; font-size: 1.1rem; margin-bottom: 1.5rem;
        }
        .cad-info-row {
            display: flex; justify-content: space-between;
            padding: 0.6rem 0; border-bottom: 1px solid #1e293b;
            font-size: 0.875rem;
        }
        .cad-info-row:last-child { border-bottom: none; }
        .cad-info-row .cad-key { color: #64748b; }
        .cad-info-row .cad-val { color: #e2e8f0; font-weight: 500; }
    </style>

    <div class="cad-status-page">

        <!-- En-tête -->
        <div class="cad-status-header">
            <div>
                <div style="display:flex;align-items:center;gap:0.75rem;margin-bottom:0.4rem;">
                    <h1>Quote <?php echo esc_html( $quote_number ); ?></h1>
                    <span class="cad-status-badge-lg" style="color:<?php echo esc_attr($scolor);?>;border-color:<?php echo esc_attr($scolor);?>44;background:<?php echo esc_attr($scolor);?>15;">
                        <span class="cad-status-dot-sm" style="background:<?php echo esc_attr($scolor);?>;"></span>
                        <?php echo esc_html($slabel); ?>
                    </span>
                </div>
                <?php if ( $customer_name ) : ?>
                    <p style="color:#64748b;font-size:0.875rem;margin:0;">Customer: <?php echo esc_html( $customer_name ); ?></p>
                <?php endif; ?>
            </div>
        </div>

        <?php if ( in_array( $post_status, array( 'accepted', 'rejected' ), true ) ) : ?>
            <?php $is_accepted = ( $post_status === 'accepted' ); ?>
            <div class="cad-response-banner" style="background:<?php echo $is_accepted ? 'rgba(34,197,94,0.1)' : 'rgba(239,68,68,0.1)'; ?>;border:1px solid <?php echo $is_accepted ? 'rgba(34,197,94,0.3)' : 'rgba(239,68,68,0.3)'; ?>;color:<?php echo $is_accepted ? '#22c55e' : '#ef4444'; ?>;">
                <?php echo $is_accepted ? '✓ You have accepted this quote.' : '✕ You have declined this quote.'; ?>
            </div>
        <?php endif; ?>

        <?php if ( $price || $lead_time ) : ?>
        <!-- Cartes résumé (visible si statut ready, accepted, rejected) -->
        <div class="cad-cards">
            <?php if ( $price ) : ?>
            <div class="cad-card">
                <div class="cad-card-label">Total Cost</div>
                <div class="cad-card-value">$<?php echo esc_html( number_format( floatval($price), 2 ) ); ?></div>
                <?php if ( $price_notes ) : ?><div class="cad-card-sub"><?php echo esc_html( $price_notes ); ?></div><?php endif; ?>
            </div>
            <?php endif; ?>
            <?php if ( $lead_time ) : ?>
            <div class="cad-card">
                <div class="cad-card-label">Lead Time</div>
                <div class="cad-card-value"><?php echo esc_html( $lead_time ); ?></div>
            </div>
            <?php endif; ?>
        </div>
        <?php endif; ?>

        <!-- Détails du projet -->
        <?php if ( $description || $uploaded_file ) : ?>
        <div class="cad-section">
            <div class="cad-section-header">Project Details</div>
            <div class="cad-section-body">
                <?php if ( $description ) : ?>
                    <p><?php echo nl2br( esc_html( $description ) ); ?></p>
                <?php endif; ?>
                <?php if ( $uploaded_file ) : ?>
                    <p style="margin-top:1rem;">
                        <a href="<?php echo esc_url( $uploaded_file ); ?>" class="cad-file-link" target="_blank">
                            ↓ Download submitted file
                        </a>
                    </p>
                <?php endif; ?>
            </div>
        </div>
        <?php endif; ?>

        <!-- Message de l'admin -->
        <?php if ( $admin_message ) : ?>
        <div class="cad-section">
            <div class="cad-section-header">Message from Engineering Team</div>
            <div class="cad-section-body">
                <p><?php echo nl2br( esc_html( $admin_message ) ); ?></p>
            </div>
        </div>
        <?php endif; ?>

        <!-- Zone Accept / Reject (seulement si statut = ready) -->
        <?php if ( $post_status === 'ready' ) : ?>
        <div class="cad-section">
            <div class="cad-section-header">Your Response</div>
            <div class="cad-section-body">
                <p style="margin-bottom:1.25rem;">Please review the quote details above and confirm your decision.</p>
                <div class="cad-action-zone">
                    <form method="POST" style="flex:1;">
                        <?php wp_nonce_field( 'cad_quote_action', 'cad_nonce' ); ?>
                        <input type="hidden" name="cad_post_id" value="<?php echo esc_attr( $post_id ); ?>">
                        <input type="hidden" name="cad_quote_action" value="accepted">
                        <button type="submit" class="cad-btn-lg cad-btn-accept">✓ Accept Quote</button>
                    </form>
                    <form method="POST" style="flex:1;">
                        <?php wp_nonce_field( 'cad_quote_action', 'cad_nonce' ); ?>
                        <input type="hidden" name="cad_post_id" value="<?php echo esc_attr( $post_id ); ?>">
                        <input type="hidden" name="cad_quote_action" value="rejected">
                        <button type="submit" class="cad-btn-lg cad-btn-decline" style="border:1px solid #334155;">✕ Decline</button>
                    </form>
                </div>
            </div>
        </div>
        <?php endif; ?>

        <!-- Suivi statut -->
        <div class="cad-section">
            <div class="cad-section-header">Status Timeline</div>
            <div class="cad-section-body">
                <?php
                $steps = array(
                    'pending'   => 'Submitted',
                    'reviewing' => 'Under Review',
                    'ready'     => 'Quote Ready',
                    'accepted'  => 'Accepted',
                    'rejected'  => 'Rejected',
                );
                $order    = array( 'pending', 'reviewing', 'ready' );
                $is_done  = false;
                if ( in_array( $post_status, array( 'accepted', 'rejected' ), true ) ) {
                    $order[] = $post_status;
                }
                foreach ( $order as $step ) :
                    $active = ( $step === $post_status );
                    $color  = $active ? $scolor : '#334155';
                    $tcolor = $active ? '#f8fafc' : '#64748b';
                ?>
                <div class="cad-info-row">
                    <span class="cad-key"><?php echo esc_html( $steps[ $step ] ?? $step ); ?></span>
                    <?php if ( $active ) : ?>
                        <span class="cad-val" style="color:<?php echo esc_attr($scolor); ?>;">● Current</span>
                    <?php else : ?>
                        <span class="cad-val" style="color:#334155;">–</span>
                    <?php endif; ?>
                </div>
                <?php endforeach; ?>
            </div>
        </div>

    </div>
    <?php
    return ob_get_clean();
}
add_shortcode( 'cad_quote_status', 'cad_quote_status_shortcode' );
```

**Step 1: Activer le snippet**

**Step 2: Vérification — page sans paramètre**

Aller sur `/quote-status` → attendu : "Please provide a quote number."

**Step 3: Vérification — quote existant (statut pending/reviewing)**

Aller sur `/quote-status?quote=Q-0035` → attendu :
- ✅ Titre "Quote Q-0035"
- ✅ Badge statut coloré
- ✅ Section "Project Details" avec description
- ❌ Pas de cartes prix/délai (normal, pas encore renseignés)
- ❌ Pas de boutons Accept/Reject (normal, statut pas "ready")

**Step 4: Vérification — quote en statut "ready"**

Depuis WP Admin → Quotes → Q-0035 → Changer statut en "ready", renseigner `_quote_price` (ex: 1245) et `_quote_lead_time` (ex: 12-15 Days) → Sauvegarder.

Recharger `/quote-status?quote=Q-0035` → attendu :
- ✅ Cartes Total Cost et Lead Time visibles
- ✅ Boutons Accept / Decline apparaissent
- ✅ Cliquer "Accept Quote" → statut passe à "accepted", page se recharge avec banner vert

---

## Task 6 — Configurer JFB Form 1 : mettre à jour l'email de confirmation

**Contexte:** L'email de confirmation client contient déjà un "tracking link". Il faut s'assurer qu'il pointe vers `/quote-status?quote=QUOTE_NUMBER`.

**Où:** WP Admin → JetFormBuilder → Forms → Form 1 → Modifier → Action "Send Email"

Vérifier que le corps de l'email contient quelque chose comme :
```
Track your quote: [SITE_URL]/quote-status?quote=Q-XXXX
```

Si l'email est géré par le snippet PHP (transition_post_status), vérifier la fonction `cad_send_email_on_status_change` dans le snippet WPCode actif.

Trouver la ligne qui envoie l'email `new → pending` et ajouter le lien de tracking :

```php
// Dans l'email de confirmation client (new → pending) :
$body = "Your quote has been submitted.\n\n";
$body .= "Quote Number: " . $quote_number . "\n";
$body .= "Track your quote: " . home_url( '/quote-status?quote=' . $quote_number );
```

---

## Task 7 — Test du flow complet end-to-end

**Step 1: Soumettre un nouveau quote**

Aller sur `/request-quote` → remplir et soumettre le formulaire.

**Step 2: Vérifier la page de confirmation**

- ✅ Redirect vers `/quote-submitted?pid=XXX`
- ✅ Numéro Q-XXXX affiché
- ✅ Statut "Pending Review"
- ✅ Bouton "Go to Quote Status" fonctionnel

**Step 3: Vérifier la page de suivi**

- ✅ `/quote-status?quote=Q-XXXX` affiche les détails
- ✅ Statut correct

**Step 4: Simuler le workflow admin**

WP Admin → changer statut → `reviewing` → vérifier page status
WP Admin → changer statut → `ready` + renseigner prix + délai + message admin → vérifier Accept/Reject visible

**Step 5: Accepter le quote**

Cliquer "Accept Quote" → vérifier :
- ✅ Statut → `accepted`
- ✅ Banner vert "You have accepted this quote"
- ✅ Boutons Accept/Decline disparus

---

## Problèmes connus / Fallbacks

| Problème | Solution |
|---|---|
| `%inserted_post_id%` ne fonctionne pas dans le redirect JFB | Activer Task 1b (hook PHP) |
| Shortcode affiche du HTML brut | Vérifier que WPCode est bien actif et "Run on Front End" |
| `get_posts()` retourne vide | Vérifier que le meta `_quote_number` est bien enregistré sur le post de test |
| Nonce invalide sur Accept/Reject | Vérifier que `template_redirect` hook est bien déclenché avant output |
| Statut ne change pas | Vérifier que les statuts custom sont bien enregistrés (snippet PHP principal actif) |
