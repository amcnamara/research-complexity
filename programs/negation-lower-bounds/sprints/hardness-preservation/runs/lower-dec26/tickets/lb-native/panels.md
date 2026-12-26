# Which panel pays for a half-clique?

**Native HC.** Put $`n=\binom v2`$, $`k=\lceil v/2\rceil`$ as in [Kardeş v1, p. 4](https://arxiv.org/pdf/2612.00464v1#page=4), and take binary logs. Set

```math
L=\lfloor\log n\rfloor,\qquad r=\lfloor\log L\rfloor,\qquad H=L-r .
```

Assume the sparse seed below with constant $c$. For every fixed integer $`A\ge1`$ and all sufficiently large $v$, **every** exact single-output HC circuit with

```math
q\le H-\lceil\log(2048c(A+1))\rceil
\qquad (1)
```

has size greater than $`n^A`$. Equivalently the necessary NOT count at that size is **at least one more** than the right side. For **one budget excluding all polynomials**, take any integer $`w(n)\to\infty`$ with $`w(n)\le H`$ eventually and put

```math
L_{\mathrm{HC}}(n)=H-w(n).
\qquad (2)
```

For example $`w(n)=\lceil\log(r+1)\rceil`$ works. Each fixed degree is eventually excluded by (1), including the extra degree needed for any constant prefactor. All comparisons are on triangular lengths. Zero elsewhere gives a total family. For $`v\ge4`$, one of $v$ and $`v-1`$ is an odd factor greater than one of $`2n`$, so $n$ is never a power of two. The [opening conditional upper budget](../../../../../../../negation-bounds.md) $`\lceil\log n\rceil-1=L`$ thus exceeds (2) by exactly $`r+w(n)`$. No fixed margin below $H$ excluding all polynomials, overlap or class separation follows.

## Seed premise

Use one sequence of bipartite hosts of maximum degree three on both shores of size $`h=\lfloor m/3\rfloor`$. List the neighbors of each left vertex in three fixed slots. Ignore empty slots and trailing bits up to $m$. The total monotone function $`g_m`$ asks if the selected edges contain a perfect matching. It rejects zero for $`h\ge1`$. A certificate chooses a valid slot for each row with distinct right partners and requires each chosen flag. Distinctness gives a bijection because the shores have equal size.

The only hardness premise used here is that some fixed positive integer $c$ gives

```math
M(g_m)\gt 2^{\lfloor m/c\rfloor}\quad\text{for all sufficiently large }m,
\qquad (3)
```

where $M$ counts binary AND and OR gates in unrestricted monotone DAGs with free constants. The external source is [Artsemyeu's matching seed](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/HalfCliqueMatching.lean#L120-L221), 25 December 2026. The [prior host audit](https://github.com/amcnamara/research-complexity/blob/f15a0436771080a73fd15ea04acf436351fb7098/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/audit.md) and [build receipt](https://github.com/amcnamara/research-complexity/blob/f15a0436771080a73fd15ea04acf436351fb7098/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/build.md) cover this pin. In detail, on subgraphs of the chosen host, read each actual pair at its slot, fill spare slots by constants and share at most two constant gates. The host gate graph then has at most $`M(g_m)+m+2`$ nodes against $`2^{\kappa h}`$ for fixed $`\kappa\gt0`$. Increasing $c$ absorbs all additive charges. No efficient choice of host is needed. The external Lean build belongs to that earlier run. This deduction uses the stated premise.

## An explicit specialization for half-clique

The following proof uses uncolored positions. It spends more clique places than [the finite colored packing](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/CliquePacking.lean#L323-L398), which also handles smaller thresholds.

For $`m\ge3`$ let $`d=\lceil\log m\rceil`$, $`D=(2d)^d`$ and $`J=\binom{2d}{2}^d`$. Each side has $D$ positions, the words of length $d$ on $`2d`$ symbols. A panel index $j$ fixes an unordered pair of distinct symbols in each coordinate. Take the first $m$ binary orientations in lexicographic order. Each orientation $i$ gives opposite words $`(x_{ji},y_{ji})`$. Three facts matter.

1. Each side in one panel has $m$ different endpoints. An ordered endpoint pair determines the symbol pairs and their orientation, hence at most one $`(j,i)`$.
2. For $`i\ne i'`$, $`x_{ji}`$ and $`y_{ji'}`$ agree somewhere, so this crossed pair belongs to **no** panel. This is inducedness in the union of designated edges.
3. The count satisfies $`J2^d=D^2(1-1/(2d))^d\ge D^2/2`$ by Bernoulli's inequality, so $`J\ge D^2/(4m)`$.

Use $a$ groups per side. Index the independent blocks by $`(\alpha,\beta,j)`$. Write

```math
t=2D+1,\quad T=2m+h+t,\quad u=k-T,\quad
a=\left\lfloor\frac{v-u-J(3h+t)}{3D}\right\rfloor,\quad B=Ja^2.
```

Require $`u\ge0`$ and $`a\ge1`$. The following rules assign **every unordered pair** of distinct vertices a constant or one positive variable.

* Left vertices are $`(\alpha,x,b)`$ with a bit $b$, right vertices $`(\beta,y)`$. On the same side require equal groups and distinct positions. Between sides use $`X_{\alpha,\beta,j,i}`$ if $`b=1`$ and $`(x,y)=(x_{ji},y_{ji})`$. Otherwise use one. There are exactly $`Bm`$ variable edges, all distinct, even though their endpoints can be heavily shared.
* For each $j$ take $t$ marker vertices and three choices per row. Treat each marker as a separate part and each row as one part. Join controls only in the same panel, in distinct parts and with compatible choices. Require distinct partners between chosen rows. Isolate invalid choices. Each control permits only data positions of its own matching. A row's slot demanding flag $i$ also requires $`b=1`$ at left position $`x_{ji}`$.
* Add a planted clique of $u$ fillers joined to all usable core vertices. Isolate the remaining $`v-u-J(3h+t)-3aD`$ vertices. All pairs incident to isolates are zero. The total input count is still $n$.

**From a passing block.** Take its markers and witnessing rows, all $m$ matched positions on both sides in its two groups, and the fillers. At each left position use the actual input bit as $b$. Each diagonal edge is present and every off-diagonal pair is the constant one by inducedness. This gives $k$ vertices.

**From an arbitrary clique.** At least $T$ core vertices are needed. Data alone supply at most $`2D`$, hence there is a control. All controls agree on $j$ and bind both sets of positions. Now at most $m$ data vertices fit on each side and at most $`h+t`$ controls fit. Equality forces all parts, positions and fillers. The same-side edges fix one group on each side. Every required row sees its left bit set and its matched right position occupied, so the corresponding edge forces that flag in **the same block**. This proves exactly the OR on the whole block cube.

In the pinned colored version the same argument bounds data alone by twice the color count, then uses injectivity of colors on each matching side. Its surplus vertex names map back to core names by a left inverse. Adjacent names cannot have the same image by irreflexivity, so these extra names cannot inflate a clique. Our isolates give a separate implementation. The construction also works with $`k=\lfloor v/2\rfloor`$ after recomputing $u$ and $a$.

## Why both geometric checks matter

Take the two-flag AND certificate, with rows requiring one flag each. Both matchings use left positions zero and one. Their ordered lists of right partners are $`(0,1)`$ and $`(2,3)`$. Give the first panel flags $`(1,0)`$ and the second $`(0,1)`$. Both fail. The two active left positions and right positions zero and three are mutually adjacent. They would pass with the first panel's controls if right membership were omitted. With membership intact, neither panel admits them. If the lists are instead $`(0,1)`$ and $`(1,0)`$, edge ownership is unique but inducedness fails. Flags $`(1,1)`$ and $`(0,0)`$ lose the first panel's valid witness to a crossed zero.

[Finite fixtures](fixtures.py) enumerate all core subsets of the required size and their flag supports. The toy has two left and at most four right positions, so one marker suffices to make the target seven. With no marker, six data vertices pass even at zero. Separate fixtures break left and right group equality. Run `python3 -B fixtures.py` here. Both parities passed 96 intact and 160 adverse truth-table rows plus 8,446 arithmetic checks of (1) given the capacity inequality. These checks use tiny certificates and do not test (3).

## Removing NOTs and rounding the bound

Substitute these labels at the input of **any** HC circuit. Constants, wires and fan-out are free. Every binary AND, binary OR and unary NOT, including input negations, counts once in the DAG. No size or NOT charge increases.

For completeness, the disjoint-OR argument credited to Cruz in [Thompson, Lemma 5, pp. 3–4](https://zenodo.org/records/25165298/files/Negation_Bounds_for_CLIQUE_via_Edge_Packing.pdf#page=3) works as follows. If $`2^q\le B`$, set surplus blocks to zero and split the rest into two equal halves with target $`F(x)\vee F(y)`$. If there are no NOTs just keep one block. Otherwise the first NOT reads a monotone signal $`p(x,y)`$. Replace its output by $z$, writing the remaining output as $`W(x,y,z)`$. If some losing $x$ has $`p(x,0)=1`$, then $`W(x,y,0)=F(y)`$ for all $y$. Otherwise $`p(x,0)\le F(x)`$, and

```math
F(x)=p(x,0)\vee W(x,0,1).
```

When $p$ is zero the substitution is exact, and when it is one the first disjunct suffices. Keep the original shared gates of $p$. Later NOTs can depend on the replacement. Each step pays at most one OR for a removed NOT. At the last NOT the OR is dispensable by monotonicity of $W$ in $z$. Thus $`s_{\rm bin}+\max(q-1,0)`$ binary gates suffice for the seed, at most the starting total size. The exact finite excluded budget at a size below $`M(g_m)`$ from this packing is $`\lfloor\log B\rfloor`$.

For $`m=c(A+1)(L+1)`$, all of $`D,J,T,J(3h+t)`$ are $`v^{o(1)}`$ since $`d=O(\log\log v)`$. Eventually $`a\ge v/(12D)`$ after rounding down. Hence $`B\ge v^2/(576m)\ge n/(512m)`$. As $`2^H\le2n/L`$ and $`L+1\le2L`$, (1) gives $`2^q\le n/(512m)`$. Equation (3) now exceeds $`n^A`$. The changing block size is a restriction of one fixed HC output.

**Attribution.** The near-logarithmic order is already in the cited Cslib Frontier result, even for pointwise randomized circuits under its conventions. The deterministic argument here combines the box calculation of [Thompson, Lemma 8](https://zenodo.org/records/25165298/files/Negation_Bounds_for_CLIQUE_via_Edge_Packing.pdf#page=9), the separate panels of [Nunley v1, section 13](https://hexagonmath.org/pdf/2612.04373v1#page=21) and the slot certificate above. [Sheshadri v2, Lemma 18](https://arxiv.org/pdf/2608.07611v2#page=31) already packs polynomially computable increasing tests on polylogarithmic blocks at both roundings. No priority claim.
