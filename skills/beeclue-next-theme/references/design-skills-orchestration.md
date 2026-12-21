# Companion Design Skills Finder, Smart Router & Execution Receipts (Next.js)

This blueprint ensures **`beeclue-next-theme`** never passively skips companion design skills. On **Step 0** of every initial prompt, it discovers all installed design skills, auto-installs missing ones, routes the right stack for the aesthetic (e.g., Ultra-Luxury vs. SaaS Dashboard), and requires **verifiable execution receipts**.

---

## 1. Step 0: Dynamic Skill Finder Test & Auto-Bootstrap (Mandatory First Action)

Run this Skill Finder check immediately on the initial prompt before proposing a plan or writing any code:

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

## 2. Smart Aesthetic & Stack Skill Router

Do **NOT** blindly mix conflicting UI systems. After discovering installed skills, select and announce the **Active Skill Stack** based on the user's industry and aesthetic goal:

| Project Profile | Active Companion Skills | Explicitly Skipped & Why |
| :--- | :--- | :--- |
| **Ultra-Luxury / Editorial / Jewelry / Architecture / Hospitality** | **`hallmark`** (Material theme + Floor + `sloplint`) + **`unslop`** (Quiet chrome + 9-pass redline) + **`hairline-create` / `hairline-adopt`** (Fine-line isometric hero/brand vectors) + **`emil-design-eng`** / **`apple-design`** (if installed, spring physics & restraint) | **Skip `astryx`**: Meta's Astryx is an enterprise React component kit that pulls luxury editorial sites toward corporate admin dashboards. |
| **SaaS Platform / Developer Tool / Enterprise Dashboard** | **`astryx`** (`@astryxdesign/core` + `@astryxdesign/cli` if React/StyleX selected) + **`hallmark`** (Floor + `sloplint`) + **`unslop`** (9-pass redline) + **`hairline-create`** (interactive technical diagrams) | Keep `astryx` isolated from bespoke marketing heroes if pairing with custom Tailwind landing sections. |

---

## 3. Mandatory Read + Conflict Resolution Rules

1. **Actually Read the Active Skills**: Before writing `globals.css` or page components, read the installed `SKILL.md` files for **`hallmark`**, **`unslop`**, and (when generating vector illustrations) **`hairline-create`**.
2. **Resolve Rule Conflicts Explicitly**:
   - **Hallmark's Floor wins** on CSS & layout hygiene: `:root` tokens only, no `transition: all`, no animating `width`/`height`/`top`/`left`, `overflow-x: clip` on `html` & `body`, `minmax(0, 1fr)` on image grids, `:focus-visible`, `prefers-reduced-motion`, 1280×800 hero visibility, zero invented testimonials/metrics.
   - **Eyebrows & Tracked Labels**: Follow Hallmark's rule (*no tracked-uppercase eyebrow spam above headings*) by default for ultra-luxury restraint; if a specific UI element intentionally uses an uppercase index label, document it explicitly in Hallmark's CSS stamp waiver line.

---

## 4. Mandatory Execution Receipts (Proof Before Certification)

You MUST produce these concrete receipts in your build & QA output—never check off companion skills without running them:

1. **Receipt 1 — Skill Finder Summary**: List the discovered skill paths and the chosen Active Skill Stack (plus skipped skills & why).
2. **Receipt 2 — Hallmark Picks, CSS Stamp & `sloplint.mjs` Output**:
   - Include Hallmark's **Picks block** and top CSS stamp comment (`/* Hallmark: ... */`) in `src/app/globals.css`.
   - Run Hallmark's automated linter against the running Next.js app or built HTML and verify zero `FAIL`s:
     ```bash
     HALLMARK_DIR=$(dirname "$(ls -1 "$HOME/.gemini/config/skills/hallmark/SKILL.md" "$HOME/.claude/skills/hallmark/SKILL.md" "$HOME/.codex/skills/hallmark/SKILL.md" "$HOME/.opencode/skills/hallmark/SKILL.md" "$HOME/.agents/skills/hallmark/SKILL.md" 2>/dev/null | head -n 1)")
     node "$HALLMARK_DIR/scripts/sloplint.mjs" http://localhost:3000 --render
     ```
3. **Receipt 3 — Unslop 9-Pass Redline Receipt**:
   - After first render, write Unslop's 5-line **Direction** (Product, Character, World, Color Moment, Signature Detail), list every observed slop tell, and apply the **9 ordered passes** (`Spacing → Color → Icons → Copy → Typography → Layout → Details → Visuals → Motion`).
4. **Receipt 4 — Hairline Validation Receipt** *(when bespoke isometric figures or SVG marks are included)*:
   - Build via `hairline-create` / `hairline-adopt` and verify with `validate.mjs` / `look.mjs` before embedding.
