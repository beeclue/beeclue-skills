# Companion Design Skills Bootstrap & Multi-Skill Orchestration (Next.js)

This blueprint makes **`beeclue-next-theme`** self-bootstrapping wherever it is installed (Antigravity, Claude Code, Codex, OpenCode, Cursor). On first use, it ensures all companion design skills are installed and orchestrates them to craft bespoke, non-generic Next.js websites.

---

## 1. First-Run Companion Skill Bootstrap (Mandatory Pre-Flight)

Before scaffolding or designing components, verify whether the 5 companion design skills exist in the active agent's global or project skill directories (`~/.gemini/config/skills/`, `~/.claude/skills/`, `~/.codex/skills/`, `~/.opencode/skills/`, `~/.agents/skills/`, `.agents/skills/`):

| Companion Skill | Repo / Source | Role in Next.js Pipeline |
| :--- | :--- | :--- |
| **`hallmark`** | `Nutlope/hallmark` | Non-waivable design floor, material direction, and automated `sloplint.mjs` verification |
| **`unslop`** | `heydamir/unslop` | 9-pass craftsmanship redline (spacing, color, icons, copy, type, layout, details, visuals, motion) |
| **`hairline-create`**, **`hairline-adopt`** | `lucasmarkes/hairline` | Pointer-reactive isometric line illustrations & interactive brand/logo SVG figures |
| **`astryx`** | `meta/astryx` | Meta's accessible React 19 / StyleX design system & component invariants |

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

## 2. Multi-Skill Orchestration Pipeline for Next.js

```
                     ┌───────────────────────────────────────────┐
                     │      beeclue-next-theme (Orchestrator)    │
                     └─────────────────────┬─────────────────────┘
                                           │
       ┌───────────────────┬───────────────┼───────────────┬───────────────────┐
       ▼                   ▼               ▼               ▼                   ▼
    astryx             hallmark     hairline-create /   unslop           Design Critic
  (React 19 /       (Design Floor &  hairline-adopt   (9-Pass Redline   (100-Pt Rubric &
   Components)       Materiality)   (Interactive SVG)  Polish Audit)     sloplint.mjs)
```

### Phase 1: Design Floor & System Architecture (`hallmark` + `astryx`)
1. **Load `hallmark/SKILL.md` ("The Floor")**:
   - Route every color and font through `:root` tokens in `src/app/globals.css` (zero literal `#hex` or `font-family` outside tokens).
   - Never use `transition: all`; never animate `width`, `height`, `top`, or `left`.
   - Enforce `overflow-x: clip` on `html` and `body` (never `100vw`).
   - Use `minmax(0, 1fr)` on image-bearing grid tracks; add `overflow-wrap: break-word; min-width: 0` on display headlines.
   - Ensure hero headline, one concise sentence, and primary CTA are visible at `1280×800` without scrolling.
   - Zero invented metrics, fake testimonials, or unverified logo walls.
2. **Consult `astryx/SKILL.md` (React 19 / Component Rigor)**:
   - When building component-heavy SaaS dashboards, enterprise portals, or when Astryx is selected: install `@astryxdesign/core` + `@astryxdesign/cli` (`npm i -g @astryxdesign/cli` if missing) and start from `astryx build` / `astryx template` / `astryx component`.
   - Even when using Tailwind + Motion-Primitives, enforce Astryx's invariants: semantic component primitives, clean `isOpen`/`isDisabled` boolean APIs, `:focus-visible` outlines, and zero unstyled `<div>`/`<span>` wrapper sprawl.

### Phase 2: Bespoke Isometric Figures (`hairline-create` / `hairline-adopt`)
1. When a hero visual, empty state, technical diagram, or client brand mark benefits from interactive isometric line art (instead of generic SVG blobs):
   - Use **`hairline-create`** to synthesize a pointer-reactive figure on `@lucasmarkes/hairline`'s `kernel.js` engine.
   - Use **`hairline-adopt`** when the user supplies an `.svg` logo or diagram to rebuild it as an interactive isometric figure.
2. Mount cleanly inside a Next.js Client Component (or sandboxed `<iframe title="..." />` / `bench.html` bundle) preserving `prefers-reduced-motion: reduce`.

### Phase 3: 9-Pass Craftsmanship Redline (`unslop`)
Before finalizing the build, read `unslop/SKILL.md` and execute the 9 passes in strict order:
1. **Spacing**: Establish clean vertical rhythm and generous negative space first.
2. **Color**: Quiet tinted neutrals with a single deliberate accent moment.
3. **Icons**: Zero emoji labels; replace generic blobs with razor-thin icons (`stroke-[1.25]`–`stroke-[1.5]`).
4. **Copy**: Short, product-specific copy before locking font sizes.
5. **Typography**: Scale and line-height calibrated to actual copy length.
6. **Layout**: Asymmetric 60/40 splits and clean bento grids; zero nested cards-inside-cards.
7. **Details**: Consistent radii, crisp hairline borders, explicit `:focus-visible` states.
8. **Visuals**: One focal visual (curated Unsplash photograph or Hairline isometric figure) surrounded by calm space.
9. **Motion**: Purposeful, restrained transitions (`Motion-Primitives`) honoring `prefers-reduced-motion`.

### Phase 4: Automated Slop Verification (`sloplint.mjs` + Design Critic)
1. Locate `hallmark/scripts/sloplint.mjs` and run it against the rendered Next.js build when Node & local server/HTML are available:
   ```bash
   node <hallmark-skill-dir>/scripts/sloplint.mjs http://localhost:3000 --render
   ```
2. Resolve every `FAIL` and `REFLEX` finding before running the final **Independent Design Critic** ($\ge 90/100$).
