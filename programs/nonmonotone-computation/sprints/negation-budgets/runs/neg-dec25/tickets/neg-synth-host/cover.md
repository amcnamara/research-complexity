# Exact logarithmic seed lengths for matching on prefixes

**Claim for HOST.** Assume the [fixed layout and block costs](https://github.com/amcnamara/research-complexity/blob/8892938698443ba16858689bf392edb177df112d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/prefix.md) of revision `889293869`. Even the all-length hypothesis of Cslib Frontier's [`asymptotic_of_packed`](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/PackedSize.lean#L74-L87) holds for the dual of its perfect matching predicate. There is no new randomized extraction step. The argument below supplies the projections for the published theorem. It takes the layout as input and gives no independent verdict on HOST's proof.

## The length constraint

Write $`F_m`$ for perfect matching on a prefix with $N=N(m)$ bits and $`L=\lfloor\log_2 N\rfloor`$. Take either frozen slots indexed by length, with $`r=\lfloor N/3\rfloor`$ vertex pairs, or actual edges indexed by $r$ with $`r\le N\le3r`$. Use the last complete interval $`[2^j,2^{j+1})`$ where $`2^{j+1}\le r\lt2^{j+2}`$. Thus $`N\lt12\cdot2^j`$ and $`j+2\le L+1\le j+4`$.

For every fixed integer $`d\ge1`$, CF asks for copies at **exactly** $`\ell=d(L+1)`$ bits of **one** seed family hard at all large lengths. At $d=1$ even the first group of complete small blocks has at least $j+1$ rows per block, so $`3(j+1)\gt\ell`$ eventually. Padding the raw three-slot input does not explain the specialization. HOST's finite vote argument can use sufficiently large blocks directly. The following stronger interface works even for small $d$.

Let $P$ be the fixed rounded number of kinds per torus point. For every $`\ell\ge3P`$ let $`B=P4^h`$ be the largest such size with $`3B\le\ell`$. Let $`h_\ell`$ be PM on this block with the three-slot convention and ignored tail. Use $`g_\ell(x)=1-h_\ell(1-x)`$. Define the finitely many smaller seeds arbitrarily. Since the full block has a matching, $`g_\ell(0)=0`$. An exact monotone test of size $s$ for the dual gives one of size at most $s+2$ for the unextended block by duality and fixing the tail. HOST's cost thus requires

```math
2^{2B/P}\lt 3B+s+2,\qquad 3B\le\ell\lt12B
```

eventually. As $`2B/P\gt \ell/(6P)`$, $`s=2^{\lfloor\ell/(12P)\rfloor}`$ is impossible for all sufficiently large $`\ell`$. This fixes the seed and hardness constant before any choice of degree.

## Projection between block sizes

For $`B'=P4^{h'}\ge B`$ there is a $k=B'/B$ sheeted bipartite cover of the smaller block by the larger. Work before the right shore is renumbered. Reduce both torus coordinates modulo $`2^h`$ and preserve state and kind. Three facts suffice.

1. The [four affine moves](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Foundations/Combinatorics/Expander/GabberGalil.lean#L95-L102) and their inverses commute with this reduction since $`2^h`$ divides $`2^{h'}`$. So do [words in the moves](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/Expander.lean#L44-L70) and the products with [fixed state permutations](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/Explicit.lean#L38-L58).
2. At a [split port](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/DegreeThree.lean#L43-L53), every external edge of color $c$ downstairs lifts to a bijection between the two endpoint fibers. The permutation upstairs sends the first fiber into the second and both have size $k$. Internal path edges and extra diagonal kinds lift by identity on the sheets. Port labels keep different colors distinct even when two moves have the same endpoints on a small torus. All edges upstairs are accounted for.
3. Relabeling a shore preserves the cover by conjugation. Match edges by endpoints after undoing any numbering. Local sorted slot numbers need not agree.

Activate every lift of a selected edge and no lift of an unselected one. A perfect matching downstairs lifts by the edge bijections. Conversely, for any set $X$ of left vertices downstairs, a perfect matching upstairs must send the $`k|X|`$ vertices over $X$ into the $`k|\Gamma(X)|`$ vertices over its selected neighborhood. Cancel $k$ and apply [Hall's theorem](https://doi.org/10.1112/jlms/s1-10.37.26) on the finite equal shores. This proves equality of the two PM answers on every pullback. For the background on replacing matrix entries by permutation blocks see [Vontobel, Definitions 36–38](https://arxiv.org/pdf/1107.4196v3#page=16).

## Packing with the same coins

Fix $`d\ge1`$ and set $`i=\lceil\log_2(2d)\rceil`$. The layout eventually gives the following complete blocks in group $i$ of interval $j$.

```math
2^i(j+1)\le B'\lt4\cdot2^i(j+1),\qquad
b=\frac{2^{j-2-i}}{B'}\gt\frac{N}{192\cdot4^i(j+1)}.
```

Here $`B'\ge2d(j+1)\ge d(j+4)/3\ge B`$. For each copy use an independent $`\ell`$-bit string. At each real edge of that copy upstairs read the slot of the corresponding edge downstairs. Repeated reads **within** a copy are legal in [`Packs`](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/PackedNegations.lean#L73-L79). Fix the rest of the prefix to its diagonal alone and any ignored target bits to constants. Each block is complete and disconnected from the rest. This gives an AND of the $`h_\ell`$ on the full product cube.

For the dual $`F_m^*(x)=1-F_m(1-x)`$ flip the constants in the projection and leave the variable reads unchanged. The result is the OR of $b$ copies of $`g_\ell`$. Thus $`K_d=192\cdot4^i`$ gives $`N\le K_d(L+1)b`$, as required. Dualizing each circuit swaps AND with OR, flips constant labels, retains NOT and preserves the DAG. There are no extra NOTs. Input complementation permutes the correctness conditions, so the same input-independent coin law works with identical worst-case resource bounds. CF now gives, for every fixed size degree $A$ and every sufficiently large prefix, pointwise success at least $2/3$ at size at most $`N^A`$ only if

```math
q\ge L-\lfloor\log_2 L\rfloor-D_A.
```

The projection concerns the proof. The original target still has independent bits for distinct edges. There is no assertion about an arbitrary hard graph sequence, which may lack any cover maps.

## Verification and a failed extension

[Cover.lean](Cover.lean) proves ascent, descent to Hall's inequalities, and their combination given Hall sufficiency on the base. From `lean/` run `lean ../programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-host/Cover.lean` with Lean 4.19.0. `#print axioms` gives none for `ascend` and only `propext`, `Classical.choice` and `Quot.sound` for `descend_hall` and `matches_iff`. Finite Hall sufficiency is an explicit premise. The concrete cover, seed arithmetic and specialization to the external theorem are hand arguments.

Run `python3 controls.py` here. It checks local bijections, edge multiplicities and one lifted matching for toy split tori at sides 1, 2 and 4, plus 162 length cases. It also falsifies the same wire rule for the predicate EVEN that every component has even order.

For example take three states, four ports and all internal path edges. Ports 0 and 1 use the two horizontal shears differing by translation by one, with unchanged state. Retain these edges at states 0 and 1. At port 2 retain the edges from states 0 and 2 of the shuffle sending 0 to 2, 2 to 1 and 1 to 0, with unchanged coordinates. Drop port 3. At side one, two components each have three old vertices expanded to paths of seven vertices, hence order 21. Pulling back to side two joins the two horizontal positions, giving four components of order 42. EVEN changes value. This example uses the same split format without any hardness claim for its blueprint. It leaves the independent full-block argument for EVEN intact.
