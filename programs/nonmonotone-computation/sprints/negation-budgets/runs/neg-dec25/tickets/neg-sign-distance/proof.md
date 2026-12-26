# What disagreement height predicts on hard guards

**SIGN · reuse · candidate.** The [optimized price](price.md) is a sufficient certificate for polynomial elimination. It is unnecessary even for polynomial elimination of **every** compatible source. Knowing the exact price, both separate boundary counts and the improved additive price still leaves a power uncertainty in the cost after arbitrary circuit redesign. The hard side uses [one external sparse matching premise](matched.md#the-hard-weight-split-and-its-own-price). The upper bounds and exact price computations need no hardness assumption.

Use one output on $N$ independent bits, increasing on the full cube. A size $s$ source shares one charged NOT of an increasing guard $G$. Count all gates, including the guard, with binary AND and OR, unrestricted depth and fan-out and free constants and wires. Let $M$ denote least exact positive size. Let $R$ denote least cap of an input-independent distribution of positive circuits correct with probability at least $`2/3`$ separately at each input. Lower bounds below are for $R$ and therefore for $M$. All circuits are nonuniform.

## The decisive comparison

Fix any $`1\lt\beta\lt2`$. Under the sparse premise there is a **fixed integer** $D$ and there are infinitely many $N$ with two linear-size guards on $N$ essential inputs. Their counts of minimal ones agree, their counts of maximal zeros agree, and for both guards

```math
P_N(G)=R_{\rm add}(G)=1+N^D .
```

Here $`R_{\rm add}`$ is BAND's cost for one shared deletion recursion and a list of residual masks. For one guard some linear-size source has an increasing output essential on all $N$ inputs with $`R(F)\gt N^\beta`$. At the other guard **every** compatible size $s$ source has $`M(F)=O(s)`$.

[Proof and quantifiers](fixed.md). Stop the weight comparison at a fixed depth and spend part of its exponential gap on a lower floor for the source cap. This makes the core logarithmic in the final length. Prescribe the boundary counts by disjoint ANDs and ORs in a growing radix. Two choices of a factor with exactly two minimal ones bridge the length difference without a growing list of masks. Finally a disjoint OR forces the optimized price on a section. An output term controlled by one bit of that OR makes even unused core inputs essential while leaving a common hard restriction.

For linear sources this rules out **any fixed exponent below two** across all polynomial-price families. The price degree is chosen after the exponent. More generally, for any fixed $`a\ge1`$ the same argument gives a source of size $`O(N^a)`$ and $`R(F)\gt N^{a\beta}`$. For a single exponent tending to $`2a`$ from below one may prescribe $`1+\lceil N^{d(N)}\rceil`$ with **any** $`d(N)\to\infty`$ of subpower growth and get control overhead $`O((1+d(N))^2)`$. Obtaining that limiting exponent at one fixed polynomial price degree is open.

## Other price scales

| Test | Exact or optimized price | Genuine circuit conclusion |
|---|---|---|
| [Reviewed pairs and a control](matched.md#same-linear-price-at-the-paired-guard) on $`N=2m`$ bits | Both $`m+1`$ | Some linear source needs $`R(F)\gt N^{1+\delta}`$ on infinitely many lengths, for fixed $`\delta\gt0`$. All control sources have $`M(F)\le4s-1`$. |
| [Prescribed lower degrees](range.md) at $`N=10n`$ after starting with the reviewed pairs on $n$ bits | Every $`1+q`$ for $`N/10\le q\le N^E`$, any fixed $`E\ge1`$ | A linear source needs $`R(F)\gt n^{1+\delta}`$. Control cost is $`O_E(s)`$. Padding instead to $`N=\lceil n^{1+\eta}\rceil`$ for $`0\lt\eta\lt\delta`$ keeps a power gap even at $`q=n=o(N)`$. |
| [Longer binary construction](matched.md#matching-the-two-boundary-counts) from a weight split of length $`m=N^{o(1)}`$ | Every $`1+q`$ for $`2^{m+6}\le q\le2^{N/100}`$, with both counts matched | A size $`O(N^a)`$ source needs $`R(F)\ge N^{2a-o(1)}`$. Control cost is $`O((s+1)(m+1)(1+\log q))`$. |
| [Unconditional control](range.md#control-at-any-prescribed-price) alone | Any $`1+q`$ for $`8\le q\le 2^{N/10000}`$ at every large $N$ | All sources have $`M(F)\le(8w+3)s`$, where $w$ is the least positive radius with binomial volume at least $q$. Even exponential price permits polynomial elimination. |

All paired lengths include fresh bits, partners and selectors. Each hard lower bound uses one fixed restriction or positive encoding of the original hard problem for every draw. The [lower bound on mixed list length](range.md#the-scale-forced-on-this-mixed-rule) only concerns that rule's charge. No lower bound on formulas, shared branch evaluations or restricted rewrites is used to infer a lower bound on $R$.

## Prediction and correction

I knew the paired and weight-split circuit separations before testing the price. Those lower bounds are retrospective controls. The initial prediction was polynomial sufficiency, failure of necessity, linear price at pairs, and exponential price at a central threshold that would become polynomial after essential padding. The last prediction was wrong for the full majority padding.

* [Height repair and masks](price.md#what-the-price-buys) give $`M(F)\le O((s+1)P_N(G))`$ without constructing a circuit for the representative. Polynomial price is equivalent to a uniformly bounded disagreement height with polynomially many terms or clauses on one side of the representative. Indeed if the price is $`O(N^d)`$, any height at least a fixed integer $`j\gt d`$ eventually costs too much from $`\binom Nj`$ alone. The converse follows by counting subsets.
* [The exact covering formula](price.md#thresholds-on-the-entire-cube) considers all increasing representatives. For even $m$ the cutoff $`m/2`$ gives price $`(50/27)^m`$ up to polynomial factors. Every minimizing height is $`m/10+o(m)`$. The hard parent selected by the weight comparison need not have a central cutoff. Its actual threshold is priced by the same formula, with a lower bound from [the circuit gap](matched.md#the-hard-weight-split-and-its-own-price).
* Changing to majority on all $N$ input bits gives the exponential rate in **$N$**. Keeping the old threshold as a factor and adding an essential OR of $`L\ge2m+4`$ fresh bits gives exactly $`1+\min\{Lu,v+1\}`$, with $u,v$ measured on the old threshold. Even for an original central cutoff this has order $`2^m/\sqrt m`$, exponentially larger in $m$ than the unpadded optimum. It becomes polynomial in $N$ if $`m=O(\log N)`$. Merely having $`m=N^{o(1)}`$ does not ensure that.

**Decision for reuse.** Retain the price as an upper certificate. A test using just these numerical data cannot distinguish linear worst-case elimination from the displayed power losses. Universal polynomial elimination for unrestricted guards remains open. The examples give no superpolynomial circuit lower bound relative to source size. The next useful check is independent reconstruction of the cap floor, support equalization and common restriction in [the fixed-degree proof](fixed.md). A sharper research question is whether one bounded degree already supports the limiting quadratic exponent.

[Verification, sources and limitations](checks.md).
