# Affine checks of all outputs can miss almost every single collision

**Density · candidate hand proof.** At the specified depth $`r=2w-1`$, no width suffices for a decoder that, after a short common affine prefix, accepts exactly the solutions of a system of binary affine equations on the output bits. The number of equations and how many outputs they use are unrestricted. This is a restriction on the decoder, separate from the width question for an arbitrary decoder.

Use $`m=2^w`$, $`Q=m^2`$, uniform independent words $U$, distinctness $D$, and exactly one repeated pair $`D^{(1)}`$. At a fixed seed let $F$ be the map and $`A\subseteq D`$ the successful distinct lists. Assume $`U(D\setminus A\mid D)=\alpha`$. On each leaf $C$ of a common prefix of depth $`h=o(m)`$ in affine tests, form the binary affine hull of $`F(A\cap C)`$, taking the empty hull to be empty. Write $`C(x)`$ for the leaf reached by $x$. Then

```math
\boxed{\quad
\Pr_{x\mid D^{(1)}}\left[
F(x)\notin\mathop{\rm aff}_{2} F(A\cap C(x))\right]
=O(h/m+Q\alpha).
\quad}\qquad (29)
```

In particular this is $`o(1)`$ at the ticket's selected seed. Any simultaneous system of affine constraints satisfied by all successes in that leaf must hold throughout the hull. Consequently the decoder described above would accept almost every unique collision. An arbitrary Boolean test of the affine answers can still reject points in the hull.

**Pointwise version without a prefix.** For every fixed list with exactly one collision, the probability over independent seeds of lying outside the global hull of the successful images is at most $`(Q-1)m^{-3}`$ under the original guarantee. The averaging in (29) allows a prefix that may depend on the seed. These two statements concern different orders of quantifiers.

## An isolated collision on a cube

The sum over the binary field of the values of any one output on a $`2w`$-dimensional affine cube is zero. Its parity tree partitions that cube into empty cells and affine cells of dimension at least one, each of even size. Thus the output vector at one corner is the sum of the other $`Q-1`$ output vectors, an affine combination since this number is odd. This argument uses the depth at **each** output. It does not sum the depths.

To see the fixed-input version, let the repeated label be $z$. Translate the other $`m-2`$ labels by $z$ to form a forbidden set $B$ excluding zero. Choose two complementary $w$-dimensional linear spaces $`V,W`$ of the word space avoiding $B$. For existence, grow $V$ first, avoiding the current span and the translates of this span by $B$. At dimension $`j\lt w`$ this excludes at most $`(m-1)2^j\lt Q`$ words. Then grow $W$ while avoiding both its sum with $V$ and its translates by $B$. At step $j$ this excludes at most $`(2m-2)2^j\lt Q`$ words. Vary the two equal positions on $`z+V`$ and $`z+W`$. All other corners are distinct lists. Use this same cube for every seed. The union bound over the other corners and the parity identity prove the pointwise version.

The proof of (29) needs two changes. The pair may have to move inside a prescribed affine cell, and the cube may depend on that cell. We will correct one bit in each of several other words, then count the errors by a bijection.

## A split avoiding a larger forbidden set

For a set $`B\subseteq\mathbb F_2^{2w}\setminus\{0\}`$ of size at most $`1.1m`$, a uniform ordered pair of complementary $w$-spaces $`V,W`$ avoids $B$ with probability at least an absolute constant $`c_0\gt0`$ for all large $w$.

Choose a uniform ordered basis. Use the first $`w-1`$ vectors for $`V_0`$, the next $`w-1`$ for $`W_0`$, and the last two to extend these respective spaces. Before adding a vector to a current partial space of dimension $j$ in either initial part, the probability of first hitting $B$ at this step is at most $`1.1m\,2^j/(7Q/8)`$ conditional on the earlier choices. At most $`Q/8`$ vectors were excluded for independence. The failure bounds are below $`1/2`$ and sum to less than $`3/2`$ for $`0\le j\le w-2`$ in both parts. Hence both partial spaces avoid $B$ with probability at least $`e^{-3}`$.

Before conditioning on avoidance, $`V_0+W_0`$ is a uniform subspace of codimension two. With probability $`1-O(1/m)`$ each of its four cosets contains at most $`m/3`$ elements of $B$. Indeed take a uniform two-row binary matrix. Images of two distinct nonzero words are independent uniform two-bit strings, so each count has mean at most $`1.1m/4`$ and variance $`O(m)`$. Apply Chebyshev and then condition on full rank, whose probability tends to one. Subtracting the failure probability gives both avoidance and the coset bounds simultaneously with probability at least $`e^{-3}/2`$ eventually.

The last two vectors have distinct nonzero quotient classes. Conditional on those classes, choose them independently and uniformly within the corresponding cosets. For each extension at most $`(m/3)(m/2)=Q/6`$ vectors in its coset are forbidden by $B$, out of $`Q/4`$. Both extensions succeed with probability at least $`1/9`$. The resulting ordered split is uniform by invariance under invertible maps. This proves the claim with $`c_0=e^{-3}/18`$.

## Price the correction words

On each prefix leaf of rank at most $h$, let $`\delta(T)`$ be the rank lost by deleting the word columns of $T$. As in the supervisor's deletion test, choose a maximizer of $`\delta(T)-|T|/5`$. The coefficient here gives four-wise uniformity. At most $`5h`$ words are selected. Refine by fixing their labels. On each refined cell $C'$ deleting any $j$ remaining words costs at most $`j/5`$ in residual rank by maximality. Thus any four remaining words are uniform independent. As in [the averaging argument](variation.md), the planted mass with an endpoint outside the remaining positions is $`O(h/m)`$. We can drop cells with repeated fixed labels for plantings inside the remaining positions.

Fix one remaining pair $e$. The residual rank $q$ is unchanged by deleting it. After that deletion any further $`j\ge1`$ words cost at most $`(j+2)/5\le j`$ in rank. Choose $q$ independent pivot columns on distinct remaining words outside $e$. For completeness, if there are $l$ available words, adjoin the same $`l-q`$ independent dummy vectors to each word in a new summand. Any $j$ words span at least $`q-(l-j)+(l-q)=j`$ dimensions. The [independent representatives criterion and proof](../mag-fiber/packing.md) give $l$ independent representatives, exactly $q$ of which are real. The choices depend on the affine equations and the pair, before the input is drawn.

Let $u$ be uniform on $C'$ and $`v_e`$ its conditioning on equality on $e$. A word chosen for a pivot has its present label and an alternate label toggling just that pivot bit. Under $`v_e`$ the probability that an alternate equals any other current label or a different alternate is at most $`(qm+\binom q2)/Q=O(h/m)`$. All comparisons have an unfixed pivot word and use at most two additional free words besides the planted pair. Four-wise uniformity suffices.

Now take a list $x$ drawn from $`v_e`$ with exactly this collision and no such conflicts. Write $z$ for its repeated word. The other words and their pivot alternatives translated by $z$ make a forbidden set of size at most $`m-2+q\le1.1m`$, excluding zero. For a uniform complementary split write $`d=d_V+d_W`$ with components in the two spaces. Vary the equal words to $`z+d_V,z+d_W`$ and correct the changed equations by the chosen pivot bits. The correction is possible and linear in $d$ since the real pivot columns span the residual column space. For each split avoiding the forbidden set, every nonzero $d$ yields a distinct list. The difference of the two varied words is $d$, so these $Q$ points form an affine cube of dimension $`2w`$.

## An error is counted with cost at most the alphabet size

For any fixed split, the map from a planted list $x$ and an arbitrary $d$ to the resulting list in $C'$ is a bijection onto $C'$. This includes planted lists having other repetitions and splits failing avoidance. Indeed $d$ is recovered as the new difference and the shift in all words is a fixed linear function of $d$. Undoing it gives the unique planted list. Thus, with $`E=D\setminus A`$,

```math
\mathbb E_{x\sim v_e}\sum_{d}\mathbf1_E(\mathrm{shift}(x,d))
= Q\,u(E).
```

If the collision output lies outside the hull on its original prefix leaf, every split avoiding the forbidden set has at least one erroneous corner by the parity identity. Average over **all** splits independently of the planted list. The favorable probability is at least $`c_0`$ on every conflict-free list with exactly that collision. Thus the retained bad mass is at most $`O(h/m)+Q\,u(E)/c_0`$ on this cell and pair. The argument also bounds failure of membership in the smaller hull on $C'$ itself.

Use the cell and pair weights of [the proof of (28)](variation.md). The total error contribution is at most $`Q\,U(E)/c_0`$, and the discarded pair and conflict masses total $`O(h/m)`$. Divide by the retained planting mass, at least $`1/2`$, to prove (29).

The conclusion controls all affine equations simultaneously. In particular making the family of parity checks larger cannot repair this type of decoder. The free upper example uses a nonlinear double-hit rule. The exact quadratic MCSP predicate need not have affine acceptance on the image either, so (29) alone does not improve (16) there.
