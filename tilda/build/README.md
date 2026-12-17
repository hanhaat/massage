Tilda copies (2026-12-17, assets moved off GitHub to static.tildacdn.com):
- site-hero-v6.full.html -> T123 6809225601 (hero + ScrollTrigger inline; T123 limit is 120 000 chars)
- mm-gsap-block.html     -> T123 6962917601 right after the hero (GSAP core)
Hero waits for window.gsap && window.ScrollTrigger (polling), so block order is not critical.
