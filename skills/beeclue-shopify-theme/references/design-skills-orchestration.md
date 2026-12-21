# Companion Design Skills Finder, Smart Router & Execution Receipts (Shopify OS 2.0)

This blueprint ensures **`beeclue-shopify-theme`** never passively skips companion design skills. On **Step 0** of every initial prompt, it discovers all installed design skills, auto-installs missing ones, routes the right stack for Shopify Liquid OS 2.0, and requires **verifiable execution receipts**.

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

## 2. Smart Aesthetic & Stack Skill Router (Shopify OS 2.0)

| Project Profile | Active Companion Skills | Explicitly Skipped & Why |
| :--- | :--- | :--- |
| **Ultra-Luxury / Editorial / Artisanal Shopify Storefront** | **`hallmark`** (Material theme + CSS Floor + `sloplint --render`) + **`unslop`** (Quiet chrome + 9-pass redline) + **`hairline-create` / `hairline-adopt`** (`snippets/hairline-figure.liquid`) + **`emil-design-eng`** / **`ui-ux-pro-max`** (if installed) | **Skip `astryx` runtime**: Astryx is React 19 + StyleX only and incompatible with Shopify Liquid templates (apply only semantic token/ARIA invariants). |

---

## 3. Mandatory Read + Conflict Resolution Rules

1. **Actually Read the Active Skills**: Before authoring `assets/base.css` and `sections/*.liquid`, read the installed `SKILL.md` files for **`hallmark`**, **`unslop`**, and (when crafting interactive vector art) **`hairline-create`**.
2. **Resolve Rule Conflicts Explicitly**:
   - **Hallmark's Floor wins** on CSS hygiene: `:root` tokens in `snippets/css-variables.liquid` only, no `transition: all`, no animating `width`/`height`/`top`/`left`, `overflow-x: clip`, `minmax(0, 1fr)`, `:focus-visible`, `prefers-reduced-motion`, 1280×800 hero visibility, zero invented reviews/urgency.
   - **Eyebrows & Tracked Labels**: Follow Hallmark's rule (*no tracked-uppercase eyebrow spam above headings*) by default for ultra-luxury restraint; if an editorial index label is intentionally used, document it as an explicit waiver in Hallmark's CSS stamp.

---

## 4. Mandatory Execution Receipts (Proof Before Certification)

You MUST produce these concrete receipts alongside `shopify theme check` before certifying:

1. **Receipt 1 — Skill Finder Summary**: Discovered skills list + Active Skill Stack (noting `astryx` skipped for Liquid).
2. **Receipt 2 — Hallmark Picks, CSS Stamp & `sloplint.mjs` Output**:
   - Include Hallmark's **Picks block** and top CSS stamp comment (`/* Hallmark: ... */`) in `assets/base.css`.
   - Run Hallmark's automated linter against the `shopify theme dev` preview URL and verify zero `FAIL`s:
     ```bash
     HALLMARK_DIR=$(dirname "$(ls -1 "$HOME/.gemini/config/skills/hallmark/SKILL.md" "$HOME/.claude/skills/hallmark/SKILL.md" "$HOME/.codex/skills/hallmark/SKILL.md" "$HOME/.opencode/skills/hallmark/SKILL.md" "$HOME/.agents/skills/hallmark/SKILL.md" 2>/dev/null | head -n 1)")
     node "$HALLMARK_DIR/scripts/sloplint.mjs" http://127.0.0.1:9292 --render
     ```
3. **Receipt 3 — Unslop 9-Pass Redline Receipt**:
   - After initial section scaffolding, write Unslop's 5-line **Direction**, list observed slop tells, and execute the **9 ordered passes** (`Spacing → Color → Icons → Copy → Typography → Layout → Details → Visuals → Motion`).
4. **Receipt 4 — Hairline Validation Receipt** *(when isometric figures or adopted merchant `.svg` marks are embedded)*:
   - Verify with `validate.mjs` / `look.mjs` before embedding in `snippets/hairline-figure.liquid`.
