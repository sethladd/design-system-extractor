# DESIGN.md Template

Use this template as the starting structure for the DESIGN.md output file. Fill in each section
with data extracted from the website. Delete sections that don't apply (e.g., if a site has no
forms, skip the Forms subsection of Components). Add subsections as needed.

---

# [Site Name] — Design System

> Extracted from [URL] on [Date]

## Design Philosophy

[1-2 paragraphs describing the overall visual language, mood, and brand personality.
What does the design communicate? Who is the target audience? What emotional response
does the design aim to evoke? How do the visual choices work together to achieve this?]

---

## Color System

### Primary Palette

| Role | Color | Hex | Usage |
|------|-------|-----|-------|
| Primary | [swatch description] | `#XXXXXX` | [Main CTAs, links, brand accents] |
| Secondary | [swatch description] | `#XXXXXX` | [Supporting UI, secondary actions] |
| Accent | [swatch description] | `#XXXXXX` | [Highlights, notifications, emphasis] |

### Neutral Palette

| Role | Color | Hex | Usage |
|------|-------|-----|-------|
| Background | [swatch description] | `#XXXXXX` | [Page backgrounds] |
| Surface | [swatch description] | `#XXXXXX` | [Cards, panels, elevated surfaces] |
| Border | [swatch description] | `#XXXXXX` | [Dividers, input borders] |
| Text Primary | [swatch description] | `#XXXXXX` | [Headings, body text] |
| Text Secondary | [swatch description] | `#XXXXXX` | [Captions, metadata, placeholders] |

### Semantic Colors

| Role | Hex | Usage |
|------|-----|-------|
| Success | `#XXXXXX` | [Success states, confirmations] |
| Warning | `#XXXXXX` | [Warnings, caution states] |
| Error | `#XXXXXX` | [Errors, destructive actions] |
| Info | `#XXXXXX` | [Informational states] |

### CSS Custom Properties

[If the site defines CSS custom properties, list them here:]

```css
--color-primary: #XXXXXX;
--color-secondary: #XXXXXX;
/* etc. */
```

---

## Typography

### Font Families

| Role | Family | Source | Fallback Stack |
|------|--------|--------|----------------|
| Headings | [Font name] | [Google Fonts / self-hosted / system] | [fallback, sans-serif] |
| Body | [Font name] | [Google Fonts / self-hosted / system] | [fallback, sans-serif] |
| Monospace | [Font name] | [if used] | [fallback, monospace] |

### Type Scale

| Level | Element | Size | Weight | Line Height | Letter Spacing | Transform |
|-------|---------|------|--------|-------------|----------------|-----------|
| Display | — | Xpx | X00 | X.X | Xpx | — |
| H1 | `<h1>` | Xpx | X00 | X.X | Xpx | — |
| H2 | `<h2>` | Xpx | X00 | X.X | Xpx | — |
| H3 | `<h3>` | Xpx | X00 | X.X | Xpx | — |
| H4 | `<h4>` | Xpx | X00 | X.X | Xpx | — |
| Body | `<p>` | Xpx | X00 | X.X | Xpx | — |
| Small | `<small>` | Xpx | X00 | X.X | Xpx | — |
| Caption | — | Xpx | X00 | X.X | Xpx | — |

### Usage Notes

[Any observations about how typography is used: heading capitalization conventions,
how emphasis is handled (bold vs color vs size), use of italic, link text styling, etc.]

---

## Spacing & Layout

### Spacing Scale

[Identify the base unit and the scale. Example:]

| Token | Value | Usage |
|-------|-------|-------|
| xs | 4px | [Tight gaps, icon padding] |
| sm | 8px | [Inline spacing, small gaps] |
| md | 16px | [Standard padding, component gaps] |
| lg | 24px | [Section padding, card padding] |
| xl | 32px | [Large section gaps] |
| 2xl | 48px | [Hero padding, major section breaks] |
| 3xl | 64px | [Page-level vertical rhythm] |

### Grid System

- **Max container width**: [e.g., 1200px, 1440px]
- **Column count**: [e.g., 12-column grid]
- **Gutter width**: [e.g., 24px]
- **Side margins**: [e.g., 16px mobile, 40px desktop]

### Breakpoints

[If observable from the page or CSS:]

| Name | Width | Notes |
|------|-------|-------|
| Mobile | < Xpx | [Single column] |
| Tablet | Xpx–Xpx | [2-column layouts] |
| Desktop | > Xpx | [Full layout] |

---

## Effects

### Border Radii

| Token | Value | Usage |
|-------|-------|-------|
| none | 0 | [Sharp corners] |
| sm | Xpx | [Subtle rounding on inputs, small elements] |
| md | Xpx | [Buttons, cards] |
| lg | Xpx | [Containers, modals] |
| full | 9999px / 50% | [Circular avatars, pill buttons] |

### Shadows

| Token | Value | Usage |
|-------|-------|-------|
| sm | [box-shadow value] | [Subtle lift, input focus] |
| md | [box-shadow value] | [Cards, dropdowns] |
| lg | [box-shadow value] | [Modals, popovers] |

### Borders

| Style | Usage |
|-------|-------|
| [e.g., 1px solid #E5E7EB] | [Dividers, input borders] |
| [e.g., 2px solid #3B82F6] | [Focus rings, active states] |

### Transitions

[Common transition patterns observed:]

| Property | Duration | Easing | Usage |
|----------|----------|--------|-------|
| [e.g., all] | [e.g., 150ms] | [e.g., ease-in-out] | [Hover states] |

---

## Iconography

- **Style**: [Outlined / Filled / Duotone / Mixed]
- **Library**: [e.g., Heroicons, Lucide, FontAwesome, custom SVGs]
- **Default size**: [e.g., 20px / 24px]
- **Color behavior**: [Inherits text color / Fixed color / Contextual]

---

## Component Inventory

### Buttons

#### Primary Button
- **Visual**: [Description of appearance]
- **Styles**: `background: #X; color: #X; padding: Xpx Xpx; border-radius: Xpx; font-weight: X00;`
- **Hover**: [How it changes on hover]
- **Active/Pressed**: [How it changes when clicked]
- **Disabled**: [Appearance when disabled, if observed]
- **Seen on**: [Pages where this appeared]

#### Secondary Button
[Same structure...]

#### Ghost/Text Button
[Same structure...]

### Navigation

#### Header Navigation
- **Layout**: [e.g., Horizontal bar, logo left, links center, CTA right]
- **Behavior**: [Sticky? Transparent on hero? Changes on scroll?]
- **Mobile**: [Hamburger menu? Bottom nav?]
- **Styles**: [Key CSS values]

#### Footer
- **Layout**: [Column structure, content sections]
- **Styles**: [Background, text colors, link styles]

### Cards

#### [Card Type Name]
- **Visual**: [Description]
- **Styles**: [Key CSS values]
- **Hover**: [Effect, if any]
- **Content structure**: [Image + title + description + CTA, etc.]

### Forms

#### Text Input
- **Default**: [Appearance description and key styles]
- **Focus**: [Focus ring style, border changes]
- **Error**: [Error state if observed]
- **Placeholder**: [Placeholder text styling]

#### [Other form elements as observed...]

### [Other Components]

[Add sections for any other components observed: modals, tooltips, tabs, accordions,
progress bars, badges, alerts, avatars, breadcrumbs, pagination, etc.]

---

## Interaction Patterns

### Hover States
[General approach to hover effects across the site. Do elements change color? Scale?
Show shadows? Underline? How consistent is the hover treatment?]

### Focus States
[How focus indicators work. Custom focus rings? Default browser outlines? Color and style.]

### Transitions & Animations
[Common motion patterns. Page transitions? Scroll-triggered animations?
Loading states? Micro-interactions?]

### Navigation Behavior
[How pages load. Full page refresh? SPA transitions? Scroll behavior?
Anchor link scrolling?]

---

## Layout Patterns

### Homepage
[Describe the homepage layout pattern: hero section + feature grid + testimonials + CTA, etc.]

### Content Page
[Blog post or article layout: header + content + sidebar, or single-column with max-width, etc.]

### Listing Page
[Grid of cards, list view, filter sidebar, etc.]

### [Other patterns observed]

---

## Accessibility Notes

- **Color Contrast**: [Observations about text/background contrast ratios]
- **Focus Indicators**: [Are custom focus styles present? Sufficient visibility?]
- **ARIA Usage**: [Any ARIA attributes observed in the accessibility tree]
- **Keyboard Navigation**: [Any observations about tab order, keyboard shortcuts]
- **Alt Text**: [Are images properly labeled?]
- **Semantic HTML**: [Does the site use semantic elements? Heading hierarchy?]
