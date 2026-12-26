# How far from the ends can one positive selection work?

[The two native endpoint circuits](ends.md) are unconditional. The following converse in scale uses a separate matching bound. It applies even when a positive circuit can be redesigned using all the raw inputs. It also shows where perfect geometric coverage cannot be implemented at one polynomial price.

## Claim for scattered weights

Use the graph notation of [the radius proof](radius.md). Here $`u=\Theta(\sqrt n)`$ can be the direct or nested data order. Write $`L=\log_2 n`$. We use [the three-slot premise and constant convention](https://github.com/amcnamara/research-complexity/blob/8cad81080c40e33f656162d8c88671516b3eecdd/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-converse/panels.md#the-reverse-order-of-choices). Namely for some positive integer $`c_0`$ and all sufficiently large $s$ there is a bipartite host of maximum degree at most three on two shores of size $s$ whose perfect matching bit on $`3s`$ edge slots requires more than $`2^{\lfloor3s/c_0\rfloor}`$ positive gates. Unused slots do not affect the answer. See [Artsemyeu's declaration at the pinned revision](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/HalfCliqueMatching.lean#L76-L156). This external premise concerns deterministic exact size. I checked the declaration and use the bound without a dependency rebuild.

Fix the final price $`n^D`$ for a constant $`D\ge1`$, including the selector, all relabelings, preprocessing and guards. Put $`s=\lceil c_0(D+2)L/3\rceil`$. For all sufficiently large lengths **one** positive circuit at this price agrees with HALF-CLIQUE everywhere on at most $`3s`$ distinct weights of

```math
[W+2su,\ T-10s]. \qquad (14)
```

Thus it succeeds on at most $`2su+13s`$ mixed weights in total. In particular any band of mixed weights of width $`\omega(\log n)`$ on which it succeeds must lie within $`O_D(u\log n)`$ of $W$. By (8) and the sparse test, a polynomial positive circuit exists on the full low interval through $`W+C u\log n`$ for any fixed $C$. A different one exists from $`T-C\log n`$ through the high end. The degree can depend on $C$. Under the premise the two sizes of the accessible end intervals are sharp up to constants.

This extends [the middle-third cap](https://github.com/amcnamara/research-complexity/blob/b03f74276f81e6e1d1985d2787419d966db3a1df/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/caps.md#putting-the-control-inside-both-targets) by changing the lower and upper graphs available to the **same** placement. The positive count interpolation below is from [the earlier scattered-weight argument](https://github.com/amcnamara/research-complexity/blob/392ace1af4a608dcfb609b3a6eee47ef0a6e9af8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/layers.md).

## A matching test across the interior

Take the host for this $s$. It has a perfect matching, as otherwise its bit would be constant. Write $l$ for its actual edge count, $`s\le l\le3s`$. A positive circuit on those bits works on the slots by ignoring the rest.

Use $l$ vertices for the host edges. Join two of them precisely for disjoint host edges. Add one anchor, with its $l$ incidences to the edge vertices carrying exactly the $l$ input bits. Among these $`l+1`$ vertices a clique has at most $`s+1`$ members. Equality needs the anchor and a perfect matching whose flags are high, and that suffices.

The remaining $`w=u-l-1`$ vertices are padding. Give them a single fixed partition into $`k=b-s-1`$ balanced parts. Eventually $`k\le w\le3k`$. At the low setting take one representative per part, put all edges among the representatives and join them completely to the $`l+1`$ test vertices. At the high setting allow **all** cross edges between padding parts and all edges from padding to the test vertices. There are no other new edges. The padding contributes at most $k$ in the high setting. It already contributes $k$ to any positive matching witness in the low setting. Thus **every intermediate filling**, independent of the flags or chosen as an increasing function of them, gives exactly the matching bit at target $b$.

Let $`E_0,E_1`$ count ones at low and high settings with the flags zero. At low only $`b+l-s\le b+2s`$ vertices need be nonisolated. Thus

```math
E_0\le\binom{b+2s}2\le W+2su .
```

At high the missing pairs within the padding number $`\max(w-k,2w-3k)`$. Among the test vertices there are the $l$ absent flags and at most $`2l`$ missing pairs from conflicts, since each host edge shares an endpoint with at most four others. Therefore

```math
N-E_1\le \max(w-k,2w-3k)+3l
       \le (2u-3b+3)+10s . \qquad (15)
```

Indeed $`w-k=u-b+s-l\le u-b`$, while $`2w-3k=2u-3b+1+3s-2l`$. In particular $`E_1\ge T-10s`$.

## One circuit for all selected weights

Suppose one positive circuit handles at least $`l+1`$ whole weights in (14). Select any $`a_0\lt\cdots\lt a_l`$ among them. When $i$ flags are present, set

```math
p_i=a_i-i-E_0
```

additional edges high from a fixed ordering of the $`E_1-E_0`$ optional edges. Feasibility follows from $`0\le p_0\le\cdots\le p_l\le E_1-E_0`$ by the strict integer steps. Each optional position is a positive threshold on the flag count or a constant. One shared bank of all thresholds costs $`O(l^2)`$ gates by prefix counting. The graph has exactly $`a_i`$ edges. Substitution now contradicts the matching premise since $`n^D+O(l^2)\lt2^{\lfloor3s/c_0\rfloor}`$ eventually. Thus at most $`l\le3s`$ such weights can work. The remaining two mixed pieces have just $`2su`$ and $`10s`$ weights, giving the asserted total. A consecutive band longer than $`13s`$ must enter the low piece and cannot extend beyond the first $`3s`$ weights of (14).

## Two failures of affordability despite coverage

Under the premise take $`d=\lfloor L^2\rfloor`$. The following examples use one common positive price for all layers at each length.

1. In $`[T-d+1,T]`$, each of the first $`d-1`$ layers passes (1). All but $`O_D(L)`$ of these layers belong to (14). Their joint positive answer would contradict the cap.
2. Take $`A=W+\lfloor u L^{3/2}\rfloor`$. In $`[A,A+d-1]`$ each of the last $`\lfloor d/2\rfloor`$ layers passes (2), since adding $`\lceil d/2\rceil`$ to $b$ raises the binomial threshold by $`\Omega(ud)`$. Every one belongs to (14) eventually. Their joint positive answer is also excluded.

In either case any polynomial bank of compatible first or last cuts giving a complete cone cover would yield just such an answer by (4). Hence a favorable rank assignment at a fixed polynomial price cannot recover **these whole subintervals**. The obstruction leaves room for smaller growing widths inside (14). In particular there is no conclusion about sublogarithmic central bands.

## Checks

[Price.lean](Price.lean) checks the upper padding count, size split, monotone interpolation arithmetic and total mixed weight count. Lean 4.19.0 at trust zero uses only subsets of `propext`, `Classical.choice` and `Quot.sound`. [price.py](price.py) checked 138,912 parameter choices and compared the two fixed compatibility tables to all target subsets over 1,616 filled small graphs. The reduction and asymptotics are hand arguments. The controls use no external lower bound.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-cones
python3 -B "$dir/price.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Price.lean")
node graph/github_math.cjs "$dir/price.md"
```
