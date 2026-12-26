# Putting actual pivot mass on the intervening ranks

A different exact order closes two loopholes in the [single-swap example](swap.md). Here **every** pair law puts substantial mass on the intervening addresses. And with a common sum of negative predicates, even adaptations after filling the unused positions have a cost. This uses the [alignment by maximum multiplicities](cover.md#allow-unrelated-tests) only when the same predicates really apply on the array.

## Source and conclusion

Assume the given exact polynomial K3 family with $`P=2^q=n^{1-o(1)}=o(n)`$. Take [the independent array (7)](array.md) with $`a=1`$, $`p=m+1`$, $`b=p^3`$, $`H=J=\Theta(n/b)`$. Both $p$ and $H$ grow at least as fixed positive powers of $n$. Assume the placement inequalities there and both ballot labels. Use the [experiment (19)](information.md#experiment). In each trial one cell is current. Earlier cells are high except for their enables, later ones are empty. On a noncollision there are $`T=b-p`$ equally likely choices $`t'=0,\ldots,T-1`$ for the unused high count of the current cell. A fixed reserve avoiding the measured injection suffices for the elementary count below.

Define
```math
G=\lfloor P/H\rfloor,\quad D=\lfloor G/\lceil\log_2 p\rceil\rfloor,\quad
C=2m+1,\quad d=D-2C-1. \qquad (27)
```
Then $`G=p^{3-o(1)}=o(T)`$, $`D=o(G)`$, $`d\sim D`$, $`C=o(D)`$, and $`HG\sim P`$. The conclusions below are for sufficiently large dimensions.

* There is a globally exact polynomial K3 circuit with at most $`q+O(1)`$ NOTs. For every program, opposed pair and central layer, recounting even a single program's pivot scores over the cells requires $`\Theta(P)`$ runs, also after discarding any vanishing mass on the two signs. The pair law is arbitrary.
* Allow a different retained list per cell. For a typical trial the rank still rises by at least $`(1-o(1))D`$ between endpoints, if the discarded mass tends to zero. Predicting these changes by an increasing $`U_V`$ of range $`W=o(n)`$ in (19), with vanishing error and no comparable loss on the extra term, costs at least $`(2-o(1))H\log_2 p`$ bits of mutual information. The same lower bound holds for whole-array domination even with arbitrary increasing extra terms.
* Allow the local lists to change even with $`t'`$ and the remaining filling. For negative predicates that are suffixes of the supplied order on the whole array, a common envelope paying the maximum multiplicities still costs $`\Omega(H\log p)`$ bits under the weight condition below. This includes the case of unrelated positive counters under a hard law.

These are restrictions on converting a given order. None bounds the power of arbitrary new predicates for the target.

## A positive counter for unused bits

Use [the pin layer, clamped ranks and word cost](noise.md#ordering-every-pivot-incorrectly) with the same $`r_0,r_1`$ and $`\rho(x)=2|x|+1-g(x)`$. Denote by $`t_i`$ the number of ones in the $T$ unused positions of cell $i$ and put $`Z_i=\lfloor Gt_i/T\rfloor`$. These positions are specified by the decoded pins. With $`K=2P+H(C+D+G)=O(P)`$, the address on a valid program is
```math
K+r_0+r_1+\sum_{i=1}^H \left(\rho(x_i)+D e_i+Z_i\right). \qquad (28)
```
Here $`e_i`$ is the enable. Each added term has polynomial positive cuts on the pin layer. Use thresholds of the unused-position count for $`Z_i`$. Add them to both the plain and answer-incremented sums as in (17). Use ranges $`[0,K-1]`$, $`[K,2K-1]`$, $`[2K,3K-1]`$ for below, at and above the pin layer. The old clamped-to-zero-ignored source handles invalid and outside cases as before. The address is always below $`3K`$. Thus the same full-cube readout has $`\lceil\log_2(3K)\rceil`$ NOTs with actual input bits the address in order. No positive bands are assumed.

## Paired occupancy and deletion

Fix the program, cell and all choices through the independent reserve, avoiding collision. Subtract the constant contribution of the other cells and branch terms including the overall offset. For a pair $`y,n'`$ write $`z=\lfloor Gt'/T\rfloor`$. The relative addresses at the start, yes pivot and no pivot (also the end) are
```math
s=z+\rho(y),\qquad y_*=D+z+\rho(y),\qquad e=D+z+\rho(n'). \qquad (29)
```
Their answers are zero, one, zero. The value $z$ ranges over $`0,\ldots,G-1`$ with atom probabilities between $`\alpha=\lfloor T/G\rfloor/T`$ and $`\beta=\lceil T/G\rceil/T`$, both asymptotic to $`1/G`$.

At **every** relative address $`D+C+k`$ for $`0\le k\lt G-C`$, each pivot sign has mass at least $`\alpha`$. Indeed for each word with contribution $r$ choose $`z=k+C-r`$. The uniform filler count is independent of the pair. This works for every pair law, including a single pair. The common offsets increase by $`G+2m-1`$ from one current cell to the next, since the earlier word is full but disabled and the later word empty. Thus these occupied intervals are disjoint. All words can be compensated by ignored prefixes to the same central layer without changing the order.

With one common list, every missing two-label address costs at least $`\alpha/H`$ in the sum of omitted pivot probabilities for a uniform cell. Here use any fixed legal reserve per cell and all fills, with no collision aborts. The surviving two-label addresses force a fall between each consecutive pair of them. Even total omission at most $`1-\epsilon`$, $`\epsilon\gt0`$ fixed, leaves at least $`(\epsilon-o(1))HG`$ runs. This proves the first conclusion and shows that the count comes from actual placed pivots, without any unused levels.

## Separate lists and the cost at the endpoints

Now use the random conditional reserve in (19). For each noncollision allow **any** retained score list chosen before $`t'`$ and the fills, even depending on the entire program, description, cell and reserve. Include its randomness before $`t'`$. Let $`\mu`$ be the sum of omitted yes and no probabilities, averaged with collisions contributing zero. Let $E$ count the retained descents through the given score, defined on all array words as in [the mass comparison](mass.md#a-sufficient-condition-with-losses). Extra retained scores are harmless. A missing address means at least one of its two keys is absent.

For $`z\ge D`$ use the window of $d$ indices
```math
z-D+C+1\le k\lt z-C . \qquad (30)
```
Every interval $`[D+k,D+k+C]`$ for these indices lies strictly between $s$ and $e$ in (29). If $L_z$ of their paired addresses are missing then
```math
E(X^+)-E(X^-)\ge d-1-L_z . \qquad (31)
```
The remaining addresses force this many distinct falls. The same lower bound applies to any integer rank with the retained keys in order and both labels distinguished by the score twice the rank plus the answer.

Each missing index costs at least $`\alpha`$ in conditional discarded mass. It appears in (30) for at most $d$ different $z$. Hence, assigning zero to $`L_z`$ on collisions or $`z\lt D`$,
```math
\mathbb E L_z/d\le (\beta/\alpha)\mu,\qquad
\Pr[\text{noncollision and }z\lt D]\le D\beta=o(1). \qquad (32)
```
In particular if $`\mu=o(1)`$ the claimed rank increase holds except on vanishing probability, counting collisions as exempt.

The following quantitative test uses $`U=U_V`$ of (19). Put $`X^\cup=X^-\lor X^+`$. On noncollisions define
```math
\tau=\mathbb E\left[e_2+\min\left(1,\frac{(B(X^-)-B(X^+))_+}{d}\right)\right],
```
again averaging with zero on collisions. Here $`e_2`$ is the sum of the two endpoint errors with the prescribed offset and tolerance $`1/8`$. Alternatively suppose $`U=E+B`$ up to an additive constant on the whole array with $B$ increasing. Then set $`\tau=0`$ regardless of the size of $B$, because $`X^-\le X^\cup`$ and $`X^+\le X^\cup`$ give
$`U(X^\cup)-U(X^-)\ge E(X^+)-E(X^-)`$.
An additional residual of oscillation $r$ on the block simply adds $`r/d`$ to this alternative charge.

Mark collisions with probability one and otherwise mark with probability
```math
\min\left(1,\frac{U(X^\cup)-U(X^-)}d\right).
```
By (31)–(32) its actual probability is at least
$`1-D\beta-(\beta/\alpha)\mu-\tau-5/(4d)`$.
Indeed when the endpoint tests pass, the offset cancels and they lose at most $`1/4`$ before accounting for the decrease of $B$.

Use [independent resampling](information.md#comparison-after-independent-resampling), appending the pair with the same law on both sides. The mark uses only the observable setup and this pair. The replacement and enable together add at most $p$ positions in going from the start to the union. For unrestricted injections avoiding the reserve and fixed words the two subset marginals are uniform on the unreserved positions at sizes $`t'+|y|`$ and $`t'+1+|y\lor n'|`$. Thus [the union sweep (24)](swap.md#the-lower-bound) with length at most $p$ yields comparison probability at most
```math
z_c=\frac{2p}b+\frac{2pcW}{dH(b-p)} \quad\text{with }c=1 . \qquad (33)
```
Here the two factors of two allow conditioning on good injections, and $c$ allows a smaller payment $`d/c`$ below. The same binary information inequality gives, when $`z_1\lt1`$,
```math
\frac{I(\Sigma;V)}H
\ge \left(1-D\beta-\frac{\beta}{\alpha}\mu-\tau-\frac5{4d}\right)
\log_2(1/z_1)-1 . \qquad (34)
```
As $`W=o(n)`$ and $`Hd\sim P/\lceil\log_2 p\rceil`$, we have $`z_1=p^{-2+o(1)}`$. This proves the second conclusion and gives a logarithmic bound even if $`\mu+\tau`$ stays a fixed distance below one.

## Even lists chosen after filling can cost information

Allow each classifier $`A-E`$ to be chosen after **all** filling choices but before drawing the pair. Require margin at least one on yes and at most zero on no, allowing total probability $`\nu`$ of failed tests summed over the two signs, averaged as in (32). Count omitted labels as failures. Put $`c=2\ell-1`$ for an interval of $`\ell`$ weights starting at $l$.

Require $E$ to be a nonnegative combination of Boolean upper suffixes of (28) with the answer, as functions on the **whole program array**. Require the same $`U_V`$ for all the trials with a given description. At each fixed program, current cell and reserve it must include these predicates with at least their maximum coefficients across the filling choices and classifiers used, plus any increasing remainder. It is enough to meet this condition on choices of positive probability. Use finite choices, or essential upper bounds. No common decomposition of $U$ between different programs is needed. It is the function on the array that is shared.

Suppose there is a coupling of the yes and no marginals at each fixed setup for which
```math
|y|\le |n'|,\qquad A(Y)\le A(N)
```
except on probability $`\xi`$, where $`Y,N`$ are the two pivot arrays. Two cases where this applies are useful.

* If $A$ is increasing in the same score, take $`\xi`$ to be the largest yes-minus-no gap of a weight threshold, including constants. Indeed the weight coupling follows from forward transport without congestion, now allowing equality. On ordered weights (29) gives the required score order. This includes the same-weight swap, with $`\xi=0`$.
* For an **unrelated** increasing integer $`A\in[0,L]`$ with positive cuts at cost $s$, use a hard law at gap $`\xi`$ for positive tests of cost $`(L+1)(s+2m^2+4)`$. Every upper set of the pair $`(A,|x|)`$ is tested by an OR over thresholds of $A$, each combined with one weight threshold, after fixing all other positions. Thus [the common coupling argument](information.md#one-common-comparison-of-four-quantities) applies. Failure of the exact positive price (3) at this test cost supplies one such law for **all** choices. This case makes no assumption about an ordering of the positive predicates.

Fix a noncollision through the reserve. Call an index $`0\le k\lt G`$ covered if at some filling with $`z=k`$ a permitted classifier has a pair of correctly classified ordered witnesses satisfying both comparisons. A failure to cover forces the sum of conditional classification errors plus $`\xi`$ to be at least one throughout those fillings. Thus the expected number of uncovered indices, counted as zero on collisions, is at most $`(\nu+\xi)/\alpha`$.

For each covered $k$ in (30), choose one such pair. The margin and comparison of $A$ force $`E(N)-E(Y)\ge1`$. The predicates paying for this rise switch within the interval with endpoints
```math
2(D+k+2|y|)+1,\quad 2(D+k+2|n'|+1)
```
in the relative score. The array offset is the same for all these choices. One predicate can switch for at most $c$ different $k$, since two such indices differ by at most $`2(\ell-1)`$. All the switches lie strictly between the **current** start and end addresses by (30), even when these witnesses use different pairs and fills. The common sum therefore rises from the start to the union by at least the number of covered indices in (30) divided by $c$. The positive remainder cannot reduce this rise.

Repeat the mark argument using $`d/c`$ instead of $d$. The uncovered positions pay as in (32). We obtain
```math
\frac{I(\Sigma;V)}H\ge
\left(1-D\beta-\frac{\beta}{\alpha}(\nu+\xi)\right)\log_2(1/z_c)-1 .
\qquad (35)
```
Since $`c\le 2p`$ we have $`z_c\le p^{-1+o(1)}`$. This gives the claimed cost when $`\nu+\xi`$ stays bounded away from one, even at a fixed weight where the cut overlap is just one.

The [maximum multiplicity rule](cover.md#allow-unrelated-tests) is essential here. Separate small totals per filling need not provide the common sum. A predicate that agrees with the suffix only on one filling need not switch on the same interval elsewhere. The [single-edge relabelling estimate](https://github.com/amcnamara/research-complexity/blob/cd903bc313005e0f04fed9c24720b74d6f6834fd/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/reports/2026-12-26-175218-hour-08.md#removing-the-endpoint-loss-on-a-single-weight) also does not apply. The negative comparisons here can inspect enables, the unused count and many data positions of one cell. Independent vertex permutations would not supply its observation hypothesis.

## Limits and checks

Omitting scores saves one vote per lost label in [the earlier sufficient test](mass.md#a-sufficient-condition-with-losses). Here the near-linear obstruction survives even on an actual-law list on the program. Equation (34) also gives the scale of extra **decrease** needed to escape via one-sided endpoint tests. Equation (35) covers adaptation with supplied negative suffixes and maximum multiplicities. Neither excludes a new negative predicate depending on a different feature of the input. Resetting (28) by deleting the filler and enable terms is itself cheap. It leaves the adverse ordering of equal-weight pivots from $`\rho`$.

[Filled.lean](Filled.lean) checks the window inclusions and lengths, the inverse count, existence of occupied addresses, the surviving-rank inequality, the cut overlap and the endpoint charge. Lean 4.19.0 at trust zero reports only subsets of `propext`, `Classical.choice` and `Quot.sound`. [filled.py](filled.py) checked 44,308 windows with 48,919 retained falls after removing 18,634 scores, 556 sharp overlap bounds and 66,258 maximum-coefficient comparisons. The circuit construction, probabilistic implications and scaling are hand arguments.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-redesign
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Filled.lean")
python3 -B "$dir/filled.py"
node graph/github_math.cjs "$dir/filled.md"
```
