# Breaking the support symmetry by preserving count moments

RATIONAL · [slack](../../../../../../OBLIGATIONS.md) · restricted author construction. The [orbit obstruction](support.md#a-limitation-of-even-the-best-equivariant-list) at `fad60265b5a497a5d36efbf3e7bdbb9b8c4219bd` does not apply to a lift reasoning about numbers of labels in a mask. This branch pays the rare uniform layer there, including its full-support modification. It tolerates an unbounded number of label classes if each connected group of counts has bounded covariance rank. A perturbation below defeats the combination with the row proposals.

## Group counts of the hidden mask

Decode the [registered fields](../../../../MODEL.md), reject any negative pair and accept zero. Normalize to $h,z$ at positive mass. Group labels interchanged by transpositions preserving all pairs. This is an equivalence relation since the transpositions generate all permutations inside each class. For classes $U_i$ put $`s_i=|U_i|`$. Compute means and second moments for putative mask counts $T_i$ by summation.

```math
 u_i=h(U_i),\qquad
 B_{ii}=u_i+2z(E(U_i)),\qquad
 B_{ij}=\sum_{a\in U_i,b\in U_j}z_{ab}\quad(i\ne j),\qquad
 C=B-uu^\top .
```

For a genuine input these are true moments. Join distinct indices when $`C_{ij}\ne0`$. Use each connected component $I$ separately. The following bound uses an announced cap $l$ on the rank of each diagonal block $C_I$. Fail this branch if a block exceeds the cap or is not positive semidefinite.

1. The total $`\sum_{i\in I} T_i`$ must be the constant $`a_I=\sum_{i\in I}u_i`$. Indeed the total over all components is $r$, so all component sums have zero variance by the absence of cross covariance. Require nonnegative integral $a_I$ with total $r$.
2. Every count vector of positive probability is in $`u_I+\mathop{\mathrm{im}} C_I`$ because every null direction has zero variance. Take independent rows of a column basis of that image. Values on these at most $l$ coordinates determine the vector. Enumerate their integer values from zero up to the respective class sizes. Solve the resulting nonsingular systems exactly. Keep only integral coordinates in range and the specified component sum. Rank zero has the one candidate $u_I$ subject to the same checks.
3. Give each retained vector a nonnegative weight. In each component require weights summing to one and matching all its specified first and second moments. These are linear constraints on this list.

A genuine input within the rank cap supplies witnesses without revealing any hidden triples. Conversely choose counts independently between components according to the witnesses. This preserves the cross moments because they equal products of the means. It does not assert independence in the original law. Within each class choose a uniform subset of the given size independently conditional on the counts. This makes an $r$-mask. A singleton in class $i$ has probability $`u_i/s_i`$, a pair within it has probability $`(B_{ii}-u_i)/(s_i(s_i-1))`$ when the pair exists, and a cross pair has probability $`B_{ij}/(s_i s_j)`$. Class invariance identifies these with **every** observed pair. Hence this branch accepts only genuine inputs.

A variant subtracts the minimum pair entry from every pair before doing these steps, treating zero residual as successful. The removed constant nonnegative array is a uniform clique mixture. Use it only as an additional branch. On the rare layer plus uniform background the old missing pairs identify the offset exactly. The unperturbed layer has at most three classes and constant counts. Even if some classes merge, their sums are still constant.

## Price and explicit separate certificates

Set $`P=k(k+1)^l`$. Compute the partition, moments, graph and candidate data by a deterministic circuit using $`\mathrm{poly}(P,k,w)`$ gates and generation time at field width $w$. Use direct transposition checks, transitive closure, and rational elimination with pivot and zero tests. The counts and moments use a common denominator dividing a polynomial-bit integer from normalization. Minors of the cleared matrices have $`O(k(w+\log k))`$ bits by the determinant expansion. Thus fraction-free elimination, or elimination reducing fractions at each step, and the solves have polynomial bit cost. For the semidefinite check use positive diagonal pivots and their Schur complements, rejecting a negative diagonal or a zero diagonal with nonzero row. Each Schur entry is also a ratio of minors. All lists can be padded to fixed length.

Use the gate constraints of [the support construction](support.md#an-explicit-joint-lift). The variables for the lists have bounds zero and one, with an upper bound of the computed validity bit. Clear a common moment denominator before writing the matching equations. Computed coefficient bits $v$ multiplying a weight $\lambda$ cost four inequalities for $y$,

```math
 0\le y\le v,\qquad 0\le\lambda-y\le1-v .
```

Thus $`y=v\lambda`$ at every binary input. The coefficient signs and powers of two are linear. This is a single lift with at most the gate count times a constant plus $`O(P k^2(w+k\log k)+N)`$ inequalities and polynomial-bit constants. No discrete auxiliary decisions or products of free weights are used. A union with the row branch, the minimum subtraction branch, or a finite number of easy controls uses the usual scaled sum of bounded lifts. Give each branch a nonnegative scale, the scales sum to one, homogenize all its inequalities and equations and sum the projected inputs. At a Boolean corner every positive branch has that same corner by extremality in the cube. A zero-scale bounded lift contributes zero. This gives polynomial cost for fixed $l,b$ and quasipolynomial cost for polylogarithmic $l,b$. It may reject points in the free gap. Duplicate encodings are harmless, since all tests use the decoded entries.

Separate rational proofs are also available **without expanding a product law**. From any rational count witness do the following.

* Retain mass, all singleton and pair readings, a total of $`a=1+k+\binom k2`$ coordinates. Whenever a list exceeds $a$, use a dependence of these Boolean columns. Subtract a multiple of the dependence to kill one positive weight without making any negative. A constant row forces both signs. Use label order to break ties. This can break the symmetry of the list while preserving the entire reading.
* Generate a compressed uniform choice of $j$ labels from $s$ by starting empty and adjoining a uniform unused label at each step, compressing after every step. From size $u$ to $`u+1`$ the singleton and pair probabilities update by

```math
 p_i'=p_i+(1-p_i)/(s-u),\qquad
 p_{ij}'=p_{ij}+(p_i+p_j-2p_{ij})/(s-u).
```

  Only retained data enter, so the output has the uniform moments. Combine two independent lists on disjoint label sets by products of probabilities and unions of masks. Cross moments are products of the retained means. Compress after each join. Mix the lists for count choices with their given weights within each component, compress, then join the components.

The list before any compression has length polynomial in $P,k$ and the number of rounds is polynomial. For bit control take dependencies from minors of at most $`a+1`$ columns, with integer entries of $`O(a\log a)`$ bits. A common probability denominator grows by at most the absolute departing dependence entry per deletion, because the step size is the departing weight divided by that entry. A product joins denominators multiplicatively, a mixture may use their product, and a one-label update multiplies by at most $s$. Use a tree of operations with separate copies for each enumerated count choice. Bit lengths then add over polynomially many operations. A feasible count polytope has a rational vertex of polynomial bit length by the same minor bound after clearing equations. The linear lift itself needs no selection algorithm for that vertex. Extraction given such a witness uses polynomial bit work. The final list gives at most $a$ separate pure identities with base degrees at most three and polynomial expanded size. They recover the exact loss, including zeros.

## A common failure for the two branches

Fix $`b\ge2`$ polylogarithmic, $`s=\lfloor r/(32b)\rfloor`$. On $r$ rare labels $R$ take a hidden cycle. Take a uniform $s$-set with probability one half. Otherwise choose a uniform cycle edge, then $`s-2`$ further labels uniformly without replacement. Append the same $`r-s`$ fixed fillers in every case. Both components have the same singleton probabilities on $R$. Clear the two denominators by $`2r\binom{r-2}{s-2}\binom rs`$, inside the grid. Optional uniform addition as in the [orbit example](support.md#a-limitation-of-even-the-best-equivariant-list) preserves the distinctions below.

The pair probabilities on $R$ have just two levels. The adjacent level exceeds the nonadjacent one by

```math
 \frac{\binom{r-4}{s-2}}{2r\binom{r-2}{s-2}}\gt0 .
```

For a given pair, sum over edges meeting it in two, one or zero labels. Relative to a nonedge the changes in their counts are $`1,-2,1`$. The numerator after a common denominator is $`\binom{r-2}{s-2}-2\binom{r-3}{s-3}+\binom{r-4}{s-4}`$, giving the stated difference. No two cycle vertices are interchangeable by just their transposition for $`r\ge5`$. The count covariance restricted to those singleton classes has rank at least $`r-1`$ by the uniform half of the law. Only constant vectors have zero variance there, by exchanging one selected and one unselected label. This implies the covariance graph on $R$ is connected before uniform contamination, since a disconnected graph would give at least two independent component sums of zero variance. With full support the complete class covariance has nullity exactly one by the same exchange argument. Either way the small-rank branch fails, also after removing the minimum.

For the row rule, even allow a support computed from $u$ selected rows at once. Suppose two labels with identical singleton and selected-row data must receive the same decision unless they are selected rows themselves. Outside the selected cycle vertices and their neighbors all rare labels look identical. Thus a proposal uses at most $`3u`$ rare labels or at least $`r-3u`$. This applies even when the rows are chosen adaptively by inspecting the whole input. When $`3u\le s/2`$ the [large-support cost](support.md#a-limitation-of-even-the-best-equivariant-list) rules out **any number** of these proposals in the component lift. No orbit-count argument is needed. This is a failure of the union of these methods, with no claim against a rule inspecting individual pair entries to separate otherwise identical signatures.

As a control, the cycle example itself has a polynomial-size asymmetric proof. Identify $R$ by its intermediate singleton level after removing the uniform offset. Use the two pair levels to read the cycle. Generate the uniform count list and one list per edge with its endpoints fixed by the one-label construction above. Reattach fillers, mix as specified and verify the original pair entries exactly. This also describes a sufficient extra branch, without a coverage claim beyond the stated family. It is why the failed rules cannot give a lower bound for arbitrary redesign.

## Verification and comparison

[The earlier symmetry comparison](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-outer-incidence/symmetry.md#3-a-small-factorization-with-a-controlled-size-error) at `60b6b17981fd40c7e2126f7d24a3fea628649d0e` prices a bounded number of classes in the direct face problem. The count representation is classical, see [Fontana and Semeraro, Theorem 5.1 and Remark 2](https://iris.polito.it/retrieve/2f194e60-a60a-4a7e-996f-357ed563e661/ExchBern_jspi_Rev2.pdf#page=27). Here the cap is on **each connected count covariance rank**, with a separate target of a grid lift and small positive certificates. The reduction of finite probability lists is ordinary constructive Carathéodory. No external theorem is needed for the elementary derivation.

Run `python3 -B counts.py` with [checks.py](checks.py) present. Exact checks compress 35 uniform triples on seven labels to seven weighted triples, recover six independent count components, and see the jump from zero to rank eight and eleven respectively after the cycle modification on nine and twelve labels. These checks and the hand derivations have no independent or additional Lean verdict. Priority remains open.
