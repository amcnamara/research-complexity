# The exact remaining comparison is about a common rank

At native order $V$ write $`N=\binom V2`$, $`R=\log_2 N`$. Consider one integer function $`r(x)\in\{0,\ldots,L-1\}`$ on the full native cube.

* Every cut $`[r(x)\ge t]`$ must have a positive circuit of the specified price. In particular $r$ is increasing.
* For **every** allowed matching projection $`\pi`$ and every value $a$, one positive circuit must be correct on the subset of its image with $`r(x)=a`$. The answer there is native HALF-CLIQUE. Equivalently, by substitution and representative wires, one circuit must give matching on the entire corresponding subset of the flag cube. Behavior at other levels or outside this image is unrestricted.

The rank is common to all projections. The level tests may depend on both the projection and the level. In particular there is no polynomial bound on the number of allowed projections. All gates are binary AND and OR with free wires, constants and sharing.

**Unrestricted characterization.** The four statements in [the amplification result](scale.md), including the requested logarithmic mean gain, are equivalent to existence, eventually at one polynomial price, of such ranks with $`L=O(N/R)`$. One may use exactly $`L=\lfloor N/R\rfloor`$ available values. In the list exclusion one can require even $`J=1`$ at a suitably increased degree.

**Weight characterization.** Requiring in addition that ranks depend only on total native weight, with $`L=O(N/R)`$ and any fixed implied constant, is equivalent to polynomial positive circuits for logarithmic matching bands. The unrestricted common rank question is therefore separated from the local question by **one explicit restriction on the rank**. We do not prove that this restriction is free.

## Ranks exclude lists at the same length

Suppose there are $L$ available values. For a forward component and $`1\le t\le L`$ test
```math
[r\ge t]\lor\left([r\ge t-1]\land C_{\pi,t-1}\right), \qquad (25)
```
where $`C_{\pi,t-1}`$ is the level test. At price three times the rank and level price plus two, (1) and the common index law give
```math
\Pr_{P_i}[r\ge t-1]\le \Pr_{Q_i}[r\ge t]+\epsilon .
```
At the intervening step simply test the common cut at $t$. Thus on a list of length $L$ the probability of rank at least $i$ on $`Q_i`$ is at least $`1-(2i-1)\epsilon`$ by induction. For $`(2L-1)\epsilon\lt1`$ this is impossible at $`i=L`$. This works at $`\epsilon=1/N`$ for every fixed coefficient in $`O(N/R)`$. All these comparisons use the same interior laws. For a larger coefficient than one, [scaling](scale.md#changing-scale-once) converts this ceiling to the other statements. To keep $`J=1`$ at the **exact** length, first obtain the rank at the exact length by the next argument, then reapply (25).

## From absence of a list to one rank

Fix $`2\le L\le N`$, price $s$ and $`0\lt\epsilon\lt1`$. Assume there is no $L$-pair list. We give a rank with $L$ values at price polynomial in $`N,s,1/\epsilon`$. The argument also works if all positions are required to lie in a specified native weight interval, with level correctness restricted to that interval.

Let $`\mathcal C`$ consist of all allowed single-component pairs of native laws with directed gap at most $`\epsilon`$ at price $s$. For each host and projection these are the linear images of a bounded polytope of pairs of flag laws. There are finitely many choices up to names since every flag occurs and a passing host has at most $N$ vertices per shore. We can ignore projections with an empty sign. All tests have finitely many distinct truth tables. The convex hull of $`\mathcal C`$ is precisely the set of allowed mixed forward pairs. If $`\mathcal C`$ is empty use rank zero and the level-separation argument below directly.

Otherwise take $L$ independent **choices of pairs** in this convex hull. This means the feasible set is its Cartesian power. The adversary chooses an intervening index $`1\le i\lt L`$ and positive test $G$ of price $s$, scoring
```math
\mathbb E_{Q_i}G-\mathbb E_{P_{i+1}}G .
```
By compactness and absence of a list the minimum of the maximum is strictly greater than $`\epsilon`$. Finite minimax on the extreme points gives a single mixture of adversary choices with this guarantee for every tuple. Its expected score uses the actual forward laws, since the same $`P_i,Q_i`$ occur in both the set constraints and the payoff.

Sample $`M=\lceil 64(N+1)L^2\epsilon^{-2}\rceil`$ columns independently. Let $`H_i(x)`$ count the samples assigned to link $i$ accepting $x$, and put $`H_0=H_L=0`$. There is a draw on which every $`H_i(x)/M`$ is within $`\epsilon/(4L)`$ of its own mean. Indeed Hoeffding and the union bound give failure probability at most
```math
2L\,2^N\exp\big(-M\epsilon^2/(8L^2)\big)\lt1 .
```
Thus the minimum **unnormalized** total score is positive. Set
```math
a_i=\min_{(P,Q)\in\mathcal C}
\big(\mathbb E_Q H_i-\mathbb E_P H_{i-1}\big),\qquad
p_0=0,\quad p_i=\sum_{j=1}^i a_j .
```
Regrouping by pairs shows that $`p_L`$ equals this minimum. Each term minimizes independently, and a linear minimum over a convex hull equals the minimum on its generators. In particular $`p_L\gt0`$.

Use cuts $`A_i(x)=[H_i(x)\ge p_i]`$, so $`A_0=1`$, $`A_L=0`$. Thresholds round up, with constants outside the count range. Define $r$ by taking the length of the initial run of true cuts starting at $`A_1`$. Its cuts are prefix ANDs. All the cuts together cost at most $`Ms+2M^2+L`$.

No single component from $`\mathcal C`$ can have both signs supported at rank $`i-1`$. Otherwise $`A_{i-1}=1`$ throughout its yes law and $`A_i=0`$ throughout its no law. Hence
```math
\mathbb E_Q H_i-\mathbb E_P H_{i-1}\lt p_i-p_{i-1}=a_i ,
```
a contradiction. This argument excludes **every** hard pair of laws on that rank and projection. It does not assume that conditioning an existing pair preserves its gap.

Fix a projection and rank value. A missing sign admits a constant. Otherwise every pair of laws on those two sign sets has some positive test of price $s$ with drop greater than $`\epsilon`$. Indeed a counterexample can be pulled back to flags since the projection is injective and native wires recover them. As in [the two-set argument (11)](https://github.com/amcnamara/research-complexity/blob/2122ce227e275ee5dab013b1817a2fdf25ddee52/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-middle/gain.md#recovering-positive-separators), minimax on point pairs now yields a test mixture separating **all** such point pairs in mean by more than $`\epsilon`$. Taking $`M`$ samples suffices to separate them strictly by vote count, since $`2^{2N}\exp(-M\epsilon^2/2)\lt1`$. Threshold between the largest no count and smallest yes count. This is a positive circuit of size at most $`Ms+2M^2`$ for this projection and this level. In the empty-$`\mathcal C`$ case apply the same proof on the whole image.

This extends [the alternating-law minimax argument](https://github.com/amcnamara/research-complexity/blob/01c32161baa7157015daa8db9f5464d6f91a59ce/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-ranks/alternation.md#proof). There the row choices are individual signed points. Here only legal **pairs** can be minimized independently, and only intervening tests are in the first game. The second minimax step is what supplies separate local circuits at one common rank. A single positive circuit for the entire native level would be a stronger conclusion.

## When the common rank only uses weight

Suppose first the [matching band assertion](https://github.com/amcnamara/research-complexity/blob/2122ce227e275ee5dab013b1817a2fdf25ddee52/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-middle/gain.md) holds. Pad any projected host to $N$ flags with isolated forced pairs set high to obtain band circuits for $`e=\lfloor c\log_2 N\rfloor`$ consecutive active weights for some fixed $`c\gt0`$. Translation of weight and truncation at the ends are allowed. Take $`r(x)=\lfloor |x|/e\rfloor`$. Its cuts are ordinary weight thresholds. In a level starting at physical weight $b$, read one representative for each flag and count the remaining positions separately, including repetitions and all pins. For every active start $a$, AND the matching band circuit starting there with
```math
[\text{representative weight}\ge a]\land
[\text{remaining weight}\ge b-a].
```
OR over starts zero through the number of flags. On the level every passing term has active weight at most $`a+e-1`$, so no term can falsely accept. For a yes use the actual representative weight. This gives the required polynomial level test for arbitrary multiplicities.

Conversely suppose a weight-dependent rank with at most $`C N/R`$ values works. On the integer interval from $`\lceil N/3\rceil`$ through $`\lfloor 5N/12\rfloor`$ there is a run of at least $`R/(13C)`$ equal ranks eventually. Indeed all ranks are nondecreasing with weight. For a given subcubic matching host with $m$ essential flags on side $h$, use $`V=128m`$ and $`N=\binom V2`$. In the [one-selector projection](https://github.com/amcnamara/research-complexity/blob/2122ce227e275ee5dab013b1817a2fdf25ddee52/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-middle/wires.md) the $m$ leaves see each other just when the corresponding host edges are disjoint, and $`V/2-h-1`$ universal fillers on the main block enforce the threshold. Every flag is read once. The baseline number of ones is at most $`\binom{V/2+m}2\lt N/3-m`$ eventually. The separate block has at least $`V/2-m`$ vertices. Even leaving one vertex isolated there, the baseline plus the number of available pairs there is at least $`2\binom{V/2-m-1}2\gt 5N/12`$ eventually. This block stays below threshold since it has at most $`V/2`$ vertices.

Pin just enough separate edges high to put any desired active start at the first weight of the run. This remains a full-cube projection. Its level test pulls back at the same price and handles a band of at least a fixed positive multiple of $`\log m`$ consecutive weights, truncated when necessary. The price is polynomial in $m$. The [extension to inessential input positions](https://github.com/amcnamara/research-complexity/blob/2122ce227e275ee5dab013b1817a2fdf25ddee52/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-middle/gain.md#recovering-positive-separators) by the fixed cubic restriction is unchanged. This proves the weight characterization.

Consequently the open implication has a precise static form. Given ranks with polynomial positive cuts and polynomial tests separately on every projected level, can one **choose** weight-dependent ranks with those properties, allowing new fixed constants and a new degree? Symmetry under permutations of vertices alone does not give symmetry under all permutations of edges.
