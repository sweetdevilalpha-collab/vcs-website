# Design System Strategy: The Architectural Silence

## 1. Overview & Creative North Star
The Creative North Star for this design system is **"The Curated Monolith."** 

This system rejects the frantic density of modern "SaaS" interfaces in favor of architectural stillness. We are not building a dashboard; we are designing a digital gallery. The experience must feel "expensive"—not through gold gradients or flashy animations, but through the extreme restraint of space and the precision of typography. 

We break the "template" look by treating the screen as a physical site. We use intentional asymmetry to guide the eye, creating a cadence that feels like walking through a high-end estate. Negative space is not "empty"; it is a structural element that provides authority and breathing room for the content.

## 2. Colors & Materiality
The palette is rooted in the tactile world of high-end construction: Alabaster stone, Obsidian glass, and weathered Stone.

*   **Primary Surface (`surface` / #FAFAFA):** Our Alabaster base. It should feel like a matte, premium paper or a gallery wall.
*   **The Anchor (`on-surface` / #2D3435):** We use a slightly softened Obsidian for text to maintain readability while keeping the high-contrast "editorial" punch.
*   **The Architectural Accent (`secondary` / #635F57):** Our 'Stone' tone. This is used for subtle metadata, secondary labels, and tonal shifts that suggest shadow and depth.

### The "No-Line" Rule & The Hairline Exception
To maintain a premium feel, avoid using 1px solid borders to create "boxes." Instead:
*   **Sectioning:** Define large content areas through subtle background shifts (e.g., moving from `surface` to `surface-container-low`).
*   **The Hairline:** 1px dividers are permitted only when they act as "architectural joints"—vertical or horizontal lines that run the full width of a container or bleed to the edge of the screen, emphasizing the grid rather than enclosing a component.

### Signature Textures
Use `surface-container-highest` for floating elements with a 60% opacity and a 20px `backdrop-blur`. This creates a "Frosted Vellum" effect, allowing the architectural layout to peek through the navigation, suggesting layered transparency.

## 3. Typography: The Editorial Voice
Typography is the most critical asset in this system. It conveys authority through contrast.

*   **The Headline (Newsreader):** Use this high-contrast serif for all `display` and `headline` levels. It suggests heritage, intellect, and exclusivity. 
    *   *Director’s Note:* Avoid standard line heights. Keep headlines tight to feel like a masthead.
*   **The Body (Manrope):** A minimalist sans-serif for `title`, `body`, and `label` levels. 
    *   *The "Expensive" Detail:* All sans-serif type must use generous tracking (letter-spacing). For `label-sm`, use `0.08rem` tracking to mimic the look of luxury blueprints.

## 4. Elevation & Depth
In this system, depth is achieved through **Tonal Layering**, never through heavy drop shadows.

*   **The Layering Principle:** Treat the UI as stacked sheets of material.
    *   Base: `surface`
    *   Low-Level Inset: `surface-container-low` (used for subtle asymmetrical content blocks).
    *   Raised Elements: `surface-container-lowest` (used for cards that need to "pop" against a slightly darker background).
*   **Ambient Shadows:** If an element must float (like a custom dropdown), use an ultra-diffused shadow: `box-shadow: 0 20px 40px rgba(17, 17, 17, 0.04)`. It should be felt, not seen.
*   **The Architectural Corner:** The `borderRadius` scale is strictly **0px**. No exceptions. Curves are a startup cliché; right angles represent architectural precision.

## 5. Components

### Buttons: The Weighted Interaction
*   **Primary:** Solid `on-surface` (Obsidian) with `surface` (Alabaster) text. No rounded corners. The hover state should be a 1:1 color flip (Inverted).
*   **Tertiary:** Only text in `label-md` (Manrope, high tracking) with a 1px hairline underline that appears on hover.

### Input Fields: The Blueprint Style
*   **Visuals:** No enclosing boxes. Use a single bottom hairline (`outline-variant` at 20% opacity).
*   **Focus:** The hairline transitions to 100% `on-surface`. Labels should be `label-sm` (Stone) and positioned above the hairline to feel like a notation on a blueprint.

### Cards & Lists
*   **Cards:** Never use borders. Separate cards using vertical white space (use the top of your Spacing Scale). Use an asymmetrical layout within the card—for example, text aligned left with a large, right-aligned image that bleeds off the card's "invisible" edge.
*   **Lists:** Remove all dividers between list items. Use a `surface-container` background shift on hover to indicate interactivity.

### Navigation: The Gallery Header
*   Use a fixed top navigation with the "Frosted Vellum" glass effect. Use `title-sm` for nav links with generous horizontal padding (48px+) to emphasize the luxury of space.

## 6. Do’s and Don’ts

### Do:
*   **Embrace Asymmetry:** Place a headline on the left and the body text starting at the 60% mark of the grid. 
*   **Use Hairlines as Accents:** Use a single vertical 1px line to separate a sidebar from the main content, running from the top of the viewport to the bottom.
*   **Prioritize Negative Space:** If you think a section needs more content, it probably needs more white space instead.

### Don’t:
*   **No Rounded Corners:** Any radius above 0px breaks the architectural integrity of the system.
*   **No Generic Grids:** Avoid standard 3-column "feature" sections. Use 2:1 or 1:2 ratios to create editorial tension.
*   **No High-Contrast Borders:** Never use a 100% opaque border to box in a component. It creates "visual noise" that destroys the serene vibe.
*   **No "Flashy" Buttons:** Avoid gradients, heavy shadows, or "bouncy" animations. Transitions should be slow (300ms+) and linear/elegant.