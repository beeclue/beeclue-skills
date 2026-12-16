# Companion Design Skills Bootstrap & Multi-Skill Orchestration (Free Elementor)

This blueprint makes **`beeclue-elementor-commerce`** self-bootstrapping wherever it is installed (Antigravity, Claude Code, Codex, OpenCode, Cursor). On first use, it ensures all companion design skills are installed and orchestrates them to craft bespoke WooCommerce + Free Elementor storefronts without page-builder bloat.

---

## 1. First-Run Companion Skill Bootstrap (Mandatory Pre-Flight)

Before scaffolding theme files, widgets, or Elementor JSON templates, verify whether the 5 companion design skills exist in the active agent's global or project skill directories (`~/.gemini/config/skills/`, `~/.claude/skills/`, `~/.codex/skills/`, `~/.opencode/skills/`, `~/.agents/skills/`, `.agents/skills/`):

| Companion Skill | Repo / Source | Role in Elementor Pipeline |
| :--- | :--- | :--- |
| **`hallmark`** | `Nutlope/hallmark` | Non-waivable CSS/layout floor, Global Kit alignment, and automated `sloplint.mjs` verification |
| **`unslop`** | `heydamir/unslop` | 9-pass craftsmanship redline eliminating "page-builder slop" across Elementor containers |
| **`hairline-create`**, **`hairline-adopt`** | `lucasmarkes/hairline` | Pointer-reactive isometric line illustrations embedded via custom Elementor widget or HTML |
| **`astryx`** | `meta/astryx` | Design-system token rigor, accessible state naming, zero inline `#hex`/`px` spaghetti |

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

## 2. Multi-Skill Orchestration Pipeline for Elementor Commerce

```
                  ┌──────────────────────────────────────────────────┐
                  │     beeclue-elementor-commerce (Orchestrator)    │
                  └────────────────────────┬─────────────────────────┘
                                           │
       ┌───────────────────┬───────────────┼───────────────┬───────────────────┐
       ▼                   ▼               ▼               ▼                   ▼
    hallmark            astryx      hairline-create /   unslop          sloplint.mjs &
  (Design Floor &    (Token & A11y   hairline-adopt   (9-Pass Redline   Design Critic
   Kit Sync)          Invariants)   (Custom Widget)    Polish Audit)    (>= 90 Score)
```

### Phase 1: Kit Token Discipline & Design Floor (`hallmark` + `astryx`)
1. **Enforce `hallmark/SKILL.md` ("The Floor")** across `style.css`, Elementor Active Kit (`_elementor_page_settings`), and seeded JSON templates:
   - Never hardcode arbitrary hex colors or pixel font sizes in Elementor widget JSON when a Global Kit token or `:root` CSS variable applies.
   - Never use `transition: all`; never animate `width`, `height`, `top`, or `left`.
   - Set `overflow-x: clip` on `html` and `body` (never `100vw`).
   - Keep container nesting depth $\le 2$ (`Parent Container > Column Container > Widget`) and use `minmax(0, 1fr)` on CSS grids.
   - Hero headline, one concise sentence, and primary CTA visible at `1280×800` without scrolling.
2. **Apply `astryx` System Invariants** to Custom Elementor Widgets (`\Elementor\Widget_Base`):
   - Bind widget `selectors` to CSS custom properties (`var(--color-action-primary)`, `var(--primitive-font-heading)`).
   - Enforce accessible ARIA attributes (`role="progressbar"`, `aria-live="polite"`, `:focus-visible` states).

### Phase 2: Bespoke Isometric Figures in Elementor (`hairline-create` / `hairline-adopt`)
1. Replace generic Elementor Icon Boxes and stock vector blobs with tactile interactive figures:
   - Invoke **`hairline-create`** (new figure) or **`hairline-adopt`** (client `.svg` mark).
   - Expose in Free Elementor either via a custom `Beeclue_Hairline_Figure_Widget` (`\Elementor\Widget_Base`) or embedded inside an Elementor section template (`assets/elementor-templates/`).

### Phase 3: 9-Pass Craftsmanship Redline (`unslop`)
Before finalizing seeded Elementor pages and capturing `screenshot.png`, read `unslop/SKILL.md` and audit all sections across the 9 ordered passes:
1. **Spacing** (responsive `clamp()` / `rem` padding instead of huge fixed `120px` gaps)
2. **Color** (quiet tinted canvas + 1 deliberate accent)
3. **Icons** (zero emoji labels, zero default icon-box spam)
4. **Copy** (concise, domain-grounded headlines before typography sizing)
5. **Typography** (synced Global Kit hierarchy)
6. **Layout** (asymmetric splits, clean grids, zero nested card-in-card clutter)
7. **Details** (consistent border radii, crisp hairlines, keyboard focus states)
8. **Visuals** (one focal visual or Hairline figure per viewport chapter)
9. **Motion** (smooth, reduced-motion-safe transitions)

### Phase 4: Automated Slop Verification (`sloplint.mjs` + Design Critic)
1. When Node and the WordPress URL are reachable, run Hallmark's `sloplint.mjs` on the rendered homepage before capturing `screenshot.png`:
   ```bash
   SITE_URL=$(wp option get home --path=/path/to/site)
   node <hallmark-skill-dir>/scripts/sloplint.mjs "$SITE_URL" --render
   ```
2. Resolve any `FAIL` or `REFLEX` issues, then certify with the **Independent Design Critic** ($\ge 90/100$).
