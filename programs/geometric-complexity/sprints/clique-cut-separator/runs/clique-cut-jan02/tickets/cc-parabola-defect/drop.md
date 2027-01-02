# The subtraction can always be made entrywise nonnegative

Use the [triple model and notation](heights.md#exact-price) with all real probability laws, all colorings and $`\ast`$. In [the subtraction criterion](../../../../../objective-mixtures/MODEL.md#the-exact-subtraction-problem) the coefficients used to subtract the uniform height loss are allowed to have **either** sign. Even insisting on nonnegative changes and identical pure averages for every description of the observed pairs costs at most a logarithmic factor in this model.

## Statement

Start with **any** witness of costs $`a,b`$ for $`L_m^+`$. Put $`l=\lceil 7\log_2 m\rceil`$, $`b_0=b+3m`$. There is a witness with costs at most
```math
        a'=a+3m+4l,\qquad
        b'=2m^2+1+4l(2b_0+1).                                      \qquad (1)
```
Every pure height is zero. For one fixed list of nonnegative columns $`F(x,q)`$ of length at most $`b'`$ and **one** nonnegative coefficient vector $`c(W)`$ per pair reading,
```math
 \begin{aligned}
   c(W)^\top F(x,q)&=U_W(x)+h'(W)-q\cdot W,\\[0pt]
   A(W)&=\sum_e\lambda_e c(t_e),\\[0pt]
   0\le c(W)&\le A(W)\qquad\text{entrywise}.
 \end{aligned}                                                       \qquad (2)
```
Here $A$ is linear in the measured pairs, independent of $`\lambda`$. Thus the **very same** vector $`A(W)-c(W)`$ works for every representing law. It is nonnegative and evaluates to $`\Delta(W)=-h'(W)`$ at every column, including every zero word at every vertex. It is zero at a pure row, and $`\Delta(W)\gt0`$ at every nonpure probability reading. The selection $c$ can be continuous piecewise linear on the cone of all genuine readings, with zero at zero. Arbitrary ties and nonpure cell vertices are permitted.

The body has another option at the **same** costs. Given any $`\epsilon\gt0`$, choose the scales so the normalized correction $`(A-c)/\Delta`$ is within $`\epsilon`$ in one-norm of an explicit correction on just $`4l`$ fixed entries, simultaneously at every nonpure reading. Normalize each nonzero dictionary row to have maximum one across the columns. This is a statement about numerical concentration. Formula (2) charges the entire list and is **exact**. The short vector alone need not obey the capacity bounds.

## A family of counts

Choose $l$ subsets $`I_s`$ of the labels whose counts $`j_s(e)=|I_s\cap e|`$ distinguish all triples. With independent fair membership, at a pair of distinct triples, condition on all bits except the inclusion of a single label of their symmetric difference. The chance of equal counts is at most $`1/2`$. Union bound over fewer than $`m^6`$ pairs proves existence. Fix one successful list once, with no random choices at use time.

For $`0\le k\le3`$ use the linear form
```math
  C_{sk}(W)=\sum_e\lambda_e(j_s(e)-k)^2
      = k^2 M+(1-2k)\sum_{i\in I_s}p_i+2\sum_{\{i,j\}\subseteq I_s} W_{ij}.
```
Put $`d_s(W)=\min_k C_{sk}(W)`$ and $`D(W)=\sum_s d_s(W)`$. Each minimum vanishes precisely when the count has one value on the positive atoms, apart from the zero law. Therefore $`D(W)\gt0`$ at every nonpure reading. This holds independently of the decomposition.

Use the normalized body $`R_0`$ of [heights](heights.md#linear-factors-on-all-pure-rows), with support $`h_0`$, special pure list $`P(t_e),g(x,q_0)`$ of length $`2m^2+1`$ and arbitrary full list $`c^0(W),f(x,q_0)`$ of length at most $`b_0`$. Pad the latter with zero entries to $`b_0`$ if necessary. Normalize all column entries into $`[0,1]`$ by rescaling each product separately and dropping zero terms before padding.

Add one hull of four scores $`-L C_{sk}`$ per $s$ by Minkowski sum, with $`L=b_0 K+T`$ for constants $`K,T\gt0`$ chosen below. Hence
```math
                        h'(W)=h_0(W)-L D(W).
```
Every pure height is still zero. A column of the new table has fixed $`x,q_0`$ and one fixed choice $`k_s`$ for each $s$, from a decomposition of the serving vertex. Keep even the entire Cartesian list if desired. Each hull takes at most four inequalities and the sum uses a product lift with free equations. At this column the new value is
```math
             S^0_W(x,q_0)+L\sum_s(C_{s k_s}(W)-d_s(W)).               \qquad (3)
```
In particular strict losses of all summands are included.

## The list and the pure coefficients

Use the special pure columns $g$. At every $`(s,k)`$ use the following additional entries, all switched off unless $`k_s=k`$.

* For each $`i\le b_0`$, put the two entries $`f_i(x,q_0)`$ and $`1-f_i(x,q_0)`$.
* Put one entry equal to one.

These are the entire fixed list. On pure rows use $`P(t_e)`$ on the special entries, $`K C_{sk}(t_e)`$ on **both** members of each pair and $`T C_{sk}(t_e)`$ on the single entry. Their averages $`A(W)`$ are obtained by replacing $`t_e`$ by $W$, by (4) of [heights](heights.md#linear-factors-on-all-pure-rows). The pair entries sum to one on the selected class of columns. Thus the average contributes $`U_W(x)-q_0\cdot W+L\sum_s C_{s k_s}(W)`$ as required before subtraction.

## Paying for all mixed rows with decreases alone

Take the finite common subdivision of the unit price hull into optimizer cells of $`R_0`$ and the four-score hulls. It is independent of $`K,T`$ since $L$ is common and positive. At **each nonpure vertex** $W$ of these cells fix one old vector $`c^0(W)`$ and one index $`s_0`$ with $`d_{s_0}(W)\gt0`$. Take $K$ so large that at all of them
```math
                         c_i^0(W)\le Kd_{s_0}(W)\quad(i\le b_0).     \qquad (4)
```
This uses finiteness of the vertex set only. There is no such gap assumption on the full continuum.

At that vertex set the special entries to zero. Write $`V_{sk}=C_{sk}(W)-d_s(W)`$. On the pair for $`(s,k,i)`$ and the single entry use respectively
```math
      \left(K V_{sk}+1_{s=s_0}c^0_i(W),\quad K V_{sk}\right),
                \qquad T V_{sk}.                                     \qquad (5)
```
By (4) these are all between zero and the corresponding coordinates of $`A(W)`$. At **every** column exactly one $k$ at level $`s_0`$ is active. The added $`c^0_i`$ terms therefore give the old entry once. The other terms give the entire additional deficit in (3). This proves (2) there. On pure vertices simply use $A$.

On each cell (3) is affine. Interpolate the chosen row coefficients with convex weights for the same cell vertices. Both inequalities in (2) persist because $A$ is linear. For a single continuous selection one may subdivide barycentrically, giving each face barycenter the mean of the already chosen coefficients of its vertices. This is consistent on common faces and preserves (2). Extend by positive homogeneity. The subdivision enters only the proof of existence of the row functions and scale. Its inequalities do not enter either physical lift or product list. The claimed nonuniform price counts every inequality and product, with no precision or uniform generation claim.

## Numerical concentration and its limit

For $`D(W)\gt0`$ let $`v^\circ(W)`$ have $`d_s(W)/D(W)`$ on each of the four single entries of level $s$, and zero elsewhere. It evaluates to one at every column. Its one-norm is at most four. The single entries of $`A-c`$ are **exactly** $`T d_s`$ on the whole price hull because $`d_s`$ is affine on each cell. In particular
```math
                    A-c=T D v^\circ+u,\quad u\ge0,\qquad
        u^\top F(x,q)=b_0 K D-h_0(W).
```
Across this family of $T$, work first with the full Cartesian list. All entries of $u$ are independent of $T$ even if the actual serving vertices change. They are piecewise affine and vanish at every pure vertex. The same properties hold for $`b_0 K D-h_0`$. Thus some finite $C$ gives
```math
              \|u\|_1+4(b_0 K D-h_0)\le C D
```
at all the vertices of the finite subdivision and therefore throughout. Divide by $`\Delta=L D-h_0\ge TD`$. This proves
```math
                    \|(A-c)/\Delta-v^\circ\|_1\le C/T .
```
After keeping only actual columns, discard any zero rows of the dictionary. Normalization to unit maximum can only shrink the other row coefficients, and the remaining single entries already have unit maximum. The estimate still holds.

Even a lower bound based on a positive threshold after this normalization cannot count many large entries outside the $`4l`$ single entries. Exact support or dimension can behave differently. For instance a **single fixed correction** valid for every law with linear $A$ would imply a support represented by at most $`b'`$ linear pieces. Indeed if $`F^\top v=\mathbf1`$, then $`\Delta`$ is the largest feasible subtraction on this fixed ray by the zero word at a winning vertex. Thus
```math
             \Delta(W)=\min_{i:\ v_i\gt0}\frac{A_i(W)}{v_i}.
```
This gives only polynomially many comparison walls at polynomial width. [The fixed-wall obstruction](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-dense-triples/walls.md) at `bf0f05490ae032a6f00f10d51cdaa1f6bcc378cf` would then force cubic width for these monochromatic tests. This distinction is why the construction retains a variable exact correction.

## Checks and limitations

The price $`L_m^+`$ is at least $`\binom m2`$ for $`m\ge6`$. Indeed at any one serving vertex subtract the column $`\ast`$ from the other columns to recover the word losses. Pair characters of the coloring signs extract the pair readings up to a constant. The triple indicators span pair space by the [exchange argument in cells](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-dense-cover/cells.md#1-what-a-pure-subdivision-buys). Consequently (1) uses at most $`O(\log m)`$ times the optimal sum if started at that sum. In particular forcing a change of sign or a difference between decompositions of the same reading cannot on its own give the proposed cubic rate up to logarithms. An exact lower bound on even the redesigned lists would still be significant. No subcubic witness is presumed or obtained here.

[Drop.lean](Drop.lean) proves the pair accounting with both bounds, the total decrease identity at a column, interpolation of the inequalities, and squared separation of differing integer counts. At trust zero in Lean 4.19 the four axiom reports list only `propext`, `Classical.choice` and `Quot.sound`. [drop.py](drop.py) uses a six-label mismatch box as $`R_0`$ with one full list and the linear pure-block image from [the first check](height.py). It checks 20,800 word and box columns, with all choices of every four-way addition by separability. This includes the zero word, equal parity readings, a doubled background and all 380 ordered distinct pairs at weight $`10^{-60}`$ by interpolation. The test fixes one old law per tested price. It does not infer that law from its pair observations. The vertex selection argument, full table construction and asymptotics are hand proofs.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-parabola-defect
python3 -B "$d/drop.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Drop.lean")
```
