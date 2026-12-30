# Design System: Aditya Iza Portfolio

## Design Read & Anti-Slop Dials
Reading this as: Personal engineering portfolio and technical dossier for engineering managers, recruiters, and enterprise product teams, in a warm archival paper editorial monograph style with crisp architectural hairlines (intentionally Light-only per owner's brand preference), dial **ENERGY 2 / RHYTHM 3 / MOTION 1**.

- **ENERGY 2 (Balanced):** Confident editorial hierarchy with clear focal points; no loud neon gradients, floating blobs, or artificial urgency.
- **RHYTHM 3 (Varied):** Every section uses a distinct layout driven by its content (asymmetric split hero, two-column chronological ledger, flagship + filterable case index, four-row technical specification matrix, 4-column credentials row + collapsible certificate archive, 3-column reading shelf, editorial photo essay + short field clips, two-column contact footer).
- **MOTION 1 (Calm):** Purposeful state transitions on hover, focus, filter changes, and dialog open/close only. Zero infinite loops, zero scroll-fade wallpaper, zero typing gimmicks, zero mouse-tracking glow. Full `prefers-reduced-motion` support.

## Identity Motif
Architectural index numerals (`01 / Experience` through `07 / Contact`) paired with crisp `1px` full-width structural hairlines. This motif echoes engineering specifications and printed technical monographs, giving the portfolio a distinct identity that survives the brand swap test (R-20, R-30).

## Color Palette (2 core neutral-ink families + 1 deliberate accent, WCAG AA verified)

### Light Mode (Default: Warm Archival Paper)
Reason: Avoids the generic AI default dark-tech cliché while maximizing long-form legibility for recruiters reading project case details and experience bullets.

| Token | Hex | Contrast Verified (`contrast-check.py`) | Usage |
| :--- | :--- | :--- | :--- |
| `--bg` | `#F7F5F0` | Base ground | Page canvas |
| `--surface` | `#FFFFFF` | Elevated sheet | Flagship case panel, modals, portrait frame |
| `--surface-subtle` | `#EFECE4` | Recessed band | Filter bar, factual metadata tags |
| `--ink` | `#161513` | `16.75:1` on `--bg` (PASS) | Headings, primary copy |
| `--ink-secondary` | `#47443E` | `8.91:1` on `--bg` (PASS) | Descriptions, bullet points |
| `--ink-muted` | `#5B574F` | `6.60:1` on `--bg`, `6.09:1` on `--surface-subtle` (PASS) | Dates, index numbers, captions |
| `--border` | `#D6D1C6` | Hairline divider | Structural rules between entries |
| `--border-strong` | `#767066` | `4.50:1` on `--bg` (PASS 3:1+ non-text) | Interactive button/input borders, focus boundaries |
| `--accent` | `#B5381A` | `5.44:1` on `--bg`, `5.92:1` on `--surface` (PASS) | Single deliberate accent: primary CTA, active filter/nav state, key links |
| `--accent-hover` | `#962C12` | `7.88:1` with `--on-accent` (PASS) | Primary button hover state |
| `--on-accent` | `#FFFFFF` | `5.92:1` on `--accent` (PASS) | Text on primary CTA button |
| `--status-ok` | `#1E6B45` | `5.94:1` on `--bg` (PASS) | Verified credential & copy-success status (paired with text, never color-only) |

### Theme Decision (R-21): Warm Archival Paper Only
Reason: Owner explicitly chose a fixed Warm Archival Paper light editorial aesthetic over dark mode, maximizing long-form legibility and print-monograph identity for recruiters reviewing case studies, CV metrics, and daylight photography.

## Typography (R-06)
- **Display / Section Headings:** `Newsreader` (serif, optical size, 400/500/600). Reason: conveys editorial clarity, system specification rigor, and human authorship instead of generic tech sans defaults.
- **Body & UI Controls:** `IBM Plex Sans` (400/500/600). Reason: engineered for crisp technical readability across long descriptions, navigation, and dense capability matrices.
- **Dates, Section Indices & Credential IDs (12–13px only):** `IBM Plex Mono` (400/500). Reason: shares the exact metric DNA of `IBM Plex Sans` for tabular dates and IDs; never used for large headings or terminal costumes.

## Shape, Elevation & Restraint Decisions (R-10, R-11, R-12, R-13, R-31)
- **Radius scale (deliberate variation):** `2px` on metadata tags and framing rules, `4px` on buttons and interactive panels, `6px` on dialogs. Zero uniform pill-shaping across every component.
- **Glassmorphism:** `0` elements (solid surfaces preserve legibility and print-monograph character).
- **Glow:** `0` elements (hierarchy comes from scale, hairline rules, and one burnt-vermilion accent).
- **Shadow:** Used exclusively on modal dialogs (`0 20px 48px rgba(0,0,0,0.22)`) to communicate overlay elevation above the page plane; all in-flow surfaces sit flat on hairline borders.
- **Responsive Breakpoints (content-driven, 5 states):**
  - Phone: `< 640px` (single column, labeled `Menu` drawer, `>= 44x44px` tap targets, tighter mobile spacing)
  - Tablet / Small Laptop: `640px – 959px` (2-column grids where appropriate, horizontal hero dossier, compact header)
  - Desktop: `960px – 1199px` (full top nav, asymmetric split hero with `4/3` portrait, two-column experience ledger, flagship + 2-column project index)
  - Wide Desktop: `1200px – 1679px` (`max-width: 1840px` fluid container with `3.6vw` gutters so standard laptops and 1080p monitors have crisp minimal side margins, 4-column credentials row, 3-column reading shelf, wider photography & project cards)
  - Large / Ultrawide Monitor: `>= 1680px` & `>= 1920px` (scales root type `106.25%` -> `112.5%` and caps `--max-width` at `2160px` so 24"–27"+ displays stay full and proportional)
