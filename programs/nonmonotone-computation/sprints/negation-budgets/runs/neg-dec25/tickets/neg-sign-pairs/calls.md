# How many branch evaluations does a universal simulation need?

In the positive oracle model below, $m$ independent pairs require order $m$ evaluations even with raw wires, adaptive queries, both branches returned together and constant pointwise error. The dependence on the advantage over guessing is also tight up to absolute constants. An interior weight threshold can require exponentially many evaluations. These facts obstruct universal substitutions between switches. An algorithm given the gates of the branches has more information.

## Interface and statement

Fix a known increasing guard $G$. A target is any pair of positive branches $`A\le B`$ with increasing total output

```math
F=A\lor (B\land\neg G).
```

A site sends one full Boolean word $w$ and gets $`(A(w),B(w))`$. Between sites allow arbitrary monotone functions of the raw input and every previous answer, constants, reuse and unlimited positive gates for free. The final bit has the same permissions. The wiring, including the distribution of wiring in the randomized model, is independent of the target. It can depend on the guard and dimensions. Each draw has at most $q$ sites and may be padded with unused sites. At each target and input require success at least $`1-\epsilon`$, where $`0\le\epsilon\lt 1/2`$. Write $`\alpha=1-2\epsilon`$.

Take $`C=\bigvee_{j=1}^m (u_j\land v_j)`$ on distinct inputs, with any additional data bits. For $`m\ge1`$ the minimum budget satisfies

```math
\max\left\{1,\frac{\alpha m}{4\log_2 3+2}\right\}
\ \le\ q_{\min}\ \le\space
1+\left\lceil\frac{\alpha m}{1-\epsilon}\right\rceil. \qquad (1)
```

Even just the lower bound family uses branches of size linear in $m$ with no auxiliary data. The bounds permit exact pointwise correctness at $`\epsilon=0`$. With zero sites even the two constant targets are indistinguishable.

**Upper bound.** Sample $`k=\lceil \alpha m/(1-\epsilon)\rceil`$ distinct pairs uniformly. Use $`B(x)`$ AND the $k$ answers $`A(x\cup e_j)`$, where $`e_j`$ contains both ports of pair $j$. With probability $`1-\epsilon`$ output this bit and otherwise output zero. A true word passes every test by monotonicity of the total output. A false word with no conflict fails the first test. On a false word with a conflict, sampling that particular pair rejects. The probability of error there is at most $`(1-\epsilon)(1-k/m)\le\epsilon`$. Every draw respects the cap.

## The first drop

For an arbitrary increasing bit $h$ supply the branches

```math
A_h=G\land h,\qquad B_h=G\lor h.
```

These recover $h$ everywhere. Compare two experiments with $`X\subseteq Y`$, identifying words with supports. At $X$ use $`h_X(w)=[X\subseteq w]`$. At $Y$ use $`g_Y(w)=[w\not\subseteq Y]`$. The required bits are one and zero. Fix a common seed. Each experiment depends only on its own endpoint. When the outputs drop from one to zero there must be a first site whose answers drop in at least one coordinate. Until that site all wires are ordered. In particular its two arguments satisfy $`w_X\subseteq w_Y`$. There are two possibilities.

* An $A$ drop implies $`G(w_X)=1`$ and $`w_X\subseteq w_Y\subseteq Y`$. Indeed the upper argument is also high, so the upper target must reject it.
* A $B$ drop implies $`G(w_Y)=0`$ and $`X\subseteq w_X\subseteq w_Y`$. The lower argument is also low, so the lower target must accept it.

The cases are disjoint. For every fixed incident pair the chance of some first drop is at least $`\alpha`$ by the two pointwise guarantees. This argument uses the first drop even on a seed where the final answer eventually stops distinguishing the endpoints.

## Counting erased positions for the pair guard

Let $W$ select a uniformly random port independently in each pair, with no other bits. Retain its ports with independent fair bits $`R_1,\ldots,R_m`$ to make $X$. For each $j$, form $`Y_j=W\cup e_j`$. The word $`Y_j`$ has exactly one conflict and is independent of the choice $`W_j`$ in that pair. Compare the same lower experiment at $X$ with each of the $m$ upper experiments at $`Y_j`$.

For fixed $W$, retention string and seed, at most $q$ indices can have an $A$ first drop. A single lower query serving such an index must contain a conflict and fit inside $`Y_j`$, so the query determines $j$. Among the erased indices the expected number with a $B$ first drop is therefore at least $`\alpha m/2-q`$.

Fix $W$ and the seed. Group all $`2^m`$ retention strings by their lower transcript $T$ of $q$ joint answers. There are at most $`3^q`$ groups because the branches are ordered. Given $T$ one can compare it with the upper transcript at each $`Y_j`$. This determines the type and location of the first drop, if any. At a $B$ first drop the upper query word at that site is also known, by running the upper experiment. **Mark** index $j$ if this word lacks the selected port $`W_j`$.

1. Every marked $j$ is erased throughout the group. Otherwise the upper query would contain $`W_j`$ by the $B$ drop condition. The lower query itself need not be reconstructed from $T$.
2. Conditional on erasing $j$, fix the seed, all other choices in $W$ and all other retention bits. Both experiments and the occurrence of a $B$ first drop are independent of $`W_j`$. Its upper query is conflict-free, so it misses a fair choice of port with probability at least $`1/2`$. Thus the expected number of marks is at least $`\alpha m/4-q/2`$.

For fixed $W$ and seed, a group with $d$ marks has probability $`p_T\le 2^{-d}`$. Averaging over nonempty groups gives

```math
\mathbb E[d\mid W,\text{seed}]
\le \sum_T p_T\log_2(1/p_T)
\le \log_2\left(\sum_T p_T/p_T\right)
\le q\log_2 3.
```

The middle inequality is concavity of the logarithm. Averaging again and comparing the bounds proves (1). The missing pairs in $X$ matter. Counting just full orientations under a word with a single conflict would leave only two lower neighbors.


## A universal lift of a weight switch would be expensive

Now use $`G=[|x|\ge t]`$ on $n$ bits. Choose a uniformly random incident pair of weights $`a\lt t\le b`$. For a fixed site and seed, conditional on $X$, an $A$ first drop requires $Y$ to contain at least $`t-a`$ particular elements outside $X$. Conditional on $Y$, a $B$ first drop requires $X$ to be inside a particular set of at most $`t-1`$ elements of $Y$. The endpoints' queries are fixed separately even with adaptivity. A union bound gives

```math
q\left(\frac{\binom{n-t}{b-t}}{\binom{n-a}{b-a}}
+\frac{\binom{t-1}{a}}{\binom b a}\right)\ge \alpha. \qquad (2)
```

For $`n=4l`$, $`t=2l`$, $`a=l`$ and $`b=3l`$, each fraction is at most $`(2/3)^l`$ by bounding successive factors.

Suppose one lifts the supplied branches to a new pair switch by the following target-independent operations, possibly using a common random seed.

* Compute the input to the lifted circuit by positive wiring with $p$ sites to the supplied branches.
* On **arbitrary** lifted words compute two ordered positive branches jointly with at most $r$ such sites. The lifted total output must be increasing on the full cube on every draw. Let $m$ bound the number of lifted pairs.
* Recover the target on the encoded input with pointwise error at most $`\epsilon`$. Additional positive processing with access to the original input and earlier answers is harmless if its sites are included in $p$.

Evaluate the lifted lower branch on the encoded input and the upper branch on each of its $m$ forced words, using the same seed. Their AND is exact for the lifted output by the argument for the upper bound with all pairs. This produces a legal original template. Consequently for the middle switch,

```math
p+(m+1)r\ \ge\ \tfrac12(1-2\epsilon)(3/2)^l. \qquad (3)
```

The argument works even on the displayed clipped branches $`G\land h,G\lor h`$ with the two elementary target families above. It requires no recovery of the underlying input and no equality between the original and encoded guard. It also works with a fixed single exact positive query map used separately in each branch. If one can inspect the supplied branch descriptions, the very examples in this proof have linear positive circuits for $h$ once the defining subset is known.

## Comparisons and limits

[SHARE on masks](../neg-share-eliminate/masks.md) at `cff622e60b41ac41628b751006e6e8e565b87f5c` gives the exact forced-word upper bound and a different lower bound on one fixed target under restricted masks and without direct raw inputs. [BAND on signed calls](../neg-band/barrier.md) at `4ea374e7852e83c010466d04f5c8ce75a1f64b42` supplies the two-experiment method behind (2). Here each answer is the pair of positive branches of a single switch, evaluated on an ordinary input word. The two query words at a drop can differ. The erasure count for (1) uses the whole lower transcript across many upper experiments, including experiments where earlier queries depend on the target.

All bounds here are hand proofs. They count joint answer sites. They do not charge for positive processing, assert a direct sum for gates inside different evaluations or lower bound arbitrary positive implementations of a fixed function. The latter distinction is essential to the separately priced substitution test.
