# ToolNest

Free online tools that run entirely in the browser. Built by `build.py` into
static HTML (59 tools + hub + admin), hosted on GitHub Pages.

## Layers system (tiers, locking, limits)

Single source of truth: **`tools.config.json`** in the repo root.

- `site`: name, Pro price label, admin password hash (SHA-256).
- `tiers`: `guest` / `free` / `pro`, each with default `maxFileMB` and
  `dailyUses` (null = unlimited).
- `tools.<slug>`: `tier` (`free` | `pro` | `locked`), `enabled`, `featured`,
  `order`, `category`, `title`, and per-tool `limits`
  (`maxFileMB`, `dailyUses`; null = use the plan default).

`build.py` reads `tools.config.json`, fills defaults for any new tool, writes
it back, and emits `assets/config.js` (`window.TN_CONFIG`).
`assets/layers.js` merges that config with a localStorage override
(`tn-config-override`, written by the admin panel), then:

- badges Pro / Locked / Disabled / Featured on hub cards and sorts by `order`,
- shows a lock overlay with an upgrade prompt on Pro/locked/disabled tool
  pages (free tools are untouched),
- counts daily uses per tool (`tn-usage`) and enforces `dailyUses`,
- blocks oversized files per plan (`maxFileMB`),
- shows the current plan chip (Guest / Free Account / Pro) in the header.
  The upgrade modal includes a "Preview Pro (testing)" switch; the admin
  panel also has a preview-as selector. User tier lives in `tn-user-tier`.

Default state: **every tool is free and enabled.** Nothing is locked.

## Admin panel

`/admin.html` (excluded from sitemap, disallowed in robots.txt).
Default password: `toolnest-admin`: change it in the panel.

Dashboard stats, per-tool tier / enabled / featured / order / limits editing,
search and tier filter, preview-as plan, usage counters, reset usage,
export/import config JSON, reset overrides, change password.
Edits save to the localStorage override and apply across the site immediately
on that device. To make changes permanent for all visitors: **Export Config**,
commit the file as `tools.config.json`, rebuild (`python3 build.py`) and push.

## Honest limitation

ToolNest is a static site, so tier locking and the admin password are a
client-side experience layer, not security. Anyone can read the page code.
Do not sell "locked" tools as truly protected until a backend exists.

## Plugging in a real backend later (Supabase or Firebase)

No tool page changes are needed; only `assets/layers.js` changes:

1. **Auth**: replace `userTier()` with the signed-in user's plan from your
   auth provider (e.g. Supabase Auth session + a `profiles.plan` column).
   Guest = no session, free = session without subscription, pro = active
   subscription (Stripe/Paddle webhook updates `profiles.plan`).
2. **Config**: replace `loadConfig()` with a fetch of the `tools` table
   (same shape as `tools.config.json`), falling back to the bundled config.
   The admin panel then writes to that table with row-level security
   restricted to admin users, instead of localStorage.
3. **Real enforcement**: move Pro tool logic (or at least its heavy/valuable
   part) behind an authenticated API/Edge Function that checks the plan
   server-side before doing work. Client overlays remain as UX only.
4. **Usage limits**: count uses server-side per user per day in the same
   function; keep the local counter as a display hint.
5. **Admin security**: drop the password hash; gate `/admin.html` data by
   admin role in the backend. The page itself can stay static.

## Build and deploy

```
python3 build.py        # regenerate all pages, config.js, sitemap
python3 deploy_push.py  # push to GitHub (Pages serves main)
```

## Advanced layer (2026-12-18)
Every tool page loads `assets/advanced.js`: a general power layer (paste, copy/download result, history, Ctrl+Enter/Ctrl+S, paste/drop files, accessibility labels) plus a per-tool Advanced panel (batch processing, ZIP downloads, PDF thumbnails, visual page picking, charts, previews and more). Locked/pro/disabled tools receive no advanced panel, so Layers locking cannot be bypassed through it.
QR Code Generator was rebuilt on qrcode-generator 1.4.4 with UTF-8 support, quiet-zone margin, contrast warnings, error-correction choice, logo overlay (auto H), frame text, PNG up to 2048 px and vector SVG.
Deploy with `python3 deploy_single.py` (one commit, one Pages build). The old per-file deploy_push.py triggers dozens of Pages builds that fail/queue.
Spec layer: `assets/spec.js` adds the feature-specification extras panel per tool.


## New tools (2026-12-18)
- AI Background Remover: @imgly/background-removal ISNet in browser, model downloads once (Fast ~40MB / Quality ~80MB) then cached, photo never uploaded.
- Image Enhancement: canvas adjustments, presets, classic 2x, plus real AI ESRGAN 2x via UpscalerJS/TensorFlow.js (about 2.4MB first download, tiled, cancel, classic fallback).
- PWA manifest + versioned service worker (network-first), 404/about/privacy/contact pages, canonicals point to GitHub Pages URL.
