```markdown
# Design System Strategy: The Architectural Monolith

## 1. Overview & Creative North Star
**The Creative North Star: "Architectural Stillness"**

This design system is a rejection of the frantic, "attention-economy" UI of the modern web. Inspired by the spatial philosophy of Aman Resorts and the precision of high-end architectural studios, it treats the digital viewport as a physical gallery space. 

The system moves beyond "templates" by embracing **intentional asymmetry** and **massive negative space**. We do not fill the screen; we curate it. By utilizing extreme typographic scale and a "silent" color palette, we convey a level of confidence that only "quiet luxury" can afford. The goal is to make the user feel as though they are navigating a boutique physical space where every element has been placed by hand.

---

## 2. Colors
The palette is rooted in the earth: stone, charcoal, and shadow. It is designed primarily for a dark-mode experience that feels "illuminated" rather than just "dark."

### Palette Strategy
- **Primary (`#cfc5b6`)**: This is our "Stone." Use it for key brand moments and primary actions. It should feel like a sliver of light hitting a dark wall.
- **Surface & Background (`#0e0e0e`)**: The "Onyx" void. It provides the depth upon which all other elements rest.
- **Tonal Hierarchy**: Use `surface-container-low` (`#131313`) through `surface-container-highest` (`#252626`) to define content areas.

### The "No-Line" Rule
To maintain an architectural feel, **explicit 1px solid borders are prohibited** for sectioning content. Boundaries must be defined through:
- **Background Shifts**: Use a `surface-container-low` section sitting against a `surface` background to denote a change in context.
- **Negative Space**: A 160px vertical gap is a more effective divider than a line.

### Surface Hierarchy & Nesting
Think of the UI as layers of stacked stone. 
- Use `surface-container-lowest` (`#000000`) for the base.
- Place `surface-container` (`#191a1a`) cards atop it.
- Reserve `surface-bright` (`#2c2c2c`) for subtle hover states or interactive "lifts."

### Glass & Texture
While the prompt forbids flashy gradients, a "Natural Diffusion" is encouraged. Use the `surface-tint` (`#cfc5b6`) at 2%–5% opacity with a high `backdrop-blur` (30px+) for floating navigation or overlays. This creates a "frosted glass" effect that mimics light passing through semi-opaque quartz.

---

## 3. Typography
The typography system relies on the tension between the organic, historical feel of the Serif and the clinical, modern precision of the Sans-Serif.

- **Headlines (Newsreader)**: These are the "Editorial Voice." Use `display-lg` (3.5rem) and `display-md` (2.75rem) with tight leading (e.g., 1.1) to create a sense of authoritative scale. Headlines should often be placed asymmetrically—pushed to one side of the grid.
- **Body & Labels (Inter)**: The "Metadata." Use `body-md` (0.875rem) with **generous tracking** (0.05em to 0.1em). This "airy" sans-serif provides a high-contrast counterpoint to the dense, sharp Serif headings.
- **Tone**: Large headers should feel like a masthead; body text should feel like an architectural legend.

---

## 4. Elevation & Depth
In this design system, depth is a matter of light, not physics.

- **The Layering Principle**: Depth is achieved by stacking `surface-container` tiers. A `surface-container-high` (`#1f2020`) element on a `surface` (`#0e0e0e`) background creates a natural, soft lift without the need for artificial shadows.
- **Ambient Shadows**: If a floating element (like a modal) is required, use an extra-diffused shadow:
  - `box-shadow: 0 40px 80px rgba(0, 0, 0, 0.5);`
  - The shadow must be invisible at a glance, only felt as a "softness" around the edges.
- **The "Ghost Border" Fallback**: If accessibility requires a container boundary, use the `outline-variant` (`#484848`) at **15% opacity**. It should be a suggestion of a border, not a hard stop.
- **Hard Edges**: With a `0px` roundedness scale, every corner must be a perfect right angle. This reinforces the "architectural" and "structural" nature of the brand.

---

## 5. Components

### Buttons
- **Primary**: Sharp corners (`0px`), Background: `primary` (`#cfc5b6`), Text: `on-primary` (`#463f34`). 
- **Secondary**: Sharp corners, Background: `transparent`, Border: `outline` (`#767575`) at 30% opacity.
- **Interaction**: On hover, the primary button should shift to `primary-dim` (`#c1b7a9`) with a subtle 4px translation—movement should be "quiet" and deliberate.

### Inputs & Fields
- **Styling**: Underline-only or subtle `surface-container` fills. 
- **Focus State**: Transition the underline from `outline-variant` to `primary`. 
- **Error**: Use `error_dim` (`#bb5551`) for text. Avoid bright "emergency" reds; use the muted, desaturated tones provided in the palette.

### Cards & Lists
- **Rule**: **No divider lines.**
- **Implementation**: Separate list items with generous vertical padding (32px+). For cards, use `surface-container-low` against the primary `surface`. The change in hex code from `#0e0e0e` to `#131313` is enough to define the container for a sophisticated eye.

### Editorial Accents (Custom Component)
- **The "Stone Spacer"**: Vertical or horizontal bars (2px wide) using the `primary` token at 20% opacity. These act as architectural "guides" within the asymmetrical grid, grounding the floating text.

---

## 6. Do's and Don'ts

### Do
- **Embrace Asymmetry**: Align a headline to the left 2-columns and the body text to the right 6-columns, leaving the center 4-columns empty.
- **Use "Scale as Signal"**: If something is important, make it massive, not colorful.
- **Respect the Grid**: Even in asymmetry, elements must align to a strict (though non-traditional) grid.

### Don't
- **No Rounded Corners**: Absolutely no border-radius. Everything is a hard edge.
- **No Standard Transitions**: Avoid "bouncy" or "snappy" animations. Use slow, linear-out-slow-in easings (e.g., `cubic-bezier(0.2, 0, 0, 1)`).
- **No Icon Overload**: Only use icons if they are essential for utility. Never use icons as "decoration."
- **No Gradients**: The depth must come from the relationship between flat hex codes and light-source simulation (Glassmorphism), not linear-gradient fills.

---

### Director's Closing Note
This system is designed for a client who does not need to shout. Every pixel of negative space is a statement of wealth and time. When building with this system, your most powerful tool is what you choose to leave out. If the layout feels "empty," you are likely heading in the right direction. Just ensure that what remains is perfectly typeset and precisely aligned.```