---
name: design-system-extractor
description: >
  Derive a complete design system and design language from any live website by opening it in a browser,
  scrolling through pages, clicking around, and extracting visual tokens, component patterns, and
  interaction behaviors. Produces a comprehensive DESIGN.md file documenting the site's design system.
  Use this skill whenever the user wants to reverse-engineer, document, or understand a website's design
  system, visual language, UI patterns, or component library. Triggers on requests like "extract the
  design system from this site", "what does this website's design language look like", "document the
  UI patterns on this page", "reverse-engineer the design tokens", "create a design system reference
  from this URL", or any mention of deriving, capturing, or analyzing a website's visual design.
  Also triggers when a user says things like "I want to build something that looks like this site" or
  "what design patterns does this website use".
---

# Design System Extractor

## Overview

This skill turns any live website into a structured DESIGN.md document that captures the full design
system: color palettes, typography scales, spacing rhythms, component inventory, layout patterns,
interaction behaviors, and the overall design philosophy. It does this by actually browsing the site —
navigating pages, scrolling, hovering, and using JavaScript to extract computed CSS values — then
synthesizing everything into a single reference document.

The output is useful for rebuilding a similar site, creating a design spec, onboarding designers to
an existing product's visual language, or just understanding how a well-designed site is put together.

## Workflow

### Phase 1: Setup and Planning

1. **Get the URL** from the user. If they haven't provided one, ask for it.
2. **Get browser context**: Call `tabs_context_mcp` to see existing tabs, then `tabs_create_mcp` to
   create a fresh tab for this work.
3. **Navigate to the homepage** using the `navigate` tool.
4. **Take an initial screenshot** using the `computer` tool with `action: screenshot` to confirm the
   page loaded and get a sense of the overall design.
5. **Handle cookie banners/popups**: If a cookie consent banner or popup appears, dismiss it
   (decline cookies if possible for privacy, or accept if that's the only option) so it doesn't
   obscure the design you're trying to capture.
6. **Plan the exploration route**: Read the page to identify the main navigation links. Pick 5-8
   representative pages that are likely to reveal different parts of the design system. Good targets:
   - Homepage (already loaded)
   - An interior content page (blog post, article, product detail)
   - A listing/grid page (blog index, product catalog, gallery)
   - A form page (contact, sign up, login)
   - An about/team page (often has unique layout)
   - A page with data visualization or special UI (pricing, dashboard, features)

### Phase 2: Extract Design Tokens

On the homepage (and later pages), run JavaScript to extract the foundational design tokens.
Use the `javascript_tool` for each extraction. This is the most important phase because it
produces the precise CSS values that make the design system reproducible.

#### Color Palette

Run this extraction script on the page:

```javascript
(function() {
  const colors = new Map();
  const elements = document.querySelectorAll('*');

  elements.forEach(el => {
    const style = getComputedStyle(el);
    const props = [
      'color', 'backgroundColor', 'borderColor',
      'borderTopColor', 'borderBottomColor', 'borderLeftColor', 'borderRightColor',
      'outlineColor', 'boxShadow', 'textDecorationColor'
    ];

    props.forEach(prop => {
      const val = style[prop];
      if (val && val !== 'rgba(0, 0, 0, 0)' && val !== 'transparent' && val !== 'none') {
        const count = colors.get(val) || 0;
        colors.set(val, count + 1);
      }
    });
  });

  // Sort by frequency and return top 30
  return Array.from(colors.entries())
    .sort((a, b) => b[1] - a[1])
    .slice(0, 30)
    .map(([color, count]) => ({ color, count }));
})();
```

After extraction, you can optionally use `scripts/example.py` (a color conversion helper) to convert
the raw rgb/rgba values to hex and get suggested semantic roles. Save the JSON output from the
JavaScript to a temp file and run: `python3 scripts/example.py /tmp/colors.json`

Also extract CSS custom properties (design tokens) if the site uses them:

```javascript
(function() {
  const root = getComputedStyle(document.documentElement);
  const sheets = Array.from(document.styleSheets);
  const customProps = new Map();

  sheets.forEach(sheet => {
    try {
      Array.from(sheet.cssRules || []).forEach(rule => {
        if (rule.selectorText === ':root' || rule.selectorText === 'html') {
          const text = rule.cssText;
          const matches = text.matchAll(/--([\w-]+)\s*:\s*([^;]+)/g);
          for (const m of matches) {
            customProps.set('--' + m[1], m[2].trim());
          }
        }
      });
    } catch(e) {} // Skip cross-origin sheets
  });

  return Object.fromEntries(customProps);
})();
```

#### Typography

```javascript
(function() {
  const typography = new Map();
  const textElements = document.querySelectorAll(
    'h1, h2, h3, h4, h5, h6, p, a, li, span, button, label, input, blockquote, figcaption, th, td'
  );

  textElements.forEach(el => {
    if (el.textContent.trim().length === 0) return;
    const style = getComputedStyle(el);
    const key = JSON.stringify({
      fontFamily: style.fontFamily,
      fontSize: style.fontSize,
      fontWeight: style.fontWeight,
      lineHeight: style.lineHeight,
      letterSpacing: style.letterSpacing,
      textTransform: style.textTransform
    });

    const existing = typography.get(key);
    if (existing) {
      existing.count++;
      existing.elements.add(el.tagName.toLowerCase());
    } else {
      typography.set(key, {
        ...JSON.parse(key),
        count: 1,
        elements: new Set([el.tagName.toLowerCase()])
      });
    }
  });

  return Array.from(typography.values())
    .sort((a, b) => b.count - a.count)
    .slice(0, 20)
    .map(t => ({
      ...t,
      elements: Array.from(t.elements)
    }));
})();
```

Also extract which web fonts are loaded (helps identify the font source for the typography section):

```javascript
(function() {
  const fonts = [];
  document.fonts.forEach(f => {
    fonts.push({
      family: f.family,
      weight: f.weight,
      style: f.style,
      status: f.status
    });
  });

  // Also check for Google Fonts or other font service links
  const fontLinks = Array.from(document.querySelectorAll('link[href*="fonts"]'))
    .map(l => l.href);

  return { loadedFonts: fonts, fontLinks };
})();
```

#### Spacing and Layout

```javascript
(function() {
  const spacingValues = new Map();
  const containers = document.querySelectorAll('main, section, article, div, header, footer, nav, aside');

  containers.forEach(el => {
    const style = getComputedStyle(el);
    ['padding', 'margin', 'gap', 'rowGap', 'columnGap'].forEach(prop => {
      ['Top', 'Right', 'Bottom', 'Left', ''].forEach(dir => {
        const fullProp = prop + dir;
        const val = style[fullProp];
        if (val && val !== '0px' && val !== 'auto' && val !== 'normal') {
          const count = spacingValues.get(val) || 0;
          spacingValues.set(val, count + 1);
        }
      });
    });
  });

  return Array.from(spacingValues.entries())
    .sort((a, b) => b[1] - a[1])
    .slice(0, 20)
    .map(([value, count]) => ({ value, count }));
})();
```

#### Borders, Shadows, and Radii

```javascript
(function() {
  const radii = new Map();
  const shadows = new Map();
  const borders = new Map();
  const all = document.querySelectorAll('*');

  all.forEach(el => {
    const style = getComputedStyle(el);

    const br = style.borderRadius;
    if (br && br !== '0px') {
      radii.set(br, (radii.get(br) || 0) + 1);
    }

    const bs = style.boxShadow;
    if (bs && bs !== 'none') {
      shadows.set(bs, (shadows.get(bs) || 0) + 1);
    }

    const bw = style.borderWidth;
    const bStyle = style.borderStyle;
    if (bw !== '0px' && bStyle !== 'none') {
      const key = `${bw} ${bStyle} ${style.borderColor}`;
      borders.set(key, (borders.get(key) || 0) + 1);
    }
  });

  return {
    borderRadii: Array.from(radii.entries()).sort((a, b) => b[1] - a[1]).slice(0, 10),
    boxShadows: Array.from(shadows.entries()).sort((a, b) => b[1] - a[1]).slice(0, 10),
    borders: Array.from(borders.entries()).sort((a, b) => b[1] - a[1]).slice(0, 10)
  };
})();
```

### Phase 3: Page-by-Page Exploration

Keep running notes as you explore each page. Build up a mental inventory of components, patterns,
and any new design tokens you discover. You'll synthesize everything at the end, so focus on
observing and extracting during this phase.

For each of the 5-8 planned pages:

1. **Navigate** to the page using the `navigate` tool.
2. **Take a screenshot** using `computer` tool with `action: screenshot` to see the layout.
3. **Scroll down the page** using the `computer` tool (action: scroll, scroll_direction: down)
   and take additional screenshots at different scroll positions. Most pages need 2-3 screenshots
   to capture the full layout.
4. **Identify UI components** on each page. Use `read_page` to get the accessibility tree, which
   reveals the component structure (buttons, forms, navigation, cards, modals, etc.).
5. **Extract page-specific CSS** if you notice unique components not seen before. Use `javascript_tool`
   to get computed styles for interesting elements.
6. **Test interactions** where appropriate:
   - Hover over buttons and links to see hover states (use `computer` tool with action: hover)
   - Take a screenshot after hovering to capture the hover state
   - Open dropdown menus or navigation drawers if present
   - Note any transitions or animations you observe

**What to observe on each page:**
- Layout pattern (single column, multi-column grid, sidebar layout, hero + content, etc.)
- New components not seen on previous pages
- How the page handles empty space, alignment, and visual hierarchy
- Image treatment (rounded corners, aspect ratios, overlays, lazy loading placeholders)
- Any page-specific accent colors or styles
- Responsive clues (viewport-aware layouts, breakpoints if visible)

### Phase 4: Component Inventory

After exploring all pages, compile a component inventory. For each distinct component type you
encountered, document:

- **Name**: A descriptive name (e.g., "Primary Button", "Hero Card", "Navigation Bar")
- **Where seen**: Which pages it appeared on
- **Visual description**: What it looks like
- **Key CSS properties**: The defining styles (extracted values)
- **Variants**: Different states or versions (hover, active, disabled, sizes)
- **Interaction behavior**: What happens when you click/hover/focus

Common components to look for:
- Buttons (primary, secondary, ghost, icon-only)
- Navigation (header, sidebar, footer, breadcrumbs)
- Cards (content cards, product cards, feature cards)
- Forms (inputs, selects, checkboxes, radio buttons, toggles)
- Typography blocks (headings, body text, captions, quotes)
- Media (images, videos, avatars, thumbnails)
- Feedback (alerts, toasts, badges, progress bars)
- Layout (containers, grids, dividers, spacers)

### Phase 5: Synthesize and Write DESIGN.md

Now bring everything together into a single DESIGN.md file. The document should be both a
precise technical reference (with actual CSS values) and a readable design language description
(with qualitative observations about the design philosophy).

Use the template in `references/design-md-template.md` as your starting structure.

**Writing the design language section**: Step back from the raw data and describe the overall
feeling of the design. What mood does it convey? Is it corporate and trustworthy? Playful and
friendly? Minimalist and elegant? How does the color palette support this? How do the typography
choices reinforce the brand personality? This qualitative layer transforms raw CSS values into
a design story that helps people understand the *intent* behind the visual choices.

**Organizing color values**: Convert raw rgba/rgb values to hex where possible for readability.
Group colors into semantic categories: primary, secondary, accent, neutral/gray scale, success,
warning, error, background, surface, text. If the site uses CSS custom properties, prefer those
names.

**Typography scale**: Present the type scale as a clear hierarchy from h1 down to small/caption
text, showing font-family, size, weight, line-height, and letter-spacing for each level.

**Spacing scale**: Identify the spacing rhythm. Most design systems use a base unit (4px, 8px)
with a consistent scale. Look for patterns in the extracted spacing values and document the scale.

Save the final DESIGN.md to the user's workspace folder.

## Output Format

The DESIGN.md should follow the structure in `references/design-md-template.md`. Key sections:

1. **Overview** — Site name, URL, date of extraction, one-paragraph design philosophy summary
2. **Design Philosophy** — Qualitative description of the visual language and brand personality
3. **Color System** — Full palette with hex values, semantic groupings, usage notes
4. **Typography** — Type scale, font families, weight usage, line heights
5. **Spacing & Layout** — Spacing scale, grid system, container widths, breakpoints
6. **Effects** — Border radii, shadows, borders, transitions
7. **Iconography** — Icon style, library if identifiable, sizing
8. **Component Inventory** — Each component with visual description, key styles, variants
9. **Interaction Patterns** — Hover states, focus styles, transitions, animations
10. **Layout Patterns** — Page-level layout templates observed across the site
11. **Accessibility Notes** — Color contrast observations, focus indicators, ARIA usage

## Tips

- **Take lots of screenshots.** They're your primary way of *seeing* the design. Take screenshots
  before and after interactions to capture state changes.
- **Use JavaScript extraction liberally.** Don't guess at color values or font sizes — extract them.
  The JavaScript snippets in Phase 2 are starting points; adapt them to extract whatever you need.
- **Look for patterns, not just values.** A design system is about consistent patterns. If you see
  the same 8px/16px/24px/32px spacing rhythm everywhere, that's a 8px base scale — more useful than
  listing every individual margin value.
- **Cross-reference pages.** Components that appear on multiple pages with consistent styling are
  core to the design system. One-off styles on a single page might be page-specific overrides.
- **Note what's missing.** If a site has no visible focus indicators, inconsistent button styles,
  or clashing font sizes, that's worth documenting too.
- **CSS custom properties are gold.** If a site defines `--color-primary`, `--spacing-lg`, etc.,
  those are the designer's own names for their tokens. Always prefer these over raw values.
