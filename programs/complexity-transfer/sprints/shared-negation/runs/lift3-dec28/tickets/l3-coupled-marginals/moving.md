# Unknown components with jointly constrained parity choices

**PREFIX · circuit · candidate.** Strengthen [the fixed partition construction](quotient.md) at `a217144a5224359b86a7fb4fa0b8ae38ec45f811`. The circuit here is fixed **before** the partition into hard pieces, the positions of the changed links, the incoming row law or the trajectory. The cut data need not factor across the owners whose attainable parities vary. All that is fixed for coupling is a coloring of the link coordinates and a tree of sets of possible sites. A path of local moves can run through any other component.

Use the same [full comparison](../../../../SPRINT.md) at `c060812c806717c8acbca153a2de1d39121b3dfc`, the same one-unit template, $B$ for presence of the compulsory lower stars and $E$ for violation of the upper mask. All original physical gates, graph choices, singleton charge and both closures are unchanged. No assignment, exact reference test or complete sign list is an output or supplied input. We prove a sufficient routing test. Failure of that test invokes the old full decision.

## Release to a color

Index the even marginal basis by **all** owner links and all nonzero symbols on them. Every owner choice satisfies its odd socket totals and internal cycle equalities, ignoring all other owners. It contributes the nonzero entries of its incident link marginals. Let $z$ be the sum over owners. Color each basis coordinate either zero or one of $r$ singletons. Let $`\Phi`$ send them to zero or the corresponding unit vector of $`\mathbb F_2^r`$. Define the syndrome $`s_u`$ of an owner choice as its contribution under $`\Phi`$. Fix one representative coordinate of each used nonzero color, and use the dummy for zero. A color with no coordinate can be removed.

Use the [elementary transfer graph](quotient.md#simultaneous-changes) on all these coordinates. At one owner take changes with zero socket totals and matching cycle marginals, using only enabled permissions. An edge realizes the indicated pair of flips, with **all** other links unchanged. A link is mobile if every one of its coordinates reaches its representative. Paths need not stay in the color. Compute these bits positively, using $`O(P^3)`$ gates. Let $`H_x`$ be the graph on owners containing the **nonmobile** links. No compiler is given this graph as negative bits.

On every permission input, full feasibility is equivalent to the simultaneous conditions

```math
 \text{local choices agreeing on }H_x,\qquad \sum_u s_u=0 .      \qquad (4)
```

Indeed a solution satisfies both. Conversely the mismatch is supported on mobile links. For each nonzero coordinate in the mismatch sum one path to its representative. The contributions at all representatives cancel because of the syndrome equation. Thus the sum of the changes equals the mismatch, including zero on nonmobile links. Even when the paths use a common socket, adding their coefficient changes there gives one allowed change. Applying the combined changes yields a solution. Nonmobile links may have been used on those paths. No independently chosen marginal replacements are assumed.

## A tree of possible sites

Fix a set $D$ of owners and a tree of at most $O(P)$ bags, each containing at most $b$ members of $D$. Every member occurs and its bags form a connected subtree. Empty bags are allowed. One bag can be empty if $D$ is empty. Write $`r\ge1`$, $`b\ge1`$ and impose $`r b\le\lfloor\ell\rfloor`$. Fix a catalogue of $`O(P^{5/4})`$ sets covering the required small pieces by containment, including singletons. Its individual size is at most $`V=\lceil H_0\ell X^\gamma\rceil=P^{o(1)}`$ for fixed constants and $`G=1+\log_2 X=o(\ell)`$, as in [the preceding net](../l3-row-mass/growth.md#uniform-prices). It covers every induced expanding piece of size at most $`C X\ell`$. The test works for other components contained in these sets too.

Require the following on the local branch.

1. Each component of $`H_x`$ fits in some catalogue set.
2. If two sites in $D$ belong to one component of $`H_x`$, some bag contains both.
3. Each owner outside $D$ has at most one possible syndrome among its own local choices.

The first two tests are **positive** in mobility. Failure is monotone as a function of formal nonmobile-edge indicators. Compute its dual on the available mobile bits, using transitive closure, scanning all containing sets and checking forbidden pairs. The third test has a positive violation predicate $Q$, by constant-size local truth tables per owner for simultaneous existence of two distinct syndromes. A single owner uses a bounded number of coordinates even for growing $r$. If no choices exist its absence is caught by feasibility tests below.

The second condition implies every component's entire set of sites occurs together in one bag. Root the tree. For each such site take its occurrence nearest the root. Pick a deepest such occurrence. Pairwise intersection implies every other occurrence subtree contains that node, by following the path from the root to an intersection. This is the elementary subtree Helly argument. Components containing no sites require no bag choice.

## Project a local answer before combining it

For each catalogue set $S$ test existence of local choices on $S$ agreeing on every nonmobile internal link. For each bag $T$ and assignment $`\sigma:T\to\mathbb F_2^r`$, add to this local test the equations $`s_u=\sigma(u)`$ at sites in $`T\cap S`$. Call the latter answer $`f_{S,T,\sigma}`$. **No condition** is imposed by a site outside $S$. Each predicate is positive in its own permissions and the internal mobile bits. A mobile bit merely removes an equality. The inputs to these predicates are a bounded number per owner in $S$. Although the syndrome length may grow, the colors are fixed and all unused coordinates of the syndrome are zero. Ordinary signed circuits have polynomial size in $`V+\ell`$, uniformly in $P$, by elimination on the coefficient equations. The right sides of the added syndrome equations are constants in each test.

Require the plain tests and define a table at each bag by

```math
 T(\sigma)=\bigwedge_S f_{S,T,\sigma}.
```

Exactness follows in both directions. A solution of (4) restricts to every requested test for its bag assignments. Conversely take consistent assignments on all bags with table value one. For each component use a containing catalogue set and a bag containing all its sites. Restrict the corresponding witness to the component. There is no outgoing nonmobile requirement, so these restrictions are simultaneous and match the global site labels. The plain tests suffice for an empty site set. The unique syndrome at every nonsite is now also forced. Thus only consistency of bag labels and the **one** total XOR in (4) remain. This argument does not combine potentially incompatible conditional witnesses at individual sites.

Calculate the possible XORs of the nonsites by the convolution from [the quotient construction](quotient.md#decision-cost). For the sites, charge each at its occurrence nearest the root. At each bag maintain, for each assignment there, all attainable subtree XORs of charged sites. Initialize by the table bit and the XOR of its own charges. From a child OR over child assignments agreeing on the intersection, then convolve the two XOR sets. Process children one at a time. Running intersection proves by induction that each bit means exactly existence of a compatible subtree assignment at that syndrome. At the root OR over assignments and intersect the resulting XOR set with the nonsite XOR set, testing nonempty intersection. Equality is the zero-sum test in characteristic two. These tables use only AND, OR and prewired indices.

**Why the joint table matters.** With two sites and allowed pairs $00,11$, the total must be zero although both individual bits have full projection. Add a fixed external one. All single-site answers permit a spurious sum. In the physical construction one can put equality along the path between two contact digits and couple both to a single parity region. Computing an independent marginal for each terminal discards the correlation this test retains.

## One physical circuit

Use the positive vector of all permissions and all mobile flags, of length $O(P)$, padding by the raw ports if desired. The [shared selector](quotient.md#decision-cost) works for correlated positive coordinates. Use $`w=\lfloor c\ell/G\rfloor`$ with sufficiently small fixed $c$ to keep cleared subsets of a support of size $O(V)$ below $`P^{1/2}`$. In detail the binomial estimate has exponent at most
$`(c\ell/G)\big(\log_2(eH_1/c)+\log_2 G+\gamma\log_2 X\big)\le\ell/2`$
for sufficiently large fixed $`H_1`$. This includes the additional mobile entries. The signed computations, all cuts and all cleared sets cost $`P^{1/2+o(1)}`$ per test, absorbed by $`O(P^2)`$ for the outside table. The actual word on the selector branch is its vector-weight rank.

There are $`O(P^{5/4}P2^{rb})=O(P^{13/4})`$ local predicates. Their total is $`O(P^{21/4})`$. The tree computation costs at most

```math
 O\big(P(2^{2rb+r}+2^{rb+2r})\big)=O(P^4)
```

including separate compatibility scans per parent assignment and one XOR convolution per child. Reachability and the catalogue conditions fit $`O(P^3)`$ eventually. Hence the whole local decision costs $`O(P^{21/4})`$ and $`k_0=\ell-L+\log_2 G+O(1)`$ NOTs. If occurrence counts per site are bounded, a catalogue set touches only $O(V)$ bags, and all its disjoint-bag tests just use the common plain bit. This lowers the price to $`O(P^{9/2})`$ eventually, since $`P^{5/4} V 2^{rb}P^2\le P^{9/2}`$. If in addition $rb$ is bounded, the price is $`O(P^{7/2})`$.

For full correctness put $`E\lor Q`$ at the first NOT input and the conjunction of its complement, $B$ and tests 1 and 2 at the second. Use the local decision if that second bit is one and **any** full source otherwise. Share the suffix NOT gates as in [the main routing](quotient.md#arbitrary-source-and-scores). For source size $s$ and $k$ NOTs the result has size $`s+O(P^{21/4}+k)`$ and $`k'=\max(k,k_0)+2`$. For instance $`s\le P^8-P^6`$ with $`k=O(\ell)`$ suffices at the literal cap. Without additive room a source saturating $`P^8`$ gives $`P^8+O(P^{21/4})`$, inside every fixed power above eight eventually. The stricter prices just proved can replace the additive term. A hypothetical $`2^k=o(P)`$ still gives $`2^{k'}=o(P)`$ at this price. The known width-seven source has sufficient slack unconditionally.

Thus [the score bound (3)](quotient.md#arbitrary-source-and-scores) holds on all actual distinct positive labels in the branch, simultaneously for all placements satisfying 1–3. The class may be chosen by the analyst **after** seeing this full circuit subject to the fixed colors, bags and catalogue. There is no assumption on other observed producers, any assignment output, the behavior on negative probes or the amount of surviving mass. This is still a restricted upper and obstruction. Unbounded dependencies among uncertain sites can defeat condition 2.
