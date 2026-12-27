# The specified four-occurrence formula at two addresses

**Verdict — confirmed under the two external inputs below.** Put $`M=2^{32784}`$ and $`L=100000M^3`$. For every positive multiple of three $N$ with $`q=\lfloor\sqrt{(N-6)/288}\rfloor\ge L`$, every exact binary rectangle DAG of size $s$ finding a false clause on the assigned full input product satisfies

```math
\log_2 s\gt \frac{N}{576\cdot4\cdot8640\,L^2}-2 .
```

The bound holds for every fixed ordering of occurrences and triples. It counts all physical vertices including sinks. The displayed threshold includes equality. Near that threshold the numerical lower bound can be negative.

## Scope and prior exposure

I read [the assigned argument](https://github.com/amcnamara/research-complexity/blob/76e034c471ab67166c79a23d82874e61a1443002/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-regular/proof.md#L111-L131), its source and maps, and [the geometric construction](https://github.com/amcnamara/research-complexity/blob/76e034c471ab67166c79a23d82874e61a1443002/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-regular/minor.md) using `git show` at `76e034c471ab67166c79a23d82874e61a1443002`. All six evidence files and the parent result matched the default pin. This verdict covers only the specified eight-port family and the exact rectangle size inequality. It gives no verdict on width, other families or comparisons.

**Prior exposure.** Before the 05:47:33 UTC freeze I had reviewed TRACE, SIGNED, the general two-address host bound and the Boolean range theorem. I knew the four-occurrence control, the launch strategy, tuple trees, charge transport, the fixed-alphabet results and the general minor reduction. I had seen related ticket and commit text. This is a fresh test of the stated linear exponent with substantial prior exposure to its ingredients.

## External inputs

1. **Spectral estimate.** I checked [Hoory, Linial and Wigderson, Bulletin of the AMS 43 (2006), Construction 8.1 and Theorem 8.2, p. 503](https://webusers.imj-prg.fr/~julien.marche/Ref_GL_GT/LinialHooryWigderson_expander_survey.pdf#page=65). The graph uses the four specified shears and their inverses, counting multiple edges and self-loops. The stated nonconstant eigenvalue bound is $`5\sqrt2`$ for every positive modulus. I rely on this published statement. At modulus one the base cut inequality is vacuous.
2. **Polynomial calculus and lifting.** I checked the December 26 public Lean source at `1c9f5388130f439e65dc1f7cbf900ff4863ad0df` in Sam McGuire's repository. [Basic](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/Basic.lean#L25-L37) and [Lifting](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/Lifting.lean#L16-L17) give the full Index product, common vertex output and the exact binary cover model with children numbered before parents. [PolySyntax](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/PolySyntax.lean#L57-L68) uses literal products for all subcubes with a common answer. [TseitinSigns](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinSigns.lean#L22-L28) and [TseitinPC](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinPC.lean#L74-L83) give the connected rational obstruction. [AllDegrees](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/AllDegrees.lean#L23-L30) and the witness in [RectangleLower](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/RectangleLower.lean#L10-L19) fix $`M=2\cdot32768\cdot2^{32768}`$ before choosing the graph. I inspected these external preprint declarations and their model without rebuilding the external library.

## Source and exact constants

Use $`k=\lfloor q/L\rfloor`$, $`h=k^2`$. In either eight-port graph the matching uses each port exactly once because the four maps are permutations. A fixed point joins opposite ports. Distinct parallel moves on the base have different port ends. The graph is simple and cubic. Moving by an inverse unshifted shear and then its shifted version gives a unit step in either coordinate. Connectivity follows even with repeated base neighbors.

For the source let $T$ be a set of base points. Applying the Laplacian to its centered indicator counts each crossing once, giving at least $`(8-5\sqrt2)|T|(1-|T|/h)`$ crossings. The coefficient exceeds $`8/9`$. For a shore of $u$ ports with $`8h\le3u\le16h`$, write $`b,c`$ for cycle and matching crossings. Round each cycle to its majority side to obtain $T$. Each split cycle moves at most four ports for at least two cycle crossings. The number $r$ moved satisfies $`r\le2b`$. With $`a=8|T|`$, we have $`|u-a|\le r`$ and at most $`c+r`$ matching crossings after rounding, since each port belongs to one matching edge. Thus

```math
128h^2\le 9u(8h-u)
\le 9a(8h-a)+72hr
\le 648h(c+r)+72hr
\le 1440h(b+c).
```

The second inequality follows by factoring the difference of the quadratics. Hence $`b+c\ge4h/45`$, including both middle endpoints. This checks the [rounding input](https://github.com/amcnamara/research-complexity/blob/b17b22d8af279e640c0116c137e3d3ed8b77ec4f/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-width/width.md#the-explicit-cubic-graph) at its cited revision.

Take $`d=\lceil4h/135\rceil`$. Every middle cut has more than $`3(d-1)`$ edges. There are $`8h\ge4`$ vertices and no nontrivial zero cut. The external obstruction excludes degree $`d-1`$ over the rationals for returning any defective **vertex** on this raw graph. The lifting statement therefore forces

```math
d\le 256\lceil\log_2(2s)\rceil\lt256(\log_2 s+2)
```

for any size $s$ DAG for the $M$-address source, whose $`12h`$ coordinates cost $`32784\cdot12h`$ and $`M\cdot12h`$ bits. I check below why a size $s$ target DAG would give such a source DAG.

## Check of the geometric step

**Guest.** Split the charged origin's first cycle edge and put the charge at the inserted vertex. In [the selector](https://github.com/amcnamara/research-complexity/blob/76e034c471ab67166c79a23d82874e61a1443002/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-regular/proof.md#L44-L73) the leaves are the tuple vertices themselves. A degree-three vertex contributes $`M^3+3M(M^2-1)=4M^3-3M`$ vertices. The degree-two insertion adds $`M^2+2M(M-1)`$ and the three-way charge tree adds $`M^2-2`$ more. Distinct tree interiors and at least two leaves per data tree ensure simplicity. Every vertex has degree three.

In each of the $`k^2`$ cells the eight old vertices contribute $`8(4M^3-3M)`$. Even the origin with its extra $`4M^2-2M-2`$ has at most $`34M^3`$ vertices. The $`4M`$ outgoing and $`4M`$ incoming designated ends are separate roots, including for a return to the same cell. With $v$ guest vertices in a cell there are $`(3v-8M)/2\le51M^3`$ other edges. This accounts for the split cycle edge internally.

**Unit paths.** Write $`B=q/k`$ for cell side and $`e=1/B`$. All offsets are fractional parts in units of $B$. A horizontal step from offset $`(u,v)`$ uses midpoint first offset $`u-2v`$ or $`u+e+2v`$ modulo one. I checked the three sign regions in [the placement](https://github.com/amcnamara/research-complexity/blob/76e034c471ab67166c79a23d82874e61a1443002/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-regular/minor.md#L20-L43). On the low rows the minus and plus intervals lie in $`[-0.21,0.05]`$ and $`[0.45,0.711]`$. In the middle only $`[-0.59,0.09]`$ is used. On the high rows the intervals lie in $`[-0.55,-0.29]`$ and $`[0.79,1.051]`$. After reduction these avoid $`[0.1,0.4]`$ and the two choices on any one row are separated. Same-sign noncollision uses translation of the **actual** coordinate modulo $q$. Multiplication by $k$ need not be invertible. Vertical midpoints have the opposite inside and outside coordinates. Direct square-to-square shear edges are therefore still available.

**External connections.** For $`s_j=j/(1000M)`$ the four intended sums in the changed coordinate are $`0.36+2s_j`$, $`1.12+2s_j`$, $`0.365+s_j`$ and $`1.14+s_j`$. Rounding the tails up changes these by less than $`3e`$. The carries are exactly zero, one, zero and one. Wrapping by $q$ subtracts $k$ scaled units. Each move is a permutation of the coarse cells, so each head group appears exactly once per cell. On the left the height groups start at $`0.12,0.145,0.365,0.38`$, and on the right at $`0.12,0.14,0.36,0.38`$. Their spans are below $`0.001+3e`$ and consecutive heights within a group have nominal spacing $`1/(1000M)\gt3e`$. All $`8M`$ ends are distinct. Equal heights on opposite sides are harmless.

**Inside each cell.** With $`B\ge100000M^3`$, the last of $`34M^3`$ consecutive columns starting at the ceiling of offset $`0.15`$ is below $`0.16`$. The low rows starting at the ceiling of $`0.104`$, including one extra row above $`51M^3`$ edges, stay below $`0.106`$. Send both endpoints of each internal edge rightward by the unshifted shear at their own row. The joining segment has first offsets in $`[0.358,0.372)`$, clear of the columns. The destination cell map is bijective, so these low segments cannot collide across cells. External turns are above $`0.11`$. On each side order the columns from outside inward by increasing turn height. A lower turn never reaches a taller column, while a higher turn passes above every shorter one. Left and right turns stay on their own sides.

This gives disjoint connected branch sets with separate joining paths. In the eight-port graph expand the fine points into cycles. Join the three incident attachments in each branch set by a tree and take their median, allowing zero-length arms at coincident attachments. Arms share only the center. The result is a subdivision with a unique guest owner for every used wire. The [independent port test](checks.md#physical-ports) also constructs these paths explicitly at two test scales.

## Every surviving output

On the split edge duplicate the source address and complement Bob's table only on the origin half. The insertion always sees opposite bits. At the original charged vertex, one incident bit and the charge both flip, preserving its defect. Alice selects the tuple of incident addresses at each vertex. She sets address one on the paths connecting the selected tuples and on the path from the charge center to the selected insertion tuple. She sets zero elsewhere. On each data tree and link Bob supplies zero in the first cell and the corresponding split table entry in the second. On charge wires he supplies zero and one. This sends a one to the selected insertion tuple. Internal bits cancel in pairs. The charge center, insertion tuples and unselected tuples are satisfied. The only possible defects are at selected copies of defective original vertices.

Repeat both parties' data along each subdivision path. Start unused wires with address zero and both table entries zero. Move the charge from the guest center image to the prescribed host origin by complementing both table cells on a fixed connecting path, possibly empty. On a nonempty path this toggles exactly the two endpoint parities, even if the path uses otherwise inactive wires. Thus the defect set stays exactly at the specified centers. Both input maps are separate.

**Regularization.** The host has $`p=12q^2`$ edges and $`8q^2`$ stars. Each bit occurs eight times. Four copies used twice each receive one incoming and one outgoing occurrence. Each of $`4p`$ links adds five fresh bits with counts $`4,4,4,3,4`$. The six private clauses force $t$ by successively giving $`b\lor c`$, $`a\lor b`$, $`t\lor a`$ and $`t\lor\neg a`$. Hence the implications around a cycle force agreement in any satisfying assignment, which would contradict odd total parity. The positive triples use the remaining $`4p`$ occurrences exactly once.

There are $`24p=288q^2`$ variables and $`32q^2+28p+4p/3=32p`$ clauses before padding. The pad modulus $`\ell=(N-288q^2)/3`$ is integral and at least two. The four choices per index are distinct even at two, with each pad variable occurring four times. All clauses have three distinct variables. Projected stars and signs distinguish old clauses, fresh variables distinguish the link blocks, and the triples and pads have separate supports. Totals are $N$ variables, $`4N/3`$ labels, $N$ Alice bits and $`2N`$ Bob bits.

Copy the address and both cells of each host input to all four copies. Use constant-one tables for all other variables and fixed addresses there. All seven clauses per step, all triples and all pads hold, regardless of the fixed orderings. Every surviving clause identifies the defective host vertex by its original star. Its location identifies a fixed guest tuple and thereby a defective source vertex. The decoder is the same on the entire sink. No address is needed. Labels impossible on the image may be sent to any source vertex. Separate inverse images preserve the full root, every covering pair with arbitrary overlap and enlargement, and all shared nodes including empty rectangles and sinks. This proves the size implication without restricting the legal target domain or imposing a depth bound.

Finally $`q\ge L\ge3`$ gives $`N\lt288(q+1)^2+6\lt576q^2`$, and $`k\ge1`$ gives $`q\lt(k+1)L\le2kL`$. Since $`d/256\ge k^2/8640`$, the source inequality gives the strict displayed bound.

## Verification boundary

The [independent checks](checks.md) include exact integer endpoints, private assignments, shuffled copies and triples, and physical port traces. Local Lean covers the cut and exponent arithmetic and the Boolean link implication. I separately replayed the pinned `Grid.lean`, `Routing.lean`, `grid.py` and `route.py` using the cited `lift-width/checks.py` at `b17b22d8af279e640c0116c137e3d3ed8b77ec4f`. Those Lean checks cover midpoint separation and local tree and parity identities. The full placement, graph construction and all-output argument remain hand proofs. The generic host result with a logarithmic loss would not suffice here. Priority remains open.
