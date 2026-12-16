# Companion Design Skills Bootstrap & Multi-Skill Orchestration (WooCommerce)

This blueprint makes **`beeclue-woocommerce-theme`** self-bootstrapping wherever it is installed (Antigravity, Claude Code, Codex, OpenCode, Cursor). On first use, it ensures all companion design skills are installed and orchestrates them alongside BeeClue's WordPress/WooCommerce engine.

---

## 1. First-Run Companion Skill Bootstrap (Mandatory Pre-Flight)

Before scaffolding theme files, verify whether the 5 companion design skills exist in the active agent's global or project skill directories (`~/.gemini/config/skills/`, `~/.claude/skills/`, `~/.codex/skills/`, `~/.opencode/skills/`, `~/.agents/skills/`, `.agents/skills/`):

| Companion Skill | Repo / Source | Role in WooCommerce Pipeline |
| :--- | :--- | :--- |
| **`hallmark`** | `Nutlope/hallmark` | Non-waivable CSS/layout floor, material direction, and automated `sloplint.mjs` verification |
| **`unslop`** | `heydamir/unslop` | 9-pass craftsmanship redline (spacing, color, icons, copy, type, layout, details, visuals, motion) |
| **`hairline-create`**, **`hairline-adopt`** | `lucasmarkes/hairline` | Pointer-reactive isometric line illustrations & interactive brand/logo SVG figures |
| **`astryx`** | `meta/astryx` | Design-system token discipline, accessible state conventions, zero literal `#hex`/`px` bloat |

### Auto-Install Command (Run Once on First Use if Missing)
```bash
# Detect missing companion skills across standard agent paths
check_skill() {
  local name="$1"
  for dir in \
    "$HOME/.gemini/config/skills" \
    "$HOME/.claude/skills" \
    "$HOME/.codex/skills" \
    "$HOME/.opencode/skills" \
    "$HOME/.agents/skills" \
    ".agents/skills" \
    ".claude/skills"; do
    [ -f "$dir/$name/SKILL.md" ] && return 0
  done
  return 1
}

install_if_missing() {
  local skill_name="$1"
  local package_repo="$2"
  if ! check_skill "$skill_name"; then
    echo "Installing companion skill: $package_repo..."
    npx --yes skills add "$package_repo" --skill '*' -g -y || \
      echo "⚠️  Offline or npx unavailable; skipping auto-install for $package_repo and continuing with built-in system."
  fi
}

install_if_missing "hallmark" "Nutlope/hallmark"
install_if_missing "unslop" "heydamir/unslop"
install_if_missing "hairline-create" "lucasmarkes/hairline"
install_if_missing "astryx" "meta/astryx"
```

---

## 2. Multi-Skill Orchestration Pipeline for WooCommerce Themes

```
                  ┌──────────────────────────────────────────────────┐
                  │     beeclue-woocommerce-theme (Orchestrator)     │
                  └────────────────────────┬─────────────────────────┘
                                           │
       ┌───────────────────┬───────────────┼───────────────┬───────────────────┐
       ▼                   ▼               ▼               ▼                   ▼
    hallmark            astryx      hairline-create /   unslop          sloplint.mjs &
  (Design Floor &    (Token & A11y   hairline-adopt   (9-Pass Redline   Design Critic
   Materiality)       Invariants)   (Hero/Brand SVG)   Polish Audit)    (>= 90 Score)
```

### Phase 1: Token Discipline & Design Floor (`hallmark` + `astryx`)
1. **Enforce `hallmark/SKILL.md` ("The Floor")** inside `style.css` and `woocommerce.css`:
   - Every color and font declared in `:root` 5-layer tokens (zero literal `#hex` or `font-family` declarations outside `:root`).
   - Never use `transition: all`; never animate `width`, `height`, `top`, or `left`.
   - Set `overflow-x: clip` on `html` and `body` (never `100vw`).
   - Use `minmax(0, 1fr)` on image-bearing product grids and editorial split tracks; add `overflow-wrap: break-word; min-width: 0` on display headlines.
   - Instant `:focus-visible` outlines and `@media (prefers-reduced-motion: reduce)` fallbacks.
   - Hero headline, concise sentence, and primary CTA visible at `1280×800` without scrolling.
   - Zero invented review counts, fake urgency counters, or placeholder logo walls.
2. **Apply `astryx` System Invariants** to PHP/CSS Components:
   - Although WordPress PHP themes do not import React packages directly, enforce Astryx's structural rigor: token-driven spacing/colors, explicit boolean/ARIA state attributes (`aria-expanded`, `aria-hidden`, `aria-checked`), and zero unstyled wrapper spam.

### Phase 2: Interactive Isometric Brand & Feature Figures (`hairline-create` / `hairline-adopt`)
1. For artisanal/editorial brand storytelling chapters, shipping/care diagrams, empty-cart states, or converting a client's `.svg` logo into an interactive centerpiece:
   - Invoke **`hairline-create`** (new concept) or **`hairline-adopt`** (existing `.svg` mark).
   - Output via a self-contained partial `template-parts/ui/hairline-figure.php` (using `kernel.js` or a sandboxed figure container) with `prefers-reduced-motion` support.

### Phase 3: 9-Pass Craftsmanship Redline (`unslop`)
Before scoring the finished WooCommerce storefront, read `unslop/SKILL.md` and audit `front-page.php`, `archive-product.php`, `single-product.php`, and `cart/drawer.php` across all 9 ordered passes:
1. **Spacing** → 2. **Color** → 3. **Icons** → 4. **Copy** → 5. **Typography** → 6. **Layout** → 7. **Details** → 8. **Visuals** → 9. **Motion**.
Eliminate any AI tells (purple gradients, emoji labels, glossy blobs, cards-inside-cards, uneven margins) before taking `screenshot.png`.

### Phase 4: Automated Slop Verification (`sloplint.mjs` + Design Critic)
1. When Node and a live/staging WordPress URL are reachable, run Hallmark's `sloplint.mjs` against the rendered storefront before capturing `screenshot.png`:
   ```bash
   SITE_URL=$(wp option get home --path=/path/to/site)
   node <hallmark-skill-dir>/scripts/sloplint.mjs "$SITE_URL" --render
   ```
2. Fix any `FAIL` or `REFLEX` issues, then finalize with the **Independent Design Critic** ($\ge 90/100$).
