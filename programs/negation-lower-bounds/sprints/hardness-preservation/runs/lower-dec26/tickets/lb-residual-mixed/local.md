# Testing a local way to beat the crossing

Here we give a sufficient condition for a fixed fractional gain and rule out a class of proposed realizations of that condition. In particular the expensive projections from [the signal lower bound](high.md#a-high-projected-leaf-can-require-linear-information) fail the test. All words in this note use the actual K3 seed.

## What a successful local construction would buy

Suppose that at every large length a full K3 subtree with a **fixed** number $`B=2^l`$ of bottoms, on data from one word $x$, computes $`h(x)`$ exactly. Its score is always $d$ on losing inputs. Use projections, or use polynomial positive processing throughout in the circuit version. The tree may be chosen anew for each length. Monotonicity and the true output on winners imply its score is always at least $d$.

Take $`t=\lfloor D/(4B)\rfloor`$ disjoint aligned copies in the first tree. Use $`f=D/2-1`$ raw free bottoms elsewhere, zero other unused bottoms and set all remaining fresh leaves to the identity image. This fits since $`Bt\le D/4`$. The first tree answers the OR on $`f+t`$ different words. On losers it has score between $`td`$ and $`td+f`$. If $`td\lt 2U`$, put $`2U-td`$ spare losing words of score one on unused bottoms, with room eventually. Use the notation $`d_*=\max(td,2U)`$.

Set the second tree to pass with score $`D+2U-d_*`$. This is an integer between one and $D$ for large lengths, since $`d\le B`$. Use identity fresh leaves and exactly that many identity bottoms with zeros elsewhere. The graph takes $g$ further words by [the matching group projection](https://github.com/amcnamara/research-complexity/blob/27a0ed9d174b4f045d634b5c5621c76ae491f3fa/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-threshold/attain.md), with $`gm=(1/4-o(1))Q`$. Thus the actual K3 reply gives the desired OR on

```math
r=f+t+g\ge D+D/(4B)-o(D),\qquad r\le2D . \qquad (15)
```

The weight is always at least $`2P_0=Q(D+2U)`$ and on total rejection at most $`Q(D+2U+f+U)=3P_0-Q`$. The two proposals $`(0,1)`$ therefore work with the same [overflow check](triangle.md#installation-in-one-query) as in the adverse construction. If the subtree score is constant on the **entire** cube they are legal everywhere. Copies cost at most $t$ times the single outside cost, still polynomial in $n$. There is only one physical continuation. This is a conditional test, with no claim that such a subtree exists.

In the positive-circuit version one loses no existence strength here by requesting an everywhere constant score. Replace every leaf with base score zero by the zero word. Leave the high leaves alone. The resulting answer $`h_0`$ is below $h$. If an actual winning proof in the original subtree uses any low leaf, the original score is strictly above its base value. To verify this, follow the proof upwards from that leaf. At a majority with positive sum of base child scores the increment persists. At zero sum a second passing child also has positive increment. Consequently

```math
h(x)=h_0(x)\lor [S_{\rm local}(x)\gt d].
```

The threshold term is cheap and positive by the original unary computation, and is below $h$ by the losing-score premise. Implement that one bit at a new constant-score leaf by taking a maximal losing set of score one and feeding the bit at one missing position, as in [the guard](guard.md#a-false-leaf-of-score-one). Pass it through a constant-height OR subtree with zero siblings. Join the two subtrees with an identity fresh leaf. All leaf scores are now constant. This conversion uses positive gates even if the original data were projections.

## Maximal losers miss many positions

Write $`\mathcal H`$ for the qualifying polynomial images. For every losing word $N$,

```math
|\mathbb F_m\setminus N|\gt \frac{mc}{100k} \qquad (16)
```

eventually. Here is a direct bound, including the size cutoff on the images. Suppose the complement has density $q$ with $`kq\le c/100`$. Use the original random polynomial of degree below $c$ on the $k$ evaluation arguments. The probability of avoiding this complement agrees with $`(1-q)^k`$ up to absolute error at most $`\binom{k}{c-2}q^{c-2}`$, by consecutive Bonferroni bounds through order $`c-2`$. Indeed the intersection probabilities up to this order are independent products. This error is at most $`(\exp(1)kq/(c-2))^{c-2}=o((1-q)^k)`$ by $`(1-q)^k\ge\exp(-2kq)`$ for large lengths.

After fixing the values at two arguments, the same argument for the remaining $`k-2`$ evaluations gives an upper bound $`2(1-q)^{k-2}`$ for avoidance on those arguments. Thus the conditional probability of any specified pair agreeing given full avoidance is $`O(1/m)`$, by summing over common values and using the lower bound just proved. The expected pair collision count under avoidance is $`O(k^2/m)=O(1)`$. With positive conditional probability there are at least $`s=\lceil k/2\rceil`$ distinct values. That gives a qualifying support inside $N$, a contradiction.

Now suppose $N$ is inclusion-maximal losing. A monotone bit $`U(x)\ge h(x)`$ ignoring a set $`D_U`$ of at least $`\alpha k`$ coordinates, for fixed $`\alpha\gt0`$, satisfies $`U(N)=1`$ whenever $`D_U`$ meets the complement. Indeed add one such missing bit. The word wins and $U$ does not see the change. For a uniform invertible affine map $`\phi`$, the complement of $`\phi(N)`$ is a pairwise uniform sample without replacement of the original size. The number of its points in $`D_U`$ has mean at least $`\alpha c/100`$ and variance at most its mean. Thus

```math
\Pr_\phi[U(\phi(N))=0]\le 100/(\alpha c). \qquad (17)
```

Here maximality is preserved by the same affine symmetry as in the seed comparison.

## A mixture of upper and lower estimates of one seed

There is no polynomial positive circuit in the source variables plus the following additional oracle bits that computes the exact seed on its entire cube at all sufficiently large lengths, even on a subsequence of unbounded lengths.

* Up to $`o(c)`$ upper estimates $`U_j\ge h`$, each ignoring at least $`\alpha k`$ positions.
* A fixed number of lower estimates $`L_j\le h`$, each ignoring at least $`\alpha k`$ positions.

The estimates are functions of the source word. Their ignored sets can be different, overlap arbitrarily and vary with the length. They may themselves have unbounded cost. The circuit can use the bits in any positive arrangement with arbitrary sharing.

Replace all upper estimates by one and all lower estimates by zero, obtaining a cheap positive circuit $G$. Take a sufficiently small fixed product density $p$ so $`\Pr[h(R_p)=1]=o(1)`$. Extend each losing $`R_p`$ to a maximal loser $N$. By (17) and a union bound a fresh affine map makes all upper estimates true on $`\phi(N)`$ with probability $`1-o(1)`$ uniformly. Therefore $`G(\phi(N))=0`$ on that event, because replacing the lower bits by zero cannot increase the original negative answer. By monotonicity $`G(\phi(R_p))=0`$ there too. The transformed mask still has the product law. Thus $`\Pr[G(R_p)=1]=o(1)`$.

On the other hand, take the symmetric image of [the sparse experiment](sparse.md#one-weighted-word). With probability bounded below its $s$ evaluations are distinct and hit each lower estimate's ignored set. To see this, shrink each set to $`\lceil\alpha k\rceil`$ points. For independent draws, distinctness has probability bounded below. Conditional on distinctness, give each set a successive block of $`\lfloor s/b\rfloor`$ draws if there are $`b\ge1`$ lower estimates. Either the set is already hit or the chance to miss it in its block is at most $`(1-\lceil\alpha k\rceil/m)^{\lfloor s/b\rfloor}`$. This is bounded away from one since $`k^2/m`$ is bounded below. Multiply the fixed number of conditional bounds. The same conclusion holds for the actual evaluations. Use inclusion-exclusion over subsets of the list of ignored sets, applying the disjoint-draw and overlap computation of [the Bonferroni estimate](sparse.md#one-weighted-word) to distinctness and avoidance of each union of size $`O(k)`$. Its proof works also without a fixed first value. With no lower estimates use distinctness alone.

On this event the image is a minimum winner. Deleting a hit from it makes the seed lose and does not change the corresponding lower estimate, which is therefore zero. Replacing the upper estimates by one now shows $`G(Y)=1`$. This contradicts the [multiplicative estimate](https://github.com/amcnamara/research-complexity/blob/4475defccf1b6128917550d171ef41bea599ae3b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-dags/density.md#an-estimate-with-a-multiplicative-constant) on the symmetric image, as used in [the isolated score bound](charge.md#an-upper-bound-on-the-number-charged).

In particular no constant-size combination of the masked identities $`h(C_j\cup x)`$ with $`|C_j|\ge s`$ supplies the local construction, even with arbitrary polynomial positive controls and additional lower estimates as above. Their constant scores and their large information requirement are insufficient. General high projections need not be upper or lower estimates of the source seed. A system of many sources need not decompose into such local subtrees.
