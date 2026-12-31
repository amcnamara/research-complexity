# A cancellation seen by the incoming signs

**VECTOR · [slack](../../../../../../OBLIGATIONS.md) · local failure test.** The obstruction in [the mixed schedule](schedule.md) tested arbitrary sparse rows and charged the rank of the joint table. Two possible repairs are to demand genuine retraction images and to charge only the rank of the incoming marginals. Here is an obstruction meeting **both** demands. Its ceiling below applies to fixed arity with a common alphabet, including arbitrarily chosen projection counts at the different levels.

## Local test

Fix integers $`a,q\ge2`$, $`b\ge1`$, $`n\ge4`$ and $b$ maps $`g_s:[q]^a\to[q]`$. On disjoint sign blocks take surjective signals $`z_i`$ with values in $`[q]`$. Each joint table entry is the indicator of a tuple of signal values times the first output unit vector. Put the entries and all linear functions in $V$ and use any retraction $P$ fixing the latter. Define

* $`r_{\rm in}`$ as the rank of the images of all $`aq`$ single-signal indicators together,
* $`r_s`$ as the rank of the images of the $q$ indicators of $`g_s(z)`$.

All these images are sums of images of the joint entries. Suppose $`0\le\rho\le1`$ satisfies

```math
                \sum_s r_s\ge b\rho\, r_{\rm in}                 \qquad (1)
```

whenever at most $n$ joint entries have nonzero image, universally over such signals and retractions in all large enough balanced dimensions with the cubic storage bound.

**Necessary losses.**

* If $`b\lt a`$ then $`\rho=0`$. If $`b=a`$ then $`\rho\le1/a`$.
* If $`b\gt a`$ then $`\rho\le1-a/b`$.
* For any $b$, if $`n\ge1+a(q-1)`$ then $`\rho\le1/a`$.

The first two claims use at most four nonzero images and a single incoming linear direction.

## Realizing a signed cancellation

For a scalar table $`\lambda_z`$ of total sum zero, suppose the incoming marginal in position $i$ at color $c$ has nonzero sum $D$. A simultaneous cancellation in several maps means all their fiber sums of $`\lambda`$ vanish. We realize these data with $`r_{\rm in}=1`$.

Choose one distinguished sign $`x_1`$ in block $i$. Take $`z_i=c`$ exactly when $`x_1=1`$. For the other half of the words map the remaining signs of that block onto the other colors, invariant under simultaneously negating those remaining signs. Use a surjective map invariant under negation on each other block as well. This is possible with enough pairs of opposite words in each block. All joint labels occur by independence. The only linear functions in the span of the joint entries are multiples of $`h(x)=x_1 e_1`$. Indeed every table function has only the first output and is invariant under simultaneous negation of all signs except the distinguished one. Conversely the table records $`x_1`$.

Send the entry at $z$ to $`\lambda_z h/(2D)`$. The indicator of the distinguished color has image $`h/2`$, and the constant first output has image zero. Thus the map fixes $h$ and extends consistently by the identity on $`\mathcal H`$. The rank of the incoming images is one, and every cancelled map has rank zero. These are actual retractions with no restrictions on coefficient magnitude. For fixed parameters choose the balanced ambient size $u$ large enough for the blocks and $`u^2+q^a\le u^3`$. The list of tests can also include the marginals and projected colors by increasing $u$ if needed. This embedding does not itself give a growing loss over $`\sqrt u`$.

## Detecting a cancellation in the input

Take any $a$ maps as a tuple $G$. If the tuple is not injective, the difference of two colliding cells has a nonzero incoming marginal in some coordinate where the cells differ. This also covers fewer than $a$ maps by repetition.

If $G$ is bijective, test every rectangle in two output coordinates with the others fixed. Its alternating signs pulled back by $`G^{-1}`$ have zero fiber sums under all $a$ maps. If even one incoming marginal detects such a rectangle we are done. Otherwise every indicator of a color of any coordinate of $`G^{-1}`$ has zero mixed differences on every rectangle.

For each such binary indicator every first difference in one coordinate is independent of the other coordinates, by changing them one at a time. If a first difference is nonzero, its two values must be zero and one in a fixed order for every setting of those other coordinates. Comparing every other color to the first of the two shows that the whole indicator depends on that coordinate alone. The indicators of different colors of a fixed input coordinate are all nonconstant and disjoint. They must depend on the same output coordinate, since nonempty conditions on distinct coordinates can hold simultaneously. Surjectivity forces a permutation of colors. Bijectivity forces the coordinates assigned to different inputs to be distinct.

Thus unless the selected tuple is a coordinate permutation with separate color permutations, there is a cancellation on two or four cells seen by the input. It realizes $`r_s=0`$ on all selected maps, with every other $`r_s\le1`$. If every choice of $a$ maps is of permutation form, every map reads a single coordinate. For $`b\gt a`$ two read the same coordinate and can occur in one choice, a contradiction. For $`b=a`$ a difference along just one of the input coordinates leaves only one nonzero projected rank. This proves the first two claims.

## When the cap permits a larger test

At the all-first-color cell place minus the sum of $`a(q-1)`$ independent linear functions. Place those functions separately at the cells differing from it in exactly one coordinate. Place zero elsewhere. Use surjective signals on separate blocks, each invariant under negation, this time for every block. The joint table is even, with zero intersection with $`\mathcal H`$, so the specified images extend by fixing $`\mathcal H`$. There are enough independent linear functions at large $u$. Every non-first color marginal gives its own independent function, whereas the projected images of every map sum to zero. Thus $`r_{\rm in}=a(q-1)`$ and $`r_s\le q-1`$, proving the third claim.

## A consequence for repeated use of (1)

Use a fixed arity $a$ and alphabet $q$ across $h$ levels with $`n=a^h`$, applying a factor as in (1) with this same cutoff $n$ and with $`b_i`$ maps at level $i$. Write $`K=n\prod_i\rho_i`$ for the propagated price before losses to exceptional tables or weight normalization. Charge all joint cells along all paths, with total count $N$. Then

```math
                              K=O(N^{1/6}).                    \qquad (2)
```

If $`n\ge1+a(q-1)`$ then $`K\le1`$. Otherwise $`K\le n\le aq`$. For $`a\ge6`$ already $`N\ge q^a`$ and $`(aq)^6/q^a\le a^6 2^{6-a}`$ is bounded. When $`2\le a\le5`$, put $`k=6-a`$. The first two claims imply $`(a\rho_i)^k\le b_i`$. Indeed for $`b_i\gt a`$ put $`t=a/b_i`$, so

```math
              \frac{(a\rho_i)^k}{b_i}
               \le a^{k-1} t(1-t)^k
               \le \frac{a^{k-1} k^k}{(k+1)^{k+1}}\lt1.
```

Multiply this estimate except at the last level, bounding that last gain by $a$. Its joint tables alone cost $`q^a\prod_{i\lt h} b_i`$ with levels numbered from one. Hence $`K^6=K^a K^k\le (aq)^a a^k\prod_{i\lt h} b_i\le a^6 N`$.

**Scope.** This obstruction applies to a local factor required for every genuine table with disjoint signal blocks, even when only incoming ranks are charged. It permits different signals for different adverse tests. It gives no sequence of cancellations in one full tree. The [previous limitation](schedule.md) allows varying arities but assumes the stronger arbitrary-row test. Neither proof covers a guarantee requiring extra relations between projections at different levels or an argument charging the actual dimension after removing dependencies. Nothing here weakens the common test for all functions in the explicit block spaces or the checked row-tile controls in [the first note](retention.md).

## Checks

[Marginals.lean](Marginals.lean) proves the binary rigidity step once the first difference is known to be constant, with only `propext` and `Quot.sound`. [Cancellation.lean](Cancellation.lean) supplies the earlier signed pairing without input visibility. The inverse-coordinate argument, the sign embeddings and (2) are hand proofs. [anchors.py](anchors.py) checks all 256 pairs of binary maps on four cells with exact ranks on three signs. There are 232 collision cases, 16 visible rectangle cases and eight permutation cases. For three binary coordinates it finds 40,272 visible cases among the 40,320 bijections. It also checks 16 larger marginal tables and all four numerical inequalities. This is a refinement of the local test in [the mixed schedule](schedule.md) with the same source comparison and open priority status.

```sh
D=programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/runs/query-lower-dec31/tickets/ql-vector-retract
python3 -B "$D/anchors.py"
node graph/github_math.cjs "$D/anchors.md"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Marginals.lean")
```
