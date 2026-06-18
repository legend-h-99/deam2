# Deem Association Design System

## Purpose

This guide documents the current UI/UX direction for the Deem Association website and the gradual adoption of shadcn/ui in the Vite React project.

## Brand Tokens

- Primary: teal `#0f827d`
- Accent: purple `#8a52a5`
- Background: white `#ffffff`
- Soft surface: `#f4fbfb`
- Text: `#132f36`
- Muted text: `#64757b`
- Border: `#dceaea`
- Radius: `8px`

The shadcn theme is mapped in `src/styles.css` through Tailwind v4 `@theme inline` tokens.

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
