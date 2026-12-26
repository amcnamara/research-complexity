# Nested comparisons cannot recover a linear matching seed

**COPY · candidate for [copies](../../../../../../OBLIGATIONS.md).** The obstruction survives a switch from [the value-set seed](https://github.com/amcnamara/research-complexity/blob/fb7aa3d63777f89809b4401c09ad84d33b91a18e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy/result.md) to the sparse matching construction used in the HALF-CLIQUE selector. Take $`N=\binom v2`$ and any sufficiently small constant fraction of $v$ for the side $h$. At width $`O(\log N)`$ a positive circuit for this matching seed needs at least $`2^{\Omega(v/\log N)}`$ gates. This permits arbitrary finite arity, nesting, repeated wires and fan-out. Recovery from transcript order and range alone therefore fails even with complete reuse. The ordinary NOT lower budget for HC and K3 stays unchanged.

## Which seed

At every side $h$ take [the degree-three construction](matching.md#the-same-graphs-in-three-slots) of the [Cslib Frontier matching proof](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L77-L107), fixed independently of all circuits and coins. In [its three-slot representation](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/HalfCliqueMatching.lean#L76-L178) set $`m=3h`$, with up to two extra ignored positions allowed. Each of $h$ rows selects one valid flagged neighbor and selected partners must all be different. This tests perfect matching on the specified subgraph. The [native selector](https://github.com/amcnamara/research-complexity/blob/db8c172b2c5edaf934468a652a146dfac86157b3/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-tradeoff/selector.md#why-sharing-a-selector-works) uses exactly these flags and compatibilities. It admits $`m\le\lfloor v/8\rfloor`$, including $`h=\lfloor v/24\rfloor`$ with no extra bits.

**Choice matters.** The cited Lean transfer uses an opaque `degreeThree_lower_bound.choose`. Its public specification gives Boolean hardness. Here we explicitly fix the witness built in the proof of that theorem and apply the same selector to it. No identity of an arbitrary existential choice with the blueprint is inferred. If the target is interpreted as the literal private Lean constant under every possible choice, the first missing fact is real hardness or another suitable lower bound for that choice. The argument gives a single sequence realizing the selector premise. Degree three alone is insufficient, as a host consisting of disjoint pairs illustrates.

## The size and arity bounds

A multislice gate is increasing, zero below a position weight $a$, one above $`a+d`$ and otherwise arbitrary. The span counts the difference of endpoints. Different gates may have different endpoints and smaller spans. Charge each gate once, including binary AND and OR, with free constants, wires and unrestricted sharing. Require one correct answer on the whole seed cube. Let $s$ be size and $r$ the maximum number of distinct nonconstant incoming signals at any gate of positive span, taking $`r=0`$ if none. Logs below are binary.

[The real matching bound](matching.md) and [weighted peeling, (1)–(3)](peeling.md) give the following necessary conditions, with $`c\gt0`$ constant and $h$ sufficiently large.

```math
\begin{aligned}
2^{ch} &\le m+2+12s(m+s+1)\binom{r+d}{d},\\[0pt]
\log(s+h+2)+\log\binom{r+d}{d}&=\Omega(h),\\[0pt]
(d+1)\log(s+h+2)&=\Omega(h).
\end{aligned}
\qquad (13)
```

Indeed even a gate with zero span and more than $r$ distinct signals costs at most $`12(m+s+1)`$ in the simulation. At other gates the binomial counts shared subproblems. It is at most $`(r+1)^d`$ by encoding a multiset of size at most $d$ in a sorted padded list. Use $`r\le m+s`$. Only the original signals entering that gate matter. A simulation of a predecessor is shared by every consumer.

The logarithmic bounds also hold for input-independent finite mixtures with pointwise success at least $`2/3`$ and per-draw caps. By the tail estimate in [the vote proof](signed.md#choosing-a-block-before-sampling) and a union bound over all $`2^m`$ inputs, some fixed list of $`O(m+1)`$ draws has an everywhere correct majority. Its threshold has span zero and does not increase $r$. The extra logarithmic cost is $`O(\log(h+2))`$.

* **Unrestricted arity.** For $`d=O(\log N)`$ and $`h/(\log N)^2\to\infty`$, (13) gives $`s\ge 2^{\Omega(h/\log N)}`$, superpolynomial in $N$. For $`s\le N^A`$ at any allowed side we need $`d+1=\Omega_A(h/\log N)`$.
* **Linear number of different signals per gate.** Suppose $`h/\log N\to\infty`$ and $`s\le N^A`$. If $`d=o(h)`$ then $`d=0`$ is impossible and $`r\ge d\,2^{\Omega(h/d)}`$ follows from $`\binom{r+d}{d}\le(e(1+r/d))^d`$. In particular $`r=O(h)`$ requires $`d=\Omega(h)`$, including arbitrary repetition maps on the seed bits. Even at unrestricted depth this resolves the superlogarithmic sides for that arity cap.
* **Small sides.** At $`h=O(\log N)`$ a positive DNF of size $`O(h3^h)`$ suffices by taking one term per valid choice of partners. A span of $`3h`$ would also allow the function in one gate. For unrestricted arity, $`h/\log N\to\infty`$ with $`h=O((\log N)^2)`$ at logarithmic width remains open here. In particular a lower bound by one fixed power is insufficient to exclude all polynomials.

## Applying the adverse transcript

A proposed method sees an increasing transcript rank taking values from zero through $`2^q-1`$. It may choose the circuit after seeing that rank. Use the [weight transcript](https://github.com/amcnamara/research-complexity/blob/fb7aa3d63777f89809b4401c09ad84d33b91a18e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy/copies.md#a-wider-test-than-constant-transcripts) for the fixed increasing target $F$ on $N$ inputs,

```math
d=\lfloor N/2^q\rfloor,\qquad
R(X)=\lfloor |X|/(d+1)\rfloor .
```

It fits since $`2^q(d+1)\gt N`$. Its NOT inputs can be realized by a prefix of polynomial size in the range in question. First compute the weight thresholds by prefix counting. At each digit OR the split comparisons gated by the current binary search flags, and use one NOT to route the two outcomes to all next flags. When $`2^q\gt N`$, singleton weights suffice and any surplus leading bits can be zero.

Every odd cut $`[2R(X)+F(X)\ge2a+1]`$ is zero below $`a(d+1)`$ and one above $`a(d+1)+d`$. Even cuts are thresholds. Substitute any earlier positive signals into their positions. Each call costs one multislice gate and all additional positive gates count once. One may even replace the behavior on the undecided layers by any increasing choice. [Positive interpolation](https://github.com/amcnamara/research-complexity/blob/8928213bed210f821d12bb3dc70302391b323371/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual/combinations.md#composing-the-replacements) permits $`O(\log N)`$ controls per call if the whole call is increasing and all fixed versions and their data wiring together have polynomial cost. OR the fixed answers each conjoined with its required true controls. The current setting contributes its answer and no smaller contributing setting can exceed it.

Thus for $`h/\log N\to\infty`$, recovery at size $`N^A`$ uniformly over admissible ranks requires

```math
q\le \log(N\log N/h)+O_A(1). \qquad (14)
```

Indeed (13) forces $`d\ge c_A h/\log N`$ eventually. At $`h=\Theta(v)`$ this gives $`q\le\tfrac12\log N+\log\log N+O_A(1)`$. It excludes all $`q\ge\log N-\log\log N-C`$ for fixed $C$. With the linear distinct-signal cap the necessary bound is $`\log(N/h)+O(1)`$. The same deductions apply to K3 using its full ambient length $`n=\Theta(N)`$ in the weight transcript and the exposed root length $N$ in the selector.

The prefix can be completed by an arbitrarily expensive positive computation of $F$. We have not shown it admits a small joint completion. A proof using common small implementations to constrain the transcript can evade (14). Merely changing the extracted residual to this matching seed cannot.

## What the proof uses

1. [Peeling](peeling.md) decrements a single position while forcing an entire repeated signal. The vote keeps the full multiplicity. This makes real simulation depend on distinct signals even if the list of positions has no size bound.
2. [Ordered removal](prefix.md) controls all scores of a real gate. The product tilt gives the moment estimate (4), scaling removes inputs before the fresh frame is known and a dyadic decomposition keeps the mass factor needed to certify every prefix at once.
3. [The two table calculations](tables.md) preserve the positive and negative laws and lengths of the matching construction. [The descent](matching.md#descending-through-a-binary-real-gate) uses both positive child certificates from one table. Forgetting the losing child and old coordinates before acquiring the negative certificate keeps the same memory allowance. This gives the candidate exponential bound in the **binary monotone real** basis.
4. [A separate signed result](signed.md) uses a common block chosen before sampling votes. It gives the existing NOT scale for binary real gates with Boolean inversions and a width-dependent loss for multislices. [The adaptive extension](adaptive.md) gives the linear exponent at half-log for each fixed real fan-in with threshold branches, without special wires. These are statements about actual computations with the indicated resources.

[Source comparisons, replay and remaining checks](verification.md) separate the external premises, priority search and local verification. The ordered estimate and its application to the two frame laws are the first independent review targets.
