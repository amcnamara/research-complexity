# Signed combinations of copies with disjoint changes

ADVERSARY · [transfer](../../../../../../OBLIGATIONS.md) · author candidate. The [fractional copies](../cc-adversary-canonical/fields.md) at `040aa28b0dd568ca367edad2baab4edc6623bdeb` have the forbidden decoding, each using a different group of edge fields. Even **unbounded** signed coefficients on those points together with genuine neighbors cannot in general recover the forbidden bits. The escape below is one common refinement of the cube itself. It works for all sections and cuts chosen **after** the refinement, including changes of which fields form a group, which genuine preimages are used, and which copies of a decoding are taken. There is a per-bit restriction on the genuine neighbors.

## Statement

Take the [whole signed grid](../../../../MODEL.md#the-registered-test) with $N$ raw bits. For each integer $h\ge1$ there is an explicit lift of the entire cube with $`O(N^3 h^2)`$ inequalities with the following property. Take a forbidden word $y$ and any finite collection of feasible lifted points, called copies, with projections $`z_j`$ decoding to the array of $y$ and distinct from $y$. Try an affine combination of these preimages with coefficients $`b_j`$ and of any genuine preimages with coefficients $`a_x`$. Coalesce identical genuine words for counting. Assume the combination is feasible with raw projection $v$.

For every bit $i$ suppose one can orient the signs by $`e_i\in\{-1,1\}`$ such that

* $`e_i b_j\ge0`$ for each copy that moves bit $i$ away from $`y_i`$,
* at most $h$ distinct genuine words disagree there and have $`e_i a_x\lt0`$.

Disjoint supports suffice for the first assumption. It also allows arbitrary overlap within a sign. For the second assumption one can simply bound the number of neighboring words **per differing bit**, irrespective of sign. There is no bound on the number of terms of the other sign. In particular the tests allow **all** genuine one-bit neighbors at once already with $h=1$.

Then $`v\ne y`$. More precisely, let $`\delta=\|v-y\|_1`$, let each copy be at bit one-norm distance at least $`\eta\gt0`$ from $y$, and choose any affine reading $L$ nonnegative on genuine words, negative at $y$ and constant across the copies and $y$. Write $`M=\|\nabla L\|_\infty/(-L(y))`$ in raw coordinates. Then
```math
     \sum_x |a_x|\le 3M\delta,\qquad
     \delta\ge\frac{\eta}{3(1+(N+\eta)M)}.                           \qquad (1)
```
Use a negative entry or a violated homogeneous cut. The latter after multiplying by $r(r-1)$ uses edge coefficients $`2-r(u+v)+r(r-1)uv`$ for membership bits $u,v$. Thus $`M\le r^2 2^w`$ for field width $w$, by integrality. The proof does not require a unique violated cut. For (12) of the cited construction one marked digit disagrees with $y$ at every summand, so $\eta=1$ works. The claim about exact reachability needs no prescribed separation of the copies from $y$.

This is a restriction on one way of forcing feasibility. The lift used for protection **includes** $y$. It does not separate the grid. It can accompany any other lift or exact nonnegative payment and makes no change to its projection or shift, including arbitrarily tiny positive shifts. For the observation test of [the criterion](../cc-adversary-canonical/criterion.md) at `698b34f3469531f467ef6c76fd45b7273eb7938b` take the new physical slacks as additional readings. Every affine combination satisfying them is a point of this lift. Copies can themselves be signed combinations if their individual slacks are nonnegative.

## Common readings

Choose a prime $`2Nh\le q\le4Nh`$. For each $`t\in\mathbb F_q`$ use the label
```math
                  g_t(x)=\sum_{i=0}^{N-1}x_i t^i\bmod q .
```
A word and any list of at most $h$ other words have different labels from one another in the following sense. At least half the maps isolate the given word from the whole list, by at most $N-1$ roots per nonzero difference. Other words need not be isolated from each other.

As in [the earlier flow](../cc-adversary-canonical/spread.md#splitting-the-readings-among-symbols) at `ed0bd388bee39fe28d9021306710b0b7e8ab0cf8`, use a unit flow for each $t$ through the $N$ layers of additions starting at zero, with the one-arc total at each bit equal to its raw value. Require nonnegative arcs. Denote the terminal probabilities by $`p_{t,u}`$. For every raw bit $i$ split each terminal probability into two nonnegative parts indexed by the two values of that bit. Require the sum over labels of the one parts to equal the raw bit. This costs at most $`4Nq^2+2N`$ inequalities including cube bounds. True distributions on words give feasible flows and splits everywhere in the cube. At a binary input they are forced by the equations. The system uses unit coefficients, and trial division, modular powers and the displayed tables take polynomial bit work in $N,h$. A nonuniform version costs $`O(N^2 h^2)`$ by taking the random maps of the earlier flow with collision fraction at most $1/(2h)$. The same proof needs only the isolation property.

## Why the signs cannot cancel

For any cube point $z$ write $`m_i(z)=|z_i-y_i|`$, affine for fixed $y$. The wrong-bit parts of the split sum to $`m_i(z)`$ for every map. At a genuine word these parts occur only on its own label. A copy that does not move that bit has zero wrong-bit parts everywhere.

Fix $i$. Multiply the equations of affine combination by $`e_i`$. Call the $h$ or fewer negatively weighted disagreeing genuine words blockers. For each map sum only over labels avoiding all blockers. All copy contributions and all remaining genuine contributions on the right are nonnegative. On the left the oriented sum at $v$ is at most $`m_i(v)`$ if the sign is positive and at most zero otherwise. Average over the maps. Every positively weighted disagreeing genuine word is included at least half the time. Thus
```math
 W_i=\sum_{e_i a_x\gt0}|a_x|m_i(x)
       \le 2m_i(v)\mathbf1_{\{e_i=1\}} .
```
Set $`R_i=\sum_x |a_x|m_i(x)`$ and $`C_i=\sum_j |b_j|m_i(z_j)`$. The raw equation gives
```math
           C_i-R_i=e_i m_i(v)-2W_i,\qquad
                  |C_i-R_i|\le3m_i(v).
```
Now write $`L(z)-L(y)=\sum_i c_i m_i(z)`$. Summing against these **signed** coefficients gives
```math
    \sum_i c_i C_i=0,\qquad \sum_i c_i R_i\ge -L(y)\sum_x |a_x| .
```
This proves the first inequality of (1). Also $`\eta\sum_j|b_j|\le\sum_i C_i\le N\sum_x|a_x|+3\delta`$. The sum of all absolute coefficients is at least one. This proves (1), including the case with no genuine neighbors. At $v=y$ the proof first eliminates every genuine contribution and then every moving copy. Small coefficients and independent choices of the best violated reading cannot avoid this conclusion.

## Scale and controls

In the original comparison columns alone every row changes exactly one of the distinguished digits, their sum already ruling out an affine combination giving $y$. The present obstruction uses no common marked positions or known correcting neighbor. All cancellations, zero and arbitrary genuine mixtures are covered by the same affine loss inequality. The free gap has no assigned outcome. The construction does not change any winner, tie or strict loss.

For a control take $r=3$ and one triangle at weight one. On two of its edges allow the names $1-0$ and $2-1$ using the two least significant digits. Start with the first names everywhere on the triangle, obtaining $x$. Change just the first edge to the second name to get $u$, or just the second to get $v'$. For $y$ change the first edge in $x$ to $1-2$. It is forbidden. Put
```math
 z_1=y+(u-x)/2,\qquad z_2=y+(v'-x)/2 .
```
In raw coordinates both are cube points with the same decoding as $y$, changing disjoint edges. Yet
```math
                 2z_1-z_2-u+(v'+x)/2=y .
```
The splits exclude this combination of any preimages. Dropping the sign hypothesis has a different outcome. On the whole cube lift take the midpoint of a preimage of $y$ and one of $`z_1`$. Twice that midpoint minus the latter preimage gives the former exactly. This uses two copies changing the **same** fields with opposite signs. Such a segment argument would presuppose a preimage of $y$ in the very separator being tested.

The cost in (1) can defeat any prescribed polynomial local count by polynomial enlargement. It cannot be applied with $h$ automatically equal to the number of rows extracted **after** enlargement in the signed criterion. That number can grow with the new inequality count. The argument neither charges a distinct budget per section nor supplies an unrestricted price bound.

## Checks and sources

[Copies.lean](Copies.lean) checks isolation at zero, orientation by each sign and the absolute-value transpose proving vanishing with arbitrary real loss coefficients. The flow construction and quantitative estimate are by hand. [copies.py](copies.py) checks 14,880 isolations and the triangle example with both kinds of overlap. Use the [pinned commands](../cc-adversary-canonical/parity.md#provenance-and-checks) with this directory and these file names. The strict Lean check uses only `propext`, `Classical.choice` and `Quot.sound`.

The isolation code is classical. See [Kautz and Singleton (1964)](https://doi.org/10.1109/TIT.1964.1053689) and the explicit construction in [Inan, Kairouz, Wootters and Özgür, Section II.B](https://arxiv.org/pdf/1808.01457#page=4). I checked the disjunctness definition and construction in the latter preprint. The local paper graph resolved both DOIs and the preprint, with sparse citing links and empty lists at the original DOI. Program and cumulative searches included cover-free families, signed support and simultaneous bit tags. The [snapshot limitations](../cc-adversary-canonical/parity.md#provenance-and-checks) and stale local history warning apply. The proposed addition is the orientation argument with arbitrarily chosen feasible fractional copies and the resulting quantitative bound. Priority and independent review are open.
