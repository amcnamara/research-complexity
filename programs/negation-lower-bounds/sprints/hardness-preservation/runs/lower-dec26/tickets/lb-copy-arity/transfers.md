# Two different consequences for comparisons

Let $`N=\binom v2`$, use $`m=3h`$ flag bits and take $`h\le\lfloor v/24\rfloor`$. The [selector packing](https://github.com/amcnamara/research-complexity/blob/db8c172b2c5edaf934468a652a146dfac86157b3/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-tradeoff/selector.md#why-sharing-a-selector-works) for ceiling HALF-CLIQUE supplies a projection to an OR of

```math
b\ge N/(32m)=N/(96h)
\qquad (15)
```

independent copies of the fixed matching seed. Each selector sees one group of slots, with one valid flag per row and distinct partners required by the other adjacencies. This works with all copies variable simultaneously. The [fixed K3 projection](https://github.com/amcnamara/research-complexity/blob/11a835b0a8bb8b8ef4708daabf84cbff2baceab1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth/bound.md#restricting-the-fixed-output) first sets its two recursive children to opposite answers, exposing exactly this graph on $`v=\lfloor\sqrt{n/8}\rfloor`$ vertices for ambient length $n$. In particular $`n=\Theta(N)`$. Logs below are binary.

## Recovery using the order and range only

Consider an increasing target $F$ on $M$ ambient bits, either HC with $`M=N`$ or K3 with $`M=n`$. Suppose the only promise on a proposed transcript is an increasing rank $R$ from zero through at most $`2^q-1`$. Allow the recovery circuit to be designed **after** seeing the rank. Charge one for each comparison of $`2R+F`$ to an integer threshold on arbitrary earlier positive signals, and one per additional positive binary gate. Constants, wires and reuse are free. The required result is one copy of the fixed matching seed on all its inputs.

**Success.** If $`2^q\le b`$, one projected comparison suffices. Begin with every copy zero in (15). For each next block leave all later blocks zero and take the odd comparison at the present rank $a$, namely $`[2R+F\ge2a+1]`$. All yes inputs pass. If a no input passes, fixing it permanently increases rank while the target stays zero. There cannot be $`2^q`$ such increases. This is the [earlier rising argument](https://github.com/amcnamara/research-complexity/blob/fb7aa3d63777f89809b4401c09ad84d33b91a18e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy/copies.md#a-wider-test-than-constant-transcripts).

**Failure.** Put $`d=\lfloor M/2^q\rfloor`$ and choose $`R(X)=\lfloor |X|/(d+1)\rfloor`$. This fits as $`2^q(d+1)\gt M`$. Every odd comparison is an increasing multislice of span at most $d$, since its undecided weights run from $`a(d+1)`$ to at most $`a(d+1)+d`$. Every even one is a threshold. This remains a circuit in the [proved gate model](descent.md) under any nesting and repetitions. Even a finite pointwise randomized recovery with per-draw caps is subject to [the same exponential bound](result.md#the-quantifiers).

Take $`h/\log N\to\infty`$. If $`2^q`$ exceeds a sufficiently large fixed multiple of $`M/h`$, then $d$ is at most the small constant fraction of $h$ in that bound. Recovery guaranteed for every rank has superpolynomial cost. Combining the two directions, the largest budget for polynomial guaranteed recovery satisfies

```math
q_{\rm recover}=\log(N/h)+O(1).
\qquad (16)
```

Here the two directions refer to budgets separated by absolute constants. They give no claim about the exact last integer. For smaller sides $`h=O(\log N)`$ the truth table alone is polynomial.

The adverse rank has a cheap NOT prefix in the relevant range by [threshold counting and binary search](https://github.com/amcnamara/research-complexity/blob/74d685c58e31624a46f45dc356dffe8ad86e27b7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-matching/result.md#applying-the-adverse-transcript). A small joint implementation of this prefix and the desired final answer is **not** assumed. Additional information from such a joint implementation can escape this argument.

## Allowing real gates and many thresholds per predecessor

The positive matching proof extends to arbitrary mixtures of the following gate types in a single DAG. Count a gate once, regardless of its description.

* Unary and binary coordinatewise nondecreasing real functions, with a final increasing threshold if needed.
* Increasing multislices on any finite list of thresholded real predecessors. A position tests its own input against its own constant. Even the number of **different thresholds on one predecessor** is unrestricted and costs no additional gates.

Here are the necessary changes to [the descent](descent.md#preparing-the-entire-dag-before-the-frames).

1. At a multislice take the actual list of threshold results as its pattern. A crossing at a position requires a strictly larger real value at the corresponding earlier score. Use certificates at the actual values, so that a legal joining of the probes still makes the earlier real node good. Equation (9) now applies to the whole list with every position counted.
2. Although the number of positions need not be subexponential, at most $`2^m`$ patterns are reachable. Use designated centers that are reachable as in (3). In [the filter argument](ball.md#the-filters-and-scores), only demand separation and injectivity for the changes of an ordered pair of reachable patterns of distance at most $w$. There are at most $`2^{2m}`$ pairs. Thus each family needs only $`2^{O(w)}O(m+1)`$ choices, regardless of the number of positions. For each pattern within its own part the two directions of (2) still hold.
3. Every count or score in (1) is a nonnegative linear combination of threshold bits. Group its terms by the original real predecessor. Within each group the entire sum is one nondecreasing function of that predecessor, and the groups combine by binary addition. The huge coefficients are legal in the auxiliary real model. For the guards $`G,U`$ group by predecessor as well. The conjunction or disjunction of the selected threshold conditions there is a single increasing test or constant. Thus the tree above the prepared scores has subexponential size and constant depth, with one guard position per predecessor, independent of which center is used. This also preserves disjointness at each tree position in (13).

All original real gates can be handled by the same two-score return as the auxiliary gates. These observations give the same sublinear-span exclusion and the same uniform constants conclusion with possibly smaller absolute constants.

## Actual signed computations

Let $`H=\min\{v,N/2^q\}`$ and let $H$ tend to infinity. For HC or K3 in the mixed basis above, permit $q$ Boolean NOTs on threshold results, or even $q$ adaptive threshold branches. Use per-path bounds $s$ on positive gates and $q$ on branches, with input-independent finite mixtures, success at least $`2/3`$ at every input and caps on each draw. The candidate implication for sufficiently small absolute $`\epsilon\gt0`$ is

```math
d\le\epsilon H \quad\Longrightarrow\quad \log(s+q+2)=\Omega(H).
\qquad (17)
```

Choose $`h=\lfloor\min\{v/24,N/(1152\cdot2^q)\}\rfloor=\Theta(H)`$ and $`m=3h`$. By (15) there are at least $`12\cdot2^q`$ copies. Apply [the one-block vote](https://github.com/amcnamara/research-complexity/blob/74d685c58e31624a46f45dc356dffe8ad86e27b7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-matching/signed.md#choosing-a-block-before-sampling) with the [one-path comparison](https://github.com/amcnamara/research-complexity/blob/74d685c58e31624a46f45dc356dffe8ad86e27b7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-matching/adaptive.md#one-path-per-draw). In each draw use lexicographic branch rank. A common losing block input causing rank to rise with probability greater than $`1/12`$ increases its expectation by more than $`1/12`$. Thus some block has no such losing input. The odd test at the preceding rank uses only the baseline path, folding its tests into the answer backwards by AND on high turns and OR on low turns. The result is a positive circuit of span at most $d$ and size $`O(s+q+1)`$. On this block yes inputs pass with probability at least $`2/3`$, no inputs fail with probability at least $`7/12`$. Majority of $`O(m+1)`$ such tests gives an exact seed circuit for some fixed sample by a tail bound and a union bound on the seed cube. Its logarithmic size is $`O(\log(s+q+2)+\log(h+2))`$. Apply the mixed positive result with $`\epsilon`$ small enough and absorb the logarithmic overhead.

In particular logarithmic span still excludes polynomial size at $`q\le\log N-\log\log N-\omega(1)`$ in this enlarged basis. This removes a span-dependent loss in [the previous mixed comparison](https://github.com/amcnamara/research-complexity/blob/74d685c58e31624a46f45dc356dffe8ad86e27b7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-matching/signed.md#applying-the-selector). It gives **no larger NOT budget** for the usual AND, OR and NOT basis. The hypothesis about special gates differs from [Nunley v1, Theorem 3](https://hexagonmath.org/pdf/2612.04373v1#page=3), which permits arbitrary monotone special functions with a separate charge for their incoming wires.
