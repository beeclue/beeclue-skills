# Companion Design Skills Bootstrap & Multi-Skill Orchestration (Shopify OS 2.0)

This blueprint makes **`beeclue-shopify-theme`** self-bootstrapping wherever it is installed (Antigravity, Claude Code, Codex, OpenCode, Cursor). On first use, it ensures all companion design skills are installed and orchestrates them alongside Shopify Online Store 2.0 engineering.

---

## 1. First-Run Companion Skill Bootstrap (Mandatory Pre-Flight)

Before scaffolding OS 2.0 directories (`layout/`, `sections/`, `snippets/`, `assets/`), verify whether the 5 companion design skills exist in the active agent's global or project skill directories (`~/.gemini/config/skills/`, `~/.claude/skills/`, `~/.codex/skills/`, `~/.opencode/skills/`, `~/.agents/skills/`, `.agents/skills/`):

| Companion Skill | Repo / Source | Role in Shopify OS 2.0 Pipeline |
| :--- | :--- | :--- |
| **`hallmark`** | `Nutlope/hallmark` | Non-waivable CSS/layout floor, material direction, and automated `sloplint.mjs` verification |
| **`unslop`** | `heydamir/unslop` | 9-pass craftsmanship redline across Liquid sections, PDP, and AJAX cart drawer |
| **`hairline-create`**, **`hairline-adopt`** | `lucasmarkes/hairline` | Pointer-reactive isometric line illustrations & interactive brand marks via Liquid snippets |
| **`astryx`** | `meta/astryx` | Design-system token rigor, accessible interactive state invariants, zero hardcoded literals |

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

## 2. Multi-Skill Orchestration Pipeline for Shopify OS 2.0

```
                  ┌──────────────────────────────────────────────────┐
                  │      beeclue-shopify-theme (Orchestrator)        │
                  └────────────────────────┬─────────────────────────┘
                                           │
       ┌───────────────────┬───────────────┼───────────────┬───────────────────┐
       ▼                   ▼               ▼               ▼                   ▼
    hallmark            astryx      hairline-create /   unslop          sloplint.mjs &
  (Design Floor &    (Token & A11y   hairline-adopt   (9-Pass Redline   Design Critic
   Materiality)       Invariants)   (Liquid Snippet)   Polish Audit)    (>= 90 Score)
```

### Phase 1: Token Discipline & Design Floor (`hallmark` + `astryx`)
1. **Enforce `hallmark/SKILL.md` ("The Floor")** across `snippets/css-variables.liquid` and `assets/base.css`:
   - All colors and fonts declared in `:root` 5-layer tokens driven by `settings_schema.json` (zero literal `#hex` or `font-family` overrides in section stylesheets).
   - Never use `transition: all`; never animate `width`, `height`, `top`, or `left`.
   - Set `overflow-x: clip` on `html` and `body` (never `100vw`).
   - Use `minmax(0, 1fr)` on image-bearing collection grids; add `overflow-wrap: break-word; min-width: 0` on display headlines.
   - Instant `:focus-visible` outlines and `@media (prefers-reduced-motion: reduce)` fallbacks.
   - Hero headline, concise sentence, and primary CTA visible at `1280×800` without scrolling.
   - Zero invented review counts, fake countdowns, or deceptive stock badges.
2. **Apply `astryx` System Invariants** to Liquid Sections & Web Components:
   - Enforce clean token mapping, explicit ARIA state attributes (`aria-expanded`, `aria-live="polite"`, `role="dialog"`), and accessible 24px–44px pointer targets.

### Phase 2: Interactive Isometric Brand & Story Figures (`hairline-create` / `hairline-adopt`)
1. For luxury craft storytelling sections, empty cart states, or transforming a merchant's `.svg` crest into a pointer-reactive centerpiece:
   - Invoke **`hairline-create`** (new concept) or **`hairline-adopt`** (existing `.svg` file).
   - Package cleanly inside `snippets/hairline-figure.liquid` (with `prefers-reduced-motion` guard) and expose as an optional OS 2.0 section/block.

### Phase 3: 9-Pass Craftsmanship Redline (`unslop`)
Before running `shopify theme check`, read `unslop/SKILL.md` and audit `layout/theme.liquid` and `sections/*.liquid` across all 9 ordered passes:
1. **Spacing** → 2. **Color** → 3. **Icons** → 4. **Copy** → 5. **Typography** → 6. **Layout** → 7. **Details** → 8. **Visuals** → 9. **Motion**.

### Phase 4: Automated Slop Verification (`sloplint.mjs` + `shopify theme check` + Design Critic)
1. Run `shopify theme check` and, when a preview URL or rendered HTML is available, run Hallmark's `sloplint.mjs`:
   ```bash
   node <hallmark-skill-dir>/scripts/sloplint.mjs <preview-url-or-html> --render
   ```
2. Resolve every `FAIL` and `REFLEX` finding, then certify with the **Independent Design Critic** ($\ge 90/100$).
