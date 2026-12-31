# How much can every full projection be forced to retain?

**Global irredundancy under the specified prunings fails to give any uniform fractional saving.** Even with $k$ and $n$ fixed, $`2\le n\lt k`$, the supremum of $`R/s`$ over those irredundant graphs is one. It is never attained. The counterexamples can have exactly the physical maximum labels and comparison gaps of a genuine size minimum, including gaps under *every* simultaneous bypass. The extra paid gates are additions. **The question for size minima remains open.**

This is a candidate on [signed reuse](../../../../../../OBLIGATIONS.md) in the [sprint model](../../../../SPRINT.md). The distinction matters even at polynomial scale. Starting with a size minimum, any diverging factor in the allowed cost overhead suffices for the examples below.

## The choices in the infimum

Let $`N_k=1+k(k+1)/2`$. Prices are height $a$ and all singleton and distinct unordered pair prices $y$. For a binary word $x$ let $`p(x)`$ consist of its bits and corresponding products, $`c_x=(0,p(x))`$, $`e=(1,0)`$, $`H_x=e-c_x`$. The high cone is given by $`H_x\cdot w\ge0`$ for all $x$, where $`w=(a,y)`$. A simple wall has one equality, and generic excludes all within-wire vertex ties whose differences are outside $`\mathbb R H_x`$ for that equality. Some maximum must have a nonpoint exposed face at every such price. Zero and the coordinates are free. Count each physical binary addition and maximum once, with sharing, repetitions, arbitrary depth and all wires observed. No specified output, randomness or error is involved.

Pruning globally bypasses any collection of maxima to one fixed child each and may discard unused gates. It cannot redirect an addition to one input or replace the circuit by an equivalent one. Call a full graph irredundant when no cheaper pruning covers. Write $`R(G)`$ for the least cost over all retained $n$ positions, all high centers where the tight words project onto the entire smaller cube, and all further prunings that cover after the following restriction. Expose every face, bypass strict maxima, and substitute zero for the omitted prices. Keep height. Let $`L(k)`$ be the full minimum.

First test the free subcube with omitted singles negative and all other prices zero. Every desired direction survives. At this center there has to be at least one strict maximum. If all tied, induction through sums and hulls makes all vertices of each wire equally priced. Every difference then annihilates the center. This excludes every nonzero multiple of $`H_x`$ for a word using an omitted bit, impossible at a generic simple wall for that word. In particular $`R(G)\le s-1`$.

Next test the [selector centers](../../reports/strict.md). A retained payload may have several tight extensions. The zero-selector branch covers every payload by itself at the level of labels. Strict comparisons may be numerous, and tied comparisons can be redundant too. For example take independent terminal segments with endpoints $`e,c_x`$ for each label, using additions for the endpoints. Freezing a subcube leaves one segment per projected label. On the selector centers, after the strict bypasses all extra segments duplicating a projected direction can be dropped simultaneously. One segment of each direction has to remain, since different directions are nonparallel. These statements concern this fixture only.

For general graphs the [remaining graph proof](../../reports/strict.md#the-remaining-physical-graph) works at **every** center in the definition. The argument needs only that all projected labels occur. At a smaller simple price perturb the center by a sufficiently small positive multiple of its zero lift. The tight full labels now project exactly to the designated smaller word. Approach this point by simple generic prices, separating one tight label by an arbitrarily small Hamming penalty with constant absorbed into height. A physical maximum has positive exposed height width in the limit by finiteness and closedness for each pair of exposed vertices. For sufficiently small perturbations the new exposures are second exposures on the old faces. Projection preserves height. A bypassed strict maximum passes the width from its chosen child, and a sum of positive width has a child of positive width. Thus some remaining maximum has positive width. This first reduction is full, regardless of the later prunings.

## A necessary dependency

At the all-ones simple wall take positive singleton prices and zero pairs initially, with height equal to that word's score. There is an open patch in its hyperplane, so avoiding any finite list of proper cuts is possible. At such a generic point of **the graph being tested**, a nonpoint witnessing maximum has a vertex difference that is a nonzero multiple of $`H_{\mathbf1}`$. It varies in *every* price coordinate. A wire without a path from an input has every slope zero in that coordinate. Thus every full graph has a physical path from each input, even just to this one witness.

The same test on a projected, further pruned graph uses its own generic points. It does not assume preservation of the old contact or a choice of witnesses across restrictions. In support functions, variation at $w$ in coordinate $i$ is equivalent to

```math
 2f(w)\lt f(w+t e_i)+f(w-t e_i) \quad\text{for all }t\gt0.
```

Indeed two exposed slopes of different coordinate values imply the strict inequalities. Conversely, for small enough $t$ only the slopes exposed at $w$ can contribute.

## A first obstruction by dilation

Fix any full irredundant $G$ of cost $s$. Give each raw nonconstant input its own chain of $D$ doubling additions. Feed *only* the ends to $G$, obtaining $`G_D`$. The maximum signs, all tie hyperplanes and the full coverage test are unchanged. Every old wire polytope is multiplied by $`2^D`$. This holds also under any common bypass choices. Zero substitution and exposure commute with this scaling. A full pruning needs all $`N_k D`$ chain gates by the necessary dependency. Contracting the chains recovers a full pruning of $G$, so $`G_D`$ is irredundant. Likewise

```math
 s(G_D)=s+N_kD,\qquad
 R(G)+N_nD\le R(G_D)\le R(G)+N_kD.
```

For the lower bound each projected full pruning requires every chain on retained coordinates, and contraction gives an allowed full pruning at the same center in $G$. The upper bound lifts a pruning from $G$ with at most all chains. No saving for zero chains has been assumed. With $`r=k-n=\lceil\sqrt k\rceil`$, $`N_n/N_k=1-O(k^{-1/2})`$. Taking $`D=\lceil f(k)s/N_k\rceil`$ gives $`R(G_D)/s(G_D)\ge (N_n/N_k)f(k)/(1+f(k))`$. The next example works even if one monitors the multiplicities of **all** the bends.

## Keeping every gap unchanged

Use one chain from height, $`B_0=a`$, $`B_i=B_{i-1}+a`$ for $`1\le i\le D`$, $`B=B_D`$. Introduce two slots for each wire. The height slots are $`(a+B,B)`$. Every other input $z$, including zero, has slots $`(z,0)`$. For input pairs $`(u^+,u^-),(v^+,v^-)`$ use

```math
 \begin{aligned}
 \text{sum}\quad & (u^++v^+,u^-+v^-),\\[0pt]
 \text{maximum}\quad & \big(\max(u^++v^-,v^++u^-),u^-+v^-\big).
 \end{aligned}
```

All operations are ordinary gates. Preserve all maximum labels, trimming additions outside their ancestry. Write $`F_D`$ for the result. Its sole new source of height inside the implementation is through the chain, including the extra gate $`a+B`$.

Temporarily keep even the unused additions. Choose *arbitrary* global bypasses of maxima in the copy and make the same choices in $G$. At each wire $g$ with resulting original value $`f_g`$ the slots have values

```math
                    (f_g+t_g,t_g).
```

The shifts are linear. For height the shift is $B$, for other inputs zero. At **either** operation the shift is the sum of the two child shifts, even for a bypassed comparison. Indeed the two positive comparison inputs are the two original child values plus the same sum of shifts. This proves the identity by induction on physical gates. Trimming unused additions has no effect on retained values. Consequences include the following.

1. Every comparison gap before its own possible bypass agrees exactly, at every real price. The faces at corresponding retained maxima are translates. Nonpoint status is identical. Extra sum wires cannot invalidate the argument by changing genericity. Full coverage is equivalent to nonpoint coverage on a dense subset of each simple patch, by closedness of the finite union of nonpoint loci. The identity holds also after zero substitution. Exposure and mandatory strict bypasses therefore match, with the same choices available at all subsequent ties.
2. A full pruning of $`F_D`$ gives a full pruning of $G$. Globally bypass a discarded maximum too, with either child if it has no surviving uses. For a retained maximum, following any required original ancestry in the pruned graph follows actual positive slots in the copy. A sum uses both, an unbypassed comparison uses both in its two cross sums, and a bypassed one still uses the selected positive slot. One can therefore keep in $G$ just the retained maxima and their pruned ancestry. Each retained old gate charges its **own** retained positive slot gate, taking the comparison itself at a maximum. This injection is valid after reconvergence. Bypassed maxima have no old cost. The same reasoning applies on a projection, even if the cheaper original pruning discards some extra labels.
3. By irredundancy of $G$, a full pruning of the copy at the original size cannot lose a single maximum. With all maxima present, every addition kept in the initial trim is still used. Hence $`F_D`$ itself is globally irredundant. This argument handles simultaneous bypasses that might change which gates are useful.
4. The pruned original on any allowed projection is full, so a surviving maximum needs a path from height. The corresponding positive ancestry in the copy contains $`a+B`$ and its entire chain. Those $`D+1`$ gates are disjoint from the positive slots charged to old gates. This works at the free and selector centers, at the origin, and at centers with no distinguished choice of extension.

Consequently

```math
 D+1+s\le s(F_D)\le D+1+4s,\qquad
 R(F_D)\ge D+1+R(G),\qquad
 1-\frac{R(F_D)}{s(F_D)}\le\frac{4s}{D+1+4s}.
```

The last inequality even drops the $`R(G)`$ term. This proves the asserted supremum at fixed size parameters. From a genuine minimum $`s=L(k)`$, taking $`D=\lceil f(k)s\rceil`$ for any $`f(k)\to\infty`$ gives cost at most $`(f(k)+4)L(k)+2`$ and loss at most $`4/(4+f(k))`$. The maximum gap data can thus be those of a genuine minimum. The total size is strictly larger. Replacing both slots by the old graph saves the chain and is an allowed **redesign** in minimizing $`L(k)`$. It is outside the pruning rule. In particular this example does not decide a fixed constant factor window above the minimum.

## Exactness and scope

Let $P$ sum the polytopes of all physical maxima once, $`C=\mathrm{conv}\{c_x\}`$, $`K=\mathrm{conv}(C\cup\{e\})`$. In the second construction $P$ changes by a single translation, hence $`Q=P\cap(P+C-e)`$ changes by the same translation and $`P+C=Q+K`$ is preserved exactly. In the first construction use the [exact coverage equivalence](../../../../../parity-of-optimization/runs/parity-dec31/tickets/po-check-accuracy/review.md) afresh after dilation. No bound on the cost of $Q$ follows. Fixed precision can miss every generic wall of weight at least two. The translation preserves even these misses. The proofs use no lower threshold on positive margins.

A [single final comparison with shared suppliers](../ac-glue/links.md) is allowed, as in the [last-comparison control](../../../../../parity-of-optimization/runs/parity-dec31/tickets/po-check-wall/review.md). Every surviving comparison is treated simultaneously, including multiple witnesses. [Exponentially many irrelevant breaks](../../../../TRANSFER.md#failure-test-for-b) can be present. They require no enumeration and change none of the identities. A disconnected superfluous component would itself violate irredundancy. If starting from a padded cover, take a least-cost full pruning first, which exists by finiteness and is irredundant by composition. No constructive selection or complexity-class inference is needed.

The [strict count](../../reports/strict.md) remains an additive lower bound. The [two-order example](../ac-charge/common.md) allowed a redesign for prescribed groups. Both comparisons are at `f29b2957bc5a9a6b5909c072b6a4363bcb457ee8`. Here a single globally irredundant graph works against **every** center and every further pruning. To prove a fractional saving for minima still requires an argument using the freedom to replace addition subgraphs or other consequences of genuine minimality. Even the complete list of attainable maximum gap functions under pruning, without the cost of realizing them, cannot detect this obstruction.

## Prior work and checks

[Hertrich and Stargalla, v2, Section 1.1, page 2](https://arxiv.org/pdf/2607.11540v2#page=2) explicitly contrast free positive scaling with the logarithmic cost of an integer dilation under paid addition. [Zhang, Naitzat and Lim, ICML 2018, Proposition 5.1](https://proceedings.mlr.press/v80/zhang18i/zhang18i.pdf#page=6) use tropical rational slots. The [earlier transport](../ac-charge/orders.md#physical-contacts-and-predecessors) already uses the cross sums. The new point here is irredundancy under simultaneous bypass, the injection on retained positive gates and the forced cost remaining after *every* eligible projection. I searched the published sprint, the program index, semantic arXiv records on pruning and scalar gates, and offline references and citations for arXiv 2607.11540, 1805.07091 and their arXiv DOIs, and 1406.3065 and its journal DOI. The 31 December 2026 search used arXiv snapshot 316 with updates through December 29, November 10 CS links from citing years 2020 onward and July Crossref links. The scalar record gave 25 references and one citation in the CS subset. Other lists were incomplete, including missing outgoing links for the Jukna record. Editions and citing papers have not all been checked. Priority and independent review are open.

[Lean](Pruning.lean) checks doubling, scaling, the coordinate width test under scaling, insensitivity to absent inputs, forced label count given physical dependencies, and the translated slots and exact gap for all shared bypass decisions. The seven axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. Unfolding wires here is for values only. The support geometry, handling of trimming, injection for the translated implementation and size conclusions are written proofs.

[Exact fixtures](pruning.py) check 15,552 formal slope-set identities in a reconvergent graph over every mask of the other inputs and all simultaneous keep or bypass choices. For the free and selector segment fixtures at $`k=5,n=2`$ they check 384 terminal masks. Of 62 full masks, 52 discard additional tied terminals and 24 keep just four. These are structural checks on fixed examples.

```sh
d=programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/tickets/ac-charge-pruning
python3 -B "$d/pruning.py"
node graph/github_math.cjs "$d/pruning.md"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Pruning.lean")
```
