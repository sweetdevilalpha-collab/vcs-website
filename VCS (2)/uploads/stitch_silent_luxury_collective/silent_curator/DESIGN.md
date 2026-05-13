# Design System Document: The Silent Curator

## 1. Overview & Creative North Star
This design system is a manifestation of ultra-luxury editorial design, where the interface acts as a quiet, invisible host. The **Creative North Star is "The Silent Curator."** 

Unlike traditional digital interfaces that demand attention through movement and density, this system prioritizes the "pause." It breaks the standard template-driven look by employing intentional asymmetry, expansive negative space, and cinematic imagery. The experience should feel less like a website and more like a private walkthrough of a contemporary art gallery—grounded, rhythmic, and deeply intentional. We do not fill space; we curate it.

## 2. Colors
The palette is built on the interplay of light and shadow, using warm, organic neutrals to prevent the high contrast from feeling clinical.

*   **Foundation:** The `background` (#F9F9F9) is a warm alabaster, providing a tactile, paper-like quality. 
*   **Typography & Contrast:** Core content uses `on_surface` (#2D3435), a deep charcoal that avoids the harshness of pure black, while `primary` (#5F5E5E) provides a soft, stony grey for secondary information.
*   **The "No-Line" Rule:** Standard 1px solid borders for sectioning are strictly prohibited. Boundaries must be defined through:
    1.  **Background Shifts:** Moving from `surface` to `surface_container_low` (#F2F4F4).
    2.  **White Space:** Utilizing the extreme spacing scale to denote context changes.
*   **Surface Hierarchy:** Depth is created by nesting containers. A "floating" element should use `surface_container_lowest` (#FFFFFF) to appear as a crisp sheet of paper resting on the alabaster base.
*   **Signature Textures:** Use subtle gradients transitioning from `primary` to `primary_container` (#E5E2E1) for large-scale immersive backgrounds to mimic the natural fall of light on stone.

## 3. Typography
Typography is the voice of the Silent Curator. It relies on extreme contrast between high-character serifs and technical, wide-tracked sans-serifs.

*   **Display & Headlines (Newsreader):** Use `display-lg` through `headline-sm` for editorial moments. These should feature generous leading (1.2–1.4) to allow the letterforms to breathe. 
*   **Body & Utility (Manrope):** All functional text—`body`, `label`, and `title`—uses Manrope. 
*   **The Tracking Signature:** Navigation items and section labels (`label-md`, `label-sm`) must use `tracking-widest` (0.15em to 0.2em). This conveys a sense of luxury and slow pace.
*   **Intentionality:** Titles are often set in `label-md` uppercase with wide tracking to act as architectural markers rather than just headers.

## 4. Elevation & Depth
In this system, "Elevation" does not mean "Drop Shadow." We achieve depth through **Tonal Layering** and atmospheric effects.

*   **The Layering Principle:** Stack `surface-container` tiers to create a physical sense of objects resting on one another. A card component should be `surface_container_lowest` on a `surface` background.
*   **Ambient Shadows:** If an element must float (e.g., a modal or a primary menu), use shadows with a blur radius of 40px–80px and an opacity of 4%–6%. The shadow color must be a tinted version of `on_surface`, never pure black.
*   **Ghost Borders:** When a container requires a boundary (e.g., an input field), use a `outline_variant` (#ADB3B4) at 15% opacity. It should be felt, not seen.
*   **Glassmorphism:** For overlays, use `surface_container_low` at 80% opacity with a `backdrop-filter: blur(20px)`. This creates a "frosted glass" effect that maintains the color story of the content beneath it.

## 5. Components

### Buttons
*   **Primary:** A solid rectangular block using `on_surface` background and `surface` text. No rounded corners (`0px`).
*   **Secondary:** A "Ghost" style. No container, only `label-md` text with a subtle `outline_variant` 1px underline that extends 8px beyond the text width.
*   **Interaction:** On hover, a slow (400ms) opacity shift. No movement.

### Input Fields
*   **Styling:** A single 1px architectural line (`outline_variant`) at the bottom. No side borders. 
*   **Labels:** Use `label-sm` with wide tracking, placed 12px above the input line.
*   **Error State:** Use `error` (#9F403D) only for the underline and helper text.

### Cards & Lists
*   **Structure:** Forbid divider lines. Use `160px` vertical margins between list items or shift the background to `surface_container_low`.
*   **Imagery:** Cards should be dominated by imagery. Text should be positioned asymmetrically—often overlapping the image edge slightly or aligned to a far-right column.

### Navigation
*   **The Vertical Menu:** A full-screen overlay using `surface_bright` and `display-md` serif typography. Transitions must be "high-latency" (subtle fades and slow masks).

## 6. Do's and Don'ts

### Do
*   **DO** use asymmetric grids. Align an image to the left and its caption to the far right, leaving the center empty.
*   **DO** use 160px+ vertical padding between major sections to enforce a slow scrolling speed.
*   **DO** treat imagery as fine art. Every photo should feel cinematic and high-resolution.
*   **DO** use `0px` border-radius for every element to maintain an architectural, monolithic feel.

### Don't
*   **DON'T** use "standard" shadows or high-contrast borders. This breaks the "Silent Curator" atmosphere.
*   **DON'T** use rapid or "snappy" animations. If an element appears, it should fade in like mist.
*   **DON'T** crowd the interface. If you feel a section needs more content, it likely needs more space instead.
*   **DON'T** use bright, saturated colors. All colors must be derived from the provided neutral and tonal tokens.