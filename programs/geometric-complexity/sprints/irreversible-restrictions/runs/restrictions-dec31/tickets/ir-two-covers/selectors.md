# A growing suffix with an exact price before and after restriction

Use [the grid construction](grid.md) at `133d6d1e82650913476e834f238280254a9eaccc`. For any $`s\ge1`$ and $`t\ge0`$, use $`4s`$ core labels and $t$ other labels called selectors. Write $`m=4s+t`$, $`N=2^s`$ and $`U=2^t`$.

There is a prefix on this full target for which the cheapest difference of two maximum trees costs **exactly $U$ additional maxima**. Any single maximum of readings requires between $`UN`$ and $`U(3N-1)`$ leaves. Fixing any $`k\le t`$ selectors to zero by negative singleton prices replaces $U$ by $`2^{t-k}`$ in both statements, even with every projected signal available. The suffix can thus grow without bound and the separation can be exponential even for $`t=O(\log m)`$. This is an optimum for the specified output operations at the given prefix. We make no optimality assertion for the entire graph.

## A common negative term

For selector word $a$ let $`l_a`$ be the score from selector-only prices. Form $`w^a`$ from the core prices by adding to each core singleton its interaction prices with all the selected ones. The core pairs stay unchanged. These are free linear maps. Use the **same** scalar $`z=d(w_{\rm core})`$ for every word, taken before adjusting those singletons. The reason [the grid circuit](grid.md#constructing-the-prefix-on-every-real-input) accepts a separate scalar is precisely that $`d(w^a)`$ might depend on $a$.

Compute all copies of $`F(w^a,z)=h_{4s}(w^a)+|z|`$ by that construction, with no extras inside the copies. End the prefix here, and use

```math
     h_m(w)=\max_a\{l_a(w)+F(w^a,z)\}-\max(z,-z).                       \qquad (7)
```

Indeed for each fixed selector word the true score optimization over the core gives $`l_a+h_{4s}(w^a)`$. This proves (7) for every price, including all interaction coefficients and ties. There are $`U-1`$ positive comparisons and one negative.

## Lower bounds with all the signals

Vary just the selector singleton prices $`b_x`$ indexed by selector words $x$, paying $+1$ at a one and $-1$ at a zero. All selector pairs and interactions with the core are zero. Each field has a unique winning selector word. Fix a common core price at which its support is positive. Every prefix reading is affine on the entire selector-price slice since no nonlinear prefix signal sees selector-only prices. By the [midpoint argument](pair.md#the-translated-price-clique-survives-every-choice-of-negative-contacts), **at least $U$ positive leaves** are necessary whatever the negative tree does.

Now restrict the core to the grid with the same zero interactions. For every selector field the internal signals of all copies have the same additive table on the grid. Thus every reading has value

```math
                           f_i+g_j+c_x
```

at row $i$, column $j$ and field $`b_x`$, with the three terms depending on the reading. Consider the $`UN`$ prices $`(i,i,b_x)`$.

* For two different diagonal indices $`i,j`$, even with different selector fields $`b_x,b_y`$, switch to $`(i,j,b_x)`$ and $`(j,i,b_y)`$. The sum of any reading is unchanged. The target sum drops by $`2|i-j|`$.
* At the same diagonal index and different fields, use the strict midpoint test on selector prices.

A globally dominated reading for a single tree therefore covers at most one of these prices. If the negative tree has one leaf, absorb it by subtraction from every positive reading. This gives a lower cost of $`UN-1\ge U`$. With two or more negative leaves the earlier $U$ positive bound already gives $`u+v-2\ge U`$.

This last lower bound even permits shared literal subtrees of the two maxima. At the first set of $U$ tests the target is strictly positive, so none of the chosen positive leaves can itself occur as a negative leaf. Two distinct negative leaves therefore give at least $`U+2`$ distinct input readings across the two trees. Combining them to at most two outputs by pure binary maxima takes at least $U$ distinct gates, since each can join at most two connected components. Here the leaves are free initial readings and the interior operations are maxima only. A later signed recombination of intermediate comparisons before the two outputs would require a different argument.

## Upper bound on a single tree

The following readings use only signals already present in one copy of (5), for any $z$. In the notation of [the construction](grid.md#recognize-a-neighborhood-and-obtain-the-perturbation) write $T$ for its scale (there called $t$), and let $`I,J`$ be the sums of the rounded digits weighted by their powers of two, without dividing by $T$. If $`T\ge 8D`$ and $`T\gt0`$, they are $`Ti,Tj`$. All the local score arguments there remain valid at equality in this inequality. Write $`L_0`$ for the first two terms of $L$, the digit sum and marked coordinate correction, omitting the three caps for the scalar input. Thus

```math
              h_{4s}(w^a)=L_0-T|i-j|
```

in this region. If $`T=D=0`$ the core prices and all these terms vanish.

Cover all ordered pairs of bit strings by $N$ diagonal entries and $`2(N-1)`$ rectangles. For each internal node of the complete binary tree of prefixes from the most significant end, use its two children in both orders as the first and second string's required prefixes. Each off-diagonal pair is covered at its first differing digit. In each rectangle use $`I-J`$ when the first string must be smaller and $`J-I`$ when larger. At a diagonal entry use zero. Subtract $`2N`$ times the scaled total number of prefix mismatches for the two strings, requiring the full strings at a diagonal entry. This count is linear in the rounded digit signals and $T$, using $`T-x_c`$ for a required one. A mismatch costs more than $`2T(N-1)`$, so each corrected reading is at most $`-T|i-j|`$ with equality on its own set.

Add $`L_0`$ to these readings. Each is dominated by the target on the zero set of $`[8D-T]_+=g+8D-T`$, a free reading. Subtract a sufficiently large multiple of this nonnegative signal from each, using the finite ray argument of [the pair proof](pair.md#a-complete-test-when-the-negative-size-is-free). This preserves all the stated contacts and enforces global domination. Finally include the one reading

```math
                       h_{4s}(w')-D_{4s} Rg ,
```

using the inner computation at the clipped input of this copy. It is dominated by the Lipschitz estimate and agrees whenever $`g=0`$. There are $`3N-1`$ readings in total. For (7) add each copy's $`l_a`$ to all its readings and combine them by one maximum.

## One actual child

Expose $k$ selector zeros with price minus one on just those singletons. Project to all remaining coordinates. Each conditional copy sees zero at the center, since its inputs ignore selector-only prices. Hence its entire derivative is its homogeneous computation with the projected inputs. All copies with the same surviving selector pattern are identical on **every** child price, including their hidden signals. Use the same starting circuit and implementation in all copies. Keep one copy per surviving pattern, eliminating duplicates simultaneously. The positive tree retains precisely the words extending by zeros and both negative slots remain tied. This produces (7) on the child. The lower bound still applies even using all the original projected readings, because the extra copies add no new functions.

With $p$ the number of maxima in one literal copy, the constructed parent charges $`U(p+1)`$ and this child charges at most $`2^{t-k}(p+1)`$. Here $`p\le G(4s)+O(D_{4s})`$ and we charge each of the distinct conditional computations in this implementation. No credit from other choices of fixed selectors is used. The fractional loss $`1-2^{-k}`$ thus occurs on this particular family. When $`t`$ grows we have no guarantee of a small relative overhead over $`G(4s+t)`$. Even for an exact-cost suffix at the given prefix, a cheaper parent with a different prefix could invalidate any inference about the optimum. The separate near-minimum construction in [grid.md](grid.md) has a one-gate suffix.

[Exact checks](selectors.py) cover the dyadic readings and the two kinds of strict product tests.
