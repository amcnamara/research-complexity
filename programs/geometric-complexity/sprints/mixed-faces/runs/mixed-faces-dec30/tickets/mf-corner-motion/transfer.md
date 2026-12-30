# Sign averages with a moving mixed optimizer

**SWITCH · [slack](../../../../../../OBLIGATIONS.md) · author candidate.** [Brief](../../../../SPRINT.md) · Starting main `169af27886117363f4a17cf7cdcfb5c43ed33852`. This uses the line and entropy argument of [RED, Corner §§1–3](../mf-corner-table/corner.md#1-statement-and-weights) at `c2506c30696fa60e1dabd346623b332c766a899a` as an author premise pending review. I extend it to projected sign choices and to positive payments at every winner. All logarithms below are natural.

## 1. Model and a quantitative statement

On an active polytope $K$ the selector weights are nonnegative and sum to one, the selector pairs vanish, selector-bank entries are between zero and their selector weight, and bank singles equal their sums over labels. All one-selector atoms are present, and tests have their complete winning faces. For the [test readings](../../../../SPRINT.md#quantitative-tests-and-counterexamples) write $L$ for the prescribed mismatch sum and $A$ for the mixed matrix minus the prescribed products with the free selector-bank coordinates. Retain the condition $`\sum_{ab}|A_{ab}|\le mL`$ on all of $K$ for every test. Take $p=m$.

Add **any** nonempty polytope $H$ varying only in the mixed entries. Translate away constant other coordinates. Count $B$ inequalities of any real lift of $K+H$, with free equations, affine output, full replacement and possibly unbounded fibers. There is no charge for $H$. Every price
```math
       mL+\langle P,A\rangle,\qquad |P_{ab}|\le1                       \qquad (1)
```
has minimum zero on $K$ by the radius and the winners. On the addition its linear part is $P$. For a fixed $`v\in H`$ put
```math
         D(P)=\langle P,v\rangle-\min_{w\in H}\langle P,w\rangle .
```
Use the left prescriptions alone. Set $n=m-1$ and take prescribed words and free words starting in zero, writing $`z\in\{0,1\}^n`$ for the free suffix. Fix one preimage per translated atom, independently of the prices and tests. At label $j$ the exact gap on the winner and on changing one bit $`a\in\{2,\ldots,m\}`$ of its prescribed word is respectively
```math
          D(P),\qquad m+\sigma_{ja}\sum_{b=2}^m P_{ab}z_b+D(P),
          \qquad \sigma_{ja}=1-2q_{ja}.                              \qquad (2)
```
Index the suffix from 2. By LP duality each price gap is a nonnegative combination of the same $B$ preimage slacks, since the minimum is attained and finite. In particular a single set of nonnegative column functions $`g_i^j(x,z)`$ and nonnegative multipliers $`f_i(T,P)`$ gives the payments (2). It suffices to have this on the indicated partial entries. No factorization of the addition is needed.

**Projected independent signs.** Select $r$ distinct lines $a$ in the left bank and a set $`E_a`$ of $`t\ge16`$ opposite positions per line, all indices greater than one. On those $rt$ entries choose independent fair signs $\xi$, with prices
```math
       P_{ab}=c_{ab}+\rho_{ab}\xi_{ab},\qquad
       \rho_{ab}\ge\rho\gt0,\qquad b\in E_a .                          \qquad (3)
```
Every other entry may depend arbitrarily on all these signs, subject to (1). Fix the whole price family and $v$ before drawing the tests. Let
```math
 \begin{aligned}
 \delta&=\mathbb E_\xi D(P),& M&=2m+\delta,\\[0pt]
 R&=128B(2m+64m\delta/\rho)/\rho,& \ell&=\ln R,\\[0pt]
 k&=\lceil\log_{3/2}(6Bmp)\rceil .
 \end{aligned}
```
If $`\delta\ell\le\rho t\sqrt r/1024`$, then
```math
             p r\,\rho^2 t^3\le 655360 B k\ell M^2 .                  \qquad (4)
```

In particular for $`r,t=\Omega(m)`$ and $`\rho=\Omega(1)`$ this proves
```math
       B=\Omega\left(\frac{m^3}{(1+\delta/m)^2\ln^2 m}\right)          \qquad (5)
```
for the global lift. To see this, take $`B\le m^3`$ and $`\delta\le m^{3/2}`$ since the other cases already follow from cost or dimension. The mixed second differences of atoms span $`m^2`$ directions in the sum, so $`B\ge m^2`$ by boundedness of the projection. Indeed directions annihilated by all inequality rows and all equations must project to zero. Both $k$ and $\ell$ are now $`O(\ln m)`$. If the hypothesis of (4) fails, (5) again follows from dimension. The proof of (4) itself uses only the partial table.

**Mean width test.** For independent signs on **all** entries one may fix any $v$. In (2) take the sign law on the indicated suffix and include independent signs on the unused positions as auxiliary draws. The proof permits these extra signs, or fix them by averaging so the conditional mean loss does not increase. Before fixing them,
```math
       \delta=\tfrac12\mathbb E_P\big[\max_{w\in H}\langle P,w\rangle
                                        -\min_{w\in H}\langle P,w\rangle\big].
```
The same formula holds with unused positions set to zero for the corresponding price law. Only the fully signed law uses solely the original corner rows. Mean loss $`O(m)`$ gives the order in RED for any number of vertices. Even $`\delta=o(m^{5/4}/\ln m)`$ forces $`B=\omega(m^{5/2})`$. An entrywise box of half-side $`O(1/m)`$ around any center suffices for the former estimate, as does Euclidean diameter $`O(1)`$ by Cauchy–Schwarz. These are sufficient size assumptions. They are unnecessary for the exact alignment cases below.

## 2. Removing heavy labels before fixing a test

Draw all $`q_j`$ independently uniformly with initial zero. For each physical factor $i$ write
```math
  b_{ij}=\mathbb E_z g_i^j(q_j,z),\qquad
  c_{ija}=\mathbb E_z g_i^j(q_j^a,z)
```
where the superscript $a$ denotes flipping bit $a$. The expectations are uniform over all free suffixes. In particular $`b_{ij}`$ is the **same** for every line. We can fix a test for which, simultaneously for all $i,a$, keeping the $k$ largest $`c_{ija}`$ over labels gives
```math
          \sum_{j\ \mathrm{discarded}} c_{ija}
                        \le 2\sum_j b_{ij}.                           \qquad (6)
```
Here and below **keep** the largest $k$ labels for use in the record and **discard** the remaining labels. Break ties arbitrarily and keep all labels when $`k\ge p`$.

To prove this, for a fixed $i,a$ condition on the unordered pairs of values $`(b_{ij},c_{ija})`$. Each pair is exchangeable by the bit flip and the swaps are independent over labels. At any positive threshold let $U$ count winners at or above it and $V$ count changes there. A label contributes a factor at most one in conditional expectation to $`(3/2)^{V-2U}`$. When exactly one value reaches the threshold, its mean factor is $`(3/2+4/9)/2=35/36`$. Therefore $`V\le2U+k`$ except with probability at most $`(2/3)^k`$. Check just the at most $2p$ positive thresholds in the unordered pairs. A union bound over these and all $i,a$ has failure probability at most $`2pBr(2/3)^k\le1/3`$. After deleting the largest $k$ from the count at each level, the remaining count is at most $`2U`$. Integrating the counts gives (6). There is no conditioning on a row multiplier.

## 3. Truncating expensive sign draws

Fix the test just found. For this proof only, put $`F_i=f_i(T,P){\bf1}_{D(P)\le64m\delta/\rho}`$. If $\delta$ vanishes all draws remain, otherwise the deleted probability is at most $`\rho/(64m)`$ by Markov. Define
```math
    \mu_i=\mathbb E F_i,\qquad V_i=\mathbb E(F_i\xi)/\mu_i,\qquad
    R_i=\max F_i/\mu_i .
```
Use only positive means. The sign tilt of [RED (3)](../mf-corner-table/corner.md#1-statement-and-weights) gives $`\|V_i\|_F^2\le2\ln R_i`$. Indeed Jensen under the law with density $`F_i/\mu_i`$ bounds $`\exp(\|V_i\|_F^2)`$ above by $`R_i\mathbb E\exp\langle V_i,\xi\rangle\le R_i\exp(\|V_i\|_F^2/2)`$. Auxiliary independent signs do not affect this calculation.

At a change on line $a$ let $`v_{ia}`$ be the $t$ entries of $V_i$ there and put $`w_i(z)=\mu_i g_i^j(q_j^a,z)`$, suppressing $j,a$. From (2)
```math
 \sum_i w_i(z)\le M,\qquad
 \sum_i\mu_i\sum_j b_{ij}\le p\delta .
```
Call a factor large if $`R_i\gt R`$. At a draw maximizing $F_i$, nonnegativity gives $`R_i w_i(z)\le2m+64m\delta/\rho`$. Thus the large factors together have weight at most $`\rho/128`$ at every change and word.

Compare two words $z,z'$ agreeing outside $`E_a`$. Subtract the two change equations, multiply by each $`\xi_{ab}`$ on the selected line and average. The common loss cancels before averaging. The unselected positions cancel by agreement of the words, even if their prices depend on the whole sign matrix. Each deleted draw had absolute difference at most $m$. Consequently
```math
 \left\|\sum_i(w_i(z)-w_i(z'))v_{ia}-
  \sigma_{ja}\big(\rho_{ab}(z_b-z'_b)\big)_{b\in E_a}\right\|_\infty
 \le\rho/64 .                                                         \qquad (7)
```

## 4. The tail in the line readings

For a label and line let
```math
    D_{ja}(z)=\sum_{i:\ R_i\le R,\ j\ \mathrm{discarded\ at}\ (i,a)}
                       w_i(z)\|v_{ia}\|_2 .
```
By (6), Cauchy–Schwarz over the $r$ lines, and the winner bound in §3,
```math
 \begin{aligned}
  \sum_{j,a}\mathbb E_z D_{ja}(z)
    &\le 2\sum_{i:\ R_i\le R}\mu_i
                     \left(\sum_j b_{ij}\right)\sum_a\|v_{ia}\|_2\\[0pt]
    &\le 2p\delta\sqrt{2r\ell}.
 \end{aligned}
```
For at least half the $pr$ pairs the expectation is at most $`4\delta\sqrt{2\ell/r}`$. On each such pair retain words with
```math
 D_{ja}(z)\le16\delta\sqrt{2\ell/r},\qquad
 |\langle v_{ia},2z_{E_a}-{\bf1}\rangle|
        \le\sqrt{2\ell}\,\|v_{ia}\|_2\quad\text{for all }i\text{ with }R_i\le R .
```
At least half the words remain. The first failure has probability at most $`1/4`$ by Markov, also true at zero expectation. The second costs at most $`2B/R`$ by the independent-sign exponential bound and a union bound.

For one such pair put $`h=16M/(\rho t)`$. At **all** words record the nearest integers to
```math
                 h\langle v_{ia},2z_{E_a}-{\bf1}\rangle
```
for the list of indices with $`R_i\le R`$ and label $j$ kept at $(i,a)$. The list precedes the choice of word. Suppose two retained words agree in record and outside $`E_a`$. Pair (7) with $`\sigma_{ja}(z-z')_{E_a}`$. The true signal is at least $\rho$ times the Hamming distance. Its upper bound is the sum of four charges.

| Source | Maximum charge | Reason |
|---|---|---|
| Listed | $`M/h=\rho t/16`$ | Rounding gives absolute dot product at most $`1/(2h)`$ on a word difference. |
| Large | $`\rho t/64`$ | Each dot product is at most $t$ in magnitude. |
| Discarded labels on other indices | $`64\delta\ell/\sqrt r\le\rho t/16`$ | Use the two bounds on retained words. |
| Deleted draws | $`\rho t/64`$ | Use (7). |


Hence the distance is at most $`t/4`$. Under the uniform word law, condition on the bits outside $`E_a`$. Every fiber of the record among retained words has probability at most $`\exp(-t/8)`$ on the remaining cube, by a Hamming ball about one of its members and the sign tail bound. If the conditional fraction retained is $u$, the conditional entropy of the whole record is at least $`u(t/8+\ln u)`$ by conditioning further on retention. This includes zero via continuity. Average over outside bits. Since the mean retention is at least half, the entropy is at least $`t/16-1/\mathrm e\ge t/32`$ for $`t\ge16`$.

By [RED (6)](../mf-corner-table/corner.md#2-information-on-a-line), the entropy of one recorded integer on the uniform cube is at most $`20h^2\|v_{ia}\|_2^2`$. Entropy subadditivity and the preceding lower bound therefore give
```math
    t/32\le 20h^2\sum_{i\ \mathrm{listed}}\|v_{ia}\|_2^2 .
```
Sum over the at least $`pr/2`$ good pairs. For any single physical inequality the sum of its squared lengths charged across pairs is at most $`k\sum_a\|v_{ia}\|_2^2\le2k\ell`$ if its tilt was kept, zero otherwise. This proves (4). All charges use one test and one sign average per physical inequality. In particular summing separate lower bounds for unrelated preimages would not establish (4).

## 5. Local checks

[Trim.lean](Trim.lean) checks the local swap moment, the exact integration of threshold counts over arbitrary finite real values by induction, sharing the winner weight across lines, the physical reuse bound, cancellation on a projection and the four-charge diameter estimate. Each declaration passed at trust zero under Lean 4.19, with only `propext`, `Classical.choice` and `Quot.sound`. [trim.py](trim.py) checks all 65,536 paired arrays of four labels with values from zero to three, including 19,678 positive trims, and 2,187 conditional swap moments. In a projected four-bit test it checks 3,072 cube and 1,024 simplex differences and truncations with unequal amplitudes and dependent prices outside the projection. This uses exact integers after scaling. These checks leave the probability bounds, choice of the common test, sign tilting, entropy arguments, application of the source estimate and the lift transfer to the hand derivation.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-corner-motion
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Trim.lean")
python3 -B "$d/trim.py"
node graph/github_math.cjs "$d/transfer.md"
node --test graph/test_markdown_math.cjs
```
