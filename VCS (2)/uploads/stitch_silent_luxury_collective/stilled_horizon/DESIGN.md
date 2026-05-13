# Design System Strategy: The Curated Void

## 1. Overview & Creative North Star
The Creative North Star for this design system is **"The Silent Gallery."** 

In high-end digital editorial design, luxury is not defined by what is added, but by what is intentionally left out. This design system rejects the "app-like" density of traditional interfaces in favor of an expansive, cinematic experience. We treat the screen as a physical space—a curated gallery where the content (photography and type) is given the dignity of immense breathing room. 

The system moves beyond the template look by utilizing **intentional asymmetry** and **tonal layering**. Elements are not boxed in; they float in a precise, mathematical relationship with white space. We prioritize the "pause" between elements as much as the elements themselves.

---

## 2. Colors & Tonal Architecture
The palette is a collection of "non-colors"—a series of warm, organic neutrals that mimic natural materials like bone, stone, and linen.

*   **Surface Hierarchy:**
    *   **Base (`surface` / `#fbf9f6`):** Your primary canvas. It is a warm, breathable off-white.
    *   **The "No-Line" Rule:** Prohibit the use of 1px solid borders to section off large areas of content. Instead, define boundaries through subtle shifts in the background color. Transition from `surface` to `surface-container-low` (`#f5f3f0`) to signal a change in context.
    *   **Nesting:** To create depth without shadows, use the "Stacked Paper" method. Place a `surface-container-lowest` (`#ffffff`) element on top of a `surface-container` (`#efeeea`) background. This creates a clean, architectural lift.

*   **Accents & High Impact:**
    *   **Primary (`#6d5c47`):** A muted bronze. Use this exclusively for high-intent moments: a single active navigation link, a subtle underline, or a primary CTA. 
    *   **On-Surface (`#313330`):** Deep charcoal. This is used for all primary text to ensure legibility while maintaining a softer, more expensive feel than pure black.

---

## 3. Typography: The Editorial Voice
Typography is the primary vehicle for the brand’s "Quiet Luxury." 

*   **The Serif (Newsreader):** Used for `display` and `headline` levels. It features high contrast and elegant serifs. 
    *   *Implementation:* Always use generous leading (line-height). For `display-lg`, ensure the leading feels "loose" to allow the letterforms to breathe.
*   **The Sans-Serif (Manrope):** Used for `title`, `body`, and `labels`. 
    *   *Signature Detail:* All Sans-Serif type must utilize wide tracking (**0.1em to 0.15em**). This creates a sense of "air" between the characters, transforming a functional font into a luxury brand mark.
*   **Hierarchy as Identity:** Use `label-sm` in all caps with wide tracking for overlines (e.g., "THE DESTINATION"). This creates an authoritative, editorial structure.

---

## 4. Elevation & Depth: Tonal Layering
This design system is strictly flat. We do not use traditional drop shadows to indicate depth. Instead, we use **Tonal Layering** and **Atmospheric Blurs**.

*   **The Layering Principle:** Depth is achieved by "stacking" the surface-container tiers. 
    *   *Example:* A modal or a navigation drawer should use `surface-bright` and be placed over a `surface-dim` backdrop.
*   **The "Ghost Border":** If a structural divider is required for clarity (e.g., in a form or complex list), use the `outline-variant` (`#b2b2ae`) at **20% opacity**. It should be a "hairline" (0.5pt to 1pt) that is felt rather than seen.
*   **Glassmorphism:** For floating navigation or over-image menus, use a semi-transparent version of `surface` with a heavy backdrop-blur (20px+). This makes the UI feel integrated into the "atmosphere" of the photography.

---

## 5. Components

### Buttons
*   **Primary:** A flat, rectangular shape with `0px` border radius. Background: `primary` (#6d5c47), Text: `on-primary` (#fff7f3).
*   **Tertiary (Ghost):** No background or border. Text: `on-surface` with a 1px `primary` underline that sits 4px below the baseline.
*   **Interaction:** On hover, the background color should subtly shift to `primary-dim` (#61503c). No "pop" or "lift" effects.

### Inputs & Fields
*   **Style:** Minimalist underlines only. No containing boxes.
*   **Active State:** The 1px underline transitions from `outline-variant` to `primary` (#6d5c47).
*   **Labels:** Use `label-md` with wide tracking, placed 8px above the input field.

### Cards & Imagery
*   **The No-Divider Rule:** Never use lines to separate cards in a list. Use `48px` to `80px` of vertical white space to separate content blocks.
*   **Full-Bleed:** Hero imagery should always be edge-to-edge. Content cards should use asymmetrical margins (e.g., 10% left margin, 20% right margin) to create an editorial flow.

### Navigation
*   **Discreet Nav:** The primary navigation should be transparent and sit atop imagery. Use `on-primary` (white-ish) text when over dark images and `on-surface` (charcoal) when over light surfaces.
*   **The Progress Indicator:** Use a 1px hairline `primary` (#6d5c47) line at the very top of the viewport during page transitions.

---

## 6. Do’s and Don’ts

### Do:
*   **Embrace the Asymmetric:** Offset your text columns. Let an image take up 60% of the width while the text takes up 30%, leaving 10% as "dead" space.
*   **Use Massive Margins:** If you think there is enough white space, double it. Luxury is the ability to "waste" screen real estate.
*   **Prioritize Type Scale:** Use `display-lg` for impactful statements, but keep the surrounding area completely empty.

### Don’t:
*   **No Rounded Corners:** `0px` radius on everything. This system is architectural and sharp.
*   **No Heavy Shadows:** If an element needs to stand out, use a color shift or a 1px ghost border. Never use a standard "Drop Shadow."
*   **No Pure Black:** Avoid `#000000`. It is too harsh for this organic palette. Always use `on-surface` (#313330).
*   **No Standard Grids:** Avoid 12-column layouts that feel "boxy." Think in terms of "Golden Ratio" proportions and focal points.