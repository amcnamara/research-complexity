# Paying for the mask choice

**MOMENT · [slack](../../../../../../OBLIGATIONS.md) · candidate restricted construction.** The [earlier genuine example](../cc-moment/stability.md) at `cf4a3655a3227a1c79067dd0273096eb80b8b154` does admit a short selective proof. A bit of each decoded row and an ordering by incident weight suffice, even with arbitrary relabeling. The same lift takes the ties and both genuine neighbors below, preserves each offending word, and handles a class of mixtures specified by its columns. Completeness for arbitrary genuine inputs is the issue.

## From a known direction to a tight test

Use the [registered grid](../../../../MODEL.md#the-registered-test) with $`w=dJ`$ bits per unsigned field. Decode exactly. Require nonnegative entries. Write $x$ for the Boolean word, $A$ for any $r$-set, $`J_A=\sum_{i\in A}x_i`$ and $`g(j)=(j-1)(j-2)/2`$. Once $A$ is available one can use $`g(J_A)\ge0`$ directly on actual words, since $`J_A`$ is integral. This holds independently of the input. There is also a way to obtain almost this much by **long chains of exact expectation bounds alone**.

In a normalized Boolean word functional $P$ positive on squares through base degree three, start at $`P(g)\ge-c_0`$ with $`c_0=1/8`$ by completing a square, abbreviating $`g=g(J_A)`$. Given the valid lower bound $`-c_a`$ on the current slice, require $`P((1-x_i)(g+c_a))\ge0`$ for $`i\in A`$. These are legitimate square localizations since each literal is idempotent. They keep every actual word. Now

```math
 rP(g)\ \ge\ P(J_A g)-c_a(r-P(J_A)),\qquad
 J_Ag=3\binom{J_A}{3}.
```

Triples are indicator squares. If $`P(g)\lt0`$ then $`P(J_A)\gt1`$ since pair indicators are also squares. Thus $`c_{a+1}=(1-1/r)c_a`$ is valid. The same direction can be reused without a uniform relative reserve. On the [original negative slice](../cc-moment/stability.md#the-rule-and-its-scope) with $`\delta=1/(4r(r-1)d\,2^w)`$, $`r\lceil\log_2(2/\delta)\rceil`$ rounds give $`c_a\lt\delta/2`$, since $`(1-1/r)^r\le1/2`$. Use the same rounds on each selected mask. When their nonnegative mixture is the input, the negative slice is empty. On any other input all actual violations still pass. No near-minimizer selection is required.

For $M$ explicitly selected masks these updates take $`O(Mr^2(w+\log k))`$ scalar inequalities beyond the initial moment conditions, with coefficients of $`O(r(w+\log k)\log k)`$ bits, by the geometric formula. They can be listed with polynomial bit work per term. This is a proof about moment inequalities. I do not treat testing a semidefinite slice as a unit gate. The following direct linear construction supplies the separate size bound.

## A linear lift with observable choices

Let $`D_i=\sum_{j\ne i}Y_{ij}`$. Use all ordered lists of at most $b$ predicates on a label $v$. The menu consists of

* $`v=i`$ for any named label,
* $`D_v\ge D_i`$ or $`D_v\le D_i`$,
* a specified bit of $`Y_{iv}`$, taking $`Y_{ii}=0`$.

Use the first true predicate, or one final default, to partition the labels into at most $`b+1`$ cells. Include the empty list. There is no tie breaking by an unannounced label order. A column chooses an integral count between zero and $r$ in each cell, totaling $r$. It is the sum of the pair arrays of **all** masks with those counts. Empty classes of masks supply zero. For cells $`C_j`$, counts $`u_j`$, and $`a_j=|C_j\cap\{i,l\}|`$, the edge entry is

```math
             V_{il}=\prod_j\binom{|C_j|-a_j}{u_j-a_j},
```

using zero for impossible choices. Every column has a word inequality. Its unnormalized loss is the sum of $`g(J_A)`$ over the masks defining the column, nonnegative on **every** word. One need not enumerate this sum to generate the column.

Require the decoded array to satisfy $`Y=\sum_V \lambda_V V`$ with $`0\le\lambda_V\le d\,2^w`$. The cap suffices because a nonzero column has a positive integer entry. No mass is lost by setting the weights of zero columns to zero. Thus the branch accepts precisely the nonnegative span of its proposed columns at each corner. It includes every encoding of zero. A strictly negative entry is impossible. For a nonzero nonnegative input let $`m_Y=\sum_{i\lt j}Y_{ij}/\binom r2`$. Its unnormalized loss at each word is

```math
      m_Y F_Y(x) = m_Y-\sum_i\frac{D_i}{r-1}x_i+
                             \sum_{i\lt j}Y_{ij}x_ix_j .
```

This is linear in the array. Thus a putative representation would make every violating sign impossible at **that same word**, with no summation over incompatible witnesses. In the original mixture table the common winner, all ties and strict losses remain unchanged. The construction makes no use of the free region between the promises. Every test on the decoded entries is invariant under cancellations.

**Cost.** The number of columns is at most $`(b+1)(3k+kw)^b(r+1)^{b+1}`$. All decoding, comparisons, cell counting and integer products use Boolean gates. For example tabulate binomial coefficients by Pascal addition through $k$ and select entries with equality tests. Nonzero partial products have at most $`k+1`$ bits. For each output bit $z$ of a column entry use a variable $u$ with $`0\le u\le\lambda_V`$, $`u\le d\,2^w z`$ and $`u\ge\lambda_V-d\,2^w(1-z)`$. At every Boolean input these inequalities force $`u=\lambda_V z`$ even for fractional weights. Sum with the bit place values. AND gates take three inequalities, complements use equations, and the cube takes $`2N`$ inequalities. Per column a generous bound including circuit generation, all scalar constraints and all coefficient bits is $`(b+k+w)^{12}`$ up to a constant, using schoolbook arithmetic and sparse rows. To see this, scan $`O(k^2)`$ edges and $`O(b+1)`$ cells per edge, using at most $`O(k^2)`$ table entries and $`O((b+k+w)^2)`$ bit operations per entry or product, with wire indices and coefficients of $`O((b+k+w)^2)`$ bits. Dense output would still be polynomial in the displayed total. Constant $b$ costs polynomial size, polylogarithmic $b$ costs quasipolynomial size. We need only a constant on the examples below.

## First adverse cases

Take $`b=6`$.

* **The signed reading on a genuine input.** Use exactly [the main masks, copies and auxiliaries](../cc-moment/stability.md#a-genuine-array-with-every-local-change-checked). The auxiliary weight $W$ is even. On any first direct copy, the low bit of each incident edge therefore detects exactly its one main mask, except for that copy itself. Name the copy and take it together with the odd cell. This gives each main mask as a single column, destroying the earlier negative reading. In fact the full array is accepted. Write $`q=N_b m`$ for the number of underlying bits there. Each of the $`r-2`$ common padding labels occurs in at least $`(R+1)qR^2`$ auxiliary masks counting repetitions. Every other label occurs in at most $`\max(2qR^2+R,R(1+2R))`$, and in at most one main mask. This gives a strict threshold on incident weight for the parameters there. Each auxiliary mask differs from that padding set on at most four labels. Name those labels first, then use the threshold and specify full or empty cells for the rest. All original weights are permitted. The test works without being told the grouping.
* **Marked layer.** For the [layer arrays](../cc-moment/layer.md#a-perturbation-retaining-covariance-and-local-minimality) at `0699625cb955a7fa55f1f9856599dc6629bf23a3`, name the anchor and use the bottom $r$ singleton frequencies, exactly the data labels for large parameters. At perturbation zero the two conditional laws are fixed-count orbits on this partition. For positive perturbation each offending word still reads $`-e/H`$ after normalization by the earlier equation (2). None is excluded from the word tests. Each separately excludes the proposed representation.
* **A unit step across the boundary.** At the [four-edge repair](../cc-adversary/repairs.md#three-neighboring-arrays) at `e2fb753a16d674711b5401492d15a6cb9fa3ff22` the degree order identifies $S$ for $`r\ge7`$. Inside, each frequency is at most $`2/r`$, outside it is at least $`(r-2)/(2r)`$, and the swap changes neither. Name the four changed endpoints and use that threshold. The tie $`KV`$ and the genuine neighbor $`KV+\Delta`$ are invariant under permutations of the remaining labels inside each cell. Average a genuine law over these permutations. It preserves the pairs and gives a mixture of the selected count columns after scaling. For the minus input the exact unnormalized loss on $S$ is $`-1`$, excluding it even at the smallest stated normalized step. The same evaluation passes every chosen word inequality. The construction never compares a rounded loss to zero.

An extra uniform component is easy when the distinguishing predicates remain available. For example, add the sum of every mask with a common nonnegative integer coefficient to the first example. Every edge gets the same offset, preserving the order. The parity predicate can be complemented by choosing the other cell after naming the direct copy. The whole-set column pays for the extra component.

## Comparison and replay

The [earlier miss estimate](../cc-moment/conditioning.md#a-common-test-for-a-proposed-reset) at `8583a812ad3bfce43489aa6e6434b71a9de77b76` uses the same hit identity. Here it suffices to propagate one scalar bound per selected mask. Compare the [RATIONAL support lift](../cc-rational/support.md) at `fad60265b5a497a5d36efbf3e7bdbb9b8c4219bd` and [count method](../cc-rational/counts.md) at `aabdb159be0572738c121f945943f4ce277dc39d`. They already allow observable supports and grouping by counts respectively. Here many overlapping, input-dependent partitions may contribute to a **single** conic representation. The formula for an orbit sum is elementary. No novelty is claimed for counting or for the binary gate construction.

Run `python3 -B selection.py` here. The [finite check](selection.py) compares 15 columns with full enumeration, recovers 515 masks on a small copy example, averages the unit perturbation laws at $`r=5`$ and checks 1,890 integer identities. It tests examples and arithmetic only. A general equality of the proposed cone with all genuine inputs would require a further argument.
