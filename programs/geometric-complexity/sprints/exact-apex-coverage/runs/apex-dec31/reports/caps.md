# Exponentially many pieces at every wall of a redesigned cover

**Supervisor consequence of [ESCAPE's simultaneous face](../tickets/ac-escape-menus/menus.md) at `1d2737df4eeb501afcb78c0a02b91c9883586931`.** The obstruction on one specially supplied hull extends to **any supplied exact cover, all labels at once**, at additive polynomial overhead and a constant factor on the original size. Even allowing every physical maximum as a potential supplier and removing global common Minkowski summands from its children does not give a small list on this presentation.

The argument is conditional on the cited author lemma. It limits an approach to the [faces question](../../../../../OBLIGATIONS.md). An independent choice of paid hulls or a different presentation remains open. There is no conclusion that a small cover exists.

## Claim

Use the [exact sprint model](../../../SPRINT.md) with $`k\ge4`$, $`d=k(k+1)/2`$, $`N=\binom k2`$, $`H_x=e-c_x`$. Given one graph of total size $s$, there is one graph of size $`O(s+N^2\log N)`$ with the same coverage on the common generic parts of all simple walls. In particular full coverage is equivalent. At every maximum capable of a nonpoint face on a generic wall the two inputs have no common nonpoint Minkowski summand.

Fix **any** simple wall label $x$. An entry consists of a physical maximum polytope $M$ and any nonempty real polytope $`S\subseteq M`$. Allow any number of entries per maximum and free internal cost. On a dense subset of this open wall require some entry with $`M^w`$ nonpoint and $`S\cap M^w\ne\varnothing`$, as in [SUBTRACT's contact test](../tickets/ac-subtract/endpoints.md). If all entry edge directions lie in a union of $J$ linear subspaces of dimension at most $`N-17r`$, then the number $H$ of entries satisfies

```math
          1\le r\le N/17,\quad r\in\mathbb Z,\quad J<2^{6r}
          \quad\Longrightarrow\quad H\ge2^r .
```

Consequently at dimension cap $`(1-\epsilon)d`$ for any fixed $`0<\epsilon\le1`$, even a single wall requires $`\max(H,J)\ge2^{\Omega(\epsilon d)}`$ for large $k$, taking $`r=\lfloor(\epsilon d-k)/17\rfloor`$. Lists may be chosen separately for each label.

## One auxiliary polytope

Use the horizontal $R$ of the cited lemma, in the space of pair coordinates only. Its summands are pyramids over coordinate boxes with pyramid $j$ having apex $f_j$ and base $`\sum_{i>j}[0,i^{j-1}f_i]`$, in the pair basis $f_i$. The physical construction costs $`O(N^2\log N)`$. Against any list of $`J<2^{6r}`$ subspaces of the pair space of dimension at most $N-17r$, it has an exposed parallelotope $F$ with $`2^r`$ vertices whose direction space $L$ meets all listed spaces trivially. This is the only simultaneous avoidance assertion used below.

## Two extra points per old comparison

Let $`g_1,g_2`$ be the first two singleton unit vectors. On every simple wall the two forms $`2e-g_i`$, $i=1,2$, have strictly positive value. Each is the sum of the gaps for the empty word and one singleton. This permits alterations that are invisible in a neighborhood of **every** simple wall, with no uniform margin needed.

Represent each old wire polytope $P$ by two physical polytopes $`\widehat P,Q_P`$. Near any simple wall price require

```math
           h_{\widehat P}=h_P+h_{Q_P}.
```

The second polytope is always a sum of copies of $R$ and a point. Start with the input and zero, and add componentwise. For an old maximum on $U,V$ at operation number $i$ in topological order, put

```math
 A=\widehat U+Q_V+R,\qquad B=\widehat V+Q_U+R .
```

Take points $`p\in A,q\in B`$ by a fixed syntactic choice, adding at sums and retaining the first input at every maximum in a parallel list of point wires. No exposure is needed. With the scale $T_i$ below use physical maxima to form

```math
 A'=\mathrm{conv}\big((A+2T_i e)\cup\{p+T_i g_1\}\big),\qquad
 B'=\mathrm{conv}\big((B+2T_i e)\cup\{q+T_i g_2\}\big).
```

The positive wire is the maximum on $A',B'$. The second wire is $`Q_U+Q_V+R+2T_i e`$. All notation for adding a point means translation. At every simple contact the added points lose strictly by the two gap sums above. This proves the local identity by induction. Supports agreeing on a neighborhood have identical exposed faces there, by taking all directional derivatives. Thus the local identities hold for exposed faces as well.

For cost, take a power of two $C$ bounding one and all slope one-norms of $R$. Its logarithm can be taken $`O(N\log N)`$ by the displayed boxes. Put $`T_i=64^i C`$, starting at $i=1$. Every slot through step $i$ has slopes of one-norm at most $`3T_i`$. Indeed both $A,B$ have bound $`7T_i/64\le3T_i/16`$ from the preceding two slots and $R$. Adding $`2T_i`$ still fits, and the sum case follows from $`6T_i/64\le3T_i`$. All translations use raw coordinates with shared doublings. The point wires use at most one additional sum per sum and no new comparison. This pays for all gates, sharing and discarded wires within the stated cost.

## Why global stripping fails

At the two price vectors $`g_1+g_2`$ and $`g_1-g_2`$, $A'$ exposes just its extra point. At $`g_1+g_2`$ and $`g_2-g_1`$, $B'$ exposes just its extra point. Indeed height contributes zero and the advantage of $T_i$ exceeds twice the one-norm bound for $A,B$.

A common summand therefore exposes the same unique point at all three vectors. For each pair of vectors, the same unique point of the sum is exposed, so any decomposition of that point attains both directions in every summand. The shared vector identifies the two summand points. Unique exposure at opposite vectors at the same point forces a singleton. The two extra comparisons themselves each have a point child. All maxima internal to $R$ are horizontal and cannot witness a generic wall.

On dense common generic prices the extra horizontal parts expose points. The copied maxima retain the nonpoint status of their originals. An extra comparison can inherit a nonpoint face only from an old input face, which already requires an earlier nonpoint maximum. Thus existence of a witness agrees. Any miss persists on an open patch by finiteness, proving the full-coverage equivalence even if the lists of excluded prices differ.

## Why choices across all gate labels still cost pieces

Project differences by $`\pi(\alpha,u,b)=b+\alpha(c_x)_{\rm pairs}`$, which kills $H_x$ and is the identity on pair coordinates. Apply the simultaneous avoidance assertion to the projected list of spaces. Obtain $F,L$ as above. Choose a price $w$ on the open simple wall exposing $F$ in $R$, generic **relative to**

```math
           W=H_x^\perp\cap L^\perp.
```

Such prices contain a relatively open set in $W$. Pair prices can range over the relative interior of the normal cone of $F$. Sufficiently large signed singletons favoring $x$ ensure strictness against every other word, and height is set by equality. Avoid every within-wire vertex equality not forced by $W$. Thus every tied difference in a wire at $w$ lies in $`\mathbb R H_x+L`$.

For each entry meeting $M^w$, its intersection with this face is an exposed face of $S$. Every edge of the intersection projects both into $L$ and into a listed projected space, hence projects to zero. The whole intersection has one projection by connectedness of the edge graph. This includes points inside segments.

For each vertex $`p_*`$ of $F$ choose a sufficiently close simple wall patch with $R$ exposing $`p_*`$ alone. This is possible by perturbing the pair prices toward a direction exposing that vertex and resetting the height. Take all patches so close that every wire face there is included in its face at $w$. Restrict to generic prices, an open dense condition. An entry serving two such patches would supply points of $M$ with the same projection, so their difference lies in $`\mathbb R H_x`$ by the tied-difference property. Each point therefore also attains at the other price.

Every potentially serving $M$ has, near **both** prices, the support and exposed faces of the same sum $R+D$ for some polytope $D$ depending only on that gate. This holds for the two added comparisons as well as the copied one. Decompose the first point as $`p_*+d_*`$ in this sum. If it attains at the second price, $`p_*`$ must attain there in $R$, impossible for a different vertex. Thus each entry can serve at most one of the $`2^r`$ patches, regardless of the chosen maximum or number of other witnesses.

## Scope

The comparison is against the supplied physical hulls. Even without a global common summand, the same factor is present **locally** on all contacts. Returning to the supplied graph undoes the change. A proof using alternative paid hulls, an appropriate minimality assumption or a bound after local cancellation remains possible. This observation complements the [signed loss obstruction](net-padding.md). Both allow arbitrarily small margins, one or many witnesses and arbitrary unused breaks. An approximation missing an open patch keeps a miss. No class inference follows.

[Lean](ApexCaps.lean) checks the opposite-direction uniqueness implication, scalar dominance and size estimates, and incompatible attainment after summing. Four Lean 4.19 reports use only `propext`, `Classical.choice` and `Quot.sound`. The simultaneous face lemma is an author premise from ESCAPE. The physical construction, normal cones, projection and counting are written supervisor arguments. Independent review and priority remain open.

```sh
D=programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/reports
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/ApexCaps.lean")
```
