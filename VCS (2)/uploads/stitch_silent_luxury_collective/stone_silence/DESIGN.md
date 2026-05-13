```markdown
# Design System: High-End Editorial & Quiet Luxury

## 1. Overview & Creative North Star
**Creative North Star: The Silent Curator**

This design system is an antithesis to the loud, cluttered nature of modern "SaaS-style" interfaces. Inspired by the architectural philosophy of Aman Resorts and the rhythmic layouts of high-end editorial magazines, it prioritizes atmosphere over utility. We are not building a dashboard; we are curating a digital sanctuary.

To break the "template" look, designers must embrace **Intentional Asymmetry**. Instead of perfectly centered grids, use varying column widths and unexpected white space to guide the eye. Elements should feel "placed" rather than "poured" into a container. By utilizing high-contrast serif displays against minimalist sans-serif bodies, we create a tension that feels both ancient and avant-garde.

---

## 2. Colors & Tonal Depth
The palette is a sophisticated study in neutrals. We avoid pure blacks and generic grays in favor of "Soft Stone" and "Warm Whites."

### The "No-Line" Rule
**Explicit Instruction:** Prohibit the use of 1px solid borders for sectioning. Traditional UI borders create a "boxed-in" feeling that destroys the editorial flow. Boundaries must be defined solely through:
- **Background Color Shifts:** Transitioning from `surface` to `surface-container-low`.
- **Negative Space:** Using the spacing scale to create invisible boundaries.
- **Tonal Transitions:** Subtle shifts in depth that suggest containment without a hard edge.

### Surface Hierarchy & Nesting
Treat the interface as a physical environment. 
- Use `surface-container-lowest` to `surface-container-highest` to create a sense of stacked materials (e.g., a thick linen card sitting on a stone table).
- **The Glass & Gradient Rule:** For floating elements, use `surface` colors at 70-80% opacity with a `backdrop-blur` of 20px-40px. This creates a "frosted glass" effect that allows the underlying content to bleed through, softening the overall composition.
- **Signature Textures:** For primary CTAs, do not use a flat fill. Apply a subtle linear gradient from `primary` to `primary-dim` (top-left to bottom-right) to give the element a tactile, metallic sheen.

---

## 3. Typography
Typography is the primary vehicle for our luxury brand identity. It should feel like a masthead for a boutique publication.

*   **Display (Noto Serif):** High-contrast and elegant. Use `display-lg` (3.5rem) with reduced letter-spacing (-0.02em) for hero headlines. This conveys authority and timelessness.
*   **Headline (Noto Serif):** Used for section headers. The contrast between the serif's curves and the layout's sharp edges creates visual interest.
*   **Body (Manrope):** A clean, airy sans-serif. We use `body-md` (0.875rem) with a `light` or `thin` weight (300-400) and generous line-height (1.6) to ensure the text "breathes."
*   **Labels (Manrope):** Use `label-md` in all-caps with increased letter spacing (+0.1em) for navigation or metadata. This mimics the small-print aesthetic of architectural blueprints.

---

## 4. Elevation & Depth
In this system, elevation is a whisper, not a shout.

*   **Tonal Layering:** Depth is achieved by "stacking." A `surface-container-lowest` card on a `surface-container-low` background provides enough contrast to imply lift without traditional shadows.
*   **Ambient Shadows:** When a shadow is required for a floating component (like a modal or dropdown), use a massive blur (60px-100px) and a very low opacity (4%-6%). The shadow color must be a tinted version of `on-surface`, never a neutral hex gray.
*   **The "Ghost Border" Fallback:** If an element requires a border for accessibility (e.g., an input field), use the `outline-variant` token at 20% opacity. 100% opaque borders are strictly forbidden.

---

## 5. Components

### Buttons
- **Primary:** `primary` background with `on-primary` text. Rectangular (0px radius). Use a subtle gradient. Padding: 16px 32px.
- **Secondary:** `surface` background with a "Ghost Border" (`outline-variant` at 20%).
- **Tertiary:** Text-only in `primary` with a 1px underline that fades in on hover.

### Cards & Lists
- **Rule:** Forbid divider lines.
- Use `surface-container-low` for card backgrounds and separate them with 48px or 64px of vertical space. 
- Editorial lists should use `label-sm` for numbering (e.g., "01.", "02.") in `tertiary` (Muted Gold) to add a decorative, rhythmic element.

### Input Fields
- Avoid boxed inputs. Use a bottom-border-only approach with `outline-variant` at 30% opacity. 
- On focus, transition the bottom border to `primary` and subtly shift the background to `surface-container-low`.

### Interactive Progress / Indicators
- Use extremely thin (1px or 2px) lines for progress bars using the `tertiary` (gold) token to feel like fine jewelry or architectural detailing.

---

## 6. Do’s and Don’ts

### Do
- **Use Intentional Asymmetry:** Offset images and text blocks to create a custom, high-end feel.
- **Embrace White Space:** If a section feels crowded, double the padding. White space is a luxury commodity.
- **Tonal Contrast:** Use `surface-bright` against `surface-dim` for subtle, sophisticated sectioning.
- **Accessibility:** Ensure that while colors are muted, the contrast between text (`on-surface`) and background meets AA standards.

### Don’t
- **No Rounded Corners:** Everything is 0px. Softness comes from lighting and color, not geometry.
- **No "Startup" Shadows:** Avoid the heavy, tight shadows seen in generic UI kits.
- **No Vibrant Colors:** The only "pop" allowed is the `tertiary` gold accent, and even then, use it sparingly (e.g., a single icon or a thin line).
- **No Standard Grids:** Avoid 12-column layouts that look like a Bootstrap template. Break the grid with overlapping elements or large margins.