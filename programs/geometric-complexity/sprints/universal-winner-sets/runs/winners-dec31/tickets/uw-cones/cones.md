# How many choices are forced on one simplex?

**CONES · [Faces](../../../../../../OBLIGATIONS.md) · author argument.** Use the [tagged hull and identity (1)](../../../../SPRINT.md). Let $`r=\lfloor\log_2 n\rfloor`$, $`k=2^r`$, and fix arbitrary positive and negative real lifts with respectively $b$ and $a$ inequalities. The same pair must give $`R^w=U_n^w+Q^w`$ at every price with exactly $k$ winners. Equations and affine output maps are free. Fibers may be unbounded. There is no error or randomization.

For **every** list $S$ of size $k$, put $`m=n-2r-2`$ and suppose $`m\ge1`$. Consider the entire relatively open cone $`\mathcal N_S`$ exposing exactly its simplex. Two necessary inequalities are

```math
 bJ_S\ \ge\ (3/2)^m,\qquad
 \sum_{i=1}^b L_i\ \ge\ (3/2)^m.                                      \qquad (2)
```

Here $`J_S`$ counts any finite menu of points of $Q$ meeting every maximizing face on $`\mathcal N_S`$. The second test allows a different optimizer on each test, even after the lifts are chosen. It counts different sets of columns that can give **positive slack on one physical inequality** in a specified family of translations, summed over inequalities. Section 4 defines $`L_i`$. This is a stronger demand than a list of many optimizers with unspecified activity. It still allows the same inequality to serve many sets. There is no conclusion yet about superpolynomial $`W(n)`$.

## 1. First comparison

Use the $k$ words with high bits zero and unrestricted low $r$ bits. Compare the canonical price $`w_S`$ in [TRANSFER, Section 1](../../../../TRANSFER.md) with $`v(x)=-\sum_{j=r+1}^n x_j`$. The latter suppresses all tags, including all private coordinates. Both give score zero on $S$ and at most $-1$ outside, so the entire segment belongs to $`\mathcal N_S`$. On this one cone alone the face identity is consistent with the simplex itself and a point, of cost $k$. That observation says nothing about a pair required to work on other lists.

Even on **any genuine pair**, the endpoints can be made to have disjoint optimizer sets on both sides. Pick $n$ distinct indicator coordinates unused by $S$, one for each of $n$ primes greater than $k$, and let $`g_i`$ be the unit of that indicator minus the unit of bit $n$. There are enough such primes since at most $k$ primes are at most $k$. Add the same sum of $`[0,g_i]`$ to both bodies, using $2n$ inequalities per side. Each sign goes from negative to positive. A common maximizer of a sum at two prices would have to maximize in each summand at both prices, by taking any one decomposition.

At the midpoint change each chosen tag price independently by $`\pm 1/(2n)`$. The members keep score zero and outsiders still lose by at least $`1/2`$. Every one of the $`2^n`$ sign vectors forces a different endpoint pattern in the added summand, with disjoint maximizing faces between patterns. Strict signs persist on relatively open patches. Even changes intrinsic to the projected bodies admit this cheap refinement, independently of optimizer choices, hidden ties or bases. Common addition always preserves (1) at every eligible price, by the face formula for sums.

In the other direction, a **forced** menu for this same list can already be obtained with zero tag prices. In the next argument use the special first exposure

```math
 u(x)=-(1-x_n)\sum_{j=r+1}^{n-1} x_j .
```

Its zero set is $S$ together with the cube $`x_n=1`$. Read height $`x_n`$ and the correlation display on bits $`r+1,\ldots,n-1`$. These are zero on $S$. Thus Sections 3–4 apply with $`m=n-r-2`$ when positive. This uses other eligible lists to constrain the pair. The polytope with only $S$ as vertices would fail those tests.

## 2. A disjoint cube for every list

Put $`c=r+1`$. Among the $`2^c`$ assignments of the top $c$ bits pick one, $`\beta`$, absent from $S$. Let $B$ be its cube and $`D_\beta(x)`$ the Hamming distance on these bits. Let $`M_S(x)`$ count primes for which the residue of $x$ is unused by $S$. The price

```math
 u(x)=-D_\beta(x)M_S(x)
```

is linear on the tagged display, since every indicator comes with its products with individual bits. It exposes precisely $`S\cup B`$. In fact two words collide at fewer than $n$ primes by the product bound on their nonzero difference. The $`n^2+1`$ primes therefore separate any outsider from all of $S$ at some prime. They also give each $`s\in S`$ a private indicator among the members. Multiply that indicator by the mismatch literal at any position where $s$ differs from $`\beta`$. Call the resulting linear form $`l_s`$. Its values on $S$ are the delta function of $s$, and it vanishes on $B$.

Write $`d=n-c-r=m+1`$, and let $`g(x)=(1,c_d(x))`$ use the singles and unordered pairs on the middle $d$ bits. The constant one is the sum of indicators of one prime. The **linear** map $P$ specified by

```math
 P f(x)=g(x)-\sum_{s\in S} l_s(f(x))g(s)
```

sends the first face to a pyramid $`K=\mathrm{conv}(\{0\}\cup(\{1\}\times C_d))`$. Its apex has precisely the $k$ words of $S$. Each base vertex has exactly the $k$ low-bit completions. No assertion about words off this face is needed. Specifying the linear forms by expansions above fixes them on the whole ambient space, including outside the affine hull of the tags.

## 3. Getting a full identity without assuming one at the limit

Let $`R_0=P(R^u)`$ and $`Q_0=P(Q^u)`$. Then

```math
 R_0=K+Q_0 .                                                          \qquad (3)
```

For every price $z$ giving a unique vertex of $K$, the actual price $`u+\epsilon P^\top z`$ has exactly $k$ winning words for sufficiently small positive $`\epsilon`$. Simultaneously for each of the three original polytopes, this perturbation first maximizes $u$, then $`P^\top z`$ on that face. This follows from the finite vertex sets. Projecting (1) gives $`R_0^z=K^z+Q_0^z`$. Evaluating at $z$ gives equality of supports. These $z$ are dense, so continuity and separation give (3), hence also equality of all projected faces. We did **not** use (1) at $u$ or at an ineligible perturbed price. In particular (3) does not say $`R^u=U_n^u+Q^u`$. Restricting the original lifts by the two optimality equations and composing projections costs no new inequalities.

Label one middle bit $0$ and the remaining bits by $`[m]`$. For each $`A\subseteq[m]`$ let $`I=\{0\}\cup A`$. Use height $h$, singles $`y_j`$ and products $`y_{jl}`$ in

```math
 v_A=-h+\sum_{j\in I}y_j-\sum_{\{j,l\}\subseteq I}y_{jl},
 \qquad e=-h .
```

On a base word with $t$ ones in $I$, $`-v_A=(t-1)(t-2)/2\ge0`$. Thus $`v_A+\eta e`$ strictly selects the apex whenever $`\eta\gt0`$. For each $A$ choose $`q_A`$ maximizing $`v_A`$ on $`Q_0`$, then $e$ there. This is equivalent to maximizing $`v_A+\eta e`$ for all sufficiently small positive $`\eta`$. Such choices exactly project from the winning negative face at

```math
 w=u+\epsilon P^\top(v_A+\eta e)\in\mathcal N_S                      \qquad (4)
```

for sufficiently small $`\epsilon\gt0`$ after choosing $`\eta`$. No uniform radius across real lifts is asserted. A menu on the cone can therefore furnish all $`q_A`$ with at most $`J_S`$ distinct points. Moreover one can use one representative of each vertex of $Q$ projected onto $`\mathrm{span}(\mathcal N_S)`$ uniquely winning somewhere on the cone. At any tie perturb inside the cone avoiding the finite proper tie hyperplanes of distinct projections and pass to a constant subsequence. Thus (2) really forces many open cells when $b$ is small, even with hidden degeneracy.

## 4. What an individual inequality must do

Use the lift of $`R_0`$ from Section 3. Let $`p_X`$ be the base vertex with bit $0$ off and remaining ones $`X\subseteq[m]`$. By (3) every $`q_A+p_X`$ is present. Its positive support slack at $`v_A`$ is

```math
 h_{R_0}(v_A)-v_A(q_A+p_X)
   =\frac{(t-1)(t-2)}2,\qquad t=|A\cap X|.                              \qquad (5)
```

Choose any optimal dual certificate for each $`v_A`$. By affine linear programming duality the left side on any preimage is a nonnegative combination of the $b$ physical slacks. Equation terms vanish and any constant surplus is zero by attainment, even with unbounded fibers. Call $i$ live on $A$ if its multiplier is positive.

For live $i$ let $`H_i(A)`$ be the set of $X$ for which **some** feasible preimage of $`q_A+p_X`$ has positive slack on $i$. Let $`L_i`$ count the distinct such sets as $A$ ranges over tests on which $i$ is live. A disjoint pair must have a live row with $`X\in H_i(A)`$, by (5). At a singleton intersection **every** preimage has zero slack on every live row. For each fixed $i,H$ the rectangle

```math
 \{A: i\text{ live on } A,\ H_i(A)=H\}\ \times H
```

therefore avoids singleton intersections. The rectangles cover all disjoint pairs. By [Kaibel and Weltge, v6, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3) each covers at most $`2^m`$ of the $`3^m`$ disjoint pairs. This proves the second inequality of (2). With menu choices each $`H_i(A)`$ depends only on the point and the row, so $`L_i\le J_S`$, proving the first. The second inequality also holds if the sets are computed on arbitrarily selected individual preimages, even fresh at every entry. That version need not have $`L_i\le J_S`$.

In particular a polynomial positive budget requires a physical row with exponentially many different sets for **each list**, even minimizing over the optimizer and dual choices. If one could always obtain $`\max_i L_i\le 2^{o(m)}`$ on some list after polynomial-cost redesign of putative polynomial pairs, (2) would exclude every polynomial on those unbounded lengths. A bound on the number of bases is not such a theorem. A row with many sets can even be one that is forced by all dual certificates. The next test is to concentrate (5) on such a row using common padding.

## Sources and verification

All internal comparisons here use `838e8edcaf69575fd5b0c04c9acc4dd84edf111e`. [The earlier edge join](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/merged-fan/edge.md) adjoins a correlation base to a fixed pair under a full sum. Its product estimates for optimizer counts are stronger than a single disjointness table. [The basic optimizer cover](../../../../../../CONTROL.md#a-cover-by-optimizing-faces) already uses common columns per point. Here the new issue is an arbitrary growing prescribed list under (1). The missing-prefix gate, exact projected sum and row profiles above are author deductions. Neither a rate improvement for that older problem nor priority is claimed.

The tagged display, including its $`D_n=O(n^5\log(n+1))`$ coordinate bound, is from [TRANSFER, Section 1](../../../../TRANSFER.md). Its residue separation uses [Eppstein, Goodrich and Hirschberg, WADS 2005, Lemma 1](https://ics.uci.edu/~goodrich/pubs/C-107.pdf#page=4) ([journal](https://doi.org/10.1137/050631847)). For $`2^n`$ items and $`k\le n`$ selections the product exceeds $`(2^n)^k`$. Their tests count residue indicators. The additional factor $`n+1`$ in the tag blocks permits the linear gate here. [Maksimenko, 2013, translated 2014](https://www.mathnet.ru/php/archive.phtml?jrnid=fpm&option_lang=eng&paperid=1501&wshow=paper) gives a fixed-neighborliness consequence for faces of Boolean quadric polytopes with index $N$ in the range $`s\le3\lfloor(\log_2 N)/2\rfloor`$. That range alone would require exponential $N$ at $`s=k=\Theta(n)`$. Neither comparison prices physical inequalities after cancellation. The external combinatorial bound is [C1](../../../../../../LITERATURE.md), also replayed formally below. No compilation assumption is used. Input bit length is separate from $n$ and $`D_n`$. The exponents here are in $n$. No generator, bit bound on the unknown pair or class implication follows.

[cones.py](cones.py) checks eight canonical comparisons, 20 lists on 31,232 word incidences and 2,752 base tests with integer arithmetic. [Profiles.lean](Profiles.lean) proves the payer and singleton implications for finite sums, the base slack sign and the cover count from diagonal coverage, reuse and singleton exclusion. The imported [valid-set bound](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-conditional/Rectangles.lean) is the pinned earlier Lean proof. All displayed axiom lists use only `propext`, `Classical.choice` and `Quot.sound`. The geometric hypotheses, lift duality and applications remain hand proofs.

```sh
d=programs/geometric-complexity/sprints/universal-winner-sets/runs/winners-dec31/tickets/uw-cones
python3 -B "$d/cones.py"
tmp=$(mktemp -d)
git show 838e8edcaf69575fd5b0c04c9acc4dd84edf111e:programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/check-conditional/Rectangles.lean > "$tmp/Rectangles.lean"
(
  cd lean
  export LEAN_PATH="$tmp:$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --root="$tmp" -o "$tmp/Rectangles.olean" "$tmp/Rectangles.lean" &&
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Profiles.lean"
)
```
