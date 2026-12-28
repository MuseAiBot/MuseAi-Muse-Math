# Security Policy

## Supported versions

| Version | Supported |
| --- | --- |
| 0.1.x | Yes |

Only the latest release receives security fixes.

## Reporting a vulnerability

Please report security issues privately, not in a public issue.

Use the repository's private vulnerability reporting channel
(**Security** tab → **Report a vulnerability**) so the report stays
confidential until a fix is ready.

Include:

- What the issue is and where it lives (file and line if known).
- Steps to reproduce it, with sample numbers if the issue is in the
  arithmetic.
- What impact you believe it has.

You can expect an acknowledgement, an assessment, and a fix or a clear
explanation of why no fix is needed. Please give a reasonable window to
ship a fix before disclosing the issue publicly.

## Scope notes

- `muse_math.py` uses only the Python standard library and reads no
  credentials, files, or network resources.
- The web page (`index.html`, `style.css`, `app.js`) is fully
  self-contained: no external CDN assets, no analytics, no login, and no
  data leaves the browser.
- Never include real credentials, tokens, or personal data in a report.
  Redact anything sensitive before sending.
