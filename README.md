# Aditya Iza Nurrahman | Personal Portfolio

Live site: **[adityaiza.vercel.app](https://adityaiza.vercel.app)**  
Latest CV: **[CV_Aditya_Iza_Nurrahman.pdf](https://adityaiza.vercel.app/CV_Aditya_Iza_Nurrahman.pdf)**

Personal engineering portfolio and technical dossier built with semantic HTML, modern CSS, and dependency-free JavaScript. Deployed automatically on Vercel.

## Highlights

- **Warm Archival Paper Editorial Theme:** Fixed Warm Paper ground (`#F7F5F0`) with deep charcoal ink (`#161513`) and burnt vermilion accent (`#B5381A`), paired with `Newsreader`, `IBM Plex Sans`, and `IBM Plex Mono`.
- **WCAG AA Verified Contrast:** All foreground/background pairs checked mathematically for `>= 4.5:1` text contrast and `>= 3:1` non-text UI boundaries.
- **Interactive Dossier Components:** Filterable and searchable project index with empty-state recovery, native `<dialog>` architecture case modals, collapsible 11-certificate Dicoding archive with image previews, photo lightbox, and one-click email copy.
- **Responsive & Accessible:** Multi-tier responsive layout (phone, tablet, desktop, wide & ultrawide monitors), `>= 44x44px` mobile tap targets, visible `:focus-visible` outlines, keyboard Escape handling, and `prefers-reduced-motion` support.

## Structure

- `index.html`: Semantic page markup across Hero, Experience, Selected Work, Capabilities, Credentials, Writing, Beyond Work, and Contact.
- `style.css`: Design tokens, fluid responsive grids, and modal styling.
- `script.js`: Mobile navigation drawer, project filtering, architecture/certificate/photo dialogs, and runtime contact assembly.
- `design-system/aditya-iza-portfolio/MASTER.md`: Documented palette, typography, and layout decisions.
- `assets/life/`: Web-optimized photos, poster frames, and short field clips.

## Run Locally

Serve the repository root with any static HTTP server:

```bash
python -m http.server 8000
```

Then open `http://localhost:8000`.
