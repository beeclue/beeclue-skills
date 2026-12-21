# Companion Design Skills Finder, Smart Router & Execution Receipts (WooCommerce)

This blueprint ensures **`beeclue-woocommerce-theme`** never passively skips companion design skills. On **Step 0** of every initial prompt, it discovers all installed design skills, auto-installs missing ones, routes the right stack for WordPress/WooCommerce, and requires **verifiable execution receipts**.

---

## 1. Step 0: Dynamic Skill Finder Test & Auto-Bootstrap (Mandatory First Action)

Run this Skill Finder check immediately on the initial prompt before proposing a plan or scaffolding theme files:

```bash
# 1. Inventory all installed design & UX skills across every agent directory
for d in \
  "$HOME/.gemini/config/skills" \
  "$HOME/.claude/skills" \
  "$HOME/.codex/skills" \
  "$HOME/.opencode/skills" \
  "$HOME/.agents/skills" \
  ".agents/skills" \
  ".claude/skills"; do
  [ -d "$d" ] && echo "=== $d ===" && ls "$d" 2>/dev/null
done

# 2. Auto-install missing core companion skills on first run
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

for pkg in "Nutlope/hallmark:hallmark" "heydamir/unslop:unslop" "lucasmarkes/hairline:hairline-create" "meta/astryx:astryx"; do
  repo="${pkg%%:*}"; skill="${pkg##*:}"
  if ! check_skill "$skill"; then
    echo "Installing missing companion skill: $repo..."
    npx --yes skills add "$repo" --skill '*' -g -y || \
      echo "⚠️  Offline or npx unavailable; continuing with built-in system for $repo."
  fi
done
```

---

## 2. Smart Aesthetic & Stack Skill Router (WordPress / WooCommerce)

| Project Profile | Active Companion Skills | Explicitly Skipped & Why |
| :--- | :--- | :--- |
| **Ultra-Luxury / Editorial / Artisanal WooCommerce Flagship** | **`hallmark`** (Material theme + CSS Floor + `sloplint --render`) + **`unslop`** (Quiet chrome + 9-pass redline) + **`hairline-create` / `hairline-adopt`** (Isometric craft/brand SVG partial `template-parts/ui/hairline-figure.php`) + **`emil-design-eng`** / **`ui-ux-pro-max`** (if installed) | **Skip `astryx` runtime**: Astryx is React 19 + StyleX only and incompatible with WordPress PHP templates (keep only semantic token/ARIA discipline). |

---

## 3. Mandatory Read + Conflict Resolution Rules

1. **Actually Read the Active Skills**: Before authoring `style.css` and `front-page.php`, read the installed `SKILL.md` files for **`hallmark`**, **`unslop`**, and (when crafting interactive vector art) **`hairline-create`**.
2. **Resolve Rule Conflicts Explicitly**:
   - **Hallmark's Floor wins** on CSS hygiene: `:root` tokens only, no `transition: all`, no animating `width`/`height`/`top`/`left`, `overflow-x: clip` on `html` & `body`, `minmax(0, 1fr)` on product/editorial grids, `:focus-visible`, `prefers-reduced-motion`, 1280×800 hero visibility, zero invented reviews/metrics.
   - **Eyebrows & Tracked Labels**: Follow Hallmark's rule (*no tracked-uppercase eyebrow spam above every heading*) by default for ultra-luxury restraint; if an editorial index label is intentionally used, document it as an explicit waiver in Hallmark's CSS stamp.

---

## 4. Mandatory Execution Receipts (Proof Before Certification)

You MUST produce these concrete receipts before taking `screenshot.png` and certifying:

1. **Receipt 1 — Skill Finder Summary**: Discovered skills list + Active Skill Stack (noting `astryx` skipped for PHP/WordPress).
2. **Receipt 2 — Hallmark Picks, CSS Stamp & `sloplint.mjs` Output**:
   - Include Hallmark's **Picks block** and top CSS stamp comment (`/* Hallmark: ... */`) in `style.css`.
   - Run Hallmark's automated linter against the live/staging WordPress homepage and verify zero `FAIL`s:
     ```bash
     SITE_URL=$(wp option get home --path=/path/to/site)
     HALLMARK_DIR=$(dirname "$(ls -1 "$HOME/.gemini/config/skills/hallmark/SKILL.md" "$HOME/.claude/skills/hallmark/SKILL.md" "$HOME/.codex/skills/hallmark/SKILL.md" "$HOME/.opencode/skills/hallmark/SKILL.md" "$HOME/.agents/skills/hallmark/SKILL.md" 2>/dev/null | head -n 1)")
     node "$HALLMARK_DIR/scripts/sloplint.mjs" "$SITE_URL" --render
     ```
3. **Receipt 3 — Unslop 9-Pass Redline Receipt**:
   - After first render, write Unslop's 5-line **Direction**, list observed slop signs across `front-page.php`, `archive-product.php`, `single-product.php`, and `cart/drawer.php`, and execute the **9 ordered passes** (`Spacing → Color → Icons → Copy → Typography → Layout → Details → Visuals → Motion`).
4. **Receipt 4 — Hairline Validation Receipt** *(when isometric figures or adopted client `.svg` marks are embedded)*:
   - Verify with `validate.mjs` / `look.mjs` before embedding in `template-parts/ui/hairline-figure.php`.
