# SMTP Setup Design — CAD Quote System
Date: 2026-03-03

## Decision
Use FluentSMTP plugin with LWS email infrastructure (`contact@tobiasagossou.website`).

## Rationale
- LWS email account already exists (`contact@tobiasagossou.website`)
- SPF, DKIM, DMARC already configured and green in LWS panel
- No external service or API key required
- FluentSMTP is free, lightweight, no feature paywall

## Configuration

| Setting | Value |
|---|---|
| Plugin | FluentSMTP (wordpress.org/plugins/fluent-smtp) |
| SMTP Host | `mail.tobiasagossou.website` |
| Port | `587` (STARTTLS) |
| Auth | Username + Password |
| Username | `contact@tobiasagossou.website` |
| Password | LWS email account password |
| From Email | `contact@tobiasagossou.website` |
| From Name | `CAD Quote System` |

## Email Flows Covered
1. **New quote submitted** → admin notification (already in main WPCode snippet)
2. **Status change** → customer email (already in main WPCode snippet)
3. **JFB Send Email action** → fires on form submit (already in Form 1)

## Implementation Steps
1. Install FluentSMTP via WP Admin → Plugins → Add New
2. Configure SMTP connection (Settings → FluentSMTP)
3. Send test email to verify delivery
4. Verify admin notification fires on new quote submission
