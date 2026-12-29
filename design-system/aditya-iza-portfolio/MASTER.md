# Design System: Aditya Iza Portfolio

## Design Read & Anti-Slop Dials
Reading this as: Personal engineering portfolio and technical dossier for engineering managers, recruiters, and enterprise product teams, in a warm editorial monograph style with crisp architectural hairlines and dual light/dark themes, dial **ENERGY 2 / RHYTHM 3 / MOTION 1**.

- **ENERGY 2 (Balanced):** Confident editorial hierarchy with clear focal points; no loud neon gradients, floating blobs, or artificial urgency.
- **RHYTHM 3 (Varied):** Every section uses a distinct layout driven by its content (asymmetric split hero, two-column chronological ledger, flagship + filterable case index, four-row technical specification matrix, split credentials + collapsible certificate archive, typographic reading list, editorial photo essay + short field clips, two-column contact footer).
- **MOTION 1 (Calm):** Purposeful state transitions on hover, focus, filter changes, theme switch, and dialog open/close only. Zero infinite loops, zero scroll-fade wallpaper, zero typing gimmicks, zero mouse-tracking glow. Full `prefers-reduced-motion` support.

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

### Dark Mode (Toggleable: Warm Charcoal Ink)
Reason: Satisfies R-21 & R-34 by offering a complete, verified dark mode for readers in low-light environments, persisted in `localStorage`.

| Token | Hex | Contrast Verified (`contrast-check.py`) | Usage |
| :--- | :--- | :--- | :--- |
| `--bg` | `#131210` | Base ground | Page canvas |
| `--surface` | `#1C1B18` | Elevated sheet | Flagship case panel, modals |
| `--surface-subtle` | `#25231F` | Recessed band | Filter bar, metadata tags |
| `--ink` | `#F2EFE9` | `16.31:1` on `--bg` (PASS) | Headings, primary copy |
| `--ink-secondary` | `#C6C1B7` | `10.44:1` on `--bg` (PASS) | Descriptions, bullet points |
| `--ink-muted` | `#A8A297` | `7.38:1` on `--bg`, `6.79:1` on `--surface`, `6.18:1` on `--surface-subtle` (PASS) | Dates, index numbers, captions |
| `--border` | `#322F2A` | Hairline divider | Structural rules |
| `--border-strong` | `#807A70` | `4.40:1` on `--bg` (PASS 3:1+ non-text) | Interactive boundaries |
| `--accent` | `#EB7352` | `6.34:1` on `--bg`, `5.83:1` on `--surface` (PASS) | Deliberate accent |
| `--accent-hover` | `#F28C6F` | `7.81:1` with `--on-accent` (PASS) | Primary button hover |
| `--on-accent` | `#131210` | `6.34:1` on `--accent` (PASS) | Text on primary CTA button |
| `--status-ok` | `#56C289` | `8.45:1` on `--bg` (PASS) | Verified status paired with text |

## Typography (R-06)
- **Display / Section Headings:** `Newsreader` (serif, optical size, 400/500/600). Reason: conveys editorial clarity, system specification rigor, and human authorship instead of generic tech sans defaults.
- **Body & UI Controls:** `IBM Plex Sans` (400/500/600). Reason: engineered for crisp technical readability across long descriptions, navigation, and dense capability matrices.
- **Dates, Section Indices & Credential IDs (12–13px only):** `IBM Plex Mono` (400/500). Reason: shares the exact metric DNA of `IBM Plex Sans` for tabular dates and IDs; never used for large headings or terminal costumes.

## Shape, Elevation & Restraint Decisions (R-10, R-11, R-12, R-13, R-31)
- **Radius scale (deliberate variation):** `2px` on metadata tags and framing rules, `4px` on buttons and interactive panels, `6px` on dialogs. Zero uniform pill-shaping across every component.
- **Glassmorphism:** `0` elements (solid surfaces preserve legibility and print-monograph character).
- **Glow:** `0` elements (hierarchy comes from scale, hairline rules, and one burnt-vermilion accent).
- **Shadow:** Used exclusively on modal dialogs (`0 20px 48px rgba(0,0,0,0.22)`) to communicate overlay elevation above the page plane; all in-flow surfaces sit flat on hairline borders.
- **Responsive Breakpoints (content-driven, 3 states):**
  - Phone: `< 640px` (single column, labeled `Menu` drawer, `>= 44x44px` tap targets, tighter mobile spacing)
  - Tablet / Small Laptop: `640px – 960px` (2-column grids where appropriate, compact header)
  - Desktop: `> 960px` (asymmetric 7:5 hero, two-column experience ledger, flagship + 2-column project index, max-width `1120px`)
