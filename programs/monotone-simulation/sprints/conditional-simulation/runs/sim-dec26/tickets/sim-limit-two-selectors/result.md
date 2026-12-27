# LIMIT handback · two fixed selectors

**Candidate for [obstruction](../../../../../../OBLIGATIONS.md).** Two separately corrected positive thresholds followed by an OR suffice when every yes input clears one branch's **placed** no ceiling after averaging the placements. The exact comparison of the two corrected means costs $`O((d-1)R/b^2)+o(b^{-2})`$ for a band of width $`d`$. No common score on all source graphs is needed. Under an explicit positive-band supply the criterion holds on native HC examples with common score zero.

The pointwise two-selector hypothesis alone gives the maximum **inside** the placement average. Interchanging these operations can erase both margins against the original no ceilings, even on actual HC placements under that supply. The resulting obstruction is to that inference in (9). Whether the hypothesis alone suffices after optimizing the two thresholds on the placed no graphs remains open.

## Model and sufficient condition

Use the [original direct comparison](../sim-limit-yes/result.md#same-weights-populations-and-costs-throughout) at `5da4a8f3fe0f8ea428aeb1866db8a74762420d17`. At ambient order $`V`$ put $`N=\binom V2`$, $`R=(\log_2 N)^{3/2}`$ and $`b=\lfloor\delta V\rfloor`$ with sufficiently small fixed $`0\lt\delta\le1/200`$. HC means having a clique on at least half the vertices, rounded up. Join the source to a clique of size $`\lceil V/2\rceil-\lceil b/2\rceil`$. Fill to each of the $`W`$ integer weights between $`N/3`$ and $`2N/3`$ by prefixes of one uniform order on the outside edges. Condition on no threshold clique meeting an outside vertex at the largest prefix even after completing the core. Apply an independent uniform vertex permutation. Only weight is disclosed. Average over placement, relabelling and draw to get $`P_Z(w)`$.

One finite input-independent law per order has at most $`\lfloor\log_2 N\rfloor`$ unary NOTs per draw, counting input negatives. Charge binary AND and OR with constants, wires, sharing and fan-out free. Each successive NOT input in a fixed topological order has a positive depth-at-most-two unbounded-fan-in description after every earlier output prefix, reachable or otherwise. Require polynomial mean actual size and polynomial mean sum of prefix description sizes. Positive continuations may have arbitrary depth.

For two fixed $`[0,1]`$-valued selectors on weights put $`A_j(Z)=W^{-1}\sum_w e_j(w)P_Z(w)`$ and $`c_j=\max_{Z\ {\rm no}} A_j(Z)`$. Suppose every yes source has $`\max_j(A_j(Z)-c_j)\ge g`$. The test concerns $`b^2g/R\to\infty`$. Let $`H`$ be the optimal worst-pair gap of one weight selector over all sources, as in the parent.

Use [the two-branch bound (1)–(5)](placement.md). For a small input $`x`$ use its placed source $`Z_x`$ on the good event $`G`$ of [averages (8)–(10)](../sim-limit-averages/bands.md#one-physical-experiment-two-reference-weights) at `f317360fbcbf746bfb0ccd82abd9e96da436311c`. With the unchanged placement define

```math
L_j(x)=\mathbb E[\mathbf1_G A_j(Z_x)],\quad
t_j=\max_{y\ {\rm no\ in\ band}} L_j(y),\quad
\Gamma=\min_{x\ {\rm yes\ in\ band}}\max_{j=1,2}(L_j(x)-t_j). \qquad (6)
```

The maximum in the definition of $`t_j`$ is taken separately in each branch. For the smaller order $`s=\lfloor b^\beta/128\rfloor`$ and mixed bands, $`1\le d\le\binom s2+1`$, it suffices that

```math
\Gamma\ge C/b^2,\qquad (d-1)R\le c b^2\Gamma . \qquad (7)
```

Here $`\beta`$ is the parent's sufficiently small fixed reciprocal integer and $`C,c\gt0`$ are fixed. A lower bound with $`b^2\Gamma/R\to\infty`$ uniform over starts and candidate widths gives growing exact positive bands, trimming the widths to (7). A fixed polynomial degree works across the starts, widths and lengths. As in the parent, $`s`$ visits every sufficiently large order and $`V`$ is polynomial in $`s`$. Single-label bands use constants.

One can also multiply each branch by a separately precommitted $`[0,1]`$-valued function of the auxiliary pool count, as in [equation (3)](placement.md#a-sufficient-test-using-placed-means). The estimate uses the unnormalized score including that multiplier, with the probability cost already charged. For a simpler check with the original $`c_j`$ and no filtering, it suffices that the loss in [equation (2)](placement.md#the-loss-to-test) be at most $`g/2`$ for each yes input. The proof first corrects each fixed branch and removes its own constant offset. Both no bounds then hold simultaneously. One list of samples per branch works on the entire band by a union bound. The final OR allows different yes inputs to pass different thresholds. Choosing a winning branch on the actual inserted graph during sampling would invalidate the independence used in the signed estimate.

As an **existential** criterion, (6)–(7) includes the common-selector test up to constants. Repeat a common weight selector in both branches and take no filters. Then $`\Gamma\ge\Pr(G)H`$. For two specified selectors a third unrelated common selector need not control either of them.

## Native witness and the limit of the obstruction

The following construction assumes **every ambient band** of $`D`$ consecutive weights has an exact positive HC circuit, with one polynomial size bound across all starts and lengths and $`1\le D\le(\log_2 N)^{O(1)}`$. It separates the tests at the growing normalized scale when $`D\to\infty`$. The assumption is for this witness only. Equations (4)–(7) do not require it. In particular, if any admissible family has $`b^2H/R\to\infty`$, [the earlier transfer (16)](../sim-limit-averages/result.md#decision-rule) at `f317360fbcbf746bfb0ccd82abd9e96da436311c` supplies such growing widths. Its integer order map hits every large order, so use enclosing bands and cap the width at $`\lfloor\log_2 N\rfloor`$. This gives strictness whenever the common divergence benchmark is attainable.

### A single law

Write $`z`$ for the source edge count and $`B_1`$ for the fixed join count. On ideal core marks use the positive comparator $`T`$ from [the yes-side tests](../sim-limit-yes/blocks.md#comparisons-on-all-sources) at `5da4a8f3fe0f8ea428aeb1866db8a74762420d17`. It asks for at least $`\lceil V/2\rceil-2`$ universal vertices within the joined core. This implies at least $`h_b-2`$ source universals for $`h_b=\lceil b/2\rceil`$, so

```math
T=1\ \Longrightarrow\space
z\ge z_*=\binom b2-\binom{b-h_b+2}2\sim 3b^2/8 .
```

The join of $`h_b-2`$ universals to an independent remainder is a negative source attaining this count. The [positive decoder](../sim-limit-support/tags.md#decoding-the-joined-core-with-positive-gates) at `dc0dd2b6f272485182054974ce1132bb8d59c48a` marks vertices having at least $`0.47V`$ common neighbors with another vertex. Uniformly for every fixed source and tested weight, the error probability is at most $`\epsilon=2^{-\Omega(V)}`$. Complementary marks use the known core count. Thus lower thresholds on $`z`$ and on the number $`o=w-B_1-z`$ of outside edges are positive, the former by shifting a core threshold. Charge the decoder error in the full means, without conditioning any other step on its success.

Use [the hidden phases (5)–(7)](../sim-limit-hidden/phases.md) at `5dc61eff95c89c9440d72bd5c5e2289ea464dd1c`. Split the phases equally into two families. Let $`e_j`$ indicate the union of family $`j`$. Each family has $`\Theta(R)`$ disjoint intervals of length $`B_0=\Theta(N/R)`$. At each word of weight $`w`$ in an interval its address is selected with probability $`\rho_w\ge c_0\gt0`$. All address probabilities depend only on weight. In each interval choose uniformly one of $`M=\lceil B_0/D\rceil`$ clips of length $`D`$ except possibly a shorter last clip. For an active clip with first weight $`l`$, use the supplied circuit $`F_l`$ on a containing band. Fix an integer cut $`q`$ specified below. The two possible outputs in that clip are

```math
\begin{aligned}
\text{family 1}\quad &(F_l\wedge [o\ge l-B_1-q])\vee(T\wedge B),\\[0pt]
\text{family 2}\quad &(F_l\wedge [z\ge q+1])\vee(T\wedge B),
\end{aligned}
\qquad \Pr(B=1)=3/4 . \qquad (8)
```

The coin $`B`$ is independent and preselected. Clip to zero below and one above using positive weight thresholds. The family 1 predicate is $`z\le q+w-l`$ on this clip. Consequently every yes source with $`z\le q`$ gets the entire first signal, and every yes source with $`z\gt q`$ gets the entire second signal. No input-dependent choice is made. Wrong addresses and clips give label-independent contributions. The address uses the same charged NOTs and frozen descriptions as in the phase construction. The newly selected circuits are positive. Copying them at every transcript endpoint, of which there are at most $`N`$, still gives one polynomial bound even in the worst case.

Let $`a_j`$ collect all constant contributions in $`A_j`$ from outside the active clip, and define

```math
s_j=\frac1{WM}\sum_{w:e_j(w)=1}\rho_w
=\Theta(DR/N) . \qquad (9)
```

Every no has ideal score $`a_j+(3/4)s_j T`$, where $`T`$ is its ideal comparator bit. Thus $`|c_j-(a_j+3s_j/4)|\le\epsilon`$ and the original pointwise premise holds with $`g=\min_j s_j/4-2\epsilon`$.

### Choosing the cut and testing the placement

Use the parameters in [the correction proof](placement.md#why-the-correction-survives). Let $`B_2`$ be the fixed number of edges contributed by the clique of order $`\lceil b/2\rceil-\lceil v/2\rceil`$ joined to the pool of $`\lfloor b/4\rfloor`$ vertices. Then $`B_2\sim b^2/4`$, $`P\sim b^2/32`$ and $`U+n=o(P)`$. Choose

```math
q=B_2+U+\lfloor 3P/16\rfloor . \qquad (10)
```

The size exponent for (8) is independent of the cut. One can fix the exponent, then $`\beta`$, then this count. All placed graphs have at most $`B_2+P\lt z_*`$ edges, so $`T=0`$ on every one. In particular **every placed negative graph falls short of the global ceiling**. For every $`j`$ on mixed bands,

```math
|t_j-\Pr(G)a_j|\le\epsilon .
```

At index $`i`$ the placed edge count is $`B_2+K+U+i`$. The completion $`K`$ conditional on bias $`p`$ is binomial with parameters $`P,p`$, where $`p`$ is uniform on $`[5/32,7/32]`$. Consequently for every shift $`|r|\le n+D`$,

```math
\Pr(K\le\lfloor 3P/16\rfloor+r\mid G)=1/2+o(1)
```

uniformly. Indeed $`K/P-p`$ tends to zero in probability by the variance bound, the bias distribution is continuous at its midpoint and $`\Pr(G)=1-o(1)`$. This statement needs no independence from $`G`$. For every fixed yes input the placement averages of the two clip comparisons therefore give

```math
L_j(x)=\Pr(G)\left(a_j+(1/2+o(1))s_j\right)+O(\epsilon). \qquad (11)
```

The estimate holds uniformly for every clip offset, so nonconstant $`\rho_w`$ causes no bias. In both branches the difference from $`\Pr(G)c_j`$ is negative of order $`s_j`$. Thus even for actual native HC laws satisfying the premise, substituting a pointwise maximum for a fixed selector in (9) of the parent can give a false bound against the global ceilings. At width one the error in (4) is $`o(b^{-2})`$, too small to undo this deficit.

There are two ways to see why this is a limited obstruction.

* With the actual placed no maxima, (11) gives $`\Gamma=\Omega(DR/N)`$ uniformly. This is the unfiltered test with the original physical placement.
* Even using the original ceilings, one may preselect the filters $`f_1(K)=[B_2+K+U+n\le q]`$ and $`f_2(K)=[B_2+K+U\gt q]`$. Each retains mass $`1/2+o(1)`$ on good placements. Each retained yes receives that branch's full signal. Equation (3) with the filtered global upper bounds has margin $`\Omega(DR/N)`$. These are functions of a pre-input count, available at the signed correction step.

Finally the bare $`h_b`$-clique with isolates and a clique of size $`b-1`$ with one isolate are both yes, with $`T=0`$. Their counts lie below $`q`$ and above $`q+D`$ respectively. Their equal mixture has ideal active-clip response $`1/2`$ at every retained weight against $`3/4`$ on the comparator no. The resulting deficit $`\rho_w/(4M)`$ exceeds $`2\epsilon`$ for all sufficiently large orders. Outside the phases the two comparisons agree exactly by clipping. Thus **$`H=0`$ exactly** on the implemented law. This proves strictness of the existential placed test in the native model given the supply, with unrestricted common selectors allowed. The table mismatch in (2) with a no attaining the placed ceiling has not been shown to occur on HC. In this witness the two placed branches actually succeed.

## Verification and remaining boundary

The conditional example uses the band supply to distinguish the scores. It does not derive that supply from ordinary polynomial size. Width one alone gives only a bounded normalized rate here. The sole transfer asserted is (7), with two precommitted positive means and their final OR. A review should test the placement dependence of the maximizing index in (2), the cancellation of each separate offset in (5) and the inaccessible comparator in (10).

[Selectors.lean](Selectors.lean) checked six declarations with Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, verified compiled imports, `--trust=0` and warnings fatal. Reported axioms were within propext, Classical.choice and Quot.sound. Run `python3 -B selectors.py` for exact arithmetic. It checks 26,411 table mixtures, including 188 losses of strict pointwise coverage, 10,000 threshold comparisons and 7,952 count cases. The count diagnostic integrates the binomial law exactly over the indicated bias interval for $`P=496`$, before conditioning on $`G`$. The two filters retain about $`0.433`$ and $`0.478`$. This finite check concerns the count formulas only. I replayed the parent `pads.py`, `phases.py`, `blocks.py`, `variation.py` and `raw.py` checks. The placement, probability, restriction and circuit arguments are hand proofs.

The immediate sources are the pinned comparisons above. [Rossman, Section 4.1, Lemmas 4.1–4.2](https://www.math.toronto.edu/rossman/criticality-circuits.pdf#page=3) states the switching estimates relevant to the inherited restriction analysis. The extra issue here is the placement dependence of the selector and the subsequent signed average. I checked the program and historical index, semantic matches and local scholarly leads. The local history warned of staleness. The citation graph uses S2AG CS v2 of 2026-11-10 with partial coverage from 2020, arXiv 316 updated through 2026-12-25 and Crossref to arXiv through 2026-07. A broad academic search exceeded local memory, and the narrower title and citation search covered only selected leads, including 10.4230/LIPIcs.CCC.2019.1. The local corpus did not resolve 10.1080/01621459.1963.10500830. Priority and independent verification remain open.
