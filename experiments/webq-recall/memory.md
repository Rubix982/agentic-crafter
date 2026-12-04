# R-057 · Core Web Vitals and WCAG 2.2, from memory

Written 2026-12-04 by Claude from memory, before fetching any source.

web.dev, Core Web Vitals
- CW1 Three metrics: Largest Contentful Paint (good ≤ 2.5 s), Interaction to Next Paint (good ≤ 200 ms; replaced First Input Delay in March 2024), Cumulative Layout Shift (good ≤ 0.1).
- CW2 Assessed at the 75th percentile of page loads, separately for mobile and desktop, from field data (Chrome UX Report).
- CW3 Lab tools (Lighthouse) cannot measure INP directly; field data differs from lab data.

W3C, WCAG 2.2 (October 2023)
- WC1 Four principles: perceivable, operable, understandable, robust (POUR); levels A, AA, AAA; most laws reference AA.
- WC2 Text contrast at least 4.5:1 (3:1 for large text) at AA.
- WC3 All functionality available from a keyboard; visible focus; WCAG 2.2 added Focus Not Obscured, Target Size (Minimum) 24 by 24 CSS pixels, Dragging Movements, Accessible Authentication, Redundant Entry, Consistent Help.
- WC4 4.1.1 Parsing was removed (obsolete) in 2.2.
