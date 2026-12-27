# Five simultaneous readings and the role of a shared positive table

**ORACLE · candidate hand proof for [locality](../../../../../../OBLIGATIONS.md).** This strengthens the [four-reading argument](four.md). Use $`N=2^n`$, $`s=n^2`$, $`B=\Theta(n^4\log n)`$, $`L=N/B`$ and binary logs. The set $Y$ consists of truth tables computed at their addresses with at most $s$ paid binary AND and OR, unary NOT and constant gates. Inputs, output designation and fanout are free. Write $`\Lambda=\log |Y|=O(n^2\log n)`$ by gate descriptions.

Suppose $`Q=O(L)`$ fixed one-bit readers of at most $B$ raw positions each, followed by arbitrary free decoding of just their answers, decide membership on every table. The reader functions may be different and arbitrary. All read simultaneously with no preprocessing.

**Claim.** All but $`o(N)`$ positions occur at **five or more distinct readers**. In particular for raw pins $W$ counted with repeats,
```math
 W\ge (5-o(1))N,\qquad Q\ge(5-o(1))L. \qquad (6)
```
The proof uses two consequences of exactness. A sparse change at a cheap background can be tested by forcing a witness to have minimum size exactly $s$. A large change can be tested by dimension at a single positive background. For the latter, the common background has to be cheap and sufficiently random on each individual support.

## Grouping and separating positions

Suppose at least $`\epsilon N`$ positions have at most four readers along a subsequence, for some fixed $`\epsilon\gt0`$. Collapse repeated pins within a reader. As in [the padding for three](four.md), use at most $`4\lceil L\rceil`$ extra dummy readers of arity at most $B$ to give each of these positions exactly four distinct readers. Write $`q\le CL`$ for the padded count, with fixed $`C\ge1`$.

For the proof we can group disjoint sets of readers together and observe the tuple of their answers. Their support is the union of their input sets. We retain a positive density of candidate positions, passing to subsequences if needed. Start with singleton groups. For a pair of groups its multiplicity is the number of retained positions meeting both groups.

**Reduction.** If a positive density of positions meet pairs of multiplicity at least $`\gamma B`$ for a fixed $`\gamma\gt0`$, assign one such pair to each. The graph of such pairs has bounded degree, since each group has support at most $`4B`$ and each position meets at most four groups. Greedily partition the edges into boundedly many matchings. One matching retains a positive density of assignments. Mark groups independently with probability one half. Keep assignments whose chosen pair is marked and whose other incident groups are unmarked. Fix marks retaining at least one sixteenth. Merge only the retained matched pairs. At each retained position just one merge occurs. Each of its four original readers is in one of the resulting incident groups, with no extra member in any of them. This last property holds inductively since both merged groups were incident to that position.

Stop at two groups per position, or when for every fixed $`\gamma\gt0`$ the affected positions number $`o(N)`$. In the latter case discard $`o(N)`$ positions so the maximum pair multiplicity is $`o(B)`$. Indeed for successive thresholds $`B/j`$ wait until at most $`N/j`$ positions are affected, and let $j$ increase sufficiently slowly. One of these cases is obtained by at most two mergers per position. Write $t$ for the common number of incident groups. With $`t=4`$ all are singletons. With $`t=3`$ just one is a pair.

Now use [the sibling separation in the first argument](four.md#a-domain-on-which-one-small-collision-suffices) on group supports. Erase three address bits $`I=\{y,u,v\}`$, writing $x$ for the projection. For uniform $I$ the expected number of incidences having a sibling in the same group support is at most $`3qB\log(4B)/n=o(N)`$ by the entropy argument there. Fix a good triple and discard these positions. Discard also fibers containing a position incident to more than a sufficiently large constant $H$ groups, losing at most $`8CN/H`$ positions. Take a common half for $v$. Mark groups independently with probability one half and require the candidate's groups marked and all its siblings' groups unmarked. This retains at least a $`2^{-4-7H}`$ fraction for some choice. Denote the resulting set by $S$, with $`|S|\ge\alpha N`$ for a fixed $`\alpha\gt0`$. No member of $S$ has a sibling **anywhere** in the union of supports of groups incident to $S$. Projections of $S$ are distinct.

Let $X$ be any background given by a circuit of size at most $`s/2`$ on $x$ only. For a set $P$ write $`X^P`$ for toggling those positions, and $F$ for the full observation. For every fixed $k$, uniformly in these backgrounds, exactness implies
```math
 P,P'\subseteq S,\quad |P|,|P'|\le kn,\quad
 F(X^P)=F(X^{P'})\quad\Longrightarrow\quad P=P'. \qquad (7)
```
Use the [same exact threshold extension](four.md#a-domain-on-which-one-small-collision-suffices) on the union of supports touched by the difference. In that proof take the prescribed function $D$ to be $X$ XOR the indicator of projected toggles in $P$. No other prescribed bit changes by sibling separation. The indicator costs $`o(s)`$ by the chunk count there. The fresh cylinder, input substitutions and final restriction of $v$ work unchanged. This uses the [MERGE saturation argument](../mag-merge-feedback/feedback.md#an-exact-size-witness-with-one-unused-input).

If $`t=2`$, make an edge per position between its two groups. Take a bipartite cut keeping at least half the edges. Order the readers of each group and retain a most frequent pair of singleton response vectors on the two sides, including the lengths in the label. There are boundedly many labels. The $`\Omega(N)`$ remaining edges on at most $q$ vertices give an even cycle of length at most $`2n+2`$, as in [the frequent-pair argument](four.md#frequent-reader-pairs). Its two alternations violate (7) at zero. We are left with $`t=3,4`$ and maximum pair multiplicity $`o(B)`$.

## Independent erasures at a fixed cheap background

Fix a constant $R$. For a position $`i\in S`$ call a singleton group $c$ incident to it erasable if there is a witness $`P_{ic}`$ of at most $R$ positions of $`S\setminus\{i\}`$ such that

* each witness position meets $c$ and **no other** group of $i$,
* the answer of $c$ agrees at $`X^{P_{ic}}`$ and $`X^{P_{ic}\cup\{i\}}`$.

Let $`E_i(X)`$ mean at least $`t-2`$ such erasures exist. We will show, uniformly for the backgrounds of (7),
```math
 \#\{i\in S:E_i(X)\}=o(N). \qquad (8)
```
Suppose otherwise and choose one background per counterexample, $`t-2`$ erasures per eligible position and their witnesses. Randomly give each group one role among left, right, $`t-2`$ red roles and neutral. Require the two retained groups in a fixed order to be left and right, and the chosen erasures to take their respective red roles. Require every other group of any witness position to be neutral. The roles are consistent at each candidate by the witness requirement. Only boundedly many choices are imposed, so some assignment leaves $`\Omega(N)`$ candidates.

Each candidate makes an edge between its left and right groups. Its color in each red role is the corresponding group identity. Retain a largest label class, labeling by the ordered answer vectors of all its incident groups on $`X^{\{i\}}`$, in role order and including their lengths. The label space is bounded. Every color occurs on at most $B$ edges in its role.

**Cycle test.** It suffices to have a simple cycle of length at most $`2n`$, allowing parallel edges as a cycle of length two, on which equal colors in the same role occur only on adjacent edges. Compare the two alternations of that cycle. For a color appearing just once, toggle its witness on both tables. For a color appearing twice, omit its witnesses on both tables. These are the only possibilities, since the graph is bipartite. At a left or right group the two tables give the two singleton comparisons on adjacent edges, equal by the labels. The same holds at a repeated red group since its two edges are adjacent. At a once-used red group the two alternatives agree by erasure. No witness interferes with any other comparison since its remaining groups are neutral. All other groups see identical inputs on the two tables. Thus (7) fails with at most $`2n(1+2R)`$ toggles per table. In particular the graph has no parallel edges.

**Nonadjacent repeats.** Peel to minimum degree $`d=\Omega(B)`$ as in [the earlier trace proof](four.md#two-short-cycles-with-distinct-colors). For each red role separately use its normalized matrices $`M_c`$, their sum $M$ and the moments $`T_r`$ of that proof. The graph is now simple. With $D$ its degree diagonal, $`P_c=D^{-1/2}M_c D^{1/2}`$ and $`P=\sum_c P_c`$, the matrix $P$ is stochastic. We have
```math
 \sum_c M_c^2\preceq I,\qquad
 \sum_c M_c M^2 M_c\preceq(2B/d^2) I . \qquad (9)
```
Indeed $`\sum_c P_c^2`$ has row sums at most one. Every entry of $P$ and hence $`P^2`$ is at most $`1/d`$ by simplicity. The sum of entries of $`P_c`$ is at most $`2B/d`$ by the global color bound. Thus each coordinate of $`P^2P_c\mathbf 1`$ is at most $`2B/d^2`$. Multiply by $`P_c`$ and sum over $c$ to bound the row sums of $`\sum_c P_c P^2 P_c`$. Similarity to the symmetric matrices gives (9).

For two cyclically nonadjacent steps of a closed walk of length $`2n`$ the equal-color weight is
```math
 \sum_c\mathop{\mathrm{tr}}(M_c M^a M_c M^b)
 \le \frac{\sqrt{2B}}{d}\,T_{2n-4},
 \qquad a,b\ge1,\quad a+b=2n-2 . \qquad (10)
```
In an orthonormal eigenbasis of $M$ with eigenvalues $`\mu_i`$, expand the trace as in (4). Bound the absolute product of eigenvalue powers by $`|\mu_i\mu_j|`$ times the weighted arithmetic mean of $`|\mu_i|^{2n-4}`$ and $`|\mu_j|^{2n-4}`$ with weights proportional to $`a-1,b-1`$. For each fixed $i$ the sum over $`c,j`$ of squared transformed entries $`(M_c)_{ij}^2`$ times $`|\mu_i\mu_j|`$ is at most $`\sqrt{2B}/d`$. Use $`|\mu_i|\le1`$ and Cauchy–Schwarz with the two diagonal bounds in (9). The same applies with $j$ fixed.

Since $`T_{2n-4}\le 4T_{2n}`$ by Hölder and $`q\le2^n`$, the total excluded fraction over step pairs and the at most two red roles is $`O(n^2/\sqrt B)=o(1)`$. We must also exclude adjacent backtracks. In a simple graph their weight for a prescribed consecutive pair is $`\sum_i(M^2)_{ii}(M^{2n-2})_{ii}\le T_{2n-2}/d`$, since $`(P^2)_{ii}\le1/d`$. All $`2n`$ such exclusions cost $`o(T_{2n})`$. A shortest closed segment of a surviving walk gives a simple cycle with the required property. Adjacency inherited from the walk stays adjacency on the cycle. This proves (8).

## Sampling one inexpensive background

Choose a sufficiently large **constant** $K$ below and use $`R=100K`$ in (8). Activate projected addresses independently with probability $`p\in[K/B,2K/B]`$ in an ideal experiment. Put independent fair bits on the active addresses and zeros elsewhere, making the background $X$ constant on each projection fiber. Let $A$ be the active members of $S$.

We use an actual experiment supported entirely on backgrounds of cost at most $`s/2`$. On any fixed set of at most $`16B`$ distinct projections, the joint law of activation and labels is within $`o(1/B)`$ in total variation of the ideal law. Only these local comparisons of probabilities are used. Here are explicit details.

Hash $x$ by a uniform binary linear map into $`m=\lceil 6\log B\rceil`$ bits. The chance of any collision on the given set is $`O(B^2 2^{-m})`$. On those keys use two independent polynomials of degree less than $`l=\lceil\log B\rceil`$ with uniform independent coefficients over the field of order $`2^m`$. The first value in binary order is tested against a fixed threshold chosen to give an allowed $p$. Use one coordinate of the second value for the bit when active. Set the bit to zero otherwise. For fixed choices these operations use $`O(nm+l m^2)`$ paid gates, by binary parity trees, polynomial evaluation by successive multiply-adds and fixed polynomial-basis multiplication followed by linear reduction. XOR costs at most four ordinary gates. This is $`o(s)`$.

Conditional on any injective keys on the given set, Vandermonde interpolation gives independence on any $l$ of them. To see the total variation estimate, let $u$ be the set size. For a specified active subset of size $`j\lt l`$ with specified labels, exclude activity on the remaining keys by inclusion-exclusion. The consecutive truncations of orders $`l-j-1`$ and $`l-j`$ bound both probabilities and differ by at most $`(p/2)^j\binom{u-j}{l-j}p^{l-j}`$. Summing over all such patterns and bounding the two tails of at least $l$ activations gives total error at most
```math
 O(B^2 2^{-m})+(2^l+2)\binom{u}{l}p^l=o(1/B).
```
Indeed $`up\le32K`$ is bounded. For $`u\lt l`$ the conditional laws already agree.

**Transferring (8).** The event $`E_i(X)`$ depends on at most $`16B`$ projections in the incident supports. It is invariant under changing the projected value at $i$, since no sibling occurs there and toggling $i$ just exchanges the sides of each equality. Thus it is independent of activation at $i$ in the ideal experiment. Here and below expectation without qualification is for the actual inexpensive experiment. With $`\Pr`$ for that law,
```math
 \mathbb E\#\{i\in A:E_i(X)\}
 \le p\sum_{i\in S}\Pr[E_i(X)]+o(N/B)=o(L). \qquad (11)
```
The last step uses (8) on **every actual background**. It would be insufficient to know that few positions are erasable on average while assuming that positions active on the same background were sampled independently of that fact.

Call an active position bad if (11) counts it, if another active member of $S$ meets two of its incident groups, or if some incident group contains more than $R$ members of $A$. Write $b$ for their number. Conditional on activation at $i$ in the ideal experiment, the second event has probability $`o(B)p=o(1)`$ by the maximum pair multiplicity. For each incident group the other active members have mean at most $`8K`$. The probability of at least $R$ others is at most $`(8eK/R)^R`$ by a union bound over subsets of size $R$. Transferring the local events back gives
```math
 \mathbb E|A|\ge \alpha K L-o(L),\qquad
 \mathbb E b\le 8K L(8e/100)^{100K}+o(L). \qquad (12)
```

## Only one nonlinear group per surviving position

At a group $g$ freeze the inputs outside $`A_g`$, the members of $A$ there, at their values in $X$. In a singleton group call a position of $`A_g`$ additive if flipping it changes the answer **at every filling** of $`A_g`$. Then on this cube the output is the XOR of all additive bits and a Boolean function of the rest. This follows by flipping the additive bits from zero in sequence. Write $`U_g`$ for the remaining positions. For a two-reader group declare $`U_g=A_g`$ and use its entire two-bit output function. Call these residual functions $`h_g`$.

A nonbad position $i$ lies in at most one $`U_g`$. Indeed, in every singleton where it is nonadditive there is a filling of the other active inputs on which it can be flipped invisibly. The toggles from $X$ to that filling witness erasure. There are at most $R$ of them, and each meets only this one among the groups of $i$. For $`t=4`$ two such singletons would give $`E_i(X)`$. For $`t=3`$ even one such singleton suffices, and the paired group already counts as one residual group. This explains the need for (11).

**Flats in a color class.** Fix any dimension $d_0$ and tolerance $`\eta\gt0`$. For all $`u\ge u_0(d_0,\eta)`$ and every function on $`\mathbb F_2^u`$ with at most four values, all but an $`\eta`$ fraction of points belong to an affine subspace of dimension $d_0$ through the point on which the function is constant. Indeed each color's exceptional set contains no such subspace. Every set of density at least $`\eta/4`$ contains one for large enough $u$. To see this, start with that set and repeatedly intersect the current set with a translate by a direction outside the span of the previous directions. At density $`\rho`$ the mean intersection density over all translations is $`\rho^2`$. The forbidden span occupies at most $`2^{d_0-u}`$ of the directions, so we may retain density at least $`\rho^2/2`$ at each of the fixed number of steps for large enough $u$. The intersection remains invariant under the accumulated span and is nonempty at the end.

Conditional in the ideal experiment on the activations at a particular group and the labels outside $`A_g`$ there, the bits on $`A_g`$ are uniform and independent. This uses the sibling separation, including for labels outside $S$. The set $`U_g`$ and function $`h_g`$ are already determined under the conditioning. Thus the expected number of groups with $`u_0\le |U_g|\le R`$ for which $`X|_{U_g}`$ lacks the stated flat for $`h_g`$ is at most $`(\eta+o(1))q`$ in the actual experiment. We never condition this estimate on other groups passing their tests.

**One common affine space.** Discard all bad positions. Discard also all positions of any residual set $`U_g`$ that contains a bad position, has size below $`u_0`$ or lacks the indicated flat. Groups with $`|A_g|\gt R`$ have only bad active positions. Otherwise the additional loss due to a bad position is at most $`4R`$ per bad position. If $M$ positions survive, then
```math
 \mathbb E M\ge
 \alpha KL-(1+4R)\,8KL(8e/100)^{100K}
 -u_0CL-R(\eta+o(1))CL-o(L). \qquad (13)
```
Take $`d_0=\lceil1000(C+1)/\alpha\rceil`$, $`\eta=\alpha/(10000(C+1))`$, then fix $`u_0\ge d_0`$ and finally $K$ large enough that $`R\ge u_0`$ and the lower bound exceeds $`\alpha KL/2`$ for large $n$. These are constants. Some actual $X$ with its activations attains this many survivors.

Each surviving residual set remains whole and they are pairwise disjoint, since their positions belong to at most one residual set. On each take the flat through the actual word. Leave the other surviving bits free and keep everything else at $X$. This gives one affine space through $X$ of dimension at least
```math
 M d_0/R\ge \alpha d_0 L/200\gt q+\Lambda .
```
On it each residual function is fixed. All remaining effects on the answers are additive, even when the same position contributes to several other readers. Imposing the at most $q$ linear equations that the answer string equal its value at $X$ leaves more than $`2^\Lambda`$ tables. All would be accepted since $`X\in Y`$. This contradicts the count and proves (6).

## What is still missing

At degree five with five separate readers the cycle test would need three erasures. Excluding three leaves **two** possible residual functions per active position. Even if each separately has many flats through the actual word, these may overlap on inputs. The direct product step in (13) requires disjoint residual sets. The proof gives no universal impossibility for $`Q=O(L)`$ and no construction at five. The [supervisor's menu estimate](../../reports/2026-12-27-105444-menu.md) concerns several choices of earlier tests. The present proof uses a single fixed tuple at all local perturbations and at the large affine restriction.
