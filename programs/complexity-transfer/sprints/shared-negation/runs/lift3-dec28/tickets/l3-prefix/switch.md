# The choice of positive changes the prefix bound

**Candidate, separate from the [minimum obstruction](prefix.md) at `77502b1a38b160fc759a7eb50fb447cf271af927`.** Keep exactly that ordered split host, circuit, charge, physical size $`O(P^6)\le P^8`$, $`k\le\lceil\ell\rceil-16`$ NOTs, both closures and zero error. Keep one wire product throughout each comparison. Here $`\ell=\log_2 P`$.

| Selection of each positive | Best bound from scores through depth $j$ on the indicated sequence |
|---|---|
| [CONTROL](../../../../CONTROL.md) minimum | $`O(P/\ell)`$ for every order and tie |
| Largest positive transcript strictly below the negative maximum | $`(m+1)2^j=\Theta(P)`$ for the choices below |

The second row changes the selection rule. The earlier obstruction is universal over eligible products for the first rule on this circuit. The second row is an existence result on this same circuit. In particular, the rank example does **not** block every way to certify distinct words by short prefixes.

The first product uses $`m=\Theta(P/\ell)`$ and $`j=\lceil\log_2\ell\rceil`$ with the direct Lift2 promises. The second uses **identical total tasks**, $`T=\ell(\log_2\ell)^2`$, $`m=\Theta(P/T)`$ and $`j=\lceil\log_2 T\rceil`$. Both depend on the three lower premises in the [Lift2 closeout](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing). All Lift2 links here use `c060812c806717c8acbca153a2de1d39121b3dfc`. The selector analysis itself needs only the stated product and grouping facts.

## A different certified walk

At the current exterior let $t$ be the actual transcript at the fresh block's top and $b$ its maximum on negatives. Use the same topological order throughout. The guard gives $`\min_{R} p\lt b\le t`$, so we can always choose

```math
 a=\max\{p(x): x\in R,\ p(x)\lt b\}.
 \qquad (5)
```

Save any attaining positive, then recompute the exterior. This preserves strict descent and interleaving with the negative maxima. Scoring needs only the distinct actual positives. Neither the extremizations nor the weights are operations performed by the separator.

Consider the [reviewed selector](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-split/independent.md) of (3) in [the obstruction](prefix.md). The number $D$ of crossing incidences is linear in $P$, $`2^k=\Theta(P)`$, and $`2^{k-1}\le\lfloor D/4\rfloor\lt 2^k`$. Put $`T=\ell`$ for the direct version or use $T$ above for the total version. Take $`m=\lfloor cP/T\rfloor`$ with $c\gt0$ sufficiently small and $`j=\lceil\log_2 T\rceil`$. Thus $`m\lt Q=2^{k-j}`$ since $`2^j\lt2T`$ and $`2^k\ge D/4`$. Eventually $`1\le j\lt k`$.

We arrange the rank at the image of the logical top to be

```math
 r_0=4(2^{k-1}-1)+2 .
```

In both installations below there is a negative losing exactly two rank units and a positive losing exactly four, at **every exterior reached by the specified choices**. If the current rank is $`4t+2`$, the negative has transcript $t$, hence $b=t$. The positive has transcript $t-1$, hence realizes (5). Choose that positive to resolve ties. The new rank is $`4(t-1)+2`$. By induction the actual values including the initial one are

```math
 p_i=2^{k-1}-1-i,\qquad 0\le i\le m.
```

They all have the prefix with integer value $`2^{j-1}-1`$. Its unit indicator has $`W=2^{-j}`$ and $`\alpha=1`$. This attains the trivial maximum $`(m+1)2^j`$ at this depth. For minima on the very same substitution, (1) of [the obstruction](prefix.md) gives the first row since $`2^j=O(T)=o(P/\ell)`$. On the direct product, the empty-prefix score alone gives $`m+1=\Theta(P/\ell)`$ for **any** separator under the cap. Thus the minimum rule's uniform order for short prefixes is sharp.

## Direct installation

Use the [simultaneous witnesses](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/independent.md#simultaneous-witnesses) on $m$ disjoint connected retained regions $`U_i`$ of size $`\Theta(\ell)`$. We recall the constants to specify hardness. In the [fixed construction](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/review.md), with first skeleton order $`n=\lfloor v/(10A)\rfloor`$, degree bound $`\Delta`$, packing expansion $\epsilon$ and coverage $\rho$, choose $`t_0=\lceil C\ell\rceil`$ owners per piece. It is in $`[\lceil\log_2 n\rceil,n]`$ eventually. There are at least $`\rho n/t_0`$ pieces. The socket middle boundary is at least $`\lambda t_0`$ with $`\lambda=\epsilon/[3(1+(\Delta+\epsilon)/2)]`$. Choose $C$ large enough that

```math
 \lambda t_0\gt 768\lceil\log_2(4P^{12}+2)\rceil .
```

The induced packing, fixed-alphabet Index lifting at $`q=2^{32784}`$ and connected rational Tseitin degree exclusion then rule out even $`P^{12}`$ monotone gates on each piece. Indeed the pulled-back rectangle DAG would have at most $`2P^{12}+1`$ nodes including sinks and yield degree at most $`256\lceil\log_2(4P^{12}+2)\rceil`$. Its source is connected, has at least four vertices and odd charge. The [tuple and tree simulation](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#simulate-each-source-under-every-adjusted-odd-charge) takes internal address rows and internal slope columns with one marked anchor. The higher exponent is just slack in the auxiliary hardness premise for identical promises below. The separator cap stays $`P^8`$.

Read full host ports in each $`U_i`$. Positives contain a coherent assignment supported on internal edges. Negatives are subsets of the slope columns with a singleton right side at **any** vertex of $`U_i`$, enlarging the set including the original marked anchor. With internal slopes $s$ extended by zero, a column requires $`\sum_{e\ni w}s_e x_e=[w=o]`$ at the port of vertex $w$, marked at $o$. This excludes every internal coherent row by summation. Combine positive rows by union, zero elsewhere. For one negative block take a path from the physical charge to $o$ with edge indicators $a$. Host tables $`(a_e,a_e+s_e)`$ give exactly the desired column inside and enable every port outside, irrespective of the other block words. The public charge never moves.

All exterior ports start enabled. We can pin a crossing incidence at an exterior vertex to zero by disabling precisely its tuples with address one there. All positive witnesses still work because this edge is not internal to any active piece. Negative coverage survives deletion. At logical top all group lists are subcubes with exactly these fixed coordinates, hence rank drops one per pin. Since $`|U_i|=O(\ell)`$, at most $`O(m\ell)`$ incidences lie at active vertices. By reducing $c$ this is at most $D/8$. As $`D/3\le r_0\le D`$ eventually, we can pin exactly $`D-r_0`$ exterior incidences.

A connected $`U_i`$ meets a growing number of the bounded selector groups. The internal edges between them connect those groups, so there are at least four internal crossing edges in every piece eventually. In the fresh block choose one such edge. Require a one at one end and a zero at the other by restricting the tuples at those vertices. This is a negative column with slope one only on this edge and mark at the first end. Alternatively fix four distinct internal crossing incidences to zero, leaving the all-zero row as a witness. This is a positive. Every new restriction is on a fresh boundary coordinate, including when groups are shared. Group lists still allow all internal bits and all remaining crossing bits. Thus the losses are exactly two and four, respectively.

### If the partial tasks must be identical

The pieces above need not be isomorphic. A single promised task has positives $`\prod_i R_i`$ and negatives $`\prod_i D_i`$ over all $m$ slots, with mixed inputs unspecified. Use $m$ independent copies. From copy $i$ wire only its slot $i$ to the host. Every required completion still maps correctly, and the projected local positive and negative images are unchanged. Unread slots cost no wires or gates. The arity per copy can now be $`O(P)`$.

Here is why the common promise remains hard. Each slot admits two laws on its positives and negatives such that **all** monotone tests of size $`P^8`$ have signed acceptance gap less than $`1/(2m)`$. Otherwise apply the [two-law voting argument](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-transcripts/review.md#audit-of-the-implication) with parameter $R=2m$, padding the input count bound to $P$. At each round use a test reaching that gap against the current laws. In $`N=2P(16m^2-2)`$ rounds this gives an exact separator at cost $`NP^8+N(N+1)=O(P^{11})\lt P^{12}`$ eventually. This contradicts the piece bound. Now change the product of all negative laws to the product of positive laws one slot at a time. At each change, conditioning on the other slots gives a monotone test on one slot of no larger size, so the total gap is less than $1/2$. An exact separator for the common promise would have gap one. This argument needs no independence inside a slot and gives no total guarantee for mixed slots.

## Identical total installation

For a version with answers on **every** assignment, take the [hard block of logarithmic order](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-shallow-front/proof.md#a-hard-block-of-logarithmic-order) at order $`t=\lceil C'\ell\rceil`$ for a sufficiently large fixed $C'$. It tests binary span membership of the unit target with a permission per column. It has top positive and is hard above $`P^8`$ by the same three premises, using the whole auxiliary skeleton and middle boundary at least $`\epsilon t/3`$. The coefficient equations with disabled variables forced to zero have $O(t)$ total occurrences. Use raw permissions without bypasses or majorities. Equality trees, parity trees and subdivisions give a simple subcubic guest of size $O(t)$ counting vertices and edges.

Use the [checked expansion and elementary routing](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-shallow/review.md#installing-independent-copies) inside packed regions at owner scale $`\lceil C'' T\rceil`$, now with $`T=\ell(\log_2\ell)^2`$. The order per region is $`\Theta(C'' T)`$ with uniform bounded degree and expansion, so guest capacity a constant times $`C'' T/\log_2^2(C'' T)`$ suffices for large fixed $C''$. Packing gives $`\Omega(P/T)`$ disjoint regions. Install the equations on their subdivisions, padding unused incidences there by zero. A unary permission enables the one tuple by its wire and the zero tuple always. Keep all vertices outside the installations unrestricted initially. Only $`O(mT)`$ vertices are used. As each selector group has bounded size, taking $c$ small leaves at most $D/8$ crossing incidences in groups touching an installation.

In the other groups, choose $4m$ crossing edges with mutually disjoint endpoint groups. There are at least $`D/2-D/8`$ edges between untouched groups, and each greedy choice rules out at most a constant number. This suffices since $m=o(P)$. Give four edges to each block. At one end of each edge allow zero always and one on a new wire $a$. At the other allow one always and zero on a new wire $b$. All other coordinates there are unrestricted. These are positive wires and constants. Each edge is feasible exactly for $`a\lor b`$. The common total task is therefore

```math
 f(X)\ \land\ \bigwedge_{\nu=1}^4 (a_\nu\lor b_\nu).
```

It retains the hard restriction with every pair at top. For $`(a,b)=(0,0)`$ on one edge and all other new bits high, the loss is two and the input negative. For $`(a,b)=(0,1)`$ on all four, the loss is four and the input positive, with the hard part at top in both probes. The four ORs are genuine required factors of the projected decision. No new NOT or auxiliary report is used.

At logical top before final pins the rank is at least $`7D/8`$, since every untouched group has full hull. Reserve all endpoint groups, costing $O(m)$ further incidences. In remaining untouched groups zero pins change the top rank one by one. At full pinning of those groups the rank is at most $`D/8+O(m)\lt r_0`$. Stop at exactly $`r_0`$. Nothing about the probes changes.

To verify the substitution on every completion, feasible hard assignments extend by zero on unused edges and by a permitted bit per added edge. All pins agree. Conversely every local constraint under a fixed word is affine. If one required factor fails the joint system is inconsistent. Select equations summing to $0=1$ and add them locally. Each edge has equal coefficients at its ends, giving its slope, and the local right sides sum to one. Their sum modulo two with the physical charge vector has even weight, so it is the incidence vector of a set of edges by connectedness. Use these edge bits as offsets. The resulting two-entry tables cover every enabled tuple, even when other blocks have arbitrary inputs. This is the [affine projection argument](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-escape/projection.md). The map is fixed before all answers.

## The unresolved test on a general circuit

For (5), at each reached exterior the step consumes $`t-a=(t-b)+1+(b-a-1)`$ integers. The first extra term measures how far even the highest negative falls below the current top. The second counts absent positive values just below that negative maximum. Here both terms vanish. One sufficient certificate on another circuit is a fixed product and a path along which the sum of these step costs is at most the initial transcript modulo $`2^{k-j}`$. This gives the same prefix until the path ends. More generally, $L$ visits in $b'$ bins give $`L2^j/b'`$. A large step alone does not force a large average. No bound of this kind for arbitrary shared producers is proved. In particular, on the total installation the circuit could answer the four ORs of a restricted copy by monotone gates. Their effect on this specific implementation need not survive redesign. Neither row of the comparison strengthens the unconditional lower bound.

## Checks

Run `python3 -B switch.py` here. On the square of a 36-cycle with singleton groups it checks all 768 four-OR words across the three reached exteriors, including explicit positive rows or common tables. The executable indexes edges by step length first, then starting vertex. It also checks 98,358 padding, phase and prefix cases. This toy has no hard factor. [Switch.lean](Switch.lean) verifies the maximum and predecessor step, common bin and gap identity arithmetically. Physical placements, hardness, identical-promise reduction and gate charges remain hand arguments. The [ordered signs calculation](../../reports/2026-12-28-ordered-signs.md) at `d040a7b5cfc0b7d33665d81a8adef5eccad821ce` uses the same opposite edge constraints on the whole host. Here the probes share one fixed hard product and are chosen at successive reached exteriors. No priority claim or independent verdict for this extension is intended.
