# How many optimizers suffice?

**SWITCH · [slack](../../../../../../OBLIGATIONS.md) · author candidate.** Apply [Transfer (4)](transfer.md#1-model-and-a-quantitative-statement) at `04b96c98773c2ac0f49db756db4d76b433729856`. Let $`n=m-1,\ d=n^2`$. Here $d$ counts the mixed positions off both the first row and first column. All costs below count **only** the real lift inequalities of the sum after replacement.

## 1. A list bound

Suppose a list of $N$ points of the mixed addition $H$ supplies, for every price in (1), at least one point whose loss on $H$ is at most $`\delta`$. The point can change with the price. Put $`S=N^{1/d}`$. Then
```math
    B=\Omega\left(
     \frac{m^3}{S^2\ln^3(2S)(1+\delta/m)^2\ln^2 m}\right).              \qquad (8)
```
It suffices to cover the specific grid in §2. There is no assumption on the norm of a point in the list or of $H$. One may always take the vertex list with zero loss.

* For $`N\le\exp(Cm^2)`$ and $`\delta=O(m)`$ the lower bound is $`\Omega_C(m^3/\ln^2 m)`$ with the constant also depending on the loss allowance. This includes **every addition admitting its own lift of size** $`O(m^2)`$. Indeed a lift with $h$ inequalities has at most $`2^h`$ faces other than the empty face, since each is specified by its tight inequalities. Distinct vertices of the projection have distinct preimage faces even for unbounded fibers.
* With zero loss, any fixed $`0\lt\epsilon\lt1/4`$ and $`N\le m^{(1/4-\epsilon)d}`$ give $`B=\Omega_\epsilon(m^{5/2+2\epsilon}/\ln^5 m)`$. Thus an all-price cost $`O(m^{5/2})`$ requires $`\log_2 N\ge(1/4-o(1))d\log_2 m`$ for any exact list. This is a necessary condition even for the vertex list of a free summand.
* For the **original sign corners alone**, it suffices that $`N\le 2^{(1-\epsilon)d}`$ and $`\delta=O(m)`$ to obtain $`\Omega_\epsilon(m^3/\ln^2m)`$. The constants may again depend on the implicit loss bound. This version uses only the partial entries on the listed translates. It does not require the designer to provide a global lift.

The last assertion colors signs, independently of any test. The [correlated tests comparison](../../reports/2026-12-30-223651-boxes.md) at `eef38aa20470ba5bdd4e47b0170031727f87bef9` instead colors side and word prescriptions across labels, permits motion outside mixed entries and does not assume a geometric price box. Its exponent and count of choices are different.

## 2. Finding independent coordinates at one translate

Take $`k=\lceil4S\rceil`$ equally spaced levels in $`[-1,1]`$ at every one of the $d$ positions. Set all remaining price entries to one. Color each of the $`k^d`$ prices by a list member within the loss allowance, breaking ties once. A largest class $F$ has cardinality at least $`k^d/N`$. On sites $E$, call a choice of one unordered pair of distinct levels at each site **shattered** when every combination of one of the two levels at each site occurs as the restriction of a member of $F$. No consistency away from $E$ is required.

Write $s$ for the largest such size. The multiclass Sauer bound is
```math
       |F|\le\sum_{j=0}^s \binom dj\binom k2^j\le 2^d k^{2s}.           \qquad (9)
```
See Haussler and Long, [Corollary 5, p. 224](https://paperzz.com/doc/6982876/a-generalization-of-sauer-s-lemma) ([journal, August 1995](https://doi.org/10.1016/0097-3165(95)90001-2)), using Natarajan dimension. For clarity, the number of shattered choices including the empty choice for a nonempty family is at least the size of the family. Induct on the number of sites, starting with zero. Slice at the final site. The union of the slices supplies the choices omitting that site and each pairwise intersection supplies choices including the site with that pair. A word in $a$ nonempty slices contributes $`1+\binom a2\ge a`$ to the sum of these sizes, which proves the induction. Counting all possible choices gives (9).

It follows that $`s\ge d\ln2/(2\ln k)`$. For each binary assignment on such a shattered choice select one extension **before** choosing the test. Every selected price has the same available translate with loss at most $\delta$. The level pairs have half separation at least $`\rho=1/(k-1)`$. The unspecified entries may depend on all the signs. Transfer (7) uses words agreeing off the selected coordinates and therefore never counts any of that dependence as independent variation.

For the corner-only assertion take $`k=2`$ regardless of $S$. Now $`|F|\ge2^{\epsilon d}`$ and the first inequality of (9) forces $`s=\Omega_\epsilon(d)`$. Indeed for $`0\lt x\lt1`$ the sum is at most $`x^{-s}(1+x)^d`$. Take $x$ small enough that $`\ln(1+x)\le\epsilon\ln2/2`$.

## 3. Uneven row lengths

Order the counts of selected entries in the rows as $`t_1\ge\cdots\ge t_n`$. There is some $r$ with $`t=t_r`$ such that
```math
          r t^3\ \ge\ (2s/3)^3/n^2 .                                \qquad (10)
```
Indeed $`U=\max_i i t_i^3`$ satisfies $`s\le U^{1/3}\sum_{i=1}^n i^{-1/3}\le(3/2)U^{1/3}n^{2/3}`$ by integration. Keep any $t$ entries in each of the first $r$ rows. Fix any other choices in the shattered projection. This supplies precisely (3) in [Transfer](transfer.md). There is no need for two different rows to use the same opposite positions.

For (8), if $`S\gt m`$, $`\delta\gt m^2`$ or $`B\gt m^3`$ the bound follows by dimension or immediately. Otherwise both logarithmic charges in Transfer are $`O(\ln m)`$ and (10) gives $`t=\Omega(m/\ln m)`$, so $`t\ge16`$ eventually. Use the actual mean loss $`\delta'\le\delta`$ on the selected prices. If the hypothesis of (4) holds, it gives
```math
        B=\Omega\left(
          \frac{m r t^3\rho^2}{(2m+\delta')^2\ln^2m}\right).
```
If the hypothesis fails, the quantity inside this last bound is $`O(mt)`$ by $`\rho^2rt^2\lt1024^2(\delta')^2\ell^2`$. Dimension alone then suffices. Inserting (10), the lower bound on $s$ and $`k=O(S)`$ proves (8). For the corner-only version both $r,t$ are of order $m$ and the hypothesis holds for large $m$ even on the partial table, taking $`B\le m^3`$ as before.

## 4. Cube and simplex

A cube $`[-R,R]^{m^2}`$ at any $`R\gt0`$ has a different unique minimizer $`-RP`$ for each sign matrix $P$. A list recovering all of them exactly must be that large. But varying every suffix entry independently over $`\{0,1\}`$ admits the same all-negative corner of the cube at every price, including all ties. This gives (3) directly with $`\rho=1/2`$ and no error. The all-price lower bound therefore survives **at every scale**. The same observation holds for arbitrary axis-parallel boxes.

For a simplex $`R\,\mathrm{conv}\{e_{ab}\}`$ pin $`P_{11}=-1`$ and keep independent signs on all suffix entries. The first coordinate vertex minimizes simultaneously at **sign corners** regardless of $R\gt0$. A general simplex in the mixed space has at most $`m^2+1`$ vertices and the corner-only version applies. These arguments do not imply that a cube's sign corners suffice at arbitrary scale.

[visits.py](visits.py) exhausts 131,584 families in alphabets of sizes two, three and four, checks (10) on 25,702 profiles and checks 512 signed cube prices, 256 pinned simplex prices and 512 binary magnitudes on nine sites. These are finite checks. Equations (8)–(10), the lift interpretation and the source transfer are hand deductions. The local formal checks of the physical charge are in [Trim.lean](Trim.lean). Independent review and novelty remain open.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-corner-motion
python3 -B "$d/visits.py"
node graph/github_math.cjs "$d/visits.md"
node --test graph/test_markdown_math.cjs
```
