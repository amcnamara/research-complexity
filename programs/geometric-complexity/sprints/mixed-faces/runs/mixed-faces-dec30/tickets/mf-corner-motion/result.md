# Which corner payments survive mixed motion?

**SWITCH · [slack](../../../../../../OBLIGATIONS.md) · candidate at wind-down.** [Experiment](../../../../SPRINT.md) · [Exact active model](transfer.md#1-model-and-a-quantitative-statement). I use the [RED corner argument](../mf-corner-table/corner.md) at `c2506c30696fa60e1dabd346623b332c766a899a` as an author premise pending review. The proof charges the inequalities of the redesigned positive lift, with free equations and no charge for the mixed addition.

## 1. Findings

* [Transfer (4)–(5)](transfer.md) gives $`\Omega(m^3/\ln^2 m)`$ for every addition whose **mean sign width** is $`O(m)`$. It gives a gain above $`m^{5/2}`$ for mean sign width $`o(m^{5/4}/\ln m)`$. Positive losses at winners are allowed. A single test controls the tail after keeping the largest label contributions to each physical row on each changed line.
* [Visits (8)](visits.md) gives the same nearly cubic order for every addition with $`\exp(O(m^2))`$ vertices, at any amplitude. This includes additions admitting their own $`O(m^2)`$-inequality lift. More generally an exact list of at most $`m^{(1/4-\epsilon)(m-1)^2}`$ possible optimizers for fixed $`0\lt\epsilon\lt1/4`$ still gives a gain above $`m^{5/2}`$. These are sufficient conditions on the free summand.
* The unit simplex admits one fixed optimizer at independent sign corners after pinning one entry. A cube uses different vertices at all sign matrices. One orthant of interior prices gives it the nearly cubic **global** bound at any scale. In contrast the original corner payments can be cheaper than $`m^{5/2}`$ on a polynomially large cube, even including all points, as proved below.

The unrestricted all-price improvement for **every** mixed addition remains open. The [one-translate baseline](../mf-near-masks/bounds.md#2-an-unconditional-bound-in-this-model) at `ba08a68c49d8c72f9453cff3d3b0f2b642d57ad6` gives $`\Omega(m^{5/2})`$ without a radius. None of these statements concerns arbitrary motion on selector-bank entries or signed circuits.

## 2. Failure at the original sign corners

Use as active body the convex hull of the regular label pieces. At one label $j$ let bank means be $`x,y\in[0,1]^m`$ and impose
```math
              (x_a+y_b-1)_+\le V_{ab}\le\min(x_a,y_b).
```
These pieces contain all atoms. At a winner the prescribed bank is fixed and the mixed entries are forced, giving exactly the convex mixtures of free words. At a left prescription each $`|V_{ab}-q_{ja}y_b|`$ is at most $`|x_a-q_{ja}|`$ by the interval, and similarly on the right. Summing and taking mixtures gives the required full radius.

Add the mixed cube of half-side $R$ and write a generating column as the sum of a label point and $`-RU`$ for a sign matrix $U$. At a sign price $P$ the gap is
```math
     mL+\langle U,A\rangle
       +\langle P-U,A\rangle+\tfrac R2\|P-U\|_F^2 .                   \qquad (11)
```
The first two terms together use $`4pm`$ products. For each label, side, prescribed position and bit, store the line payment with the **column** sign matrix $U$, masked by the label. For example the left payment at bit $q$ is $`m|x_a-q|+\sum_b U_{ab}(V_{ab}-q y_b)`$. It is nonnegative by the same intervals. This is the entire cost on the partial entries with $`U=P`$.

For the remaining terms invoke the [signed matrix product completion, §4 (6)](../mf-switch/neighborhoods.md#4-paying-a-signed-matrix-product-by-squared-disagreements) at `4d22dbf0f8fdd8464afdb9f545f9f4c31ada6ed6`. Here is the precise substitution for **all** mismatched columns. Write $`W=(1+P)/2,\ Z=(1+U)/2,\ D=W-Z`$. Let $`Q^X_{ja}=[B_j=X]q_{ja}`$ and analogously $Q^Y$. With $X,Y$ now denoting the full selector-bank arrays,
```math
 \langle P-U,A\rangle
   =2\langle D,V\rangle
     -2\langle D^\top (Q^X)^\top,Y^\top\rangle
     -2\langle D (Q^Y)^\top,X^\top\rangle .
```
The first term takes $`2\|D\|_F^2`$ of the budget, using the two endpoint disagreements per site times $`2(1\pm V_{ab})`$. For each other term use the cited completion with first inputs $W,Z$ or their transposes, second input the negative transposed prescription matrix, third input the corresponding transposed bank array. Multiply by two. Each second input has entrywise sum norm at most $pm$ and each third input has entries bounded by one. Thus $`R=1+2Cpm`$ suffices for the polynomial scale $C$ of that lemma at exponent $`2.38`$. The remaining nonnegative multiple of $`\|D\|_F^2`$ has a row-dependent coefficient and needs only two products per site. This proves width $`O(m^{2.38})`$ on the entire sign-price family, conditional on the cited completion and its rational exponent input.

Every point of the sum is a convex combination of the generating sums. Choose one such presentation per point before any price and average the column readings. Affinity gives exact payments, including all ties and fractional points. They can be appended to any true lift via a basis of the row equations as in [the same argument, §5](../mf-switch/neighborhoods.md#5-from-the-factors-to-actual-sums-and-lifts). The full lift still pays the global lower bound. In fact this particular active body satisfies every even mask, so the [exact prefix result](../mf-mixed-motion/prefix.md#1-statement) at `81c6d816d11722ce51576c148fd810c5cf6df6aa` gives cubic order. This counterexample is specific to the **tested prices**. Its radius $R$ for the addition can grow polynomially. It does not give the same payment upper bound for a fixed unit cube.

## 3. Boundary of the evidence

A possible extension under consideration at wind-down used a discrete grid in the mixed entries. For $`d=m^2`$ take the negative scaled hull of $`(2d-\|U\|_F^2)u+2U`$ for signed coordinate units $u$ and grid matrices $`U\in[-1,1]^{m\times m}`$. At $`P=sQ`$ with $`s=\|P\|_\infty\gt0`$ and $Q$ on the grid, the unscaled loss is
```math
        s\|Q-U\|_F^2+(2d-\|U\|_F^2)(s-\langle P,u\rangle).
```
Expansion proves the identity and the minimum is attained at $`U=Q`$ with a maximizing unit. No general grid payment bound, numerical replay of this extension or passage to continuous directions is claimed.

**Checks and priority.** The charging and list notes give commands, exact scopes and counts for [Lean](Trim.lean), [trim.py](trim.py) and [visits.py](visits.py). Six declarations passed at trust zero, with only `propext`, `Classical.choice` and `Quot.sound`. The transfer, counting argument and §2 substitution are hand deductions. No new formal proof or finite replay of the signed multiplication lemma is included. Independent review and novelty remain open.

I compared the program, history and academic indexes by lexical and semantic search on sign averages, approximate nonnegative rank and multiclass shattering. Compare Rothvoss [v1, 24 April 2011, Lemma 5 and Appendix C](https://arxiv.org/pdf/1104.4597v1#page=25) ([SODA](https://doi.org/10.1137/1.9781611973099.32)) on rounded signs, Braun et al. [v3, Theorem 1](https://arxiv.org/pdf/1204.0957v3#page=7) ([journal](https://doi.org/10.1287/moor.2014.0694)) on the polyhedral pair, and [Haussler and Long](visits.md#2-finding-independent-coordinates-at-one-translate) on the counting step. Here the new use of the sign argument includes numerical losses at winners and arbitrary dependence outside the selected price projection. The offline graph covers S2AG CS v2 dated 10 November 2026, both endpoints in CS, citing year from 2020 and abstracts from 2018, arXiv 316 through 29 December, July Crossref links and selected 30 December updates. Citation and reference checks on the available preprint and published IDs gave S2AG incoming and outgoing counts of 5 and 0 for Rothvoss, 17 and 0 for Braun et al. and 37 and 0 for Haussler and Long. The SODA DOI did not resolve locally. I did not verify a separate preprint for Haussler and Long or reconcile all editions. Older outgoing coverage is sparse.
