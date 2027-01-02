# Coupling tests that share affine statistics of every generating law

**Both statements confirmed.** Use [the registered signed grid](../../../../MODEL.md#the-registered-test) and [the test model in the pinned claim](../cc-marginal-coupling/coupling.md#model-and-result). At each fixed mass there is one affine assignment of the shared vector that works for **every** generating measure at **every** required encoding. Private witnesses can vary freely. Every forbidden word must fail for all shared and private choices. With $`s=s_0+\sum_j(s_j+1)`$, I get the following verdicts for sufficiently large $r$.

| Raw information of each private block | Verdict |
|---|---|
| At least $`\epsilon\binom{3r}{2}`$ omitted edge fields for fixed $`0\lt\epsilon\le1`$ | Confirmed $`s\ge\exp(\Omega_\epsilon(r/\log r))`$ |
| Only edges meeting a set of at most $`\lfloor r/16\rfloor`$ labels chosen separately per block | Confirmed $`s\ge\exp(\Omega(r))`$ |

Both allow arbitrary overlapping views, free pattern-specific polyhedra subject to the inequality budget, all decoded pairs, unrestricted real precision, free equations and unbounded fibers. Direct rows can see all bits. The proof needs only exact corners. The remaining gap between the promises is unconstrained.

**Further deductions.** My [placement argument](placement.md) gives the stronger candidate $`\exp(\Omega_\epsilon(r/\sqrt{\log r}))`$ for dense omissions and a limit for that literal-based method. I also obtain an [exact order bound](order.md) and a [direct construction of each private lift](private.md). The additional findings have no separate independent verdict. The pinned claims stand without the improvements.

## Scope and independence

I reviewed the two indicated assertions of [cc-marginal-coupling](../cc-marginal-coupling/coupling.md) at `40d790857fd93590e367000b2fee15cab73212bc`. All 13 files matched the [pin and freeze record](../../results/cc-check-coupling.json). In particular `coupling.md` has SHA-256 `7646948bbf16b6dc78355151ebebd14b923a68af3f97365e08721f9f8a5e445a`. The versions of [faces.md](../cc-marginal-coupling/faces.md) and [order.md](../cc-marginal-coupling/order.md) at the pin match their cited revisions `dcfbbe83a916dd0e71924ed84f5ec98a252b0b6c` and `023b8bd3d70fe2396806abc6087c2fd1957843f0`. The [two-swap identity](../cc-adversary/repairs.md#three-neighboring-arrays) at `e2fb753a16d674711b5401492d15a6cb9fa3ff22` has file digest `a0c974bb5fe6e4652b914b31e4c8d510e5c1f6ef681021f06b42739f3503b107`. The grid model at the pin has digest `8a44bb0aca026336d09dd6d348f00e4dceab0cfcbfefc7059cd048aaa67ac79b`. This verdict excludes the extra claims on unrestricted shared coordinates, selected laws and order statistics.

This was a statement-only start by a reused reviewer. I previously handled the moment, scale, dimension and equivalent-encoding checks and knew related grid, trade, reflection, carry and table arguments. I had seen filenames, summaries and strategy material, with no known prior reading of this exact proof. I froze the test of a shared vector recording the whole law, incompatible overlapping views, free equations, bipartite omissions, direct raw-bit changes and separate observing sets before reading the proof.

## Audit of the pinned construction

**Tight masks.** Use $`g(j)=(j-1)(j-2)/2`$ for the homogeneous loss per mask with $j$ hits. In the [span argument](../cc-marginal-coupling/faces.md#all-completions) at least $`r+2`$ fillers and two markers remain under restriction. Comparing two fillers leaves at least $r$ others. Cores with one and two markers force the common filler difference to be both $l$ and a solution of $`(r-1)l=0`$. A marker with one literal then kills the remaining differences.

The resulting quadratic on nonfillers is injective in the edge prices because its evaluations with zero, one and two nonfillers recover first the common filler price, then the incident prices and finally each remaining edge. Opposite literals together always contribute one hit. With and without a marker they force their pair coefficient to vanish and their two linear terms to sum to minus the constant. Adding a third literal determines the sum of its two cross coefficients. Even with duplicate labels this leaves at most one independent cross coefficient per pair of distinct free variables. Trades give the reverse dimension by evaluating the constant, singles and products. Hence the kernel is precisely the tight span, also after fixing any subset of variables.

**Reserves and mass.** In [the partial assignment construction](../cc-marginal-coupling/faces.md#integer-pairs-with-reserves-on-every-tight-mask), every remaining mixed term contains a disagreement with a fixed variable. A marker plus two literals realizes the product, and reversing one literal subtracts that product while adding a single. These corrections stay tight on the completions. The resulting linear loss is nonnegative on the entire Boolean cube, vanishes at zero and can be padded to the prescribed coefficients. The signed correction on the common tight span has cost at most $`d! B^{12}`$ per atom. For $`B=2^{r^3}`$, both $`d!`$ and the number of masks times any needed fixed polynomial are $`o(B)`$. This leaves the claimed reserves. All target pair changes have zero row sums, preserving singleton values and the mass. Integer pairs suffice, even though the weights in a tight-span representation may be rational.

For a disjoint pair $x,y$, the signed law $`Q=V_x-M_{D_y}`$ has just one negative atom $`D_y`$, of weight minus one. Its decoded change is the same four-edge trade for all $y$. The array is positive with loss minus one on the specified cut. Its mass is the same for all pairs. This fixes **one** proposed shared value $`u(Q)`$ by extending the affine formula at that mass. The signed law only defines a test point. Its feasibility is the conclusion required of the subsequent argument.

**Direct rows.** The signs setting the matched cancellation bits can be fixed before choosing any pair. For a direct inequality choose a level minimizing the sum of absolute matched prices. At each other level the two possible best discounts sum to at least that minimum. The probability all $`r+1`$ other levels miss half the minimum is at most $`2^{-r-1}`$, enough for fewer than $`2^r`$ inequalities. Any larger count already suffices. The inequality can now fail only if its one fixed score ranks $y$ above all one-hit competitors. Indeed the two possible bit changes at the minimizing level give the price difference plus at most half that minimum in error. The other level cancels the error. The genuine repair replaces weight on a tight mask by weight on $`D_y`$ at the same mass. The witness price difference follows by affinity. The two individual repairs at levels one and two and their simultaneous repair form three corners of a parallelogram whose fourth corner is the signed point, so every free equation holds. A tight mask exists even for an empty variable row, by taking a marker and fillers.

**Private pattern and column choice.** In a block take the surviving variables $J$ and fix both outside assignments, disjoint there. Every varying term of the signed input is hidden. The four trade units and all cancellation bits are fixed. On this pattern the loss polynomial of the parent's $`T_z`$ is

```math
         1-\sum_{i\in J}z_i x_i+\sum_{i\lt j,\ i,j\in J} z_i z_j x_i x_j
                =g(|z\cap x|).
```

Thus the correction to the proposed column lies in the restricted tight span. Its norm is $`O(B^6 r^2)`$, so the determinant bound puts its coefficients below $`B^7`$. This fits even the smaller reserve. The column law $`P_z`$ is nonnegative and has at least $`4B^6`$ at $`D_z`$. Its pair entries are integral. Its visible fields may be copied exactly. Fix **one private lift per column** at this pattern before the remaining row bits are chosen. Free pattern-specific equations can therefore only impose constraints that these same lifted columns satisfy.

**Private comparison at the pinned mass.** Write $`e=B^{-3}`$, $`c=B^{-6}`$ and $`\beta=e-c`$. In the pinned two repairs the coefficient at $`D_y`$ is at least $`3-\nu`$ for $`\nu=0,1`$. The one-hit competitor is supported entirely on tight atoms. Its subtraction costs at most $`2B^9`$ per ordinary tight atom and $`2B^{11}`$ per common tight atom. The hidden trade costs at most one more. The pair difference from $Q$ is

```math
   \beta B^{11}\sum_{i\in J}E_{i,1-x_i}
     -\nu\Delta'+4T_y-4B^3 T_z .
```

The potentially fractional term cancels, and $`\beta B^{11}=B^8-B^5`$. Every displayed term is hidden. The mass and singleton frequencies are unchanged. The fields fit because $`w\ge d^2(d+1)/4`$ dominates the required $`O(r^3)`$ bits. This checks actual binary words, including the cancellation bits on observed edges.

Averaging the genuine repairs with weights $`1-\beta,\beta`$ recovers $`(1+\beta)Q+cP_y-eP_z`$ also in the affine shared coordinates. If the block excludes the signed point, it admits a separating affine reading since the finite polyhedral projection is closed. The fixed pattern is nonempty by the common columns. Evaluating gives $`e s_z\lt c s_y`$ for every one-hit competitor. Farkas expresses the reading on the common columns as nonnegative multiples of the physical slacks and a nonnegative constant. Equation residuals vanish, including on unbounded fibers. Unless some one score wins, choosing a dominating competitor for each score and summing gives $`e s_y\lt(s_j+1)c s_y\le e s_y`$ when $`s_j+1\le B^3`$. The empty competitor set is vacuous and the earlier cost threshold covers larger blocks. This proves the pinned comparison.

My [separate proof](private.md) fixes a larger mass at the outset and combines lifts of a single genuine repair and the columns. It works with no projected separation, including blocks with zero inequalities. Both methods keep the proposed signed value the same across every block. Private variables are disjoint, so feasible witnesses at this one value coexist.

## Counts and the two regimes

In the pinned prefix argument, a complete interval of columns crossed with all rows whose allowed prefix contains that interval excludes every singleton hit. [Kaibel and Weltge, v6, 25 February 2016, proof of Theorem 1, p. 3](https://arxiv.org/pdf/1307.3543v6#page=3) give at most $`2^j`$ disjoint pairs in such a rectangle on $j$ variables. The last partial interval per row costs less than its length. Ties can only decrease strict wins. This yields at most $`3\cdot2^{3j/2}`$ wins per score. Every block has $`3^{m-j}`$ disjoint outside pairs to condition on. Thus arbitrary changes of the score across those outside pairs leave the same fraction bound $`3(2^{3/2}/3)^j`$. Direct scores use all $m$ variables. The union over scores must cover all disjoint pairs. Otherwise a forbidden corner passes on one shared vector. Writing $h$ for a common lower bound on $j$, this forces $`3s\ge(3/2^{3/2})^h`$. The [independent interval proof](order.md) directly gives the sharper maximum $`(1+j/2)2^j`$.

**Incident observations.** For $`m=\lfloor r/4\rfloor`$ the five-label groups use two literals, one marker and two common fillers per variable. The $`2m`$ fillers fit into the $`r-m`$ common pool. Each anchor destroys at most one group. Each block keeps at least $`m-\lfloor r/16\rfloor`$ groups, enough for both orientations, a constant and all pair trades. Their identities may vary by block. No global unobserved label is needed. This gives the exponential conclusion with $`h=\Omega(r)`$.

**Dense omissions.** After the deletion of at most $`\epsilon k/16`$ labels, the omitted graph still has average degree at least $`\epsilon k/3`$ for large $k$. The fourth-walk bound in the [pinned proof](../cc-marginal-coupling/coupling.md#placing-the-trades) counts the four required cross edges, with at most $`6k^3`$ nondistinct tuples. Thus each fresh ordered trade has conditional success probability at least a constant $`p(\epsilon)\gt0`$. This remains valid for bipartite graphs.

The pinned placement uses $`L=\lceil C_\epsilon\log k\rceil`$ copies and $`m=\lfloor\epsilon k/(32(2L+12))\rfloor`$. There are enough unused fillers. Exposing one variable's two orientations succeeds with conditional probability at least $`p^2`$. The exponential moment bound gives at least $`p^2m/2`$ successes except with probability exponentially small in $m$. The constant-trade failure probability is at most $`(1-p)^m`$. Product trials across the $L$ indices of a matching of $u$ pairs use disjoint labels. A union bound over matchings costs at most $`[m^2(1-p)^L]^u`$. For $`u=\lceil p^2m/16\rceil`$ and sufficiently large $`C_\epsilon`$ this is at most $`2^{-u}`$. Deleting the endpoints of a maximal bad matching leaves at least $`\lfloor p^2m/4\rfloor`$ successful variables with all products available. These probability estimates need no independence between their respective success events. The price per block permits a union bound over every block simultaneously unless the claimed lower bound already holds. This proves the first assertion with $`h=\Omega_\epsilon(r/\log r)`$, including arbitrarily small fixed positive $`\epsilon`$.

## Attribution and limits

The [published correlation-polytope result](https://doi.org/10.1007/s00454-014-9655-9) supplies the valid-set bound. [Atserias and Kolaitis, v1, 20 September 2020, Theorem 4, p. 33](https://arxiv.org/pdf/2009.09488v1#page=33) concern local-to-global consistency of given relations over a positive semiring. Here the private witnesses are chosen implicitly and can use all decoded pairs. The price concerns enforcing all cut signs at once. The [earlier response rank check](../cc-check-equivalent/review.md) charges a span of projected readings. Direct rows and block-specific readings may span all bit directions here. The additional comparison with dense graph minors is in [the placement note](placement.md).

I checked program and historical records, semantic paper matches on ordered disjointness, marginal consistency and graph placements, academic title searches, and references and citations under the available arXiv and published identifiers. The local history index reported staleness. Partial S2AG computer science data through 10 November 2026, Crossref links through July 2026 and arXiv updates through 29 December 2026 leave gaps. Some reference lists were empty. The minor paper by Alon, Krivelevich and Sudakov resolved in S2AG under the journal DOI. I found no separate journal identifier for the cited positive-semiring edition. I used the linked versions. Priority is open.

**Next decision.** Retain both restricted bounds. An arbitrary shared vector may have feasible choices that depend nonlinearly on the input or on a selected law. The key relation (1) in [the private argument](private.md) can then fail. A useful test is to seek a common lift on just the finite family of repair identities used here, allowing unrelated choices elsewhere. A private block seeing the whole raw input also evades the placement premise. The unrestricted separator cost remains open.

## Replay

The pinned scripts passed 45 partial assignments, 3,500 direct repairs, 40,500 flip prices, 160 orders, nine signed points, 16 columns, 16 private comparisons and 32 rounded repairs. [joint.py](joint.py) uses the pinned `faces.py` incidence helper with different orientations and three overlapping blocks at $r=5$. Each omitted graph is bipartite, and two have disjoint edge sets. The full measure is the shared vector. I checked nine signed laws, 16 common columns and 101 simultaneous repairs, including 11 lists of length $`B^3`$ stored by multiplicity. All 404 tests with matched cancellation bits passed. [placement.py](placement.py) checks the [finite graph cases](placement.md#finite-controls) and [order recurrence](order.md#verification).

The 15 relevant pinned and ten new Lean theorems checked with `#print axioms` report only `propext`, `Classical.choice` and `Quot.sound`. My files check the [private lift implication and affine identity](Private.lean) and the [sharp upper count](Order.lean). The face construction, scale and capacity estimates, common choice of direct bits, asymptotic placement and overall assembly remain hand arguments. From the repository root use

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-check-coupling
p=${d%/*}/cc-marginal-coupling
rev=40d790857fd93590e367000b2fee15cab73212bc
for f in faces order coupling; do
  git show "$rev:$p/$f.py" | cmp - "$p/$f.py" || exit 1
  python3 -B "$p/$f.py" || exit 1
done
python3 -B "$d/placement.py" || exit 1
python3 -B "$d/joint.py" || exit 1
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Faces Order Coupling; do
    git show "$rev:$p/$f.lean" |
      "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --stdin || exit 1
  done
  for f in Private Order; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean" || exit 1
  done
)
node graph/github_math.cjs "$d"/*.md
```
