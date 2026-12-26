# A literal projection through all the row gates

[Surplus obligation](../../../../../../OBLIGATIONS.md) · [Finite tests](projection.py) · [Lean checks](Projection.lean)

**Claim.** The four CNFs below have minimum real support and minimum integer mass at least $`2^{\Omega(n)}`$ with unrestricted degree. The support bound works over every field. In the sparse cases this is exponential in the actual number of inputs. The dense row encoding has a direct projection onto the sparse three-neighbor board. The two encodings that also record hole occupancy require a second, degree-only step.

## What the list has to do

There are $`m=2n`$ rows and $n$ holes. There is one Boolean mark per edge, on the complete board or the graph constructed below. Forbid any pair of marks meeting at either end by a binary clause. Each row must have a mark. Empty holes are allowed.

A binary OR tree uses its incident marks directly as leaves. Every internal vertex contributes **one independently settable input bit** $z$ and three clauses for its children $`a,b`$,

```math
(z\lor\neg a),\qquad (z\lor\neg b),\qquad
(\neg z\lor a\lor b). \qquad (1)
```

In the dense formula $D$, give each row such a tree with a positive root unit. In the sparse formula $S$, each row uses its three-leaf clause directly. To obtain $`D^+`$ and $`S^+`$, add a tree on each hole **without** a root unit. All internal bits are distinct. Tree shapes are arbitrary for the support bound. Every formula is unsatisfiable by counting nonempty rows against hole capacity.

| Formula | Inputs $N$ | Clauses | Maximum occurrences of an input |
|---|---:|---:|---:|
| $D$ | $`4n^2-2n`$ | $`3n^3+4n^2-4n`$ | $`3n`$ |
| $`D^+`$ | $`6n^2-3n`$ | $`3n^3+10n^2-7n`$ | $`3n+2`$ |
| $S$ | $`6n`$ | $`23n`$ | $`8`$ |
| $`S^+`$ | $`11n`$ | $`38n`$ | $`10`$ |

These counts apply for sufficiently large $n$. The dense pair count is $`n\binom{2n}{2}+2n\binom n2`$, the sparse one is $`15n+6n`$. A tree with $h$ leaves has $`h-1`$ internal inputs. An internal bit occurs at most five times. A leaf occurs twice per incident tree. In $S$ every input has exactly one positive and seven negative occurrences. Both sparse encodings use the same graph. This does not imply uniform clause size or occurrence count for $`S^+`$.

A mask fixes any subset of the actual inputs to arbitrary bits and must force at least one clause false. We require a single finite list of such indicators with scalar coefficients summing pointwise to one over the **whole** cube. Delete contradictions and repetitions, merge identical masks and discard zeros. Charge support $J$ by distinct remaining masks, degree by maximum number of fixed bits including the source, and real or integer mass by total absolute coefficient. Every nonzero integer costs at least one. There are no proof variables, helper promises, symmetry assumptions, precision limits or approximation errors.

## A simple biregular graph at twice as many rows

Here is the existence argument for $S$. It adapts the [three-permutation boundary calculation](../ge-lift-alphabet/sparse.md) at `b9c28955f0ccf98774c1e5fccd3772daf8434cd0`, which has one surplus row and a deleted hole. Split our rows into two batches of size $n$. From each batch use three independent uniform bijections to **all** holes, independently across batches.

Let $`s=\lfloor 2^{-48}n\rfloor`$ and $`b=\lfloor 7t/4\rfloor`$. The probability that some $t$ rows see at most $b$ neighbors, for $`1\le t\le s`$, is at most

```math
\binom{2n}t\binom nb(b/n)^{3t}
\le \left[16e^3(t/n)^{1/4}\right]^t . \qquad (2)
```

For fixed sets, each permutation samples without replacement on its batch. The total number of samples is $`3t`$. Use $`\binom uv\le(eu/v)^v`$ and $`t\le b\le 7t/4\lt 2t`$. The bound vanishes for each fixed $t$ and is dominated by $`2^{-t}`$, so the sum tends to zero.

There is constant probability of simplicity. Given $`k=1`$ or $`2`$ disjoint bijections in one batch, the next must avoid their $kn$ edges. For each fixed $j$ there are $`(kn)^j/j!+O_j(n^{j-1})`$ ways to pick $j$ of the forbidden edges without a shared endpoint. Indeed each choice forbids only a bounded number of edges for the next pick. The probability of containing a prescribed such set is $`1/(n(n-1)\cdots(n-j+1))`$. The inclusion-exclusion sums of order $j$ therefore tend to $`k^j/j!`$, uniformly in the earlier bijections. Truncating at successive odd and even orders and then sending the orders to infinity gives avoidance probability tending to $`e^{-k}`$. The two batches thus have limiting joint simplicity probability $`e^{-6}`$.

Choose a simple graph passing (2). It has exactly three neighbors per row and six per hole. For any $`t\le s`$ rows with $r$ neighbors and $u$ unique neighbors, $`3t\ge 2r-u`$ and $`r\gt 7t/4`$, hence $`u\gt t/2`$ for $`t\ge1`$. This gives the required boundary expansion for all sufficiently large $n$. This is nonuniform existence. We do not require an efficient algorithm to recognize these graphs.

## Which substitutions cost support

Set all nonedges in the dense input to zero. Within one row the three live leaves have two branching vertices after omitting empty subtrees and contracting unary paths.

* Label each empty subtree zero. At a node with one live child copy its label.
* At the lower fork joining two leaves labeled $`a,b`$, label the output $`\neg c`$ where $c$ is the **other** live leaf.
* At the upper fork use one. This satisfies the root unit.

The upper fork sees complementary children, so every violation there vanishes. At the lower fork the images of the three violation masks in (1) are exactly

```math
ac,\qquad bc,\qquad (1-a)(1-b)(1-c). \qquad (3)
```

These are permitted row pairs and the empty triple of $S$. This is a use of functionality in the projection itself. A board with just $`a,c`$ set in this row would falsify the first gate clause without a collision or an empty row there. Pair sources on excluded edges die and other pairs remain. Every row input, including the internal ones, is now a constant or a literal on three variables.

For $`D^+`$ also prune the hole trees. Again use zero on empty subtrees and copy through unary paths. At a fork with two live children keep a **fresh independent coordinate** of the smaller formula. The bottom-up rule preserves the three clauses of every live fork, and all gate violations elsewhere die. With $k$ live leaves there are $`k-1`$ such forks, by adding the counts in the two children and one for the fork. Here $`k=6`$, leaving exactly five independent gate bits per hole. Thus the image formula is $`S^+`$ on the induced hole shapes. There is no assertion about their values.

Under these substitutions even a mask testing gates jointly across all trees becomes one mask or zero. Multiple occurrences collapse and opposite requirements kill it. By (3) a surviving source certifies a violation. Pulling the entire list back along this map therefore proves one on every smaller input with weakly smaller support, mass and degree. Substituting the Boolean functions of all leaves into the original list could instead require disjunctions in a single mask. The [formal check](Projection.lean) verifies transport through arbitrary literal images and both fork orders.

## Pricing unrestricted support on the small cube

Use [Mikša and Nordström, JACM 71(6), article 37, November 2024, Theorem 5.8](https://jakobnordstrom.se/docs/publications/GeneralizedMethodPCdegree_JACM.pdf#page=38), [preprint Theorem 4.9](https://arxiv.org/pdf/1505.01358v1#page=20). The clauses of $S$ are their graph FPHP (3.7a–c), including functionality and omitting onto. The left degree bound is three, the boundary parameter is $`1/2`$, and the range $s$ is linear. Over any field their PC degree bound is strictly greater than $`s/12`$. We need their graph theorem here. The special complete-board Theorem 5.9 concerns one surplus row.

**Degree of the hole encoding.** In the convention of their (2.2) the variable $`y_e`$ equals one for an absent mark, and its twin represents $`1-y_e`$. For each hole-tree vertex use the product $A$ of the absence variables below it for its absence coordinate, and $`1-A`$ for its twin. Each product has degree at most six. This step acts on a **degree proof** after restricting inputs, with no claim about its size.

For children with absence products $`a,b`$ the images of the three gate violations are

```math
ab(1-a),\qquad ab(1-b),\qquad (1-ab)ab . \qquad (4)
```

These follow from the Boolean axioms in degree at most twelve. The first is $`-b(a^2-a)`$, the second is $`-a(b^2-b)`$, and the third is $`-((ab)^2-ab)`$. Recursively use $`(ab)^2-ab=(a^2-a)b^2+a(b^2-b)`$. The same identities give both Boolean axioms since $`(1-a)^2-(1-a)=a^2-a`$. Complementarity becomes zero and all original clauses have their PC images.

Thus any ordinary PCR refutation of degree $d$ gives a PC refutation of $S$ in degree at most $`\max(12,6d)`$. Addition and scaling commute with substitution, and multiplication by a variable becomes successive multiplications by at most six variables, with subtraction for a complementary product. In the ordinary formal system multiplying a nonzero polynomial by a variable increases degree by one. One can also multilinearize throughout the target computation. This proves a linear degree lower bound for $`S^+`$. For a pointwise list of degree $d$, derive the terms from their sources and sum them directly in **multilinear** calculus. Each added literal costs at most one degree by multiplication or subtraction. Equality follows from the unique multilinear representative on the Boolean cube. The degree transfer above also applies directly to each multiplied source, with at most $`6d+12`$ degree before multilinearization. Thus the minimum mask degree is $`\Omega(n)`$ in all four cases.

**Size in the direction needed.** Use [§2.2 and Theorem 2.3](https://jakobnordstrom.se/docs/publications/GeneralizedMethodPCdegree_JACM.pdf#page=8) on $S$ or $`S^+`$ itself. Ordinary PCR and PC refutation degrees agree for CNFs. With $`v=6n`$ or $`11n`$ Boolean inputs, initial degree three and minimum degree $`\Delta=\Omega(n)`$, every PCR refutation has size

```math
\exp\left(\Omega\left((\Delta-3)^2/v\right)\right)=\exp(\Omega(n)).
\qquad (5)
```

Counting both twins as variables changes the denominator by a constant factor. Using the unreduced dense input count would lose this conclusion. The projection and the polynomial substitution have different jobs.

To apply (5) one still has to convert a pointwise list to formal lines. Use [Braulov, Filmus and Smal, v1, Lemma 3.1(a)](https://arxiv.org/pdf/2612.37676v1#page=10) as in [the previous full-list calculation (4)–(5)](../ge-surplus-unrestricted/direct.md) at `8efb2165427260a5199ea0a8a669903801bc1ce9`. Each mask is a succinct monomial in formal twins divisible by its clause. The sum minus one has sparsity at most $`J+1`$ and vanishes on complementary Boolean inputs. The cited pivot proof expresses it by at most $`(J+1)^2`$ monomial multiples of twin complementarity axioms over the same field. It uses only additions and subtractions. This is the sparse lemma underlying the unweighted Hitting corollary. It needs no bound on real coefficients.

Derive these multiples and the signed clause multiples using variable multiplications and scaling. Sum with the complementarity part subtracted in a balanced tree. Each line in a product costs at most three monomials, each level of summation costs $`O((J+1)^2)`$ occurrences, and there are $`O(v)`$ levels since the reduced list has at most $`3^v`$ masks. The resulting PCR size is $`O((v+1)(J+1)^2)`$. Combining with (5) proves the claimed exponential support on the smaller cube and hence on the original one.

## Controls

* For $n$ divisible by three take disjoint copies of the complete six-row, three-hole graph. It has the very same degrees and formula counts. One component suffices for an integer partition into complete local assignments labeled by a violation. Even with hole trees this takes at most $`2^{33}`$ terms for every $n$. Boundary expansion fails.
* The [previous empty-only result](../ge-surplus-unrestricted/restriction.md) applied even to partial matchings. On partial matchings with truthful row gates, the **first** false row root gives a partition with just $`2n`$ masks, using earlier positive roots. If exactly one row is empty, bare negative roots suffice at degree one. Thus the previous restricted domain cannot certify the present full-list theorem. It remains essential to count real support with all sources available.
* Remove the third clause of (1) at one internal row vertex per dense row. Set all leaves to zero, that vertex and its ancestors to one, and all other gate bits to zero. Every remaining clause holds. No violation identity exists in that case.
