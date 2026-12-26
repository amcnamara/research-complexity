# How expensive are scattered layers with exceptional words?

**Supervisor deduction, hour one.** For native HALF-CLIQUE (HC) let $v$ be the graph order and $`N=\binom v2`$. For fixed [K3](2026-12-26-095217-startup.md#exact-comparison) let $N$ be its whole length and $`v=\lfloor\sqrt{N/8}\rfloor`$. In both cases write $`M=\binom v2`$, $`k=\lceil v/2\rceil`$ and use binary logs. Thus $`M=\Theta(N)`$. Work at large allowed lengths.

Take **any** $`d\ge1`$ distinct weights in $`I=[\lceil N/3\rceil,\lfloor2N/3\rfloor]\cap\mathbb Z`$. Suppose a circuit is right on every word at those weights with fewer than $`2^{\lfloor N/64\rfloor}`$ exceptional words **in their union**. There is no requirement outside those weights. Use one output, binary AND/OR, all unary NOTs including at inputs, unrestricted fan-out, depth and redesign, free constants and wires. Write $s$ for a size cap and $q$ for a NOT cap. Under the [sparse matching premise](https://github.com/amcnamara/research-complexity/blob/52886880b8b6d04e0892db7ddfc3bb50532a714f/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native/panels.md#seed-premise),

```math
\log(s+2)=\Omega\left(\max\left\{\log N,\min\left\{v,\frac{d}{2^q}\right\}\right\}\right). \qquad (1)
```

The implied constant is uniform over weights, $d$ and $q$. The same conclusion holds with the [finite vote theorem](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/PackedNegations.lean#L166-L192) for a finite input-independent law at these per-draw caps. In this variant success must be at least $`2/3`$ **at each word** outside a common exceptional set of the stated size on the selected layers.

[Simulation LIMIT](https://github.com/amcnamara/research-complexity/blob/b03f74276f81e6e1d1985d2787419d966db3a1df/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/caps.md) obtained $`d=O_B(2^q\log N)`$ at size $`N^B`$ for whole layers without exceptions, including the pointwise model. Our calculation varies size and permits holes in the layers. The [native selector construction](https://github.com/amcnamara/research-complexity/blob/5d1ccff69f6fcab1de43f0f854a6f3cd1ed408cc/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-density/stars.md) lets the smaller instances keep the original graph order even when $d$ is much smaller than $N$. The cost of gaps and avoidance of exceptional words use [positive weight padding](https://github.com/amcnamara/research-complexity/blob/8ae934dd6fc30795cd5a9b55945c6c917d483e9e/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/layers.md) and [disjoint images](reversals.md). No assumption of small ordinary circuits for the targets enters.

## One layer already forces many input wires

Put $`b=\lfloor N/64\rfloor`$. Pick **any** two distinct graph edges $`e,f`$ and a selected weight $w$. Choose a $k$-set containing $e$ and just one endpoint of $f$. This works even when the edges meet. Put all internal edges except $e$ high. Keep the outsiders independent and allow their edges to the core except at two designated core vertices different from the inside endpoint of $f$. There are $`J=(v-k)(k-2)`$ allowed edges, including $f$. An outsider lies in no $k$-clique. The graph answer equals $e$.

For HC use $`C=\binom k2-1`$ fixed ones. Compare $`(e,f)=(1,0)`$ and $`(0,1)`$. In the other $`J-1`$ positions reserve $b$ pairs, one high per pair. Set another $`w-C-1-b`$ positions high. This fits since $`C+1+b\le N/3`$ and $`C+J-b\ge 2N/3`$ eventually. Indeed $`C/N\to1/4`$ and $`J/N\to1/2`$. For K3 fix the two children to opposite endpoints, set all optional edges except $f$ low and use the ignored bits for the pairs and the remaining ones. The fixed ones including the high child and the exchanged one total at most $`N/8`$. At least $`13N/16`$ positions are ignored.

There are $`2^b`$ disjoint pairs of words at weight $w$, differing only at $`e,f`$, with opposite answers. Some pair avoids the exceptional set. Hence a deterministic circuit must read at least $`M-1`$ graph coordinates. With zero NOTs it needs all $M$ since omission of $e$ would leave the yes word below the no word on the observed bits. The deterministic support bound is sharp for a single HC layer with one NOT. Recover an omitted bit as the complement of the threshold at $w$ on the other bits, then use a monotone DNF. This statement concerns support only.

For a law, couple the two good words by using the same draw. With probability at least $`1/3`$ both answers are right, so the output cone must then touch the pair of coordinates. Summing over all pairs, the expected number of distinct graph inputs read is at least $`\binom M2/(3(M-1))=M/6`$. A connected cone of $s$ gates reads at most $`s+1`$ inputs. In both models $`s=\Omega(N)`$, without any seed premise.

## Pack many copies while keeping constant-weight room

For exact circuits set $`P=2^q`$. For the pointwise law set $`P=6(2^q-1)+1`$. Use

```math
h=\min\left\{\left\lfloor\frac v{384}\right\rfloor,
\left\lfloor\frac{d-1}{3P}\right\rfloor,
\left\lfloor\frac{v^2}{196608P}\right\rfloor\right\}.
```

As $`N\le9v^2`$ eventually and $`P\le6\cdot2^q`$, we have $`h\ge c_0\min\{v,d/2^q\}-2`$ for an absolute $`c_0\gt0`$. Below the seed threshold the support bound suffices. Otherwise take a promised host on $h$ vertices per shore at length $3h$. Use its $`l\le3h`$ actual edges. Omitting unused slots preserves monotone hardness by substitution. There is a perfect matching in the host since otherwise the function is constant. Put $`r=Pl\le d-1`$.

Use $`a=\lfloor v/128\rfloor`$ independent selectors and $`t=\lfloor v/(384h)\rfloor`$ panels with one leaf per host edge. Leaves are joined just when their panel is the same and both matching endpoints differ. Between each selector and one panel place one copy of the $l$ flags. There are $`at\ge v^2/(196608h)\ge P`$ slots. Keep $P$ of them and set all flags of the other slots to zero. Each of the $r$ free bits occurs once.

There are $`p=h+1`$ parts, one for the selectors and one for each left endpoint across **all** panels. The core has $`p+z=a+tl\le v/64`$ vertices. Join $`k-p`$ new singleton parts completely to each other and to this core. Every transversal now needs a selector and a matching in a single panel. The selector tests those matching flags in the same copy. Conversely a passing copy fills every part. This gives the exact OR on every assignment. No mixed witnesses are permitted.

For HC make the remaining $`v-k-z`$ vertices independent. From each allow a free edge to one representative of every part except two distinct added singletons. An outside vertex can belong to a clique of size at most $`k-1`$. Set all other outside edges low. The number $C$ of fixed ones and the number $J$ of adjustable edges satisfy

```math
C+r\le\binom{k+z}{2},\qquad C\ge\binom{k-p}{2},\qquad J=(v-k-z)(k-2).
```

Here **all** data edges already lie in the first count. It would be too restrictive to require $`r\le v/64`$. We have $`k+z\le13v/25`$ and $`k-p-1,v-k-z,k-2\ge12v/25`$ eventually. Thus $`C+r+b\le N/3`$ and $`C+J-b\ge2N/3`$. For K3 use the same graph with outside edges low. Include the high child in $C$ and take the ignored bits for $J$. Then $`C+r\le N/8`$ and $`J\ge13N/16`$ suffice.

Take $`r+1`$ selected weights $`w_0\lt\cdots\lt w_r`$. Reserve $b$ pairs in the adjustable positions as before. For source weight $i$ the desired extra count is

```math
u_i=w_i-C-b-i,\qquad 0\le u_0\le\cdots\le u_r\le J-2b.
```

Set $`u_0`$ positions high. For every $`i\ge1`$ tie $`u_i-u_{i-1}`$ further positions to the positive threshold $`[|x|\ge i]`$. Set the rest low. A shared prefix table uses at most $`2r^2`$ gates by adjoining one bit with an AND and an OR per cut. Every orientation of the reserved pairs embeds the full OR cube into the selected weights. Distinct orientations give disjoint images. Some **single** orientation avoids every exceptional word, independently of the input and any coins.

## Finish on the full OR cube

The composition costs at most $`s+2r^2`$ gates and retains the NOT cap. For deterministic exact answers the [disjoint OR argument](https://github.com/amcnamara/research-complexity/blob/52886880b8b6d04e0892db7ddfc3bb50532a714f/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-native/review.md#removing-nots-with-shared-gates) gives a positive circuit of that total size on one copy. The seed premise yields

```math
2^{\lfloor3h/c\rfloor}\lt s+2r^2.
```

For the law use the identity packing of the OR on $r$ inputs **after** composing. The seed rejects zero. Charge two shared constants, set $`S=s+2r^2+2`$, and take [the trial count](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/SignedSampling.lean#L83) in the finite vote theorem. Since $`P\gt6(2^q-1)`$, that theorem forces a positive seed test at cost

```math
R=1024(r+1)2^q,\qquad V=R(S+q+1)+40(R+1)^3+6.
```

Thus $`2^{\lfloor3h/c\rfloor}\lt V`$. In this case $`2^q\le P\le r\le N`$ and $`s=\Omega(N)`$, so $`V=O((s+2)^6)`$. Both arguments give (1). No repeated use of the law on independently drawn circuits is required by the embedding.

**Scope.** At $`d\ge v2^q`$ the exponential lower bound has the same order in the exponent as listing all $k$-sets. K3 also pays for its seed trees, at most $`O(N)`$ copies of a $`2^{O(m)}`$ monotone table with $`m=\mathrm{polylog}(N)=o(v)`$. At a fixed polynomial cap, even allowing $`2^{\lfloor N/128\rfloor}`$ exceptions per layer eventually forces $`d=O(2^q\log N)`$. This is an absolute count of exceptions. For instance on the middle HC layer the constant zero answer is wrong on a vanishing fraction, since a specified $k$-set occurs with probability at most $`2^{-\binom k2}`$ at weight $`\lfloor N/2\rfloor`$. A union bound over $`\binom vk`$ choices suffices. Replacing the exception bound by a small fixed error fraction would fail. No larger all-polynomial NOT exclusion follows.

**Checks.** Run `python3 -B layer_size.py` here. The [finite controls](layer_size.py) checked 1,217,268 edge exchanges, 131,072 assignments to four independent four-bit copies and six faulty models, and 1,787,424 capacity cases, of which 208,740 had positive $h$. The small graphs test the exact mixed-copy issue separately from the large-length estimates. See also [the disjoint padding replay](reversals.py). [Scattered.lean](Scattered.lean) checks existence of one clean image given a readable orientation, the finite offset bounds and both selector capacity inequalities. Its list and capacity proofs adapt [NATIVE's finite calculations](https://github.com/amcnamara/research-complexity/blob/5d1ccff69f6fcab1de43f0f854a6f3cd1ed408cc/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-density/stars.md#lineage-and-verification). From this directory run `lean +leanprover/lean4:v4.19.0 --trust=0 -DwarningAsError=true Scattered.lean`. The four declarations use only `propext`, `Classical.choice` and `Quot.sound` or subsets. The graph interpretation, vertex margins, probabilistic argument, translations and asymptotics are hand or imported steps. Independent verification and priority remain open.
