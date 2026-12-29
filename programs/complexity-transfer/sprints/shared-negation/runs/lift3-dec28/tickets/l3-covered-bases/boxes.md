# Can the last labels even select a proper subset?

Use [promise (1) and its common contraction](matrix.md#promise). In [the terminal test](terminal.md) some two true solutions coincide under all prescribed labels. Two weaker requirements could suffice for a different proof of the algorithm.

* **Isolation.** At least one true solution is alone in its color class.
* **Reduction.** Some function of the colors retains a nonempty proper subset of the true solutions.

Both requirements allow free choice on each positive mask. A color is the value of a predeclared function on the full coefficient word, allowing a fixed order change or omission of fixed coordinates. Write $H$ for the joint bits of all colors as before. For the adverse tests even the entire color tuple may be used, allowing arbitrary decisions based on the mask as well, provided witnesses with the same tuple on that mask are treated alike. This covers adaptive use of the fixed menu. Supplying other information **about the individual witness** is outside the test.

## Sharp count for isolating one genuine solution

On [the first matrix](matrix.md#all-layers-of-the-test) take the lowest layer. After the choice of hyperplanes and later pairs, let $`v(y,u)`$ be [the prescribed vector](terminal.md#no-separation-even-on-actual-target-solutions) with the $`g-1`$ permanent zero-bottom coefficients now set to the arbitrary word $u$ and the unit coefficients adjusted accordingly. For every pair of distinct data words $`y,z`$ there is a single positive mask with exactly the following true solutions,

```math
 \{v(y,u),v(z,u):u\in\mathbb F_2^{g-1}\}.
```

Indeed the rank extension forces all other data coefficients, the later terms are both necessary in each group and the hyperplane bases are independent. For each data word form the string of all joint colors on these $`2^{g-1}`$ choices, in a common order. If

```math
                         2^{g-1}H\lt r,                          \qquad (17)
```

two distinct words give the same string. Choose their mask. Even after combining all the colors each occupied class has even cardinality. In particular no solution is isolated. For affine colors $`H\lt r`$ alone suffices, since a collision at $`u=0`$ persists under the common translation at every $u$. These pairings persist if the units are contracted and the remaining coefficient words are labeled. If some free positions are also contracted, one may simply fix them to zero and repeat the argument on the remaining free words, with a correspondingly smaller factor in (17). The data words remain distinct.

For a converse count $q$-bit maps, with $`16g\le q=O(\log M)`$, giving free use of **all** their colors. With no linearity restriction the worst-case number of maps needed for isolation at all feasible masks of one matrix is

```math
                  \Theta\left(1+\frac{M}{q\,2^g}\right).         \qquad (18)
```

This is for the original full solution sets. The lower follows from (17) and the necessity of at least one map. For the upper even a single map from the bank, chosen separately at each mask, will do. Fix a nonempty true fiber of size $a$ between $`2^g`$ and $`2^{7g}`$. Give its members independent uniform $q$-bit colors. In a fixed order, if no color is a singleton, at least half the points repeat an earlier color. At each such point, conditional on any preceding colors, the repeat probability is at most $`a2^{-q}`$. Union over the marked positions. The failure probability is at most

```math
 2^a(a\,2^{-q})^{a/2}\le 2^{-qa/4},
```

since $`q\ge 2\log_2 a+4`$. Choose $`\lceil12M/(q2^g)\rceil`$ independent maps and union over the at most $`2^{2M}`$ masks. This leaves a single bank.

The count for **affine** maps at the same width is $`\Theta(1+M/q)`$. The lower follows from the translated pairing above. For the upper each uniform linear map misses injectivity on the true fiber with probability at most $`2^{7g-q}\le2^{-q/2}`$ by counting nonzero differences in its direction space. Use $`\lceil6M/q\rceil`$ maps and the same union bound.

Neither upper gives a positive decision on the mask. The nonlinear count only needs independent colors on at most $`2^{7g}`$ points at once. For example view the $`2M`$-bit words as elements of a binary extension field, use a uniformly chosen polynomial of degree below $`2^{7g}`$ and take $q$ coordinates of its value. Evaluation on any such set is onto by interpolation and linear in the random coefficients. Once fixed, evaluation at **one supplied signed word** costs $`O(M^3 2^{7g})`$ gates by successive multiplication and addition, using a fixed multiplication tensor and both rails. This is an illustration of the difference in inputs. No word is supplied in (1), no procedure for finding a singleton class has been paid for, and the positive update of the supplier uses additivity on intermediate sums. Even the table sizes would charge the $`2^q`$ colors. For comparison, [the earlier isolation argument](../../reports/2026-12-29-034629-slices.md#realizing-all-pairs-without-changing-the-matrix) at `0905556dbf2bdd22b124f9f161933ffc931a7464` charges **each set** and varies the free dimension over a much wider interval.

## A single color on the entire fiber

Here is a version ruling out even reduction. Both the affine and arbitrary bounds will be sharp. It keeps nullity exactly $g$ throughout the interval and leaves no fixed free bottom coefficients to contract. Use the same $`r,d,U,V_j`$ and private coordinates as in [the first example](matrix.md#three-parts-of-a-single-example). Make these changes before choosing any menu.

Take unequal data dimensions with a common minimum. The larger later components pay for the successive losses in density.

```math
 A=\left\lfloor\frac{r}{2^{g+1}}\right\rfloor,\qquad
 d_i=d+2^i A\quad(1\le i\le g),\qquad
 W=\sum_{i=1}^g d_i\le gd+r\le2r .
```

1. Replace the single data component by $g$ disjoint copies with $`d_i`$ data bits in component $i$. Each uses $`16d_i`$ columns in $`15d_i`$ dimensions. As before every pair of distinct data words in a component can be realized with $`15d_i+1`$ enabled positions and exactly those two solutions.
2. Remove all nonunit zero-bottom positions. Use $`g-1`$ optional columns with independent new bottom unit directions, target zero there. Enable the first $`\Delta`$ of them. No such coefficient can occur in any true solution.
3. Use the following numbers of top units and disabled random fillers,

```math
 K=M-15W-gd-r-2g+1,\qquad F=M-W-18gd-15r+g.
```

Indeed $`K+16W+16r+19gd+(g-1)+F=2M`$. The bottom needs $`15W+gd+r+3g-1`$ coordinates, out of $`m-K=15W+gd+r+4g-1`$. Again $`K,F\ge M-P`$ and $`m-K\le P+3g`$ for large orders, so [the simultaneous completion proof](matrix.md#complete-the-augmented-matrix-before-any-proposed-choices) applies unchanged. The number enabled is

```math
 K+15W+g+(r-1)+g(d-1)+2g+\Delta=M+\Delta .
```

There is one independent dependence per data component and none elsewhere after removing the units. Hence nullity $g$ on both signs. Put the optional columns before the later groups. All the live counts (3), the [successive missing operands](cover.md#one-simultaneous-counterexample) and the [missing terminal image](terminal.md#no-onto-terminal-choice) still apply under their respective budget conditions. Choose those hyperplanes first.

On the positive choose one data word per component. The resulting full solution $`v(y)`$ is a fixed affine injection of $`y\in\prod_{i=1}^g\mathbb F_2^{d_i}`$, independent of the partner words, rank completions and layer. Each pair of coefficients encoding a bit $b$ is $`(1+b,b)`$, other bottom terms are fixed or zero and the top unit coefficients are affine. Choosing two distinct words per component and enabling their extended masks gives **exactly** the $`2^g`$ solutions from their Cartesian product, by the nullity count. They are still distinct after removing all top units.

For affine colors, let $H$ count their combined rank, at most their total bits. If $`H\lt d`$, the joint linear part on each data component has a nonzero kernel element. Use zero and such an element as that component's pair. The whole product has just one joint color. All $g$ independent differences are killed simultaneously and still supported on the negative controls. In particular this phenomenon survives contraction of the units.

For arbitrary colors use $H$ bits for the joint value and suppose $`H\lt A`$. Let $`a=2^{-H-1}`$. The densest color class has density at least $`2a`$ on the product. Start with a single independent uniform word per coordinate. Duplicate the coordinates in turn by drawing a second independent word with replacement. Let $`p_i`$ be the probability that after $i$ duplications every corner lies in the class **and** each duplicated coordinate has two distinct words. Then

```math
 p_0\ge2a,\qquad
 p_i\ge p_{i-1}^2-2^{-d_i},\qquad
 p_i\ge2a^{2^i}.                                                  \qquad (19)
```

In fact at step $i$, condition on everything except that coordinate. If the conditional probability of the old event was $z$, the two draws both work with conditional probability $`z^2`$. Its average is at least $`p_{i-1}^2`$. Excluding an accidental repeat costs at most $`2^{-d_i}\le a^{2^i}`$. This proves the recurrence and the last bound by induction, since the squared lower bound before the loss is $`4a^{2^i}`$. Thus $`p_g\gt0`$. Choose such a box and realize it as the entire fiber as above. This estimate includes dependence on growing $g$ and unequal domain sizes. For the classical box problem on equal domains see [Conlon, Pohoata and Zakharov, equation (2)](https://arxiv.org/pdf/2011.09024v2#page=2).

These tests work on every layer with the same choices if we count the combined budget over the layers. A single layer already gives the lower bounds. For $`A=0`$ use the trivial necessity of at least one bit. Thus the worst-case minimum total bits needed to reduce every feasible fiber of (1) to a nonempty proper subset are

```math
 \Theta(M/g)\quad\text{for affine colors},\qquad
 \Theta(1+M/2^g)\quad\text{for arbitrary colors}.                 \qquad (20)
```

For sufficiency take $`\lceil3M/g\rceil`$ independent fair linear forms in the first case. For a fixed true fiber all are constant with probability at most $`2^{-3M}`$ since each must annihilate its entire direction space of dimension at least $g$. In the second case take $`\lceil3M/(2^g-1)\rceil`$ independent fair color bits per word, independent also between words. The probability that every word in one fiber has the same color as the first word is at most $`2^{-3M}`$. Union over at most $`2^{2M}`$ masks in either case. On every feasible fiber some single bit then defines a nonempty proper part. As in (18) the arbitrary-color test only needs independence on each true fiber. There is no assertion that selection of the bit is cheap.

In particular $`M^{1-\epsilon}`$ trials with polylogarithmically many bits each fail even the arbitrary-color test when $`g=o(\ell)`$ or $`g=\lfloor c\ell\rfloor`$ for fixed $`0\lt c\lt\epsilon`$. For $`2^{\beta g}`$ times polylogarithmically many bits each use $`(\beta+1)c\lt\epsilon`$, where $`\beta`$ denotes a fixed nonnegative exponent. The affine obstruction at these trial counts with polylogarithmic budgets works for the entire interval of $g$. The simple [positive control](terminal.md#whole-trials-and-the-effect-of-sharing) still distinguishes the two restricted signs by the later pools. Failure to thin the true fiber alone cannot force a wrong decision.
