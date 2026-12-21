# Bressan fire confinement

**Pranav Bijwe · 21 December 2026**

The proposed lower bound for the critical construction speed is **1.6602**. The argument treats a planar fire spreading at unit speed from a disk. A builder can place barriers in disconnected pieces and switch locations freely, subject to the cumulative length budget. The conjectured threshold of 2 remains open.

[Read the proof](joint-comparison/PROOF.md) · [Run the verification](joint-comparison/README.md) · [Earlier results](EARLIER.md)

## What changes

Building on [Bressan and Talamini](https://arxiv.org/abs/2610.36919), the argument compares the burned region at two times. The [previous calculation](weighted-comparison/) gave 1.6398402111. The new comparison limits the combined contribution of the two excess areas. A backward estimate then controls how that limit affects the proof.

## Verification and scope

The written proof supplies the geometric and measure-theoretic arguments. Python with Arb checks the numerical inequalities using outward-rounded intervals. Lean 4.37.0 checks selected arithmetic implications. The full proof has not been formalized in Lean or externally peer reviewed. No priority claim is made.

Pranav Bijwe directed the work and takes scholarly responsibility. DeepSeek v4.1 Flash workers through OpenCode explored parameters, tested estimates and helped draft the arguments. Astra coordinated the research and contributed proof refinements and independent verification. Google Antigravity (Gemini/Neon) provided the earlier research framework.

[MIT license](LICENSE)
