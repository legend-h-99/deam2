# Deem Association Design System

## Purpose

This guide documents the current UI/UX direction for the Deem Association website and the gradual adoption of shadcn/ui in the Vite React project.

## Brand Tokens

- Primary: deep teal `oklch(43% 0.105 190)`
- Support teal: `oklch(68% 0.105 190)`
- Accent: humane purple `oklch(47% 0.145 322)`
- Warm highlight: gold `oklch(76% 0.14 78)` used sparingly for warmth
- Background surface: `oklch(99% 0.006 190)`
- Soft surface: `oklch(97% 0.018 190)`
- Text: `oklch(24% 0.04 205)`
- Muted text: `oklch(44% 0.032 205)`
- Border: `oklch(88% 0.032 190)`
- Radius: `8px`

The shadcn theme is mapped in `src/styles.css` through Tailwind v4 `@theme inline` tokens. Use the semantic CSS variables from `:root` rather than one-off hex or rgba values.

## Core Components

- `Button`: primary actions, secondary actions, file links, and modal actions.
- `Card`: summary blocks in internal pages.
- `Dialog`: all modal interactions, including join, login, verification, news, and gallery.
- `Tabs`: internal page organization: summary, details, updates, files.
- `Input` and `Select`: forms in modals and newsletter.
- `Badge` and `Alert`: status, license, and verification feedback.
- `Sonner`: toast feedback after successful demo actions.

## UX Rules

- Home page remains intentionally simple: hero, short about section, governance summary, partnerships, newsletter.
- Detailed data lives in internal pages accessed through the header, footer, and cards.
- Each page should show last update metadata.
- Each modal must have a clear title and description.
- Form actions should give immediate feedback through toast or inline success.
- Motion should respect `prefers-reduced-motion`.

## Accessibility

- Site language and direction are Arabic RTL.
- Images need descriptive `alt` text unless decorative.
- Dialogs use shadcn/Radix accessible primitives.
- Focus states use shadcn focus-visible rings plus existing semantic colors.
- Custom buttons and links use the shared `:focus-visible` ring in `src/styles.css`.
- Interactive marquee pauses on hover and stops when reduced motion is enabled.

## Responsive Behavior

- Desktop: compact homepage with clear bands and animated partnerships.
- Tablet: grids reduce to two columns.
- Mobile: grids collapse to one column; header menu becomes compact; actions become full width.

## Testing Checklist

- `npm run build`
- Desktop Playwright smoke test at `1440px`
- Mobile Playwright smoke test at `390px`
- Verify dialogs open and close
- Verify tabs switch in internal pages
- Verify partnership images load
- Verify reduced homepage remains simple
