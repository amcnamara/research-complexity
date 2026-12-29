# A local torus knot adds two cyclic summands

**No positive multiple of $60$ works.** Keep the preferred $1/15$ surgery and the same top tuples. Even a single slot on a fixed eight-strand knot plat can change the abstract first integral homology of the specified connected five-sheeted cover. For an arbitrary source, after a single right stabilization the same change works on **every** connected five-sheeted action at once, including any supplied one and all its alternatives. All claims concern covers of the closed manifolds.

Use $C_r=\mathbb Z/r\mathbb Z$ for $r\ge 1$. Write $Y$ for the original cover. In the stabilization replace the one positive crossing by $`n=1+60k`$ signed half-twists, $k\in\mathbb Z$. The resulting matched cover satisfies

```math
H_1(Y_n;\mathbb Z)\simeq H_1(Y;\mathbb Z)\oplus C_{\lvert n\rvert}\oplus C_{\lvert n\rvert}.
\qquad (1)
```

Thus each nonzero change here multiplies the order of the torsion subgroup by $`n^2\gt1`$, even if the free part was nonzero. Taking $`k=Pj/60`$ works for any proposed $`P\in60\mathbb Z_{\gt0}`$ and every positive integer $j$. The failure rules out any identification via the drilled exterior and even a repair by permuting the finite set of connected classes when nonempty, by comparing the maximum torsion order.

## Cutting along the summing annulus

Use [the framed dictionary](../framed-period/period.md), [the independent check](../check-period/review.md) and [the supplied class](../planted-orbit/source.md) at `f43b7c758c35b268fc197567d34049784a906350`. In these plats a positive index passes the right strand over the left. A right stabilization adds a final adjacent pair and a single crossing of index $2b$ below the original word on $2b$ strands. The new upper generator is the one forced by the last bottom pairs, so the inverse forgets it. The original letter gives a curl. With $n$ in its place the old last bottom cap runs through a tied arc. A sphere about the new pair and the strip of crossings cuts the two old ends just above the strip. Closing these ends on the old side restores the old cap. On the other side the four-strand plat with only its middle two strands twisting is the ordinary two-strand braid closure with the two outside strands returning. This gives a connected sum with $D_n=T(2,n)$, allowing the mirror under the opposite sign convention.

The same top labels work in both directions by the $60$ half-twist dictionary, which also keeps the specified marks by copying corresponding arcs at retained cuts. A connected filled action has image $A_5$ and its knot meridian $m$ is a double transposition. Indeed the image is perfect by integral homology of the base, and all proper subgroups of $A_5$ are solvable. A meridian of order three or five has cyclic centralizer of that order and cannot satisfy $`m\lambda^{15}=1`$ with commuting longitude $\lambda$. A trivial meridian normally generates a trivial image. On the added summand the matched restriction is cyclic, since the two braid meridians coincide on the original curl. Their common involution is unchanged throughout the twist.

The following reasoning works for **any** knot tied into the arc when its action is cyclic via that involution. The two knot exteriors meet in a meridional annulus. On the old side the preimage is a connected exterior cover. On the new side there are three pieces, two copies of the connected double cyclic exterior cover and one ordinary exterior. Each is attached by one annulus, covering with degree two, two or one, respectively. The incidence graph is a tree. Mayer–Vietoris therefore gives the sum of the groups modulo the three core identifications, with no additional graph cycles.

In a degree $r$ cyclic exterior cover the lifted $r$-th power of a meridian splits off a free generator. The linking map downstairs divided by $r$ takes it to one. Killing that generator gives the first homology of the cyclic branched cover by ordinary solid-torus filling. Thus gluing eliminates exactly the three free generators on the new side, identifying each with the corresponding old meridional lift, with no relation imposed on the old group. The ordinary piece has no remaining summand.

The preferred longitude on the sum is the product of the two preferred longitudes based at the cut. Their writhe corrections add and both commute with the common meridian. Every lift of the added longitude is closed and zero in the homology of its piece. A Seifert surface lifts since each of its loops has zero linking, seen by pushing off that surface. Projecting the lifted slope relations onto the old group now gives precisely the old lifted $`\mu\lambda^{15}`$ relations, and the added terms vanish. In detail, each visit to the new longitude returns to the entering sheet and contributes a boundary. The remaining lifted walk follows the old slope, including all sheet changes along the old longitude. Lifts from every starting sheet suffice since the filling slope is primitive and killed by the action. This proves the splitting after the **preferred** surgery. In particular no constant blackboard framing was assumed. The result for a general cyclic summand adds two copies of the first homology of its double branched cover.

## The integral calculation

For $`n=2j+1`$ use the exterior presentation on two meridians $u,v$ with relation $`(uv)^j u=v(uv)^j`$. Indeed two crossings conjugate both labels by $uv$, so this is the first closure equation, and the product forces the other one. This works for signed $j$. In the double cover both meridians swap the sheets. Contract edge $u_0$, with subscripts denoting the starting sheet, and put $`a=v_0,\ b=u_1,\ c=v_1`$. The core $u^2$ gives $b$. The two lifted differences, left minus right, are

```math
(-(j+1),-j,j),\qquad (j,j+1,-(j+1)).
```

For example $uv$ contributes $c$ from sheet zero and $b+a$ from sheet one. In the basis $`a,b,b-a-c`$ the two rows become $`(-n,0,-j)`$ and $`(n,0,j+1)`$. Their sum kills the last basis element, leaving just $`na=0`$ and the free core $b$. This proves (1).

## A fixed supplied tuple and literal size

Take two old pairs, the empty shifted braid, the rotation $1,2,3$ and the torus cap from [the source construction](../planted-orbit/source.md#placing-the-supplied-cover-on-an-explicit-plat). With upper port one down use

```math
(1,2^n,3)\,(-3,4,3,-5,6,5)^5,\qquad
(21435,21435,42513,15432).
```

Here $2^n$ denotes generator two repeated with signed exponent $n$. The four permutations occur at odd ports, inverse entries at even ports. This is an explicit control in the supplied-class construction, with no assertion about the image of the archived compiler. Before the torus cap the first and last crossings are curls at the top and restored bottom. The middle twist gives $D_n$. At $n=1$ the old knot is an unknot. The supplied class is the constant action on that side. It is transitive on the full diagram and remains the unique such class by the cited cap result. More generally (1) applies directly to an additional stabilized curl on **any** archived instance. There is no need to recognize the compiler image of a modified diagram.

In the fixed control the travel by original top names is $`1,7,8,5,6,4,3,2`$. The strands in the changed slot are parallel, so the crossing disk has linking number of absolute value two with the knot. The writhe is $`9+60k`$. In the common exterior the knot slope is $`(1+15B)\mu+15\lambda`$ with $`B=4d`$ for the signed circle coefficient $d$ of magnitude $`30\lvert k\rvert`$, by [the slope calculation](../cover-products/application.md#a-common-link-exterior-including-the-surgery-core). The calculation here instead reevaluates the preferred longitude on each printed diagram. It gives the following nonunit Smith factors.

| $n$ | Literal crossings | Writhe | Factors |
|---:|---:|---:|---|
| $1$ | 33 | $9$ | $112,336$ |
| $61$ | 93 | $69$ | $6832,20496$ |
| $-59$ | 91 | $-51$ | $6608,19824$ |
| $121$ | 153 | $129$ | $13552,40656$ |
| $1801$ | 1833 | $1809$ | $201712,605136$ |

Thus the exact torsion order for $`N=32+\lvert n\rvert`$ literal crossings is $`37632(N-32)^2`$. The four labels cost $28$ bits in the [permutation-index encoding](../planted-orbit/applications.md). This uses the same witness for every $n$. For positive $k$, $N=33+60k$. One can take $k$ divisible by $30$ to retain even the [earlier Bockstein comparison](../ring-period/comparison.md).

With a growing number of independent slots, adding $s$ right stabilizations and changing each curl to exponent $1+P$ gives a factor $`(1+P)^{2s}`$ at cost $`s(1+P)`$ extra crossings and $7s$ extra witness bits. Apply the annulus argument successively. For fixed $P$ this is exponential in crossing count. The exponential scale is sharp for unrestricted plats measured by crossings. A knot diagram with $N$ crossings has a Wirtinger presentation with $O(N+1)$ generators, crossing relations of bounded length and one preferred surgery relation of length $O(N+1)$. Lifting to five sheets and contracting a tree gives $O(N+1)$ rows of bounded norm except at most five of norm $O(N+1)$. Hadamard's bound on any nonzero full-rank minor bounds the torsion order by $`2^{O(N+1)}`$ even with free homology, by the determinantal divisor formula. The count here charges each signed index once. Variable-width literal encodings can also charge logarithmically many bits per index.

## Replay and limits

[walk.py](walk.py) computes the lifted word chains using the two-strand transport formula and also processes the literal lists. A path stores each endpoint and the vector of traversals of upper-generator edges with signs. Multiplication appends the second path at the first endpoint. Contract the first spanning tree in generator and sheet order, using one-based columns $`1,3,11,13`$ in the control. Rows are the four bottom products and $`m(m^{-w}U)^{15}`$ from all five starts, with $U$ the raw oriented underpass word and $w$ the signed writhe. All endpoints are checked. Contracting a tree leaves a presentation of integral homology by the remaining edges modulo the lifted rows. The script uses integral row and column operations including the divisibility test for Smith form. The direct computation is supplementary to (1).

As a second test it compares the actual integral matrices with the [previous literal walk](../ring-period/witness.py) at the same pin. In [that six-plat](../ring-period/obstruction.md), changing letter 16 from exponent $-1$ to $59$ takes factors $112,336$ to $2,696864$ and order $37632$ to $1393728$. Here the crossing circle permutation itself has two transpositions, in contrast with the trivial circle permutation in the local torus insertion.

[Annulus.lean](Annulus.lean) proves the invertible coordinate change, the exact relation lattice for all integer $j$ and the core coordinate. Lean 4.19.0 reports only `propext`, `Classical.choice` and `Quot.sound` across the four declarations. The interpretation of lifted words, topology, numerical Smith tables and size estimates remain outside this formalization. The proof awaits independent review.

```sh
t=programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets
d="$t/integral-slots"
rev=f43b7c758c35b268fc197567d34049784a906350
git diff --exit-code "$rev" -- "$t/ring-period/witness.py" "$t/one-filling/filling.py" "$t/planted-orbit/transport.py" "$t/planted-orbit/trace_check.py"
PYTHONPATH="$t/ring-period:$t/one-filling:$t/planted-orbit" python3 -B "$d/walk.py"
(cd lean && ~/.elan/bin/lean "../$d/Annulus.lean")
```
