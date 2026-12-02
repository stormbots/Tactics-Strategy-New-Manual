# Skyview Robot Design Dashboard style

The approved REBUILT draft in [index.html](index.html) sets the visual baseline for future seasons and revisions of this page. Use its semantic CSS variables and component styles when adding content or controls. The dashboard remains a single HTML file with its stylesheet embedded so students can use it offline. Keep this reference and the inline CSS in sync when an approved style change is made.

The colors come from the [Skyview installer stylesheet](https://github.com/stormbots/tactics-strategy-dev-environments/blob/a31c94b347b93869e86736e69cb3de3e21e7cce7/installer/src/style.css). The dashboard follows the browser’s preferred color scheme before the first paint and responds to preference changes. The dark theme toggle overrides that preference for the current page load. Apply colors by role so both themes work with the same component markup.

| CSS variable | Role | Light | Dark |
| --- | --- | --- | --- |
| `--text` | Main text | `#172b4d` | `#e8eef5` |
| `--muted` | Supporting text | `#4b5f76` | `#b9c7d8` |
| `--canvas` | Page background | `#f4f6f8` | `#101c2e` |
| `--surface` | Panels, dialogs, and controls | `#ffffff` | `#18283f` |
| `--sidebar` | Header background | `#eaf0f5` | `#142238` |
| `--line` | Panel borders and dividers | `#d6dfe7` | `#435771` |
| `--control` | Control boundaries | `#74859a` | `#8296af` |
| `--selected` | Selected controls and emphasized tags | `#d9e3ee` | `#314967` |
| `--subtle` | Secondary surfaces and hover states | `#edf2f7` | `#21344e` |
| `--link` | Underlined links | `#234f7c` | `#b3d5fa` |
| `--focus` | Keyboard focus outline | `#1476bd` | `#9cd3ff` |
| `--primary` | Primary button and brand mark fill | `#172b4d` | `#c9d9ed` |
| `--primary-text` | Text on primary fill | `#ffffff` | `#142238` |
| `--success` | Positive status text | `#246249` | `#8bd9b0` |
| `--warning` | Warning text and border | `#8e501e` | `#f4bc88` |
| `--warning-surface` | Warning background | `#fff7ef` | `#3c2e24` |
| `--progress` | Slider accent and selection indicator | `#274e75` | `#b2cbe8` |
| `--track` | Meter track | `#d3dde8` | `#435771` |
| `--notice` | Rules reference background | `#eaf2fa` | `#203650` |

## Typography and layout

- Use `"Segoe UI", system-ui, sans-serif` with a `1rem` body size and `1.5` line height. Use local fonts so the file works offline.
- Use a fluid page title from `2rem` to `3.25rem` with tight tracking, `1.32rem` panel headings, and `1.04rem` subheadings. Headings use `1.2` line height. Use tabular figures for changing weight values.
- Keep the compact Skyview Robotics header, the concept controls above the workspace, and the three panels in reading order: Design goals, Feature shortlist, Concept review. The content is capped at `1380px`. At `1100px` and below, move Concept review below the first two panels. At `680px` and below, stack all panels in one column.
- Reuse the existing outlined panels with `12px` corners, approximately `1rem` padding and gaps, `7px` control corners, and compact text labels for priorities. Keep primary actions visually distinct and use the existing notice and warning treatments.

Keep icon-only header and dialog actions at least `44px` square. Use inline SVG with `currentColor`, accessible button names, and the existing focus treatment.

## Live contribution meters

Use one compact segmented track per goal. The fill shows the active concept’s weighted contribution, and a tick marks the comparison concept. Automatically compare Early season and Late season using a shared scale. Retain the exact values and concept labels alongside each meter so color remains optional for reading results.

| CSS variable | Meaning | Light | Dark |
| --- | --- | --- | --- |
| `--meter-low` | Low or negative contribution | `#a02f31` | `#ff8588` |
| `--meter-mid` | Midpoint contribution | `#b27d00` | `#f3cb55` |
| `--meter-high` | High contribution | `#246249` | `#8bd9b0` |

Blend from red to yellow through the lower half of the positive scale and from yellow to green through the upper half. Negative contributions extend left of zero and use red. The colors describe magnitude. Use separate feasibility messages for constraints and warnings. Honor reduced motion and use system colors for the meters in forced-colors mode.

## Accessibility

Preserve the WCAG 2.2 AA target across both themes. Keep the skip link, meaningful headings, labeled native controls, visible keyboard focus, and appropriate status announcements. Use the `3px` focus outline with `3px` offset and the existing `44px` minimum height for buttons and standard fields. Communicate priority, selection, warnings, and results with text or another noncolor cue. Preserve forced-colors support and single-column reflow at `320px`. Keep dialogs keyboard operable and return focus to a useful control after dismissal.

For future interface revisions, review the changed states in both themes and at narrow and wide widths. Check keyboard access and focus, zoom and reflow, text and control contrast, and screen reader labels and announcements. Automated checks supplement manual accessibility review.
