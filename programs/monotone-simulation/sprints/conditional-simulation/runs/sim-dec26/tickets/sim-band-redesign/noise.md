# A signed source can defeat both supplied-order tests

## Scope

Assume only the ticket's source, polynomial-size exact K3 with $`P=2^q=o(n)`$ at the given lengths. For the information bound below take the intended regime $`P=n^{1-o(1)}`$. No growing positive band is assumed. Use [the programmed array](cover.md#setup) with a nonconstant increasing $m$-bit ballot $g$ of polynomial ordinary size fitting the placement. Assume $`p=m+1\to\infty`$, $`H\to\infty`$, with $H$ at least a fixed positive power of $n$. Use all $J$ cells, including any leftover cells with fixed programs. Put

```math
K=2P+(2m+1)J=o(n),\qquad L=4K . \qquad (16)
```

We construct another globally exact signed order using at most $`\lceil\log_2(7K)\rceil`$ NOTs, of polynomial size. With $p$ at least a fixed positive power of $n$ and $`P=n^{1-o(1)}`$ this spends at most $`q+O(1)`$. For **every** program, fixed opposed pair and ignored filling the following hold.

1. In the usual staged comparison on the array the entire supplied order ranks every yes pivot before every no pivot of at least that weight at the same stage and fixed other words. Even arbitrary positive combinations of such suffix tests cannot distinguish that pair in the required direction. This remains true with new suffix boundaries chosen after discarding any keys.
2. There are both labels at each of $`3K`$ consecutive addresses even at one common physical array weight. These addresses survive recounting on every middle-third cylinder layer. A common negative envelope as in [the class test (9)](cover.md#allow-unrelated-tests) needs almost full information about the tested program coordinates if it keeps the supplied ranks. The same conclusion holds for integer rerankings preserving all key comparisons and distinguishing the two labels.

This obstructs extracting the result from the supplied scores or a decomposition of their ranks. It does not preclude a different family of positive tests, an order changed on the hard inputs, or a different way to place the ballot.

## A region in which the program can be read

Call the graph edges outside the $`Jb`$ data positions the pins. Valid placements have one fixed number $C$ of high pins by [the construction](array.md#graph-construction). On the pin layer of weight $C$ every pin complement is a positive threshold at $C$ of the remaining pins. We may therefore recognize valid programs and read every role address with both polarities by positive gates on this layer.

In detail, check each fixed incidence, the unique bucket and address choices, the specified unused choices and the distinct-bucket condition within each cell. There are only polynomially many records, pin pairs and possible individual addresses. AND and OR tables and their duals suffice, without enumerating program tuples. A selected flag is the OR over its addresses of the address test AND the raw data bit. No data bit is inverted in this lookup.

Give the entire pin layer a middle address range $`[K,6K-1]`$. Use the supplied circuit with ignored inputs pinned low on invalid codes there and in the two outside regions. Each of these uses its actual global rank with offset zero below, $K$ in the middle, $`6K`$ above. At the middle, gate comparisons by validity or its complement. To read a comparison inside the middle range gate it by reaching the pin layer and OR with being above it. A comparison in the lower range is ORed with reaching the middle. A comparison in the upper range is gated by being above the middle. All guards are positive. **Only the valid middle case needs a new formula.**

## Ordering every pivot incorrectly

Let $`e_i,x_i`$ be the enable and data word in each cell of a valid program, and let $`F=F_\sigma`$ from (7). For each word use the increasing integer
```math
\rho(x)=2|x|+1-g(x).
```
All cuts of this integer have positive polynomial size. At even threshold $`2k`$ use the weight test at $k$. At odd threshold $`2k+1`$ accept above weight $k$ and use the complement of $g$ at weight $k$, gated by reaching that weight. Dual evaluation with each input complement supplied by a threshold at $k$ of all other inputs works at that singleton. This requires only ordinary size of $g$.

Let $`V=\sum_i\rho(x_i)`$. The cuts of $`\rho(x_i)+e_i g(x_i)`$ are obtained by ORing the original cut with $`e_i`$ AND the corresponding cut of $`2|x_i|+1`$. To get $`V+F`$, take the maximum over $i$ of the sum with just its $i$-th term so changed.

Use two copies of the original order with the graph clamped to empty and full, and ignored inputs low. Write $`r_0,r_1`$ for their ranks and $`f_0,f_1`$ for the corresponding answers. The actual K3 answer is $`y=\max(f_0,\min(f_1,F))`$. Put $`R=r_0+r_1+V\lt K`$. All cuts of $R$ and $`R+y`$ are positive. Use the available cuts of $`r_i+f_i`$ and $`V+F`$ to obtain the three modified sums, and take the same maximum and minimum.

For the moment use address $`K+R`$. At a stage the current word is enabled, earlier positions contain enabled no words and later positions contain disabled yes words. At fixed other words, for a yes $x$ and no $z$ of the ballot with $`|x|\le|z|`$, we have

```math
\rho(x)+1\le\rho(z).
```

Hence the yes score is strictly lower than the no score. Every positive suffix test on the pivot has gap bounded by the best weight threshold under any pair law. Indeed if the test accepts any yes in the interval, take the lightest accepted yes weight. Every no of at least that weight passes. Replacing the test by this weight threshold can only increase its gap. With no accepted yes the zero test suffices. The pointwise ordering also persists under any positive combination using different stages and other legal words. In particular **any** pair law supported at weights $`l,l+d`$ with $`d\ge0`$ has no positive gap in these comparisons. The construction below preserves this property.

## Many actual ranks on one layer

Call the first $`h_*=\lfloor H/2\rfloor`$ blocks active. Reserve two distinct cells outside these blocks, one as sentinel and one for the output witnesses. The unused data positions outside the active blocks number $`\Omega(n)`$ since $`Jb=\Theta(n)`$ and $`p/b=o(1)`$. Take an ordered list of $`4K`$ of them, defined for example by the first unused positions in the fixed order of the array. Let $Z$ count their ones. This list depends just on the pins, and can be computed with unary counts on their decoded values. Reserve at least $`4K+p`$ additional unused positions there for filling.

Fix a tree on the $p$ roles with a degree-three center and arms of lengths $`1,2,p-4`$, distinct for $`p\ge7`$. It has no nonidentity automorphism. Each injection induces a set of pairs of physical positions in its cell. Distinct injections give distinct such sets. The incident vertices first give the image of the injection, and agreement of the edge sets on that image would give an automorphism. In particular either of two different injections has a pair absent from the other.

Use a positive trigger $T$ on the array. It is one if any selected role bit of the sentinel cell is high, or if the two bits of any one of the induced pairs in an active cell are both high. Replace the valid middle address by
```math
K+R+U,\qquad U=\begin{cases}4K&T=1,\\[0pt] Z&T=0.\end{cases} \qquad (17)
```
The positive cuts of $U$ are the OR of $T$ with the corresponding cut of $Z$ for thresholds one through $`4K`$. At every stage the sentinel is either enabled or holds a yes word, which is nonempty. Thus $`T=1`$ on both signs for all stage comparisons. The pivot argument is unchanged even with arbitrary unassigned flags.

For occupancy, put all selected flags low except at the output witness cell. Enable that cell with a fixed yes or a fixed no word. Then $`T=0`$ and for either answer $R$ is independent of all unused positions. Consequently every $`w=K,\ldots,4K-1`$ occurs as $`R+Z`$ on both signs. For each sign set $`Z=w-R`$ and complete to total array weight $`4K+p`$ in the additional unused positions. The required added count lies between zero and $`4K+p`$. At this fixed graph weight ignored bits suffice to attain every central layer for any opposed branch words. The order is independent of them. The $`3K`$ consecutive addresses each contain the two keys in order zero then one. There is a fall between each pair of consecutive such addresses.

For instance a law uniform on the yes at each of the first $`3K-1`$ such addresses paired with the no at the next address has zero deficiency in [the mass test (5)](mass.md#the-precise-obstruction-to-this-recount) at capacity $`1/j`$ for $`j\le3K-1`$. Each path needs a different single gap. This last law concerns the placed layer. It is not asserted to defeat all positive tests or to be the independent ballot experiment. The preceding pivot inequality applies directly to that experiment.

All sums above can use binary positive gates for unary threshold counts and the comparisons of a maximum or minimum use OR or AND. There are polynomially many sums of polynomially many polynomially bounded terms. Each cut of the old order costs at most the supplied circuit size. The final address is below $`7K`$ with positive comparisons of twice the address plus the answer. Use [the shared binary readout](https://github.com/amcnamara/research-complexity/blob/8de815fd53e882ff542c7414e50b2aff6591b36c/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-exterior/redesign.md#setting-the-ends-before-preserving-keys). Its only NOT inputs are the bits of that address. This proves polynomial total price and the asserted NOT count on the **whole** K3 cube.

## The cost of retaining the order

Fix any class of programs with a common combination as in (9) of mass $`W=o(n)`$. In this paragraph call that combination $D$ to distinguish it from the addition in (17). Suppose $`E_\sigma`$ is the actual recounted rank on the program, or an integer address for which twice the address plus the answer is nondecreasing in the supplied order. The intervening two-label stretches just proved must be retained. Allow residual change at most $K$ per block, more than $`\lambda a`$ in the stated regime. The argument only needs $`B_\sigma`$ increasing.

Apply the [largest-subtree selection (11)](cover.md#select-a-path-of-programs) on the active blocks, starting with all data low. At any branching position use an alternative block differing from the chosen continuation in some cell. Add exactly the pair of bits of a tree edge of the alternative absent from the chosen tree there. In the chosen prefix the trigger stays zero, even with earlier added pairs. In an extension through the alternative it rises from zero to one. The reserve remains empty. For that extension the old endpoint in (17) was below the entire occupied interval and the new one is above it, so $`E_\sigma`$ increases by at least $`3K-1`$. Thus $D$ increases by at least $`2K-1`$ at this step, regardless of all offset choices. At a position without branching make no change. The total increase cannot exceed $W$.

There are at most $`W/(2K-1)`$ branching positions on the chosen path. Counting the other blocks freely, if $`D_*`$ classes cover all programs then
```math
D_*\ge |\mathcal P|^{a(h_*-W/(2K-1))}. \qquad (18)
```
Indeed each branching block has at most $`|\mathcal P|^a`$ choices and every other active block has one. Here $`W/K=n^{o(1)}`$ as an upper bound, and $`H`$ is at least a fixed power. This is almost the full count of programs on the active blocks. The same proof excludes even a common arbitrary template plus block oscillation at most $`K/2`$ for two different active programs, by comparing their changes at a differing tree edge for the numerical addresses (17) with the $R$ term bounded by $K$.

## Interpretation and checks

Dropping $U$ in (17) is an explicit polynomial redesign which removes the large artificial jumps. On any fixed opposed pair the remaining program addresses span only $`(2m+1)J+1`$ values. Even this can exceed the $J$ available disjoint stages by a growing factor, and the pivot comparison still fails. Neither observation applies to all possible redesigns. In particular the small separate counts on **full** cylinder layers in the question are a stronger supply than small counts on these placements.

Compare [the occupied projection at a single weight](https://github.com/amcnamara/research-complexity/blob/2f582a7cb182b1e644781141e3e1dfca23aa88dd/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-invariants/layer.md) and [the simultaneous reset-weight interval](https://github.com/amcnamara/research-complexity/blob/c6f9cf693756b698312aa3a5f0f115d0d8e4a21c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-selection/strip.md). Those proofs treat the common-rank problem for the native game comparison. Here the construction is a globally exact K3 order from a signed source, with all programs, a charge for every branching prefix and a separate obstruction on the actual ballot draws. It asserts no graph game invariance.

[Noise.lean](Noise.lean) checks the pivot inequality, vote combination, filling capacities, occupied span and the cumulative charges. Lean 4.19.0 at trust zero reports only subsets of `propext`, `Classical.choice` and `Quot.sound`. [noise.py](noise.py) checked all 5,040 and 40,320 permutations at seven and eight roles, 1,343 branching charges at 3,600 positions, 1,495 paired intervals, 66,576 predictions, 264 gate identities and 240 reversed pivots (192 at equal weight). The general constructions and class count are hand arguments.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-redesign
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Noise.lean")
python3 -B "$dir/noise.py"
node graph/github_math.cjs "$dir/noise.md"
```
