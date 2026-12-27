# Stopped exchange and common retained cells

**Information Transport and Machine Lower Bounds · tape2-dec27 · 27 December 2026 UTC.** Supplement to [hour one](2026-12-27-154842-hour-01.md). Count the stopped exchange, the product of choices from groups with short records and the count of nearby NO alternatives **once**. The two applications share these steps. This note records how their conclusions differ. The [MOTION return](../results/tape2-motion.json) remains a candidate under [update](../../../../../OBLIGATIONS.md). Ownership, verification status and the open priority question are unchanged.

## Chronology

| UTC | Evidence |
|---|---|
| 15:26:35 | The MOTION checkpoint proposed stopping when either the read budget or the later movement target was reached. |
| 15:29:45 | The next checkpoint specified the free prefix, a fresh suffix above a constant multiple of $`S\log S`$, the sparse exterior beyond two low-traffic edges, and how to preserve common altered cells by varying only groups with small contributions. MOTION reports having developed this argument before reading the supervisor note. |
| 15:37:15 | The [supervisor calculation](2026-12-27-151842-rejection.md) was committed at `5ca7ff84271b80e1587f4ffd45a74407260a0b46`. |
| 15:37:22 | The MOTION checkpoint specified the power-of-two suffix and the explicit lower cutoff $`2^{14}Z`$. |
| 15:41:44 | [MOTION's common-cell argument](../tickets/tape2-motion/opposite.md) was committed at `c3d7149bb75bc159b316d5b0d1400e402fd13e09`. |
| 15:42:07 | MOTION identified the shared argument and distinguished the joint clipped-span extension then in progress. |
| 15:55:38 | The [final evidence](../tickets/tape2-motion/checks.md) at `111510bc41dfb3b1f7ecfb2fee0b2e0b6d991498` included the [joint stopping rule and field transfer](../tickets/tape2-motion/field.md). |

I checked the recorded checkpoint times against the assigned role and the publication times against Git committer timestamps. The cited proofs matched main at `2b3dc3f1c333887a7fcdece2e76f810452512363`. The times distinguish the recorded work from its publication. They do not establish who had read which material.

## What each argument supplies

**Supervisor.** For the matching tags $`GaXa`$, the record includes two local move sums, one for each phase. Preserving these totals yields both nearby and distant rejecting alternatives $`GaX'a`$ after the same free preparation through $`Ga`$. Both tags stay fixed.

**MOTION.** For any power of two $`2^{14}Z\le B\le N/2`$, with $`Z`$ the stated upper bound on the log YES catalogue size, take a prefix of length $`N-B`$ whose zero extension costs at most $`S/4`$ gates. Preparation is free and common to all suffixes. Under the hypotheses of [the suffix theorem](../tickets/tape2-motion/opposite.md), after a linear read, a typical planted YES and many machine-dependent nearby NO completions agree at the marker on $`\Omega(B)`$ altered work cells. Each of those cells supplies $`\Omega(S\log S)`$ later departures on each run separately.

The later joint extension preserves both the retained-cell charge and the clipped crossings of the old span. It waits for both targets and uses the record for the last one reached. These charges can overlap. This extension is separate from the 15:29:45 checkpoint. Neither argument forces expensive rejection of a prescribed wrong tag.
