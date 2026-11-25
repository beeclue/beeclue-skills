# Anti-Generic Design Linter for Elementor Stores

Before certifying any Elementor theme or section template, run this linter to eliminate the common design clichés that make AI-generated or template-built sites look generic.

---

## The 10 Prohibited Design Clichés

| Violation | Description | Remedy |
| :--- | :--- | :--- |
| **1. Neon Purple/Indigo Gradients** | `#6366F1` to `#A855F7` linear gradients across buttons/hero backgrounds | Use brand-specific solids or understated monochrome with high-contrast accent. |
| **2. Universal Glassmorphism** | `backdrop-filter: blur(12px)` and translucent borders applied everywhere | Restrict frosted glass exclusively to floating navigation overlays. |
| **3. Nested Card Claustrophobia** | Cards placed inside containers placed inside another card | Use clean whitespace and subtle hairline dividers (`1px solid var(--color-border)`). |
| **4. AI Marketing Buzzwords** | "Elevate Your Lifestyle", "Discover Next-Gen Excellence" | Use specific, narrative, brand-grounded copy. |
| **5. Elementor Inline Style Bloat** | Hardcoding arbitrary hex values and pixel font sizes in widget settings | Bind widget styles to Elementor Global Colors or Theme CSS variables. |
| **6. Chaotic Border Radii** | Mixing `4px`, `12px`, `24px`, and `9999px` rounded pills on one page | Enforce uniform radius token (`var(--button-radius)`, `var(--product-card-radius)`). |
| **7. Fake Countdown Timers** | "Only 2 hours left!" countdown bars on luxury products | Prohibited for luxury and premium archetypes. |
| **8. Default Icon Box Spam** | Standard 3-column Elementor icon boxes with generic outline icons | Build bespoke editorial narrative blocks with high-res typography and photography. |
| **9. Unscaled Huge Hero Spacing** | Hardcoded `120px` margins causing giant gaps on tablet/mobile | Use CSS `clamp()` or Elementor responsive padding units (`rem` / `vw`). |
| **10. Unaccessible Contrast** | Gray text `#999999` on light gray `#F5F5F5` surfaces | Maintain WCAG 2.1 AA ratio $\ge 4.5:1$ for body text. |
