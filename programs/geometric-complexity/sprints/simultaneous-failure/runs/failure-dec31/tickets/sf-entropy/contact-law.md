# Sharp limits on charging the paying term at winning translations

**ENTROPY · structural lower-bound test for [slack](../../../../../../OBLIGATIONS.md).** On the [sprint decision](../../../../SPRINT.md), the following two proof steps fail for every proposed cubic threshold. Both allow the sampling rule to see the entire list of factors before choosing any laws.

1. Charge all distinct labels ever seen at **maximizing translations**, even with all words, ties, extra prices and conditioning on the result of the draw. The sharp universal guarantee is $D$ labels. One law forces $D$ even by min-entropy.
2. Allow **all** positive translated entries and charge the information or entropy of a draw **conditional on the translation**. The sharp universal guarantee is $`\log_2(D+1)`$ bits. Unconditional min-entropy at cubic scale would have to come almost entirely from the added slack on a family of adverse tests, by (15) below.

These are guarantees over every summand and **every finite exact list**, with no length restriction on unobserved labels. The second assertion covers Shannon entropy, min-entropy and mutual information, with the best choice of the translation or any average over it. It excludes support size outside the contacts. We do not know that the adverse laws are possible under a subcubic budget. A method that *uses* this budget inside either step is still live.

## Sampling and quantifiers

Write $`C=C_n`$ for the hull of the binary singles and pair products $`p(x)`$ in dimension $`D=n(n+1)/2`$, with $`n\ge1`$. Fix $Q$ as in the brief, $`R=C+Q`$, any generating list $`q_j`$ of $Q$ and any allowed finite price list $W$. Put

```math
 B_{w,xj}=h_Q(w)-w\cdot q_j,\qquad A_{w,xj}=h_C(w)-w\cdot p(x),\qquad T=A+B .
```

A contact is a cell with $B=0$. Use only cells with $T\gt0$ for sampling. For each fixed exact nonnegative product list of the full matrix, a draw at cell $e$ has label probabilities $`z_k(e)`$ equal to the shares of $T$ there. The contact support is the union of the supports of those laws on contacts. This union can be read from one law with positive mass on each positive contact. The best min-entropy is the log of the reciprocal of the least possible maximum label mass. For a set of positive cells $G$ write

```math
 Z(G)=\sum_k\max_{e\in G} z_k(e).
```

By [the one-guess bound](capacity.md), information about the sampled cell in the label is at most $`\log_2 Z(G)`$. At fixed $j$, take $G$ to include all its positive cells in $T$. Even for $Z$ the sharp universal bound from below on the **maximum over translations** is $`D+1`$. A uniform lower charge $`cD^{3/2}`$ by support, $Z$ or exponentiated entropy would imply $`a+b\ge cD^{3/2}`$ by applying it to the list from both lifts, since each of their inequalities pays through at most one label. A positive-block charge valid for all positive lists alone would give the same bound on $b$.

## One law at one translation, for every summand

Take a complete flag $`F_0\subsetneq\cdots\subsetneq F_D=C`$ of nonempty faces of $C$ with $`\dim F_i=i`$. The origin and the words of weights one and two certify full dimension. For each $`i=1,\ldots,D`$ there are prices $`w_i`$ exposing $`F_{i-1}`$ with a **common** maximizing vertex $`q_*`$ of $Q$. Start with $`w_D`$ and proceed downwards, adding a sufficiently small positive multiple of a price exposing the next smaller face. On both finite vertex lists the previous strict comparisons persist and the new maximizing sets nest. The last maximizing set on $Q$ contains a vertex. Use its column index throughout.

Choose $`p(x_0)\in F_0`$ and $`p(x_i)\in F_i\setminus F_{i-1}`$. At $`w_i`$ the cell for $`x_i`$ is positive and all earlier words give zero. These observations require only the mandatory facet rows of $R$. Indeed each $`w_i`$ is a nonnegative combination of normals of facets tight at $`p(x_0)+q_*`$. Their slacks add with the same weights. Each such normal leaves $`q_*`$ maximizing. At least one constituent with positive weight pays a positive slack on $`x_i`$ and all of them with positive weight vanish on the earlier words.

In the resulting $D$ observations with distinct rows, no term can pay twice. Two positive diagonal values would force a positive crossed value at a zero. With uniform sampling, each label therefore has mass at most $`1/D`$, and the label determines the observation. This proves the contact guarantee even for arbitrary replacement lists.

Allowing noncontacts, take any facet of $R$ missing $`p(x_0)+q_*`$ and sample its positive entry at $`x_0`$ as well. Such a facet exists by boundedness in positive dimension. This observation is incompatible with all $D$ previous ones at the **same** translation. Uniform sampling now gives $`D+1`$ in place of $D$ for the min-entropy exponent, information exponent and $Z$. In the point case $Q$ all these cells are contacts, which need not hold in general.

## Adverse test for simultaneous laws

Use the [CERT contact test](../sf-cert/contacts.md), sections 1 and 4, at `6a1705c37dde58562a2cfc0702eb9bfea9b8d10c`. We use its isolation response to test the support of an entire collection of laws. A bound on one signed functional would not suffice by itself, as [the off-diagonal example](loads.md) illustrates.

Consider the standard case of a simplicial normal fan refining the fan of $C$ and having its rays colored with $D$ colors, exactly one ray of each color in every maximal cone. Such polytopal fans exist in every dimension here. The [generic perturbation fact](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/merged-fan/incidence.md) at `22cc23392be8a8e262e0ec59a5f2b373c78cb35a` gives a simple refinement. For clarity, a sufficiently small generic perturbation of facet right sides has independent tight rows and each new tight set was tight somewhere previously, by compactness and finiteness. The standard barycentric subdivision of this simplicial fan is polytopal by [Backman and Castillo, v2, section 4, pp. 15–16, in particular Definition 4.4 and the displayed fan identity](https://arxiv.org/pdf/2608.22541v2#page=15). Its rays correspond to nonzero cones and a maximal chain uses each dimension once. Color by that dimension. We use only this incidence fact about the counterexample. It gives no small lift hypothesis.

Let $Q$ have that fan. In this test write $A,B$ for the original arrays and take the dilation of the cited contact test, so the observed positive table is $`T_t=A+tB`$. Start on facet rows of $Q$ and vertex translations. They are the same rays as for $`C+tQ`$ since the fan refines that of $C$. At a vertex $j$ let $`i(j,k)`$ be its incident facet of color $k$. The isolation response marking color $k$ reads

```math
 P^k_{i,xj}=[\mathrm{color}(i)=k]\, A_{i(j,k),xj},\qquad P=\sum_{k=1}^D P^k .               \qquad (12)
```

Each is a product on the **original** row and translated column. On a contact precisely the matching color can contribute and its value equals the target slack. Thus $P=A$ simultaneously on *all* contacts. The profile read at a varying $j$ need not have small ordinary rank. There are only $D$ marked labels across all those readings.

On the finite facet-vertex table fix $`c\ge1`$ such that $`|P-A|\le cB`$. This exists by equality on contacts. The same inequality holds after any nonnegative price and column expansions. For an extra price take the facet normals tight at a common maximizing sum point and their nonnegative combination. On each summand its component of that point maximizes all these normals, so both support functions combine with the same coefficients. For an extra translation use any convex expression by vertices, fixed independently of the word. Every contributing source of an expanded contact is itself a contact. In particular the inequality and (12) hold at ties with the same $c$ independently of the number and choice of extra prices or columns.

### Why the unobserved labels matter

The cone of nonnegative tables vanishing on a given set is generated by its single-cell products, all invisible on that set. Hence in testing a universal lower bound on an unrestricted list, a prescribed group of products may occur with all other labels invisible there exactly when their sum agrees there and is dominated everywhere. This elementary fact concerns the **projection of a lower-bound test**. It imposes no limit on how many labels were forgotten.

In the present test, for $`t\gt c`$ and $`s=c/t`$ the unobserved part obeys

```math
 T_t-P=(1-s)tB+U,\qquad 0\le U=cB+A-P\le 2stB.                       \qquad (13)
```

Both parts are invisible on contacts. This proves that the $D$ marks alone are compatible with the exact full table there. The first block may have completely separate labels as it has zero value on contacts. All laws, all choices of extra rows and columns, and even arbitrary filtering of positive contact draws still only expose those $D$ marks. Together with the common flag this proves sharpness for support itself.

For clarity about the near-contact conclusions, the ordinary coordinate rays for $U$ on the **source** table have at most $N$ labels, where $N$ is the number of its cells. Nonnegative expansions preserve products and their sum. Thus $N$ is independent of $t$ and the extra choices. At each positive cell their combined conditional mass is at most $2s$. For the term $`(1-s)tB`$ the translation indicators are available because the entries depend only on the price and translation. That is, for each column index $j$, the product with column indicator of that index across words and row value $`(1-s)t(h_Q(w)-w\cdot q_j)`$ accounts for that part there. This identity holds directly on the expanded table. Each fixed translation sees at most one of these labels. This checks simultaneous compatibility of the adverse laws with a **single** list before sampling. No bound on its total length is being used or claimed.

Consequently for **every** $j$, writing $`G_j`$ for all its positive cells in the translated block,

```math
 Z(G_j)\le D+1+2sN,\qquad
 H(K\mid j)\le\log_2(D+1)+h_2(2s)+2s\log_2\max(1,N)                 \qquad (14)
```

for $`s\le1/4`$, with $`h_2`$ the binary entropy. For $Z$ sum the separate maxima and for entropy reveal whether one of the labels of $U$ was drawn. The bounds are uniform over all conditional laws. At fixed dimension, take $t$ arbitrarily large, so both excesses vanish. This proves sharpness as an infimum, without assuming attainment at finite scale. This estimate does not extend to counting all rare labels in $U$ equally.


### Unconditional laws on all translations at once

Let $p$ be any joint law on positive cells, chosen even after the list. Set $`h_e=A_e/(T_t)_e`$, $`\theta=\mathbb E_p h_e`$, $`m=\max_k\Pr_p(K=k)`$. For each cell the conditional probability of a mark differs from $`h_e`$ by at most $`s(1-h_e)`$. Summing the masses of the $D$ marks gives

```math
 (1+s)\theta\le Dm+s,\qquad
 (1-s)\mathbb E_p\left[(1-h_e)[J=j]\right]\le m
 \quad\text{for each translation }j.                              \qquad (15)
```

The second inequality reads the single translation indicator in (13), with $J$ denoting the sampled translation index. In particular, to force $`m\le1/(c_0D^{3/2})`$ for an absolute $`c_0\gt0`$ on all lists, some law on this test must have $`\theta\le1/(c_0\sqrt D)+s`$. Even laws concentrating just off the contacts are subject to this estimate. Taking $`s\le1/D`$, almost all the sampling weight must be accounted for by the added slack, spread across at least $`(1-s)(1-\theta)c_0 D^{3/2}`$ translations.

There is a corresponding necessary condition on the **actual negative lists**. Test (13) with any fixed product list for $B$ in place of the translation indicators, using the same label for a product on every repeated word. Write $`L_B`$ for its best reciprocal maximum mass, as in [equation (6)](loads.md). The first inequality in (15) continues to hold. Conditional on drawing the $B$ list, the original law is reweighted by $`1-h_e`$. Hence

```math
 (1-s)(1-\theta)\le L_B m,\qquad
 \frac1m\le D+\frac{1+s}{1-s} L_B .                                 \qquad (16)
```

The first inequality is automatic if the conditioning event is null. For the second, write $`1+s=(1+s)\theta+(1+s)(1-\theta)`$ and use both bounds. To include the negative block with common matrix labels take $A=P=0$ on it and repeat $B$ there. For separate physical lists test the negative block on a separate copy of its list. This replaces $`L_B`$ on the right of (16) by at most $`2L_B`$ since the mass in each copy is bounded separately. In particular a universal common-list cubic lower bound by this law would **already require** $`L_B\ge c_0D^{3/2}-D`$ on every negative list of each such fan, by letting $s$ decrease to zero. Nothing here rules out that possibility. The necessity follows for the same $Q$ and its arbitrary negative lists, with no assumption that either physical size is small.

## Stress tests and scope

The specified padding still has this obstruction. At the vertex indexed by $j$ of the fan let $`p(y_j)`$ be the simultaneous vertex of $C$ given by fan refinement. Under padding of the dilation, the new negative vertex is $`2tq_j+p(y_j)`$, and its slack $`B'_{w,xj}=2tB_{w,xj}+A_{w,y_j j}`$ vanishes exactly at the old contacts. Indeed, at every normal maximizing at $`q_j`$, $`p(y_j)`$ maximizes as well. These are all new vertices because the normal fan stays the same. We have $`|P-A|\le (c/(2t))B'`$, and thus (13)–(16) apply with $`tB`$ replaced by $`B'`$ and $`s=c/(2t)`$. This tests the prescribed comparison of cost at most $`a+2b`$. It does not assert the particular adverse list has that length.

The lower guarantees hold under every replacement. The adverse laws refute steps quantified over **all** lists. They leave open a step exploiting the number of labels in (13), compatibility with both physical budgets, or the structure of the negative part itself. At no point is an inequality count inferred from the ordinary rank of a single translated profile. Unlike the [earlier high-rank example](../../../../../recovering-unique-disjointness/runs/udisj-dec31/reports/2026-12-31-003313-triples.md), the argument allows the complete facet set and every translation. No upper bound on the decision quantity follows from these tests.

## Verification and provenance

[ContactLaw.lean](ContactLaw.lean) checks the crossed product, per-label diagonal sum, isolation identity on an incident row, residual interval under mixtures and the averaging inequality of (15). Lean 4.19.0 with trust zero and warnings fatal reports only `propext`, `Classical.choice` and `Quot.sound` for each. The flag, fan geometry, information comparisons, limiting quantifiers and padding argument are hand proofs. The extension over extra prices uses the [facet expansion](../sf-matrix/proof.md) at `2e0e3bb79a2d9d2a30f2587aa1bfab475074c40a`. The novelty question is open. The CERT argument isolates a random subset of rows to test a single functional. Here the coloring isolates **all** the contacts in one list and constrains the distributions even at other cells. The published geometry fact concerns normal fans alone.

```sh
d=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-entropy
(cd lean &&
 export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j1 --trust=0 -DwarningAsError=true "../$d/ContactLaw.lean")
node graph/github_math.cjs "$d/contact-law.md"
```
