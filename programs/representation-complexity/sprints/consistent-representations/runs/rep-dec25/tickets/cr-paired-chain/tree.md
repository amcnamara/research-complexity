# Two necessary failures of span extension on a redesigned tree

TIMING · `rep-dec25/cr-paired-chain` · [simulation](../../../../../../OBLIGATIONS.md) · 26 December 2026 UTC

**A necessary condition on tree cuts.** The [four-test inequality](inertia.md) at `75b82c391860e11b841543cd38fea6d5519f0c3e` concerns chronological prefixes. A tree chosen by the target need not contain those cuts. We show that a polynomial-output solution must exhibit severe failures of extension on **actual edges of every proposed layout**, after real inputs have been fixed. This result is conditional on the [external price premise and finite composition inequality](profile.md#quantitative-implication-under-euclidean-prices) at `4948551ca0b389828869b660a573cf6a57ca6baa`. The long-path part is unconditional. Neither alternative by itself contradicts polynomial cost.

## Test on one edge

Use the binary restriction of the [assigned identity](chunk.md). Under further restrictions keep the tree induced on the surviving sites by deleting fixed leaves and suppressing unary vertices. Every proper subtree cut so obtained is an original edge cut restricted to the survivors.

For a proper subtree with leaf set $A$, index the coefficient array by a word on $A$ against a word on the other surviving sites and the output index together. Let $S$ be its real row span with the Euclidean norm and let $`r=\dim S`$. The subset $`R\subseteq S`$ reached by putting real product inputs on $A$ spans $S$. Write

```math
 Z=\{v\in S: Q(v)=0\text{ for every homogeneous quadratic form on }S
                    \text{ that vanishes on }R\},\qquad
 a=\max_{U\subseteq Z}\dim U ,
```

where $U$ ranges over real linear subspaces. Always $`1\le a\le r`$. If every quadratic identity on reachable inputs extends to the full span then $`a=r`$. If a quadratic form vanishing on $R$ has negative index $d$, then $`a\le r-d`$ by the subspace intersection inequality. The numbers here belong to the actual vector after restriction. One cannot assume that an identity extending to the span before fixing sites inside $A$ continues to extend after the fixing.

## Alternative for polynomial-output solutions

Fix $`C\ge1`$, let $`m\le k^C`$ and consider sufficiently large $k$. Write

```math
 L=\log_2 k,\qquad p=\lceil k^{1/50}\rceil,\qquad \eta=L^{-1/16}.
```

For **any** rooted binary tree on the sites, at least one of the following holds. The input fixings may depend on the layout and the given solution. Only real basis inputs and inputs with both state masses positive are needed at omitted sites.

1. **Nested edges.** A single remaining chain of length $`s\ge\sqrt L/2`$ has positive full-rank links. In forward or reverse path order all its proper nonempty prefixes are subtree cuts. At least $`s/16`$ such cuts have one of the four specified forms in [inertia (3)](inertia.md#the-four-tests-are-intrinsic) of negative index at least $`r/16`$. Hence $`a\le15r/16`$ there.
2. **Disjoint edges.** A single restriction leaves independent full-rank chains on disjoint subtrees, up to a positive factor. At least $p$ of these subtrees each contain at least $`\sqrt k`$ surviving sites and satisfy

```math
 r\ge 2^{\sqrt L/20},\qquad a\lt r^{\eta}. \qquad (1)
```

These are simultaneous tests with the other retained blocks still present. In particular if all restricted subtree cuts admit subspaces of dimension strictly greater than $`15r/16`$ inside $Z$, polynomially many outputs are impossible under the price premise. In (1) the lower bound on $r$ grows and the exponent $`\eta`$ shrinks.

The use of a layout here is only to specify cuts. The result allows arbitrary coefficient directions. Under the [edge convention](../cr-scope/scope.md#edges-and-sharing) at `53fe687748feab72029df70c98ab5ecc5ab58c3d`, polynomial total cost would in particular give polynomially many outputs, and the ranks measured on the target edges would be polynomial. Restrictions and isometric compression of the output span do not increase those edge ranks.

## A long path supplies nested cuts

Passing to a subsequence while fixing omitted sites to have positive masses in both states keeps all effective links positive with positive determinant, by [the fixing rule](inertia.md#repetitions-controls-and-scope). If a site in an intervening gap is instead fixed to one state, the effective link has rank one and positive entries. Its row and column factors enter the adjacent boundaries. Thus separated subsequences can be made independent by one such pin per gap. Reversal transposes links and exchanges the boundaries.

On any surviving full chain of length $n$, a root-to-leaf path of length $H$ supplies $`H+1`$ distinct sites. Start at the bottom leaf and add one representative from each successive sibling subtree moving up. Every initial segment is the intersection of this list with a subtree. There is a monotone subsequence of length $`s\ge\sqrt{H+1}`$ in path-site order. Indeed the lengths of the longest increasing and decreasing subsequences ending at a position form a distinct pair for each position, since any two sites compare strictly. Keep just that subsequence, with its induced order. Pin the other sites to have positive masses. The initial segments remain subtree cuts.

Compressing the current output span isometrically to dimension $M$ preserves all tests because all coefficient inner products are unchanged. The resulting chain of length $s$ needs at most $M$ outputs. For $`s\ge 10+6\log_2 M`$ the four-test inequality gives at least $`s/16`$ exceptional cuts. Its cut zero cannot contribute since the one-dimensional initial span is reached up to scalar. This argument has two consequences if the first alternative is absent.

* The original height is at most $`(12+6CL)^2`$. Otherwise the list just constructed gives the first alternative. Induced trees have no greater height.
* Any surviving full chain on $`n\ge\sqrt k`$ sites has $`\log_2 M\ge\sqrt L/20`$. Indeed its induced height is at least $`\log_2 n\ge L/2`$. The monotone sequence then has $`s\ge\sqrt{L/2}`$, which exceeds $`10+6\sqrt L/20`$ for sufficiently large $k$. This applies also to one block left after fixing all other blocks in a product, provided the fixed blocks have nonzero norm.

Here and below, absence of the first alternative refers to **all** the allowed restrictions of the original solution.

## A short tree supplies separated groups

Work at some stage with a full chain on $n$ sites and its induced tree of height $H$. We use a stage only when the following quotas are large. Put

```math
 b=\left\lfloor\frac{n}{4p(H+1)}\right\rfloor .
```

There are at least $`2p`$ disjoint subtrees of size at least $b$. To see this, retain all vertices whose subtree has at least $b$ leaves. Their terminal vertices in the retained tree give disjoint groups of size at most $`2b`$. If there are $j$ such vertices, internal retained vertices with a missing child each lose fewer than $b$ leaves. There are at most $`jH`$ internal retained vertices by counting paths to terminal vertices. Thus $`n\le j(H+2)b`$, which gives the claim.

Take $`2p`$ groups and set $`u=\lfloor b/(2p)\rfloor`$. Scan in path order to the earliest position where a group has supplied $u$ sites. Keep its first $`u-1`$ sites and reserve the last for a gap. Discard the rest of that group, remove the scanned prefix and repeat on the other groups. Each has lost less than one quota per previous step, so the process finishes. Put a one-state pin at the reserved gap after each group except the last, and fix remaining omitted sites with positive masses. This gives $`2p`$ independent chains, each in its own proper subtree. They all have length

```math
 n'=u-1\ge c\, n/(p^2(H+1)) \qquad (2)
```

for an absolute positive $c$ once $`n/(p^2(H+1))`$ is large. Starting at $`n=k`$, for the first six rounds even the smallest resulting length is at least $`k^{1-12/50-o(1)}\ge\sqrt k`$. This follows by multiplying (2), since $`H=O_C(L^2)`$. In particular all required quotas are indeed large. The exponent slack also absorbs rounding.

## Simultaneous extension across independent blocks

Take the current product of chains and write the restricted polynomial as $`c_0\prod_i P_i`$ with positive $`c_0`$. Write $`S_i,R_i,r_i,a_i`$ for the spaces, reachable sets, ranks and maximum subspace dimensions defined at the corresponding subtree cuts **in that product**. Fixing all other blocks at basis letters gives a full chain whose output span is a linear image of $`S_i`$, so

```math
 \log_2 r_i\ge\sqrt L/20 . \qquad (3)
```

The coefficient vector factors through a multilinear map $`T:\prod_i S_i\to\mathbb R^M`$. In detail, start with formal vectors on each block's word basis and send each word to its row in $`S_i`$. A kernel element contributes zero for every choice of exterior words by definition. Consequently the full multilinear contraction descends through each quotient, giving $T$.

The norm of a reachable row $`v_i(x_i)`$ at local tuple $`x_i`$ satisfies

```math
 \lVert v_i(x_i)\rVert^2=c_i P_i(x_i),\qquad c_i\gt0,
```

by summing the original equality over exterior basis words. In particular on the product of reachable sets,

```math
 \lVert T(v_1,\ldots,v_{2p})\rVert^2
 -\frac{c_0}{\prod_i c_i}\prod_i\lVert v_i\rVert^2 =0 . \qquad (4)
```

The difference is a homogeneous quadratic form separately in each variable. Pick any linear subspace inside each $`Z_i`$. Holding the other variables reachable, extend the first variable to its chosen subspace. With that first value now fixed, the equation still holds on the second reachable set, so extend the second, and continue. This step does not require the entire row spaces to satisfy (4).

Thus for any $t$ selected groups with $`a_i\ge q`$, there is a real multilinear composition identity for $t$ groups of $q$ variables with at most $M$ outputs. Use orthonormal bases of chosen $q$-dimensional subspaces, hold other groups at unit reachable directions and absorb the positive factor in (4). This is an implication for output count, with no efficiency assumption on changing bases.

## Six rounds suffice

Assume that neither alternative holds. By (3) fewer than $p$ groups satisfy $`a_i\lt r_i^\eta`$. Choose $`t=\lceil L^{1/3}\rceil`$ of the others, possible since $`t\le p`$. Put $`R=\min_i r_i`$ on these chosen groups, $`b_0=\lfloor\eta\log_2 R\rfloor`$ and $`q=2^{b_0}`$. Then $`b_0=\Omega(L^{7/16})`$ by (3). Use (4) and the conditional [price inequality (5)](profile.md#quantitative-implication-under-euclidean-prices) with no extra products. Since $`W_t=O(\sqrt{\log t})`$ and $`tW_t=o(b_0)`$, for sufficiently large $k$ it gives

```math
 \log_2 M\ge \sqrt t\, b_0-\sqrt{t b_0 W_t(t-1)}-1
 \ \ge\ \tfrac12\sqrt t\,b_0 .
```

Keep a group of rank $R$ and fix all other groups at basis inputs. Compress the new output span isometrically. Its dimension $`M'`$ satisfies

```math
 \log_2 M'\le\log_2 R
 \le 4 L^{-5/48}\log_2 M ,
```

using $`b_0\ge(\eta/2)\log_2 R`$. Reapply the argument with the original $`L,p,\eta`$ unchanged. After six rounds the logarithm of the dimension would be at most

```math
 (4L^{-5/48})^6 CL =4^6 C L^{3/8}=o(\sqrt L).
```

This contradicts the output lower bound for every remaining chain of length at least $`\sqrt k`$. The alternative follows. It is a necessary condition and leaves open solutions where reachable inputs obey sufficiently restrictive quadratic identities. No reduction from a general Boolean target to these real multilinear tests is claimed.

## Checks and sources

The [previous tree partition](run.md#finding-pieces-on-every-tree) at `4bd058706425d86ff0478f1fc6203ccaee7e4bea` used a bound on the number of runs in a component. Here deletion with positive fixings permits the quota argument even for scattered subtrees. The monotone subsequence bound is the classical Erdős–Szekeres argument. The product step uses the external premise and deduction pinned above. All extension and dimension comparisons are hand arguments.

[Python](tree.py) checks 5,040 orders, 1,365 patterns of positive and pinned inputs and 30 fixed-seed layouts on 8,192 sites. [Lean](Tree.lean) checks the two-block continuation implication, the numerical negative-index threshold, the count and quota inequalities and six successive contractions. Its five trust-zero reports use a subset of `propext`, `Classical.choice` and `Quot.sound`. These local checks leave the asymptotic and tree arguments and the external theorem outside the formal coverage.

```sh
python3 -B "$T/tree.py"
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$T/Tree.lean")
node graph/github_math.cjs "$T/tree.md"
```
