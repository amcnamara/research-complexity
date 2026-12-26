# A signed reader still faces a lower bound on one matching seed

**COPY · conditional result for [copies](../../../../../../OBLIGATIONS.md).** One genuine NOT still leaves exponential size on the designated three-slot matching graph. The same holds for every fixed NOT budget. With a growing budget, the first-order transition for polynomial recovery at logarithmic span is the logarithm of the ratio $`h/\log_2 N`$. The proof uses a simultaneous restriction of **one fixed host** to smaller members of its own sequence. The restriction and signed deductions await independent review.

## The output and the two budgets

Use the [same fixed graph](https://github.com/amcnamara/research-complexity/blob/74d685c58e31624a46f45dc356dffe8ad86e27b7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-matching/matching.md#the-same-graphs-in-three-slots) on $h$ vertices per shore. The output $`F_h`$ asks for a perfect matching using flagged edges. Allow all $`3h`$ bits independently, including invalid positions and multiple flags per row. Up to two more ignored bits are harmless. Require correctness on the whole cube.

Let $`N=\binom v2`$ and $`h/\log_2 N\to\infty`$. In [the recovery experiment](recovery.md) use $`h\le\lfloor v/24\rfloor`$. An increasing rank on $M$ bits has range in $`[0,2^Q-1]`$. The ambient predicate is ceiling HALF-CLIQUE with $`M=N`$ or the fixed K3 with $`M=\Theta(N)`$ and this root. After seeing the rank, design a nonuniform reader using comparisons of twice the rank plus the predicate to integer thresholds. The reader has its own cap $q$ on actual NOT gates.

Charge every gate, including every nested comparison, binary AND and OR, and each NOT even on a raw input. Wires, fan-out and constants are free. Depth, repeated uses and redesign are unrestricted. The lower bounds apply to exact circuits and to finite input-independent mixtures with per-draw caps and success at least $`2/3`$ at **each** input.

## What the lower bound excludes

Put $`H=h/(2^q(q+1)^{17/16})`$. For sufficiently large $H$ and an absolute $`\epsilon\gt0`$, the [signed size implication (9)](signed.md) is

```math
d\le\epsilon H \quad\Longrightarrow\quad \log_2(s+2)=\Omega(H) .
```

Here the positive gates can be arbitrary increasing tables on finite lists, zero below some weight $a$ and one above $`a+d`$. The result includes [SYNTH's weighted gates](signed.md#weighted-readers) charged by the maximum cardinality fitting in the span, including zero weights. At strictly positive weights normalized to minimum one the integer charge is at most the floor of the normalized span. See [the separate extension to ordered real tests](ordered.md) for additional hypotheses.

For comparisons use $`d=\lfloor M/2^Q\rfloor`$ and the rank $`\lfloor |X|/(d+1)\rfloor`$. Each comparison is an allowed gate, even on signed inputs. Therefore order and range alone fail to guarantee polynomial recovery at $`d=O(\log N)`$ whenever

```math
z=h/\log_2 N\to\infty,\qquad
2^q(q+1)^{17/16}=o(z).
```

For fixed $q$, listing at most $`3^h`$ possible matchings gives the matching $`2^{O(h)}`$ upper cost. For growing $q$, any fixed fraction below $`\log_2 z`$ still excludes every fixed polynomial in $N$.

## Where an escape is possible

* **Using the rank.** The [selector and truncated search (12)](recovery.md#a-rank-interval-sufficient-for-every-reader-design-problem) give polynomial cost for every rank through $`Q\le\log_2(N/h)+q-O(1)`$ when $`q=O(\log N)`$. At $`H/\log_2 N\to\infty`$ failure for some rank follows from $`Q\ge\log_2(N/h)+q+\tfrac{17}{16}\log_2(q+1)+O(1)`$ with a sufficiently large additive constant. For $`Q=\log_2(M/\log_2 N)+O(1)`$ the reader succeeds with $`\log_2 z+O(1)`$ NOTs.
* **For any supplied range.** [The interval upper bound (15)–(16)](bands.md) gives polynomial size at $`\log_2 z+\log_2\log_2 z+O(1)`$ reader NOTs, even using no comparisons. It needs only the ordinary polynomial size of matching and pays for all positive gates. Thus the leading term in the required reader budget is pinned down. The additive window remains open.

## Why this applies to the specified graph

1. [Route the logical torus](routing.md) using short shear words and random representatives in scaled cells. For a given displacement every prefix is a permutation. Bounding the probability of each **pair** of endpoint assignments and using the local lemma limits visitors at every physical point.
2. [Pay for each path](projection.md) with private paired indices and one port color per old edge. [Apply this to the split smaller graph itself](seeds.md). For $`t=12\cdot 2^q`$ the free cube is precisely an AND of $t$ copies of $`F_b`$, with $`b=\Theta(H)`$. One set of pins works for all independent slot values, all circuits and all draws.
3. [Decrease the expected transcript rank](signed.md#decreasing-ranks-on-winning-inputs) on winning block replacements. Some block yields a positive comparison correct with advantage on every input. Amplification there costs only a polynomial in the **smaller** side and the original size. Apply [the reviewed positive lower bound](https://github.com/amcnamara/research-complexity/blob/ce90c4963949c0cfc1a4a567bc6e05d23b1236ce/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-arity/review.md) at that side.

[Verification](verification.md) records Lean checks of local identities and rank arguments, finite controls, and the first tests for an independent review. [Prior work and alternate dependencies](comparison.md) include the stronger density result on a different graph family. Priority is open.

**Decision.** Retain the obstruction for signed readers in the range above. A useful next test is whether a restriction of this *same* host can realize $t$ independent hard components of side $`\Theta(h/t)`$ without the logarithmic loss. The adverse rank need not have a small implementation jointly with the ambient answer. This work raises no ordinary NOT lower budget for HC or K3.
