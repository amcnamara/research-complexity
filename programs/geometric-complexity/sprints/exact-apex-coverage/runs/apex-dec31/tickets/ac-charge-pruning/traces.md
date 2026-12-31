# Charging physical additions and both inputs of comparisons

**The origin realizes every allowed restriction once arbitrary further prunings are permitted.** This lets a proof retain any set of full labels projecting onto all smaller words. It need not be the tight set of a price. There is a quantitative test on physical input slots, including the additions. It applies to every graph in the [exact model](pruning.md#the-choices-in-the-infimum).

At each generic simple price take a trace of one first nonpoint maximum, as specified below. Mark the full word on both inputs of that maximum, on both inputs of each addition used in the trace, and on the selected input of each earlier maximum visited. For gate $g$ and input position $i$ let $`E_{g,i}`$ be the set of word labels ever marked there. Count a label only once per slot, however many patches and paths use it.

Write $`r=k-n`$ and

```math
      H(k,r)=\sum_{i=0}^r\binom{k}{i}.
```

For any group $A$ of physical gates choose one input $`i(g)`$ per gate. Then

```math
       \left|\bigcup_{g\in A}E_{g,i(g)}\right|\lt H(k,r)
            \quad\Longrightarrow\quad R(G)\le s-|A|.                  \qquad (1)
```

In particular at least $`L(n)`$ physical gates must **each** have at least

```math
                           \frac{H(k,r)}{s-L(n)+1}                     \qquad (2)
```

distinct full labels on **each** input. This holds for every choice of traces. If it failed, choose $`s-L(n)+1`$ gates with a smaller side below this threshold. The union bound in (1) would give cost below $`L(n)`$.

## What the origin permits

At an arbitrary center, computing the exposed faces is exactly evaluation of the original polytope graph with every strict maximum bypassed. Inputs are points, sums keep both faces, and ties take the hull of both faces. Linear projection commutes with each of these operations. Hence the same smaller graph results from zero substitution and those fixed bypasses at the origin, where every maximum ties and every label is tight. All additional bypasses compose in the physical graph by following redirected edges. Unused gates can be discarded at the end. Conversely the origin is admissible. Thus $R$ equals the least full cost after zero substitution and arbitrary pruning, minimizing also over the retained positions.

In particular successive projections even with arbitrary intermediate prunings can be represented by one pruning at the origin. The [composition argument for one-sided identities](counters.md#physical-pruning-and-composition) additionally exhibits a nontrivial combined high center with its required strict decisions.

## Which traces suffice

Fix a topological order. At each generic simple price for word $z$, take the earliest maximum with a nonpoint exposed face. All its earlier suppliers expose points by induction. Its two input slopes differ by a nonzero multiple of $`H_z=e-c_z`$. Trace both children back. At every visited addition follow both inputs. At each earlier maximum follow an attaining child, consistently at every use on this trace. If both attain they have the same slope. All decisions can be fixed per relatively open patch by the finite common subdivision. Taking a dense set of generic prices on each simple wall suffices.

For any label family $F$ projecting onto all words on a set of $n$ positions, keep the marks from $F$ alone. Let

```math
       J(F)=\{g:E_{g,0}\cap F\ne\varnothing,\quad
                    E_{g,1}\cap F\ne\varnothing\}.
```

Simultaneously bypass each maximum marked on just one input to that input. Bypass every unmarked maximum arbitrarily. Every addition touched in such traces has both inputs marked. Every retained maximum has both inputs marked as well. After following the bypasses, every predecessor of a marked input is a source or is itself marked on both sides. Indeed an incoming branch at a retained gate is marked somewhere. Along its trace each encountered bypassed maximum follows that trace, and the first surviving gate is in $`J(F)`$. Discard gates outside this set. This justifies **charging additions** without silently dropping any losing input of a retained comparison.

Each marked first comparison still contains both traced slopes at the corresponding inputs. Formally each wire can be assigned a finite set of slopes before taking convex hull. Addition forms pairwise sums. Maximum forms union. A pruning only removes possibilities, and traced sums and choices are still present. Thus both slopes still attain at the trace price. The same statement holds in a reconvergent graph, since every global bypass agrees with every relevant visit. The proof never pays per path.

Now take a smaller simple price for a payload word and lift it by zeros. Fix an extension $`z\in F`$ of that word. The lift ties the apex with this extension, possibly along with many others. It is a limit of original generic simple $z$ prices. Indeed add an arbitrarily small Hamming penalty against all other words, absorbing its constant in the height, then approach within the simple wall avoiding the proper cuts. By finiteness some traced first maximum and its two slopes recur along a sequence. The slopes still attain at the lift in the pruned graph, by closedness. Their projections still differ in height. They therefore witness the smaller wall in the fixed projected pruning. This holds with arbitrarily small original margins. No compatibility across prices other than the single mask of retained slots is needed. We have proved

```math
                               R(G)\le |J(F)|.                        \qquad (3)
```

For an irredundant graph at full size, every slot must be marked by **every complete choice of traces**, since otherwise the same argument prunes it at full size. The quantitative issue is how widely the marks spread.

## The size of the exceptional label set

Apply (3) to the complement of the union in (1). Its cardinality is strictly larger than $`\sum_{j=0}^{n-1}\binom{k}{j}`$. By the Sauer–Shelah lemma it projects onto every word on some $n$ positions. None of $A$ survives the rule for $`J(F)`$, which proves (1). For the combinatorial threshold alone equality need not suffice, as shown by the family of all words of weight below $n$. For any fixed retained positions one may instead just verify that the excluded union contains no entire fiber over a payload word. The marks are sufficient for this pruning. Other prunings may work even when a slot is marked.

A more direct test at a prescribed set $O$ of $r$ omitted positions uses the projection $`\rho_O`$ of the word labels to those positions. Taking each of the $`2^r`$ fixed omitted patterns in turn in (3) and averaging gives

```math
                R(G)\le 2^{-r}\sum_g
                |\rho_O(E_{g,0})\cap\rho_O(E_{g,1})| .               \qquad (4)
```

Both projections must contain the same pattern. The two labels realizing it may be different.

## A simultaneous necessary condition in genuine minima

Suppose $`L(k)=O(k^a)`$ and fix $`b\gt a`$, $`b\gt0`$. There are arbitrarily large record lows of $`L(k)/k^b`$, which tends to zero and is positive. At every such size, **for every size minimum**, all $`2\le n\le k`$ satisfy

```math
            R(G)\ge L(n)\ge (n/k)^b s .                             \qquad (5)
```

In particular, for every choice of traces the following two requirements hold at the same sizes.

* For $`r=\lceil\sqrt k\rceil`$, all but an $`O_b(1/\sqrt k)`$ fraction of the physical gates have both slots marked on at least $`2^{(1/2-o(1))\sqrt k\log_2 k}`$ labels each. Indeed use (2), $`\binom{k}{r}\ge(k/r)^r`$ and the polynomial cost bound.
* For $`n=\lfloor k/2\rfloor`$, a fraction at least $`2^{-b}-o(1)`$ of the gates have both slots marked on at least $`2^{k-1}/s`$ labels each, since $`H(k,k-n)\ge2^{k-1}`$.

Also at these sizes, every set of $r$ omitted positions has average normalized pattern deficit, the average over physical gates of one minus the summand in (4) divided by $`2^r`$, at most $`1-(1-r/k)^b`$. And every sequence of [row-space deletions](counters.md#consequences-for-genuine-minima) within that budget obeys the same fractional bound on cost removed. All these tests apply to all minima simultaneously. A single argument violating them at every sufficiently large size for each fixed $b$ would rule out a polynomial bound.

For a concrete sufficient payment in the other direction, take $`0\lt\delta\le1/2`$ and the requested $`r=\lceil\sqrt k\rceil`$. If for all large $k$ some minimum has a group as in (1) of size at least $`c k^{-1/2+\delta}s`$ for fixed $`c\gt0`$, then the [telescoping bound](counters.md#consequences-for-genuine-minima) gives $`L(k)\ge2^{\Omega(k^\delta)}`$. **The existence of the group is unpaid.** In the [shifted graph](pruning.md#keeping-every-gap-unchanged) the common addition chain is marked on every label. Every first contact requires a slope varying in height and hence a traced path from height through that chain. The conditional obstruction here really can be produced by extra additions under pruning irredundancy. Size minimality rules out that particular redesign.

## Restricting the direction test to wall patches

In a single application of the [counter lemma](counters.md#precise-statement) one can also test a smaller set of rows. On each original generic patch take the first comparison as above. Include its nonzero gap row if it is a selected gate. For every selected maximum in its entire ancestry include the actual input difference when its sign is the chosen strict sign. This uses **both** branches when defining ancestry, including losing ones. All these earlier inputs have point faces. The list need only cover the resulting rows over generic simple patches. If they lie in the specified union of spaces then the same cost in omitted positions suffices to remove the selected maxima.

Indeed use the center $w$ of the lemma avoiding all listed rows with nonzero projection. Make its mandatory strict bypasses. At each selected tie bypass to the side opposite to the tested strict choice. Fix a smaller simple price and its zero lift $v$. At $`w+\epsilon v`$ for sufficiently small positive $`\epsilon`$ the unique tight extension of that payload is the single full contact. Approach by original generic prices on this wall. Pass to a sequence with fixed first maximum and fixed earlier slopes. Strict choices at $w$ persist. The first maximum cannot be selected, since its row is a nonzero multiple of a tight word normal, orthogonal to $w$ with nonzero projection.

The required input slopes of this first comparison still exist after exposure, bypasses and projection. Induct on its full ancestry. Each original point slope in the sequence lies on the corresponding face at $w$ by finiteness and sufficiently small perturbation, and attains at the second exposure in direction $v$ by closedness. Addition preserves the claim. If a selected tie's fixed bypass differs from the choice on the sequence, either both slopes already agree or their difference is listed and annihilates $w$. In the latter case its projection vanishes. The alternate input thus gives the same projected slope by the induction hypothesis. This is why the test includes losing ancestors. For all other comparisons the needed choice is retained. Pruning only shrinks the respective exposed polytopes, so the two first slopes still attain and retain positive height difference. This proves coverage. It makes no assertion of value preservation off these patches. Composition with later full prunings is available via the origin.

## Scope and checks

The [exactness controls](pruning.md#exactness-and-scope) apply. The contact rows use exact equality without a margin threshold. Fixed precision can miss the required contacts. Apply the exact subtraction identity to a full remaining graph with each physical maximum counted once, without any bound on the intersection cost. One shared last comparison is permitted. Even if it is first on every patch, its two traced input networks may overlap. Other witnesses and exponentially many unrelated height breaks require no multiplicity charge or enumeration. These are existence arguments for physical prunings only.

For the set-family threshold see [Sauer, Theorem 1, pages 145–146](https://doi.org/10.1016/0097-3165(72)90019-2). The [mask proof](../ac-escape-menus/menus.md) also uses Sauer–Shelah to bound a rank defect. Here it is applied to the complement of the union of the chosen physical slot incidences. Compare the [common full ancestry argument](../ac-charge/common.md#quantifying-the-common-ancestry), which keeps both branches at every comparison. These published comparisons are at `ec1839e61e5717f3dff6d47b31fb93cccc8e770f`. I checked the published sprint and program index, semantic paper searches on shattering, and the offline academic graph under Sauer's journal DOI on December 31, 2026. The snapshots are as in [the first comparison](pruning.md#prior-work-and-checks). The graph gave 297 citing CS records and no outgoing references. I did not locate a preprint identifier for that 1972 result or check every later work. Priority and independent review remain open.

[Lean](Traces.lean) verifies the shattering and slot-count implication with the binomial sum through $`n-1`$, and both formal slope inclusions for shared maximum tags under a compatible bypass. The two slope proofs have no axioms. The three counting proofs use only `propext`, `Classical.choice` and `Quot.sound`. Physical reachability, attainment, limiting arguments, binomial complementation and the record-low consequences are written proofs. [Finite checks](traces.py) enumerate all 65,536 families on four bits, giving smallest deletions $`15,11,5,1`$ that prevent any full projection on respectively one through four bits, and check 255 marking patterns on a reconvergent fixture.

```sh
d=programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/tickets/ac-charge-pruning
python3 -B "$d/traces.py"
node graph/github_math.cjs "$d/traces.md"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Traces.lean")
```
