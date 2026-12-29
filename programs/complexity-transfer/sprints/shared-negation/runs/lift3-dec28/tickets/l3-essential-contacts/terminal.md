# Two terminal exteriors for all switch settings

**Candidate for reuse.** Keep [the model and order (2)](bands.md#decision-and-intervals) and [the physical construction (7)–(9)](path.md#changing-the-component). Even **pooling every switch setting in one comparison** leaves at most $O(P/\ell)$ disjoint certified intervals on (2). This holds with all negatives against the upward closure of the tested positives, or all positives against the downward closure of the tested negatives. We give an exact retraction on the trial family and a separate observation valid on both full closures.

## Positive flags from the raw words

Divide the ports into the interior $I$ of the two pieces and the exterior, cutting the two demand edges at their interfaces. A vertex contributes all its ports to just one side. On every other crossing require address zero in the canonical assignments. If there are edges from one piece to the other, impose agreement on them inside $I$. Compute four increasing flags.

* $A$ requires two fixed exterior assignments. For each opposite pair of demand bits $(d,h)$ use $g_i=d$ for every buffer, $h$ in the core, the constant $d$ on every connector path and $h$ on each probe. Include all pins. Test that the prescribed stars are present at every exterior vertex for both assignments.
* $E$ requires an assignment from a short list for each equal pair $(d,d)$. For each $0\le j\le m$, try $g_i=d$ through buffer $j$ and $g_i=1-d$ thereafter. Use $h=d$ in the core. A joining path takes the value of the buffer on its right throughout. Each probe takes $h$. Check presence as above, taking the OR over $j$ separately for each $d$.
* $D$ says there is **no** proof of opposite demands by pair equalities or inequalities in the exterior. At a vertex relate two incident edges by a parity if every present star obeys it. For the construction first take formal absences of raw ports. Each relation is an AND of absences of violating ports. Lift each edge to two copies recording the running parity and connect copies with the specified difference. Test reachability from the first demand edge at parity zero to the second at parity one. Dualize this whole positive computation, exchanging AND with OR and interchanging constants, now using the original raw ports. This gives $D$ with no physical complements. A path forces the opposite parity in **every** actual exterior assignment, even when the graph of relations has branching or inconsistent parts.
* $J$ is the OR of enabled **interior** stars setting one of the other crossing addresses to one.

The price is $O(P^3)$ even by ordinary all-pairs transitive closure. No exterior pattern is supplied. On the words (9) one has $A=1,J=0$. A connected setting has $D=0$ by following the copies and one opposite probe. If there is no connection, let $j$ be the last buffer joined in the initial run from zero. No probe in that run is on and the next join, if any, is off. Both equal templates indexed by this $j$ work, including the possible disagreement of the free path value with the last initial buffer. Thus $E=D=1$ there. Conversely $E$ entails $D$ everywhere, since an equal assignment excludes a proof of opposite parity.

Let $B_o$ be affine hull feasibility on the interior with all nondemand crossings zero and **some opposite pair** on the two demands. Let $B_f$ allow any pair with the same zeros. These two bits are increasing on the raw cube. Each is a signed circuit of size $O(P^3)$ on just $`t=|I|=O(\ell)`$ bits by [the elimination calculation](bands.md#arbitrary-repeated-wires-and-both-generated-closures). The following tests work beyond the installed words.

```math
 \begin{aligned}
 A\land(B_o\lor(E\land B_f)) &\quad\text{rejects all } V,\\[0pt]
 (J\lor D\lor B_o)\land(J\lor B_f) &\quad\text{accepts all } U. \qquad (10)
 \end{aligned}
```

Indeed a passing first test gives a compatible exterior assignment and interior hull feasibility, impossible under a common covering table. A positive with $J=0$ has a row using all the other crossings at zero. If $D=0$ it must have opposite demands. Thus on

```math
 \mathcal H=\{A=1,\ J=0,\ (D=0\ \lor\ E=1)\}
```

$B_o$ decides both signs in the opposite case and $B_f$ decides both in the free case. The first test accepts every positive in $\mathcal H$ and the second rejects every negative there. They retain those respective guarantees on the upward and downward closures.

All occurrences of interior bits can be marked, so (10) satisfies [(3) and the dual rule](bands.md#one-sided-positive-simulation). Thus the same cut set and literal $P^8$ bound apply to the whole union, including arbitrary overlaps, mixtures and signs followed by closure. This works with arbitrary exterior networks where these flags can be supplied at the stated price, with alternative lists of witnesses. Up to $O(P^3)$ choices of logarithmic scope at these costs fit the joint bound. There is no separate charge per compatible switch setting.

## Exact terminal comparison

Restrict to (9) on the union of the two common interior families and the full interior tops. Use the switches in any order. These are all fixed points in the original residual. Every state on a common positive or a top is positive. At a common guarded column interior the sign is negative precisely in the connected case. In the other case use the two actual zero rows with the templates from $E$.

Write $E_1$ for the all-on exterior and $E_0$ for the all-off one. Keep the interior and replace the exterior by

```math
             E_1\lor(D\land E_0).                                  \qquad (11)
```

This positive map costs $O(P^3)$. Since $E_1\subseteq E_0$, on the stated domain it fixes the two terminal exteriors and maps each word to one of them, preserving its **actual sign**, (9) and $Z$. The common expensive negative test still occurs at the all-on terminal and retains the last single-probe covering witness. It need not have exactly the same set of all covering tables. All contacts in the final series have nonzero witnesses there.

For any supplied vector $W$ sufficient on the two terminal images, with a decoder of the vector alone, use one copy after (11). On every chain the **entire vector sequence** is a sequence on a comparable terminal chain. On any of the positive, negative and combined domains, its maximum number of changes is exactly the corresponding maximum on those terminal images, since they are fixed. The same holds if $W$ was a joint observation of several circuits. With fixed interior there is at most one change, and there are none among connected settings alone. This statement compares realized heights. It does not assert preservation of signs by (11) on arbitrary inputs outside the trial domain.

## One full observation

Here is a separate construction for the full promise. It keeps the numerical positive and raw height ceilings of [the signed conversion](../l3-moving-fixed/plateau.md#heights-trajectories-and-the-grid) at `2df5ec2c961d1fc340e27df084b52c152b379e1b`. It also gives a constant bound along **any** active subsequence on our fixed interior scope, even when the interior data vary. We allow unrestricted signed producers and raw bypasses.

Use $`K=\lfloor |x|/w\rfloor`$, $R=1+\lfloor P/w\rfloor$, $`i=\lfloor |x_I|/w\rfloor`$, $r=\lfloor t/w\rfloor=O(1)$. Take $w=\lfloor c\ell\rfloor$ for sufficiently small fixed $c$. Both $i+B_o$ and $i+B_f$ have positive thresholds. At threshold $j\ge1$ use [(4)](bands.md#one-sided-positive-simulation) with start $(j-1)w$ and width $w$ on the interior. The answer must be the specified bit inside that bin, zero below it and one above it. Feasibility is increasing, so its false set is downward closed, and the induction gives exactly these values on **all** inputs. The same gives cuts of $2i+B_o$ and $2i+B_f$ by using the cuts of $i$ at even indices. Choose $c$ to work for this and the original reviewed pair. The price fits $O(P^7)$ jointly.

Let $G$ have $u$ binary gates and $k$ NOTs with actual word $s$, $N=2^k\le 2P$. It need only be correct on both original residual signs outside $\mathcal H$. Put $f=F_-\lor(F_+\land G)$ with the **original** pair. Use [the ordered cuts](../l3-moving-schedules/fusion.md#positive-production-with-all-thresholds-shared) for $2(K+s)+f$. Put $M=N+R$, $q=4$, $c_0=r+q+1$. Let $a$ be the binary number of the four flags $(A,D,E,J)$ and $h$ their sum. Take the single integer observation

```math
 S=\begin{cases}
 0 & K\lt c_0,\\[0pt]
 2Ma+2i+B_o & K\ge c_0,\ A=1,\ D=J=0,\\[0pt]
 2Ma+2i+B_f & K\ge c_0,\ A=E=1,\ J=0,\ D=1,\\[0pt]
 2Ma+2(K+s)+f & \text{otherwise}.
 \end{cases}                                                       \qquad (12)
```

Its parity decides the two full signs. All positives have at least $P/16$ ports, so the cutoff can be used eventually. Implement every cut by trying every subset of the true flags, requiring just the chosen flags, and using the corresponding branch of (12) under that formal pattern. Gate by $K\ge c_0$ at positive thresholds. All unshifted values are below $2M$, so the true proposal strictly dominates every proper subset. This is an all-raw increasing scalar. No raw flag outside it is needed by the decoder.

Count changes on increasing chains, reading descending ones in reverse. On positives the answer bit is one. The sum $K-c_0+s+i+h$ is nondecreasing and strictly increases at every change of $S$. On retained raw words, twice that sum plus the low bit strictly increases at each change, since at fixed counts and flags only the increasing low bit can vary. Allow one additional entry from the deleted initial bins. Thus

```math
 \begin{aligned}
 H_+&\le R-1-c_0+N-1+r+q\le N+R-2,\\[0pt]
 H_{\rm raw}&\le 2(R-1-c_0+N-1+r+q)+2\le 2(N+R-1)-1 .
 \end{aligned}
```

On the active subsequence count only $i,h$ and the low bit. This gives at most $r+q$ positive changes and at most $2(r+q)+2$ raw changes, even including gaps between active words and an initial entry. On the connected exact settings all flags are fixed and only the interior is read. All trial words with a zero row in each interior have at least one port per vertex, including the negatives. Hence for each fixed interior the connected trials have **identical** observation, and the disconnected trials also have identical observation among themselves. The grid range is $O(N+R)$ with a constant factor. No exact equality of the old grid length is claimed.

If $u_j$ counts binary gates by last NOT ancestor, the joint positive price is

```math
              \sum_{j=0}^k2^j u_j+O(P^7).                           \qquad (13)
```

This includes the $O(kN+P^{7/2}+(N+R)^2)$ shared overhead, flags, clipped answers and shifts. From $u+k\le P^8$ this fits literal $P^9$ for $N\le P/2$ eventually. Above this split the lower endpoint already holds. The bounds at $N=O(P/\sqrt\ell)$ and $N=O(P/\ell)$ are respectively $O(P^9/\sqrt\ell)$ and $O(P^9/\ell)$. For a literal positive $P^8$ one needs slack in the weighted sum, e.g. a fixed fraction. Unconditionally the reviewed $O(P^6)$ seven-rank circuit gives a full $O(P^7)$ positive implementation with linear global ceilings and constant active height. Substituting any paid common $Q$ first costs its own size and preserves signs. It leaves all the exact trials unchanged. A high-degree $Q$ used only to **choose** (9) is never evaluated in (10)–(13).

## Tight packing on one order and bounded packing after redesign

There is real packing on the example. First fix (2) with $b=0$. Use the cumulative connected sequence. At each step $j$ take the minimum $l_j$ and maximum $h_j$ over all the common interiors of both signs at that state. Then $(l_j,h_j]$ is certified because the comparison contains the whole expensive pair. In particular it is nonempty. Its length is at most $C_1\ell$ for a fixed $C_1$. Indeed only the $t$ ports vary, and in [the reviewed rank](../l3-window/proof.md#a-monotone-test-on-one-window) each meets only one bounded group. Use local rank zero on an empty group and the separate emptiness check. Now $h_{j+1}\le h_j-1$ because every interior loses ports and the family of interiors is common. Taking strides $\lceil C_1\ell\rceil+1$ gives $\Omega(P/\ell)$ disjoint intervals. By (10) and the bound of [the clipping argument](bands.md#physical-price), the order of this packing is **exactly** $\Theta(P/\ell)$ even allowing arbitrary pooled trials. Every step uses the same physical circuit. The lower estimate here concerns this particular word.

For a second experiment choose the interior scope **before** designing the circuit. Keep the entire bypass (2), with arbitrary allowed $b$ this time. Use the physical selector of (2) with the enlarged label

```math
             p'=p+Pi .                                             \qquad (14)
```

Here $i$ is the inner weight bin of (12). All cuts cost $O(P^7)$ jointly, $p'=O(P)$ and the leaf answer still works with the extra nonnegative summand. The actual NOT word strictly increases with every raw port anywhere. Fix this circuit throughout the second comparison.

On each inner bin $j$ let $T_j$ be the first test of (10) with the signed inner bits replaced by the corresponding clipped feasibility answers at that bin. Use $C_j$ for the second test in the same way. Both are positive and correct on their respective sides for that bin. For $h-l\lt P$ use

```math
 \begin{aligned}
 \bigvee_{j=0}^r [i\ge j]\land[p\ge l-Pj]\land T_j,\\[0pt]
 \bigwedge_{j=0}^r \big([i\gt j]\lor[p\gt h-Pj]\lor C_j\big).
 \end{aligned}                                                     \qquad (15)
```

On the matching side use $j=i$. At $p'\le h$ the two guards of a passing first term require $i=j$, since otherwise $p'\ge l+P$. At $p'\ge l$ a failed clause likewise requires $i=j$. This is the [two-tail stride rule](../l3-certified-windows/raw.md#both-tails-for-the-same-new-word) now on a bounded set of true interior bins. Both answers at **all** starts fit $O(P^7)$ jointly by using width $P$ for the label tests. Thus $O(1)$ integers meet every interval certified by the indicated families, even against the other full side. The whole common comparison still certifies at least one interval. The mechanism has gone from $\Theta(P/\ell)$ to $\Theta(1)$ with essential contacts, growing table sets, all trials and strict raw growth intact. This comparison does not imply a change of the optimum NOT count.

More generally the argument of (15) applies to **any** tests satisfying (3) and its dual on a fixed known set of at most $C\ell$ marked raw ports. Clip there by (4) with the corresponding dual start on the complemented set. No exterior rank or disjointness condition is needed. The earlier $O(P/\ell)$ bound of (2) for unknown placements also holds on (14) by including $Pi$ in $b$. One may thus keep that coverage simultaneously. When $J$ of [the growing estimate](bands.md#physical-price) varies and the common scope has $t\le C\ell J^\gamma$ raw ports, use $w=\lfloor c\ell/(1+\log_2 J)\rfloor$ and stride $\lfloor P/(1+\lfloor t/w\rfloor)\rfloor$ in place of $P$. This gives $O(1+t/w)=P^{o(1)}$ cuts at the same fixed degree, for $1+\log_2 J=o(\ell)$. A selector just on that scope has $\log_2(1+\lfloor t/w\rfloor)+O(1)$ NOTs on the covered comparison. These are scope-dependent statements. In (10)–(15) the letter $J$ for the crossing flag is independent of the growth parameter.

## Verification

[Terminal.lean](Terminal.lean) checks parity transport on a lifted relation, terminal choice, the joint image bound, flag domination, numerical potentials, bin forcing and spacing. [terminal.py](terminal.py) checks 65,536 exterior lists on two joins and two probes with arbitrary permissions for the inner pair. It records 304 opposite and 1,936 free cases including each inner choice. Ignoring the existence and obstruction guards gives 114,228 and 583 respective failures. It also checks 5,460 actual switch patterns, 30,948 inclusions, 6,912 scalar codes, 121,392 transitions and 785 forced bin cases with 90 failures of uniqueness at one extra label. The checks use the contracted graph and abstract scalar transitions. The physical implementations, validity on the full promise, use of the lower inputs and asymptotic bounds are hand proofs.
