---
status: active
priority: top
updated: 2026-12-16
source: roadmap
---

# Top Plan: Automated Pitch Validation Prototype

## Goal
Add client-side pitch detection so completed exercises can be scored automatically without external API calls.

## Next Action
1. Benchmark YIN vs McLeod Pitch Method in an `AudioWorklet`.
2. Measure mic-to-speaker latency offset on desktop and mobile browsers.
3. Wire pitch output to the existing exercise JSON schema.

## Constraints
- Keep audio processing 100% client-side with zero external CDN requests.
