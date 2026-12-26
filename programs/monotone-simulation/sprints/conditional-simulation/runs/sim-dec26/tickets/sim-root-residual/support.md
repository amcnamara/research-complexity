# The residual tests on the two probability supports

The usual packings count completions **anywhere** in the two actual classes. At a more limited price parameter one can force genuine probability statements for the same two laws. The key restriction here is a polynomial bound on the total number of distinct **low projections** in use, taken over the low support. The [usual raw capacity](balanced.md#a-problem-on-the-seed-alone) counts offers on one high input. The two restrictions are different. We may impose both, and in particular use both for the final K3 application.

Use the [same K3 hypotheses](merge.md#counting-after-the-two-numerical-tests) and an arbitrary pair of laws $`\mu,\nu`$ on one actual terminal comparison. Use the usual constants and let $`K=\lceil n^{J_0}\rceil`$, $`e=\lfloor DL\rfloor`$ and $`d=\lfloor\alpha L/\lambda\rfloor`$. The conclusions apply on the sets of [balanced (1)](balanced.md#a-problem-on-the-seed-alone) as well. Only positive bits of the terminal are data. Choices of finite tables in the proof may depend on the laws.

## One rectangle of the supports

Take any subsets $X,Y$ of the respective supports. Use **original**, unnormalized masses on them. Fix a polynomial menu of physical bags, including the empty one. List each realized low value on a single bag, and each realized pair of values jointly projected from one low onto two bags. Call these entries. Specify their indices and the exact bits on the union of their blocks. Write $N$ for the total number of entries. Assume the number of bags plus $N$ is polynomial. For zero low support the rectangle can be ignored. An entry $z$ on $U$ is offered by a high word when $`z\subseteq y|_U`$. The lists and positions will be hardwired. They require no tests for membership in $X,Y$.

Start with the set $E$ of all entries. The following definitions also apply after deleting entries.

* Keep a low word in $`X(E)`$ if **all** of its entries remain.
* For a high word $y$, start with every remaining singleton entry offered there, where singleton means one bag. Repeatedly discard a value lacking a partner on any other bag via a remaining pair entry. A partner must itself still be present. At stability keep the surviving values and all remaining pair entries between them. Denote this family by $`R_E(y)`$. If some bag is empty, take the family empty. Keep $y$ in $`Y(E)`$ if its family is nonempty.
* For an entry $z$ let $`X_z(E)`$ consist of the words of $`X(E)`$ realizing it. Let $`Y_z(E)`$ consist of the words of $`Y(E)`$ with $`z\in R_E(y)`$. In particular a bare offer that is incompatible with the other bags need not count.

All these sets decrease under deletions. Indeed the descending iteration finds the largest compatible family by induction on rounds. On an arbitrary data input $w$, compute $`[z\in R_E(w)]`$ by the same rule with the positive containment tests of present positions. Use the OR of allowed partners in each bag, AND these conditions into each old flag and repeat at most $`N+1`$ times. Require every bag occupied at the end. Write $`C_E(w)`$ for this last condition. Pair flags use both surviving endpoints. On high words these computations are exact. On $`X(E)`$ the true projections witness every requirement, so $`C_E`$ and the corresponding entry flags hold.

## Deleting at small uncovered mass

Fix $`\delta\ge0`$. For each remaining entry $z$ on $U$ consider the residuals on $`\bar U`$ of $`X_z(E),Y_z(E)`$. Delete **one** such entry whenever at least one of these holds.

1. The remaining gap $`g-g_U`$ is at most $d$.
2. At most $K$ balls of radius $e$ on one side cover all but mass **at most** $`\delta`$ of that side's indicated class. Allow arbitrary centres of the corresponding residual weight on that side.

Use the same possible centres throughout. Deletability is preserved by further deletions. Iterate until no deletion applies, at most $N$ deletions. Write $`E_*`$ for the resulting set. It is independent of tie choices, since any subset admitting no internal deletion survives all the steps by induction. Write $`X'=X(E_*), Y'=Y(E_*)`$. For every entry in $`E_*`$ on **both** sides, mass greater than $`\delta`$ lies outside **each** such union of balls. In particular there are more than $K$ separated residuals in the actual probability support on each side. Otherwise a maximal packing covers that class completely. The supporting words themselves satisfy all final requirements.

**Claim.** With exceptional subsets of $X,Y$ of mass at most $`N\delta`$ each, two positive circuits have these implications off the exceptional sets.

| Output | Accepts | Rejects |
|---|---|---|
| First | $`X\setminus X'`$ | $Y$ |
| Second | $X$ | $`Y\setminus Y'`$ |

To prove this, let $`E^-=E\setminus\{z\}`$ be one deletion. On the indicated classes for $z$ use a positive gate $G$ accepting the lows and rejecting the highs except for mass at most $`\delta`$ on either side. Pin $z$, then use the short interval at small gap or the ball guards at the stated centres, as in [the pinned comparison](merge.md#exact-tests-on-a-projected-word). The high class shrinks to subwords with the pinned bits, preserving falsity. The positive class is unchanged. The uncovered part on the covered side is the only possible error. In particular one can use constant gates for an empty cover when that class has mass at most $`\delta`$.

At this step pass the following answer to its predecessor, with $F$ the later answer.

```math
 \big([z\in R_E(w)]\land G(w)\big)\lor\big(C_{E^-}(w)\land F(w)\big).
 \qquad (1)
```

On a current low word that is about to leave, $z$ must be one of its projections and the first term accepts off the error set. A remaining low passes $`C_{E^-}`$. On a current high the first term always fails off the error set, since its flag can be true only in $`Y_z(E)`$. A high about to leave fails $`C_{E^-}`$ too. Start the backward recursion with zero or one to get the two outputs. At the front AND with $`C_E`$ for the initial full list. This handles highs without an initial compatible family. The claim follows by taking the union of the exceptional sets over deletions. It does not require reading the current classes on arbitrary inputs.

This is a size argument. Choosing the entries and centres can involve the whole pair of laws, without any gate accessing the law at evaluation. With $B$ bags a loose price for the rectangle is

```math
 O\left((N+B+1)^5(m+1)^2+(N+1)T\right),\quad\space
 T=n^{A+5\alpha/2+o(1)}+K2^{O(e+r+1)}(m+1)^{O(1)}(n^A+1).
 \qquad (2)
```

The polynomial term includes containment and a fresh descending comparison after each deletion with at most a quadratic number of ordered endpoint pairs per round. Each deletion uses one fixed local guard of price at most $T$ up to constants. There are no prefix selectors here because the selected values themselves are listed. For larger ranges the [ordinary tests on classes](volume.md#two-time-scales-at-one-fixed-degree) still apply with their different guarantee.

## A transport bound on actual words

Partition the low support into polynomially many parts $`X_i`$. For each $i$ partition the high support into polynomially many parts $`Y_{ij}`$. These can be **arbitrary** sets. They are used to specify the construction and need no recognition on the input. Use the test above for each rectangle $`X_i\times Y_{ij}`$, allowing different menus, with total bags and entries polynomial. Write $`N_{\rm all}`$ for the sum of entry counts and let

```math
 \mathcal R=\bigcup_{i,j} X'_{ij}\times Y'_{ij}
 \qquad (3)
```

use the remaining classes in each rectangle. For these fixed choices the maximum directed advantage among tests at the sum of the prices (2) plus the wiring for AND and OR is at least

```math
 \min_{\pi}\pi(\mathcal R^{\mathrm c})-2N_{\rm all}\delta,
 \qquad (4)
```

where $`\pi`$ ranges over **couplings of the original laws**. In particular, price the test first and assume no directed advantage of $`n^{-J}`$. Take $`\delta=n^{-J}/(4(N_{\rm all}+1))`$. There must then be a coupling carrying all but $`2n^{-J}`$ mass on (3), with the uncovered mass conclusion of each rectangle at that same tolerance. Both the relation and its coupling may change with the choices. The laws do not.

Indeed fix any subset $A$ of the low support, possibly of arbitrarily high description cost. For each $i,j$ choose the first output if $`A\cap X'_{ij}=\varnothing`$, the second otherwise. Take AND over $j$, OR over $i$. Every member of $A$ outside the exceptional sets passes through its own part. If $y$ is outside the neighborhood $`\mathcal R(A)`$, then for **each** $i$ consider the $j$ with $`y\in Y_{ij}`$. Either the first output was chosen or $`y\notin Y'_{ij}`$. In both cases it rejects off the error sets. This gives at least

```math
 \mu(A)-\nu(\mathcal R(A))-2N_{\rm all}\delta .
```

Only one choice bit per rectangle depends on $A$. Maximizing the first two terms gives the minimum in (4) by [Koperberg v1, Proposition 6, p. 8](https://arxiv.org/pdf/2202.02092v1#page=8). Equivalently put the given masses on the outer edges of a bipartite flow network and capacity two on each pair of the relation. A minimum cut loses exactly the largest deficiency. A flow extends to a coupling by pairing leftover masses. This step is shared with [GLOBAL's orbit comparison](https://github.com/amcnamara/research-complexity/blob/038ca8bd99a02aeace2cfa2a1eee0880dc72d097/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-single/support.md#a-middle-orbit-serves-both-links). Here the vertices are the individual terminal words, possibly superpolynomially many. The rectangular form and the two outputs supply a polynomial cut test for every subset of those vertices.


## Consequences at a fixed price

1. Use all bags $S$ with $`\sum_{j\in S}a_j\le cL/\ell`$ for a fixed $`c\gt0`$, where $`a_j`$ are the low block counts. There are $`2^{O(L)}`$ bags and each lists at most $`m^{cL/\ell}=2^{O(L)}`$ low projections even before restriction, since $`\log_2 m=O(\ell)`$. The raw number of offers on a high word is bounded by this number too. Pair lists are polynomial by multiplication. On balanced blocks this includes every set of at most a sufficiently small constant times $`L/\ell^{5/2}`$ blocks. Apply the same result to any larger bags whose supported ranges and required capacities still fit the price.

2. On **each low row** choose any one of these bags and partition by its index and the exact projection. For each such part, on **each high row** one may likewise choose any bag with $`\sum_{j\in S}b_j\le cL/\ell`$, and partition by its index and high projection. All these choices can be made after the laws are given, with no gate for the choices. Use the full menu of item 1 in each rectangle. Every pair in (3) satisfies
   $`x|_S\subseteq y|_S`$ on the union $S$ of the two chosen bags. Indeed the low value in its chosen bag is constant in the rectangle, so the high word must offer it. In the other bag the low word's own value remains, hence some high word of the rectangle still offers it by the mass condition. All high words of the rectangle have the same projection there. For every further entry the uncovered mass conclusions hold inside these selected parts. This coupling assertion allows each endpoint its own choice of a physical bag. It does not give one coupling that works for all such choice functions simultaneously.

3. At a nonempty stable family choose for each remaining entry $`K+1`$ supporting words of each type with residual distances above $e$. Choose from $`X_z(E_*),Y_z(E_*)`$. In the two resulting lists of at most $`N(K+1)`$ words each, **every** low word still has its true entries in the family, every high word still has a whole compatible family, and every entry still has both of its packings on these lists. Lists can be taken from one actual rectangle of positive coupled mass under failure at the above price. No assertion is made that replacing the original laws by these small lists preserves hardness.

   When extracting such lists in the [seed comparison](balanced.md#a-problem-on-the-seed-alone), the previous-weight test for replay is automatic for the selected highs $y$ by
   $`D(x)=\bigwedge_y\bigvee_{j\notin y}x_j`$.
   Every true word passes and each listed false word fails. The stock is inherited. Thus this finite simultaneous extension problem has no remaining separator hypothesis besides the original two circuit premises for lifting to executions. Conversely a list with only polynomially many high words is easy for just this reason.

4. A simple stronger quantitative requirement follows on taking just one rectangle. If the directed advantage is small and $`N\delta`$ is small then both surviving sets have mass near one by the two outputs. Inside them each remaining entry has **more** than $`\delta`$ mass outside any $K$ balls as specified above, and all of its high witnesses use the entry in their surviving families. Large unweighted packings outside the support, or on an arbitrarily small outlying part of the law, are insufficient here. One cannot directly substitute the global range $`m^{\sum a_j}`$ in (2) for all bags with polynomial raw count. For example, the latter can observe order $`L/\log_2\ell`$ balanced blocks with increments one, far more than the bound in item 1.


## Checks

[Support.lean](Support.lean) checks both cut implications, the two polarities of the deletion gate and preservation of any internally stable subfamily under the stated step condition. [support.py](support.py) uses two biased parity distributions with one rare extra word each, 32,769 units of mass per side and tolerance one unit. It compares opposite deletion orders in four rectangles with 216 initial entries in total. It verifies every one of 131,072 cuts, with largest deficiency 16,385 units. These are direct finite checks of the actual positive cut constructions. The flow identity, the general fixed point and the prices are hand arguments. The local academic index identified the [Koperberg preprint](https://arxiv.org/abs/2202.02092) but had no resolved CS citation record for it. The finite deficiency statement was checked against the text. No priority claim is made.
