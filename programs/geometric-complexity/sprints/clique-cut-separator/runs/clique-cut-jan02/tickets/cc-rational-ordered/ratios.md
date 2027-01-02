# Separate rational readouts still need high degree on the slots that carry mass

RATIONAL · [slack](../../../../../../OBLIGATIONS.md) · author method bound. Consider the [unsigned path families](endpoints.md) at `94d7000bfbf13d1d3a63a019c72fc5432643c038` for the [registered test](../../../../MODEL.md). The components are the [homogeneous support slots](../cc-rational/support.md#an-explicit-joint-lift) at `e164d7cda9791564bddd32837af59085c47966dd`. Allow unrestricted real weights and pair entries satisfying the slot constraints. The ratios in this note concern **choosing supports from input bits**. The separate rational square certificates of cut signs inside a chosen slot are unchanged.

## Quantifiers and result

Offer $P$ positions. For each position and label fix a real rational function of the raw input bits, with numerator and denominator of degree at most $D$. On each required point there must be **some** feasible allocation such that every positive slot's support membership bits are approximated within $`1/3`$ by their corresponding ratios. The denominator must be nonzero only where that reading is required. Unused positions may have arbitrary errors or poles. No common denominator, coefficient bound, prior choice of live positions, or link between different encodings is required. The lower bound even allows the ratios to specify the proposed sets only at these positive positions, with all other choices free.

For constant singleton cutoff $`b\ge2`$ and $`\log(P+1)=o(r)`$, coverage forces
```math
                   D=\Omega_b\left(\sqrt{\frac r{\log(P+1)}}\right).       \qquad (1)
```
For polylogarithmic $b$ and quasipolynomial $P$ it forces $`D=\exp(\Omega(\log r/(1+\log\log r)))`$. The examples have a law positive on every mask. Even **implicit** proposals via ratios approximating the normalized singleton values of one feasible witness on its positive components, to additive error $`1/(16b)`$, satisfy these same asymptotic lower bounds.

There is a matching example price at fixed cutoff. Take $t$ a sufficiently large constant times $`\log r`$ and $`m=\lfloor r/(C_b t)\rfloor`$ as in [the adjacent construction](endpoints.md#a-shorter-path-at-fixed-cutoff). Under the polynomial cap $`P\le\exp(t/512)`$, the minimum rational approximation degree on this family is $`\Theta_b(\sqrt m)`$. The upper bound uses a polynomial generator and works even if the approximations must be valid for **all** its support bits on the unsigned family. Its actual wires produce exact Boolean outputs. This is a separation from the polynomial approximation requirement on the same examples. None of these degree lower bounds excludes unrestricted polynomial-size Boolean readouts.

## Reading the endpoints on an arbitrary successful subset

Recall the parameters of the two constructions. There are $t$ paths of $m$ independent step bits each. The raw input bits on the unsigned encodings have degree at most $a$ in the steps. From at most $K$ particular membership bits per path, a fixed Boolean function predicts the path's parity sign. In every feasible allocation **some one positive slot** gives all $t$ signs correctly. For the adjacent construction $`a=2`$ and $K$ depends only on $b$. For the all-domains version $`a,K\le b^{O(1)}`$.

Fix one feasible allocation per input satisfying the ratio hypothesis. For a slot let $G$ consist only of inputs where it is positive and all its predictions are correct. We will only evaluate its ratios on $G$. Write $x$ for the $`n=tm`$ step bits and $`\sigma_j`$ for the parity sign of path $j$, taking value one on even parity.

Use the [probability polynomial for a Boolean readout](bands.md#from-membership-bits-to-predictions) at `b60e23eb618c20235a7080d1ba196fd96e5397cc`. A membership reading $z$ within $`1/3`$ of the bit gives probability $`(3z+1)/5`$ of one. An odd majority on $`O(\log(K+1))`$ independent copies makes the error at most $`1/(4096K)`$. Evaluate the expected sign of the endpoint test on independent amplified bits. All this defines rational functions $`p_j/q_j`$ with
```math
 \deg p_j,\deg q_j \le d_*=O(a D K\log(K+1)),
 \qquad 1-1/2048\le \sigma_j(x)p_j(x)/q_j(x)\le1\quad(x\in G).
```
Indeed the expectation is multilinear in the individual copy probabilities. Taking one denominator per copy suffices. For approximate normalized singleton readings $z$, instead use probability $`(z+1/(16b))/(1+1/(8b))`$ and first take the disjunction of $`4b`$ copies. At zero mass on the label the false positive chance is at most $`1/4`$. At singleton value at least $`1/b`$ the chance of missing it is at most $`(1-1/(2b))^{4b}\lt1/4`$. This only adds a factor $`O(b)`$ to $`d_*`$.

## A dimension bound with different denominators

Suppose $`d_*\le\sqrt m/16`$. We prove $`|G|/2^n\le256\exp(-t/256)`$. For a subset $A$ of the $n$ bit indices put $`\chi_A(x)=(-1)^{\sum_{i\in A}x_i}`$. Use the matrix $W$ with these characters as columns. Its rows are orthogonal of squared norm $`2^n`$, by cancellation in any differing bit.

For each column, in each path containing more than $`m/2`$ selected indices replace the selection by its complement in that path. Let $F$ be the resulting set and $J$ the changed paths. Then
```math
 \chi_A=\chi_F\prod_{j\in J}\sigma_j,\qquad
 |F|=n/2-\sum_{j=1}^t \left||A\cap\text{path }j|-m/2\right|.
```
Keep the columns with $`|F|\le n/2-t\sqrt m/8`$. These are at least a $`1/16`$ fraction. Indeed for a uniform column each absolute deviation $V$ has second moment $`m/4`$ and fourth moment $`(3m^2-2m)/16`$ by expansion in fair signs. Hölder gives $`\mathbb EV\ge(\mathbb EV^2)^{3/2}/(\mathbb EV^4)^{1/2}\ge\sqrt m/4`$. The sum has second moment at most $`t^2m/4`$. Its expectation on the kept event, including the event probability, is at least $`t\sqrt m/8`$, so Cauchy gives the fraction.

Make a matrix $R$ on the rows in $G$ only, with the discarded columns set to zero. For the retained columns set
```math
 R_{x,A}=\chi_F(x)\prod_{j\in J}p_j(x)/q_j(x).
```
On these columns $`W_{x,A}R_{x,A}`$ lies between $`(1-1/2048)^t`$ and one. Multiply row $x$ by $`\prod_j q_j(x)`$. This is invertible on $G$, regardless of the denominators' sizes. Each resulting column is a polynomial restricted to $G$ of degree at most $`|F|+td_*\le n/2-t\sqrt m/16`$. Hence
```math
 \mathop{\mathrm{rank}}\nolimits R
 \le\sum_{i\le n/2-t\sqrt m/16}\binom ni
 \le 2^n\exp(-t/128).
```
For the tail, the exponential moment of a centered fair bit is $`\cosh(\lambda/2)\le\exp(\lambda^2/8)`$ by series comparison. Multiply over $n$ bits and use $`\lambda=4(t\sqrt m/16)/n`$ for the lower deviation.

Project every row of $W$ orthogonally onto the row space of $R$. For $`x\in G`$ its inner product with the corresponding row of $R$ is unchanged, at least $`2^n\alpha`$ with $`\alpha=(1-1/2048)^t/16`$. That row of $R$ has norm at most $`2^{n/2}`$. Thus each such projection has squared norm at least $`2^n\alpha^2`$. The sum over **all** rows is exactly $`2^n`$ times the rank by orthogonality. Consequently
```math
 |G|/2^n\le256\exp(-t/128)(1-1/2048)^{-2t}\le256\exp(-t/256).
```
No error guarantee outside the slot's successful inputs was used.

Since the $G$ sets cover the step cube, either $`P\ge\exp(t/256)/256`$ or $`d_*\gt\sqrt m/16`$. For (1) take $`t=\lceil256\log(512P)\rceil`$ and the corresponding $m$ in the adjacent construction. For polylogarithmic cutoff use [the other parameters](endpoints.md#keeping-the-bound-at-polylogarithmic-cutoff) with the same $t$ and $`m=\lfloor r^{1/(4q)}\rfloor`$, where $`q=O(1+\log\log r)`$. This proves both lower bounds. The same calculation works if additional uncharged choices among menus are allowed, by including all their positions in $P$.

## A paid list at the same degree scale

Work at fixed $b$ in the adjacent construction. The ordinary [path list](path.md#opposing-construction-with-unrestricted-depth) at `c0a9a058e396b8c5eb1e1b566acc738fe75b333a` uses a compressed template of pure masks at zero step bits. It changes the first coordinate of each increment by its step bit and the first coordinate of each state by the parity of the corresponding prefix. Computing an entire prefix parity correctly on all inputs is unnecessary for **each** slot. Instead make copies of the template as follows.

### Center all prefixes on one copy

A change of signs on the step bits in sign notation is an exclusive-or with a fixed binary mask. A prefix parity can be recovered from the changed parity by a fixed correction. We construct a list of $`\mathrm{poly}(r)\exp(t/1024)`$ changes such that on every input some one change makes every prefix sign sum on every path at most $`2R_0`$ in absolute value, where $`R_0=2^{12}\lceil\sqrt m\rceil`$.

Start with a weighted four-wise independent list of changes on the $`tm`$ signs. Build it by adjoining one independent fair sign at a time and compressing on all bit products through size four, including the constant. These readings determine every four-bit law by inclusion-exclusion. New products involving the fresh bit have means half the previous shorter means. The [integral deletion argument](pools.md#producing-the-list) at `a6184c8e1a8934e23d83df33e5a0959fbb7a9790` gives polynomial generation and denominator lengths. On any fixed input the changed signs remain four-wise independent and fair.

Pad each path with zero **summands** to a power of two $M$ with $`m\le M\lt2m`$. Recursively bisect a dyadic interval when some prefix within that interval exceeds $`R_0`$ in absolute value. This describes an existence argument only. For an interval of length $l$ the probability of this event is at most $`2^{20}l^2/R_0^4`$. At depth $i$ below that interval, every subinterval sum has fourth moment at most $`3(l/2^i)^2`$ by expansion. Take threshold $`(R_0/16)2^{-i/8}`$ at depth $i$. Any prefix splits into at most one interval per depth and the thresholds sum to less than $`R_0`$. Union over $`2^i`$ subintervals and then over depths gives the claimed bound since $`3\cdot16^4\sum_{i\ge0}2^{-i/2}\lt2^{20}`$.

Even summing over all intervals in the full trees costs at most $`2^{23}tm^2/R_0^4\le 2^{-25}t`$ expected splits, since the sum of squared lengths per tree is at most $`2M^2`$. Some initial change therefore needs at most $`2^{-16}t`$ splits. On each tree with splits, read leaves from left to right. Flip an entire leaf if needed to keep the running total at its end in $`[-R_0,R_0]`$. This is possible since its own total also lies in that interval. Within a leaf the running sum stays in $`[-2R_0,2R_0]`$. An unsplit tree needs no further change.

For **every** initial change enumerate all ordered forests with $t$ roots and $`j\le2^{-16}t`$ splits. The $j$ internal positions among the $`t+2j`$ preorder symbols specify a forest. Reject malformed traversals and splits past singletons. At most $`2j`$ leaves belong to split trees, so the number of candidates per initial change is at most
```math
 \sum_{j\le2^{-16}t}\binom{t+2j}j 2^{2j}\le(t+1)\exp(t/1024).
```
Indeed for $`u=j/t\gt0`$ the log per root is at most $`u\log(4e(1+2u)/u)`$, increasing up to $`2^{-16}`$ and there below $`1/1024`$. Enumerate the chosen positions and leaf signs directly. This counts failures and unused positions too. The weights on the first list served only to prove coverage. No randomness is needed in the generator.

### Use exact wires with low-degree rational approximations

From the unsigned input, one bit per increment suffices to read its step bit. The edge between a fixed filler and a named increment of prescribed parity has one of two known counts, differing in some fixed digit. Use that digit or its complement after decoding. For each change and each prefix of length $l$, count the changed negative signs, say $z$. Output its parity if $`|l-2z|\le 2R_0`$, otherwise zero, and apply the fixed correction. Relabel the template by these state bits and the actual increment bits. On the successful change this is exactly the requisite mask list. Every other list still faces the common slot test. Include the compressed uniform addition as in the original construction.

On the unsigned family $z$ is affine in the raw bits. Let $I$ consist of the integers in $`[0,l]`$ with $`|l-2z|\le2R_0`$. Write $p$ for the Lagrange interpolant of the zero-or-one parity values on $I$. On integers $`0\le z\le l`$ use
```math
 \frac{p(z)}{1+16q(m+1)^{|I|+1}\prod_{i\in I}(z-i)^2}.
```
It is exact on the nodes. Elsewhere its absolute value is at most $`1/(16q)`$, since every denominator in the Lagrange basis has absolute value at least one, every numerator factor at most $m$, and the node product has magnitude at least one. Complementing a ratio preserves the error. Each label membership is a constant or a conjunction of at most $q$ such tests and exact bit tests. The latter include checking each specified increment, whose only changed coordinate is the first. Products approximate these conjunctions within $`(1+1/(16q))^q-1\lt1/3`$. Thus all membership bits have rational approximation degree $`O_b(\sqrt m)`$.

Readouts use integer counts and comparisons, with polynomially many gates per template copy and polynomial-time generation in its listed size. The displayed approximants can themselves be generated as products and sums with polynomial bit length by the integer node formula. They are unnecessary for enforcing exact gates. On duplicate encodings perform the full subtraction first. This preserves the exact lift guarantee on the example. The degree upper bound only concerns unsigned encodings.

There are at most $`\mathrm{poly}_b(r)\exp(t/1024)`$ proposed masks and the same order of gate cost up to polynomial factors. Taking $t$ a sufficiently large constant multiple of $`\log r`$ puts this below $`\exp(t/512)`$, which in turn is below $`\exp(t/256)/256`$ eventually. All constants in the polynomial factors are independent of this multiple. The [actual inequality charge](rounds.md#one-separator-for-the-stated-family) at `d49d7e35a2d3fc947eae8ecf69289e83c9002a74` includes the cube, gates, every support and every small-cut inequality. It is polynomial here at fixed $b$, with $`O(w+\log k)`$ coefficient bits for field width $w$. This pays one simultaneous allocation on the original signed grid. All zero encodings, the free gap, entry signs, common winner, ties and strict losses have the same guarantees as in that proof.

## Comparisons and tests

Complementing a large monomial using parity and counting lower-degree monomials follow [Smolensky, STOC 1987, Lemmas 3–4, p. 80](https://people.cs.umass.edu/~immerman/cs601/Smolensky.pdf#page=4). Here the simultaneous cancellations use many blocks, independent denominators and a real row projection on just the slot's successful inputs. Compare the definitions and distinctions in [Iyer et al., version 2, Section 1](https://arxiv.org/pdf/2310.08004v2#page=1) and the **exact** total-function estimates in [Kothari et al., version 3, Theorem 4](https://arxiv.org/pdf/2601.08727v3#page=7). A bound converting exact rational degree on the whole cube to ordinary degree does not immediately handle these approximate readings with different success domains. The dimension proof here uses no conversion theorem.

Run `python3 -B ratios.py`. [The finite checks](ratios.py) test 124 retained columns on 16 successful rows with poles allowed elsewhere, 480 binomial comparisons, 65,808 small signed sequences with 43,836 internal splits using reduced thresholds, and 4,300 interpolation values. [Ratios.lean](Ratios.lean) checks the projection energy inequality, the successful-row count given the trace, and the sign choice for the next leaf. Lean 4.19.0 at trust zero lists only `propext`, `Classical.choice` and `Quot.sound`. The endpoint implication, character substitution, orthogonality, probabilistic counting, forest generation and price are hand arguments. Priority and independent verification remain open.
