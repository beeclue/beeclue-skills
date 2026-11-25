# The Independent Design Critic: 100-Point Evaluation Rubric

Every store created with `beeclue-elementor-commerce` must be evaluated against this 10-vector, 100-point rubric. A build must achieve a score $\ge 90$ to certify as **Production-Ready**.

---

## The 10 Evaluation Vectors

| Vector | Weight | Evaluation Criteria |
| :--- | :---: | :--- |
| **1. Brand Fidelity & Archetype** | 15% | Does the design faithfully reflect the Brand DNA coordinates? Does it avoid generic template aesthetics? |
| **2. Typography System** | 10% | Coherent hierarchy, fluid scaling (`clamp`), proper letter-spacing on uppercase eyebrows, readable line-heights. |
| **3. Visual Hierarchy & Composition** | 10% | Clear focal points, intentional negative space, balanced asymmetric layout rhythms. |
| **4. Color Harmonies & Contrast** | 10% | 60-30-10 color rule followed. WCAG 2.1 AA text contrast compliance ($\ge 4.5:1$). |
| **5. E-Commerce Conversion UX** | 15% | Dynamic AJAX cart drawer, free shipping threshold progress, sticky PDP bar, friction-free checkout. |
| **6. Elementor Code Cleanliness** | 10% | Global Kit tokens utilized, zero inline style spaghetti, clean container nesting depth $\le 3$. |
| **7. Core Web Vitals Performance** | 10% | 90+ PageSpeed target, zero heavy third-party animation libraries, optimized hero LCP. |
| **8. Mobile Responsiveness** | 10% | Flawless rendering on 375px screens, touch targets $\ge 44 \times 44\text{px}$, smooth mobile navigation drawer. |
| **9. Accessibility (a11y)** | 5% | Keyboard focus visible, modal dialogs trap focus, screen reader announcements on cart updates. |
| **10. Anti-Generic Verification** | 5% | 100% pass on Anti-Generic Linter (zero AI clichés, purple gradients, or filler copy). |

---

## Scoring Tiers
- **90 – 100**: **Certified Bespoke Flagship**. Ready for deployment.
- **80 – 89**: **Acceptable with Revisions**. Address weak vectors before final delivery.
- **< 80**: **Fails Audit**. Mandatory redesign of failing sections required.
