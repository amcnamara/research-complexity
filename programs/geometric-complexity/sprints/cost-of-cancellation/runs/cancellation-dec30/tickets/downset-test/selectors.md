# Recovering the comparison bound through a projected family

**Claim.** Let $W$ be the winners at one real price for the support of the correlation hull of any nonempty Boolean family, with all singles and pair products available. Suppose some projection **of the entire winning family** has $M$ distinct words and exactly $M$ shattered sets. Such a family is called ample or shattering-extremal. In every exact signed affine and binary maximum DAG on all real prices, the number $k$ of physical maxima tied at that price satisfies, for $`h=\log_2 M\to\infty`$,

```math
k=\Omega(h^2\log h).
```

In particular one gets the target for $`M\ge |W|^c`$ with any fixed $`c\gt0`$, including every majority-closed $W$ and all families of order ideals. This uses different selector patterns from the one-hot patterns that fail for [products of chains](chains.md). Existence of a large ample projection in general is a separate question.

Pass once to the directional derivative circuit at that price. It computes the support on $W$ with at most $k$ physical maxima, preserving arbitrary sharing. Ignoring discarded labels implements every quadratic score on the projected words up to a common additive constant. The [segment argument](chains.md#an-alternative-count-on-these-very-faces) bounds the number of distinct exposed winner sets by $`3^k`$. Distinct projected winner sets give distinct full winner sets. No later test will require a new charge for a shared gate.

## A sufficient condition on the selector patterns

Let $S$ be $i$ payload coordinates in a Boolean family, and $B$ a disjoint set of $b$ selector coordinates. Call a selector pattern complete if it occurs jointly with every assignment on $S$, allowing the other coordinates to depend on the assignment. Suppose the complete patterns contain a unimodular simplex $`y^0,\ldots,y^b`$, meaning the matrix of differences from $`y^0`$ has determinant of absolute value one. A single pattern suffices for $b=0$.

Let $`\lambda_j(y)`$ be its affine barycentric coordinates. They sum to one, recover $y$ by interpolation, and are integral on every Boolean input by the determinant condition. The quadratic

```math
D(y)=\sum_{j=0}^b\lambda_j(y)(\lambda_j(y)-1)
```

is nonnegative there. Its zeros are exactly the chosen patterns, since each integer term is nonnegative and vanishes only at zero or one. This is the step permitting other selector patterns, including incomplete ones, anywhere in the projection.

Independently assign an order of $S$ to each chosen pattern. For a payload word $x$ and positions $`p_j(l)`$ numbered from one, use

```math
\left(\sum_{l\in S}x_l\right)^2-\sum_{j=0}^b\sum_{l\in S}(2p_j(l)-1)\lambda_j(y)x_l-A D(y).
```

Choose $A$ larger than the maximum absolute value of the first two terms combined over all Boolean inputs and orders. Off the simplex vertices this makes the score strictly negative. At vertex $j$, the least sum of $v$ distinct positive odd costs is $`v^2`$, with equality precisely for the prefix of length $v$. Every such prefix occurs. Hence the projected winners determine each order, giving $`(i!)^{b+1}\le 3^k`$ in a single test. The affine selector functions are used in specifying a price, with no assumption on internal circuit representations.

## Why ample projections supply the simplex

Write $F$ for the projected family and $`\mathcal S(F)`$ for its shattered sets. A set is shattered if all assignments occur and strongly shattered if this holds at a common fixing of the other coordinates. For a set $S$ let $`R_S(F)`$ consist of those common fixings. This is the reduction along $S$. The connectedness used here is classical, from [Bandelt, Chepoi, Dress and Koolen, Theorem 3](https://doi.org/10.1016/j.ejc.2005.03.001) as restated in [Chalopin et al., Theorems 3.1 and 3.2](https://arxiv.org/pdf/1812.02099v2#page=5). Here is a direct proof of what we use.

Split at one bit into slices $U,V$ on the remaining coordinates. Put $`P=U\cup V`$ and $`R=U\cap V`$. Without the bit one has exactly $`\mathcal S(P)`$. With the bit one has at least all extensions of $`\mathcal S(R)`$. The inequality $`|\mathcal S(F)|\ge |F|`$ follows by induction using $`|P|+|R|=|F|`$, with zero labels immediate. For ample $F$ equality forces $P,R$ ample and the extensions to be exactly as listed. Also $U,V$ are ample, since without the bit one has at least the union of their shattered collections, and with it all extensions of the intersection.

Consequently $`R_S(F)`$ is ample by successive intersections, and its shattered sets are precisely those disjoint $T$ with $`S\cup T\in\mathcal S(F)`$. In particular every shattered set is strongly shattered. Every nonempty ample family is connected by one-bit steps. If a bit varies, each slice is connected by induction and they overlap after deleting that bit since its singleton is strongly shattered. Otherwise the family is a singleton.

Now fix a shattered $S$ and take **all** its extension labels

```math
B=\{j\notin S:S\cup\{j\}\in\mathcal S(F)\}.
```

Exactly the labels in $B$ vary on $`R_S(F)`$. Walk in this connected family starting at any fixing, visiting enough vertices to change every varying coordinate. Project the walk onto $B$. Take the start and the vertex just after the **first** change of each new coordinate. In order of first change the difference rows have diagonal entries $`\pm1`$ and zeros in all later columns. They give the required unimodular simplex of complete selector patterns. Repeated changes along the walk are harmless.

## Counting extensions

Apply the [incidence argument](../identified-inputs/ties.md#a-sharper-bound-when-the-winners-contain-a-downset) at `fe781bf8ad72686a1bca5cf448b479f877d7cfb8` to the **abstract** downset $`\mathcal S(F)`$. Its size is $M$. The number of active labels is at most $k$. Indeed the walk for empty $S$ witnesses full affine dimension on the active labels. For the circuit bound write each maximum as one slot plus the positive part of the slot difference. Eliminating affine wires leaves one direct linear input row per positive part plus the output row. Every gradient on an open branch belongs to the output row plus the span of those at most $k$ rows. Each distinct vertex wins on an open branch, so the affine dimension is at most $k$.

Let $`N_i`$ count shattered sets of size $i$ and $`b_i`$ be the largest number of extension labels at that level. For every populated level,

```math
(i!)^{b_i+1}\le3^k,\qquad (i+1)N_{i+1}\le b_i N_i.
```

The second inequality counts incidences. For $`i\ge I=\lceil k^{1/4}\rceil`$ and large $k$, the last half of $`i!`$ gives $`\log(i!)\ge c_0 i\log k`$ for an absolute $`c_0\gt0`$. Thus $`N_{i+1}\le (R/i)^2 N_i`$ for $`R=C\sqrt{k/\log k}`$ and large enough absolute $C$. Earlier levels have at most $`k^I`$ members each. Multiplying just the growth factors exceeding one costs at most $`(R^{\lfloor R\rfloor}/\lfloor R\rfloor!)^2\le\exp(2R)`$. Hence $`M\le(k+1)k^I\exp(2R)`$, proving $`h=O(\sqrt{k/\log k})`$ and the claim. This multiplies cardinality estimates. The budget $k$ is the same across all levels.

## Which actual faces are ample?

Suppose $W$ is closed under the coordinatewise majority of any three members. Delete constants, retaining one representative from each class of identical or complementary columns. This projection preserves cardinality. Flip at one word to include zero. These operations preserve majority and flips preserve shattered sets. On this reduced family, write $`i\preceq j`$ if bit $j$ forces bit $i$ to be one. This is a partial order since identical columns were merged. Supports are ideals. The principal ideal of each label occurs as a word, since one may intersect all supports containing it by taking majority with zero. Unions of supports lying inside a common word also occur, by taking majority with that word.

A shattered set $S$ must be an antichain contained in some word. Conversely such a set is shattered by unions of its principal ideals inside that word, selecting exactly any desired subset of $S$. The map taking a support to its maximal elements is thus a bijection onto the shattered sets, with inverse taking the generated ideal. The reduced projection is ample and $`M=|W|`$.

There is a converse for the **whole exposed family of the full correlation hull** after this reduction. Substituting constants, repeated bits and complements into the original exposing score leaves a quadratic exposing exactly the reduced words on their entire cube. If the reduced family is ample, that score has no pair coefficient on a shattered pair, by taking the mixed difference on a common fixing realizing its square. For each remaining pair choose an absent pattern. Its indicator is a quadratic with pair coefficient $`\pm1`$ vanishing on all words of the family. Subtract suitable multiples of these indicators to eliminate every pair term. The affine remainder is constant on the family, hence constant everywhere by the walk at empty $S$. Thus every word avoiding the forbidden patterns is a winner. Such a family is majority-closed, since a forbidden pair in a majority would occur in at least one of the three inputs. Reinstating constants, copies and complements preserves closure.

For context, [Jeavons, Cohen and Gyssens, Proposition 5.4 and Example 5.8](https://www.lix.polytechnique.fr/~richoux/teaching/Jeavons-Cohen-Gyssens-97%20-%20Closure%20Properties%20of%20Contraints.pdf) give the classical characterization by unary and binary constraints. Every nonempty family so defined occurs as a full winning family by penalizing each forbidden pattern. The extra exposure hypothesis matters for the converse above. The cube on three bits minus $111$ is ample and fails majority on its three doubletons. It cannot itself be the whole exposed family on just those labels.

## Failure of arbitrary affine interpolation

Use three selectors $y$, $`d\ge1`$ payload bits $x$, and two additional bits $h,a$. Maximize

```math
-\left(\sum y_j-2h-a\right)^2-a\sum x_l .
```

All eight selector patterns occur, each with unique auxiliary settings. Even patterns allow every payload and odd ones require the empty payload. Thus $`L=4\cdot 2^d+4`$. The four complete patterns are affinely independent, with absolute determinant **two**. They cannot be isolated by a quadratic selector score, since the even and odd averages agree. Even a joint quadratic on the indicated selector and payload bits trying to keep every even row's empty prefix must keep every odd empty prefix if all scores are bounded above by that tie value. This test fixes the split and discards the two auxiliary labels. They remain legitimate in the original problem, and retaining just the payload already gives a large cube. This is an obstruction to that isolation step alone.

## Checks

[Selectors.lean](Selectors.lean) checks nonnegativity and the exact zero set for arbitrary integer coordinates summing to one. Both statements use `propext`, `Classical.choice` and `Quot.sound`. Deriving the integral coordinates, realizing the scores, counting, the family characterizations and the circuit reduction are hand proofs.

[selectors.py](selectors.py) checks all 65,535 nonempty four-bit families. The 4,169 majority-closed families become ample after deleting constants and aliases. The 5,529 ample families give 44,240 payload splits tested for the triangular witnesses, complete fibers and penalty on all selector inputs. In 9,600 splits additional selector patterns occur outside the projected reduction. A separate test realizes 1,296 different faces on three payload bits with competing selector patterns. The last test enumerates the parity obstruction on one through four payload bits.
