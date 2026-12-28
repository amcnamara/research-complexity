# Counting vertices with two neighbors in a small set

**SOURCE · structural lemma.** Starting from the [ordered graph of the preparation result](https://github.com/amcnamara/research-complexity/blob/a3330eeb4984b63c9bb9c0255b7796420b84218b/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-preparation/table.md#statement), we can enforce the following extra property by more ordered matchings. Write $`Q=2^q`$, $`l=\lfloor\log_2 q\rfloor`$ and $`V=2^{\lfloor9q/16\rfloor}`$. Use binary logs. At every sufficiently large $q$, for each set $S$ of at most $V$ vertices on one side,

```math
\#\{y:\lvert N(y)\cap S\rvert\ge 2\}\le q^{270}\lvert S\rvert . \qquad (1)
```

This works in both directions and persists in **every** subsequent sequence of matching lifts. It will let us count dense sets more cheaply than listing all their vertices. In (1) we count a vertex of large degree once. Counting all pairs at that vertex would fail even for a single star.

## Initial graph and random choices

Start with $K$ blocks on each side, $`1\le K\le Q`$. Between every block pair put the complete first-level incidence of one edge. At each lift give every left vertex $R$ children, every right vertex $R+J$ children. Each old edge gives a matching from left child $i$ to right child $i+s$, $`0\le i\lt R`$, for a shift $`0\le s\lt J`$ specific to that edge. Distinct old edges are free to share an endpoint. Use lexicographic order on the digits, so each initial block pair still has an increasing injection from the entire left block. Descendants of a single edge at any depth form a matching.

In phase one take the [first graph and its proof](https://github.com/amcnamara/research-complexity/blob/a3330eeb4984b63c9bb9c0255b7796420b84218b/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-preparation/table.md#counting-small-sets) unchanged, with $m=l$, $`J=2^l`$, $`R=2^{2l}`$ and $`\lfloor5q/(2l)\rfloor`$ lifts. Its proof only needs $`K\le Q`$ for the initial degree, size and number of edge names. Use the first-failure estimate there. Except with probability $`2^{-\Omega(q^2)}`$, every set of at most $V$ vertices in total induces at most $q$ times its size in edges. Indeed the previous degree bound $`64\cdot 2^{\min\{j\ge0:l2^{2j}\ge q^2\}}`$ is eventually at most $q$. Peel vertices of degree at most that bound. Replacing the generating polynomials by ones with more independent evaluations and larger fields preserves the proof.

This edge bound persists through arbitrary further lifts. Given any set of later vertices let $`z_x`$ be their count at ancestor $x$. For each old edge $xy$ at most $`\min(z_x,z_y)`$ selected edges descend from it. Sum the old edge bound on $`\{x:z_x\ge i\}`$ over positive integers $i$.

In phase two take

```math
m=256l,\quad J=2^m,\quad R=2^{m+l},\quad h=\lfloor5q/(2m)\rfloor,\quad
f=240l,\quad c=4l,\quad b=260l,\quad D_*=2^{2l}.
```

Use $h$ lifts, fresh at each depth. Conditional on the past, any at most $`k_*=2^{300l} V`$ distinct shifts there are independent and uniform. These are also sufficient independence parameters for phase one. The description can be a list of coefficients of one polynomial of degree less than $`k_*`$ per depth over the binary field of order $`2^{16q}`$. Fix a polynomial basis. Name an edge by its block pair and earlier left digits. Evaluate at the distinct names in that field and take the low $`\log_2 J`$ bits. The names fit since the left block length through phase two is at most $`Q^{5+(5/2)(257/256)}`$. Independence follows by fixing all but the first required coefficients and inverting the Vandermonde matrix on the requested points. All strings define valid matchings.

## Two counting observations

Call $y$ a center for $S$ when it has two distinct neighbors in $S$. Put $`d_y(S)=\lvert N(y)\cap S\rvert`$. At every depth after phase one,

```math
\sum_{y:\ d_y(S)\gt D_*}d_y(S)\le 2q\lvert S\rvert
\qquad(\lvert S\rvert\le V). \qquad (2)
```

Here the earlier edge bound is only available on **total** size $V$. For $`1\le v=\lvert S\rvert\le V/2`$, if there were at least $v$ such centers take $v$ of them. The resulting $2v$ vertices contradict $`D_*\gt2q`$. Thus all these centers can be included at once, giving the displayed bound. For $`V/2\lt v\le V`$, split $S$ in half. For each part there are fewer than $4q$ times the part size divided by $`D_*`$ vertices of degree above $`D_*/2`$ into it, by the preceding argument with that threshold. Every original heavy center belongs to one of these lists. Their union $Y$ has size at most $`4qv/D_*\le V/2`$. Apply the edge bound to $Y$ with each half. The sum is at most $`q(v+2\lvert Y\rvert)\le2qv`$.

Here is the counting rule for passing down through matchings. Suppose each of some later centers chooses one pair of distinct neighbors in a later set $`S'`$. Project back to the earlier graph. Each pair projects to **distinct** neighbors of its projected center, by matching. For every earlier vertex $x$ on the side of $`S'`$ count its descendants in $`S'`$ as $`z_x`$ and set $`S_i=\{x:z_x\ge i\}`$. Charge a chosen pair to the projected neighbor with smaller $`z_x`$, breaking ties consistently. For fixed center $y$ and charged neighbor $x$ at most $`z_x`$ different later centers give this charge. They use distinct descendants of the edge $xy$ and distinct descendants of $x$. Give them different indices $i$ from $1$ through $`z_x`$. **Both** projected neighbors then belong to $`S_i`$.

Thus if projected pairs must pass some test, an upper bound on the number of chosen centers is

```math
\sum_{i\ge1}\ \sum_{\substack{y\ \mathrm{with\ a\ passing}\\[0pt]\mathrm{pair\ in}\ S_i}} d_y(S_i). \qquad (3)
```

Only the existence of a passing pair is tested in the inner sum. We may count all neighbors at such a center. This estimate will also apply to pairs at the end of several further lifts.

## Ranks for pairs

Fix which side contains $S$. Assign costs to children on that side only. At each parent allow arbitrary costs in $`\{0,\ldots,f\}`$ with at most $`2^t`$ children of each cost $`t\lt f`$. Give every pair of distinct neighbors at a common center rank $q$ at the start of phase two. Each such pair at the next depth has a unique projected pair. From that rank $r$ and the two neighbor costs $`t,u`$ define

```math
r'=\max\{b,r+c-f+\min(f,t+u)\}. \qquad (4)
```

For every cost assignment up to a depth, every $S$ of size $`v\le V`$ on the specified side there and every integer $`k\ge b`$, require at most $`2^k v`$ centers with **some** pair in $S$ of rank at most $k$. It suffices to consider $`k\le q+ch`$ and $`v\ge1`$. Initially there are at most $Kv$ relevant centers, as each vertex on either side has degree at most $K$.

Condition on any past where this holds. For fixed $S$ at the parent depth call a pair eligible if it has a lift centered at some child of its center with rank at most $k$. Fix the previous path costs of $S$ and the current child costs at $S$, considering only extendible histories. We bound the sum of $`d_y(S)`$ over centers with an eligible pair.

* Centers of degree above $`D_*`$ contribute at most $2qv$, by (2).
* For the others an old rank at most $k-c$ costs at most $`D_* T`$ in the sum, with $`T=2^{k-c}v`$. If $`k-c\lt b`$ that case is empty.
* Let $Y$ count centers of degree at most $`D_*`$ with an eligible pair of old rank above $k-c$. For a witness we need $`t+u\lt f`$ and old rank at most $k-c+f-t-u$. There are at most $`2^{k-c+f-t-u}v`$ candidate centers at these costs, using the old invariant or the empty case. Each has at most $`D_*^2`$ ordered pairs, with at most $`2^{t+u}`$ choices for the two children. For a specified choice, the two different incident edges use independent shifts. After fixing one shift, at most one value of the other gives the same center child. This applies also when subtracting shifts from right digits, where some inverses may be absent.

Consequently $`\mathbb E Y\le\eta T`$ for $`\eta=D_*^2(f+1)^2 2^{f-m}`$. Events for distinct centers use disjoint edge sets. Each uses at most $`D_*`$ shifts. Put $`z=2^{b-c}v\le T`$. Since $`D_*z\le k_*`$, for any $z$ centers the indicators in this last count are independent. Expanding the binomial moment gives

```math
\Pr(Y\ge T)\le
\frac{(\eta T)^z}{z!\binom{T}{z}}\le(e\eta)^z\le 2^{-10lz}. \qquad (5)
```

The last inequality holds eventually since $`\eta=(240l+1)^2 2^{-12l}`$. For this fixed size $v$ there are $`2^{O(vq)}`$ choices for the vertices, path costs and threshold. Only the paths to $S$ matter for the previous ranks, including when two paths share a prefix. Current lists below cost $f$ at each vertex add $`O((m+l)2^f)`$ bits per vertex. With $b-c=256l$, (5) covers this cost. Summing over $v$, depth of first failure and both choices of side costs at most $`2^{-\Omega(q^2)}`$ in failure probability.

On success the sum of degrees in the test is at most $`2qv+2D_*T\le 2^k v`$. Apply (3) with the passing criterion of eligibility, taking the set of all child centers with a pair of rank at most $k$. The sum of the sizes of $`S_i`$ is the child set size. This proves the invariant by induction, simultaneously for all these choices.

## Removing the costs

Fix any set $`S'`$ of at most $V$ vertices on the specified side after phase two or after **arbitrary** further lifts. For each center choose one witnessing pair in $`S'`$. Use the counts $`z_x`$ of descendants in $`S'`$ through the phase two paths. For a child $`x'`$ of $x$ with positive count assign cost

```math
\min\{f,\lceil\log(z_x/z_{x'})\rceil\}.
```

Give unused children cost $f$. Summing child counts proves the quotas, and each used path costs at most $`\log V+h`$. If a chosen pair never hit rank $b$ in phase two, its final phase two rank would be at most

```math
q+(c-f)h+2\log V+2h
=\left(1-\frac{236}{256}\frac52+\frac98+o(1)\right)q\lt0 .
```

Thus every pair hits $b$. At any one depth with this hit, use (3) on the pairs hitting there. In each $`S_i`$ the invariant bounds the number of centers with a passing pair by $`2^b\lvert S_i\rvert`$. Counting at most $`D_*`$ neighbors at each light center and using (2) for heavy ones bounds (3) by $`(2q+D_*2^b)\lvert S'\rvert`$. Sum over the $h$ depths. This gives (1), including its persistence and either choice of side. The argument allows the chosen pairs, paths and subsequent lifts to depend arbitrarily on the first two phases.
