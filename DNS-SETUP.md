# DNS setup for vaskor.app (GoDaddy)

GitHub Pages is on and the `CNAME` file in this repo already asks for `vaskor.app`. These
records make that resolve. Do them in this order.

## 0. First, remove GoDaddy's own records for `@`

In GoDaddy DNS management for `vaskor.app`, delete any existing "parked" A record or
domain forwarding on `@` (the root domain). If you don't, it conflicts with the A/AAAA
records below.

## 1. Add these records

| Type | Name | Value | TTL |
| --- | --- | --- | --- |
| A | @ | 185.199.108.153 | 1 hour |
| A | @ | 185.199.109.153 | 1 hour |
| A | @ | 185.199.110.153 | 1 hour |
| A | @ | 185.199.111.153 | 1 hour |
| AAAA | @ | 2606:50c0:8000::153 | 1 hour |
| AAAA | @ | 2606:50c0:8001::153 | 1 hour |
| AAAA | @ | 2606:50c0:8002::153 | 1 hour |
| AAAA | @ | 2606:50c0:8003::153 | 1 hour |
| CNAME | www | laids12.github.io | 1 hour |

These four A and four AAAA addresses are GitHub Pages' standard, fixed addresses (not
specific to this repo) — same for every GitHub Pages custom domain.

## 2. Verify domain ownership in your GitHub account (separate from the above)

This step stops anyone else claiming `vaskor.app` on GitHub Pages under a different
account. It's per-account, so only you can generate this value:

1. Go to github.com → Settings → Pages → **Verified domains**.
2. Add `vaskor.app`.
3. GitHub will show you one TXT record to add — something like:

   | Type | Name | Value |
   | --- | --- | --- |
   | TXT | `_github-pages-challenge-laids12` | *(the value GitHub shows you)* |

   Add exactly that name and value in GoDaddy. Don't use the example above — copy the
   real one from GitHub's page.
4. Back on GitHub, click Verify once the TXT record is live (DNS can take a few minutes
   to an hour to propagate).

## 3. Tell Claude when done

Once both parts are added, say so. Claude will then:

- confirm the records resolve (`dig vaskor.app`),
- turn on **Enforce HTTPS** once GitHub has issued the certificate,
- confirm `https://vaskor.app`, `https://vaskor.app/privacy/` and `https://vaskor.app/terms/`
  all load.
