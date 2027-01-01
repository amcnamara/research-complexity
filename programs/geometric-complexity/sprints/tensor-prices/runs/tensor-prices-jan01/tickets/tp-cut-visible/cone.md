# When do deficit columns alone suffice?

CUT · [transfer](../../../../../../OBLIGATIONS.md) · author candidate. This complements [the visible comparison, (8)](visible.md#paying-every-prescribed-column) at `05d891968ee448d485077272fbaf3bd72004bb4c`. There, one extra row function suffices for every prescribed visible radius of polynomial bit length. Here we test whether it can be dispensed with **in the operation of taking nonnegative column combinations**. Coefficients can have arbitrary total weight.

## Criterion for an arbitrary body

Use the [direct table](../../../../TRANSFER.md#1-the-actual-table) at $`r=\lfloor n/12\rfloor\ge3`$, $k=3r$, with all mask laws, words and vertices. For **every** nonempty real physical polytope $Q$ let $P$ be its projection to visible pair coefficients. Write $T$ for the original vertex deficits, $M$ for the word table with no vertex index, and $S$ for their sum on paired columns. The following are equivalent.

1. For some nonnegative matrix $A$, the comparison $Y=TA$ satisfies $`Y\le S`$, pays every contact exactly, and pays the **single word reading the pair 12** exactly at every original vertex projecting to a neighbor of any projected winner at that row.
2. There is a vertex of $P$ winning on **all** actual prices, and $M=TN$ for some nonnegative $N$.
3. The entire exact table satisfies $S=TE$ for some nonnegative $E$.

In particular even condition 1 implies

```math
 \mathrm{xc}(Q)\ge\mathrm{rank}_+(T)\ge\mathrm{rank}_+(M)
 \ge(3/2)^r .                                                    \qquad (10)
```

This uses no prescribed relative accuracy, no zero-word restriction off contacts, and no extra sign property of the body. On the polynomial-cost bodies of (1) in the visible comparison, **one** additional nonnegative outer product beyond $TA$ is therefore necessary and sufficient for the ticket at $`R\ge1`$ and sufficiently large $n$. A new factorization may reuse or replace row functions in ways that are not column maps of $T$. Whether the minimum ordinary nonnegative width is $`\mathrm{rank}_+(T)`$ or one larger on those bodies remains open.

## A price exposing at most one edge

Use the linear identification with pair space from [the construction](visible.md#the-price-space-and-the-comparisons), which preserves the visible graph. Put $`e=e_{12}`$. The word setting the two indicated labels and no other bits has loss $`p(w)=w^\top e`$. The pure rows missing that pair span $`e^\perp`$.

Indeed the pair vectors of all subsets of size $r$ drawn from $k-1$ labels span its full pair space. For coefficients annihilating all of them, interchange two chosen labels $i,j$. The differences of their coefficients against the other labels sum to zero on every subset of size $r-1$ of those others. Exchanging elements there makes all differences equal, hence zero. All pair coefficients are therefore equal and the original vanishing gives zero. Apply this once omitting label 1 and once omitting label 2. The two spaces together contain every coordinate except 12.

Choose a mixture $`w_0`$ of these pure rows avoiding every equality between vertices of $P$ whose difference is outside the line $`\mathbb R e`$. Each such equality misses some allowed row by the span calculation. Finitely many proper hyperplanes cannot cover the relative interior of their hull. All projected winners at $`w_0`$ now lie on a common line parallel to $e$. Their face is

```math
 [u,v],\qquad u=v-\beta e,\qquad \beta\ge0.                       \qquad (11)
```

A point is allowed. Choose a pure row containing 12 and move a sufficiently small positive fraction from $`w_0`$ towards it. At this new legal row $`w_1`$, $`p(w_1)\gt0`$ and $v$ wins uniquely in $P$. All old strict gaps survive by finiteness. If $`\beta\gt0`$, (11) is a genuine edge of $P$, no matter how many edges the designer inserted elsewhere.

## Proof of the criterion

Assume condition 1. Take an original vertex over $u$, which exists by taking a vertex in its preimage face, and the pair word above. At $`w_0`$ its value is zero. Every positive coefficient in this column of $A$ must therefore use an original vertex with zero deficit there. Allow **all** such vertices, including any with nonvertex images. Their projections have the form $`v-d_i e`$, $`0\le d_i\le\beta`$. Let their coefficients be $`c_i\ge0`$. At every row their deficits are $`T_v+d_i p`$ in terms of the upper endpoint's deficit.

At $`w_1`$ we owe the exact loss at $u$ by adjacency, or by contact in the point case. Since $`T_v(w_1)=0`$, dividing by $`p(w_1)\gt0`$ gives

```math
 \beta+1=\sum_i c_i d_i\le \beta\sum_i c_i .
```

Thus the point case is impossible and $`\sum_i c_i\gt1`$. Now apply domination to this **same** paired column on every row.

```math
 \left(\sum_i c_i\right)T_v(w)+(\beta+1)p(w)
 \le T_v(w)+(\beta+1)p(w).
```

Consequently $`T_v(w)=0`$ everywhere. At any one original vertex over $v$, condition 1 pays every word exactly on all rows by contact. Select those columns of $A$ to get $M=TN$. This proves condition 2.

Given $M=TN$, add the original unit column for each paired vertex to the appropriate column of $N$. This proves condition 3, which immediately gives condition 1. For example, the visible hull of zero and the negatives of all word vectors realizes condition 2. Zero wins universally and interpolation of deficit columns at the negative word vectors supplies $M$. Its cost is subject to (10).

## Cost and comparison

For completeness restrict the rows of $M$ to pure masks selecting one label from each pair $`(i,r+i)`$ according as $`i\in U`$ or not, over $`U\subseteq[r]`$. For $`V\subseteq[r]`$ use mode $01$ and labels $V$ only. With $`j=|U\cap V|`$ the [loss formula](../../../../../objective-mixtures/MODEL.md) gives $`(j-1)(j-2)/2`$. This is one on disjoint inputs and zero on single hits.

Each positive rectangle avoiding single hits covers at most $`2^r`$ disjoint pairs by [Kaibel and Weltge, corrected v6, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3). Here is the induction. Split the two families by last-element status, dropping that element to obtain $`A_0,A_1,B_0,B_1`$. Both smaller rectangles $`(A_0\cup A_1)\times B_0`$ and $`A_0\times(B_0\cup B_1)`$ avoid single hits. For each disjoint pair of prefixes, the two original extensions with last bits $10$ and $01$ cannot coexist since crossing them gives a single hit. The extension $00$ contributes to both smaller rectangles if present. Thus the sum of their disjoint counts dominates the original count. Start with one at size zero. Covering all $`3^r`$ disjoint pairs by the supports of nonnegative factors proves (10) using lift duality for $T$.

The [physical alignment argument](../../reports/2027-01-01-175045-alignment.md) at `a11a073d0ab5b235fa28d62f8c8a97b77ebf0c94` uses exactly the operation $Y=TA$ with stochastic columns and pays every required physical neighbor. This proof pinpoints the change under projection. The visible segment (11) can join vertices separated by many edges in the original graph. The original-column support argument uses positivity, one row-independent coefficient vector and exact payment across that segment. It does not constrain arbitrary nonnegative factorizations of $Y$ to use those coefficients. In particular (10) supplies no exponential lower bound on unrestricted $B$ or $V$.

The [previous boundary calculation](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-kernel-boundary/center.md) at `1f6875409484126e022ca8757878050a97903a53` permits new dictionaries after an addition and uses a comparison premise. [CONTACT](../tp-contact/shared.md) at `ab0a1de29c4481ff6ccf0d34a7aa94518a295f43` couples the zero word and contacts in a partial table. The criterion here concerns the specific nonnegative column operation after arbitrary physical redesign. I supplemented the [shared search](visible.md#sources-scope-and-replay) with nonnegative column cones, winners and slack. I checked the rectangle argument in the corrected preprint and searched the academic reference and citation lists under arXiv 1307.3543 and [the journal DOI](https://doi.org/10.1007/s00454-014-9655-9), including OpenAlex links dated 30 December 2026. The authors flag a correction in Lemma 2 of the journal edition. We only use the counting argument. Priority and independent review remain open.

[Cone.lean](Cone.lean) checks exclusion outside the zero face, the excess coefficient sum from the neighboring row, and the forcing of zero upper-endpoint deficit at any row. For the last two checks restrict to the face indices. All three trust-zero reports list only `propext`, `Classical.choice` and `Quot.sound`. The span, exposure, column identification and rectangle arguments are by hand.

```sh
d=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-cut-visible
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Cone.lean")
```
