# One full observer with few changes throughout the covered union

**Candidate obstruction and reduction for reuse.** Use the [fixed experiment](common.md), including the physical gate counts, singleton charge and all of both closures. This construction needs no hardness premise. It works simultaneously for [the parity decision](bridge.md) at `68f43afe365bed070610793396c5d358caaa6973`, [the unknown pairs](paired.md) and [the shared changing tree](shared.md). At logarithmic peripheral scale, in the joint ninth-power conversion from arbitrary eighth-power signed circuits, those cases can all be made to cost **only** $O(P/\ell)$ positive changes on any one trajectory. The same bound applies to any subsequence of positive points on the trajectory lying in their union. Both signs remain correct everywhere on the original closures. The global positive and all-raw height ceilings and the grid ceiling of the conversion need not increase.

This also handles a bank of other decisions under the conditions below. A second version lets one discard this whole union when designing a signed decision for the fixed-point residual. There is **no** signed source with a growing full saving assumed to exist unconditionally. Taking the known width-seven circuit gives an unconditional sufficient observer, with the stated trajectory bound but a linear global ceiling.

## One shifted count

Take a common increasing subword map $Q$ as in (1), preserving rows, idempotent and charged once. Work first on the formal input $z$, then substitute $z=Q(x)$ throughout. Write

```math
 K=\lfloor |z|/w\rfloor,\qquad R=1+\lfloor P/w\rfloor .
```

Here $w=\lfloor c\ell\rfloor$ or the width in (8). Take $c$ sufficiently small to work for all the chosen regional tests. The original bits $F_\pm$ and original $Z$ are unchanged. Changing the compiler's bin size does not change those predicates. We use $K+F_\pm$ by their positive thresholds.

There are $a$ decisions, each with two positive raw flags $A_i,D_i$. The decision is **active** for $A_i=1,D_i=0$. Let its bit be $B_i$, correct on both promised signs when active. It suffices that all cuts of $K+B_i$ are positive with a shared implementation, so $B_i$ need only be increasing when $K$ stays fixed. Put

```math
 q=2a,\qquad h=\sum_i(A_i+D_i),\qquad
 \mathcal H=\{z:\text{some decision is active}\}.
```

The union can have many incomparable or overlapping regions. In the main application use the two decisions above with the larger local class of the shared tree and $q=4$. Extra copies with different designations or catalogues are allowed. The ordinary changing chain of (1) alone can also be handled by the decision of [the core test](bridge.md) with the following modification. Require **every** component of the varying graph on the whole host to fit in a listed region. Use $A=1$ and $D$ for a failure of containment. Then the plain tests on those regions suffice, by common fixed values on the intercomponent edges. Include both endpoints of each edge as a region as in that test. This covers (1) since its varying components fit in the enlarged catalogue and its exterior pin is constant. Thus three decisions suffice for all the examples.

Let $G$ be a raw circuit on $z$, with $u$ binary gates and $k$ NOTs. It only needs to decide the promised signs on

```math
 Z^\circ=Z_Q\setminus\mathcal H,\qquad
 Z_Q=Z\cap\mathrm{Fix}(Q). \qquad (9)
```

In particular any full signed separator, any residual circuit and any fixed-point residual circuit qualify. It gets no auxiliary inputs. Write $N=2^k$, $t$ for its actual NOT-input integer and $f=F_-\lor(F_+\land G)$. A gate can serve any number of uses. With $u_j$ the counts by last NOT ancestor, [the ordered cuts (1)–(2)](../l3-moving-schedules/fusion.md#positive-production-with-all-thresholds-shared) provide all cuts of $t$ and

```math
 2(K+t)+f,\qquad
 \text{at joint price}\quad
 \sum_{j=0}^k 2^j u_j+O(kN+P^{7/2}+(N+R)^2).
```

They are increasing on the **entire** cube, independently of correctness. The flag and local decision costs are additional.

## Put aside the fine transcript on the active set

Take an integer spacing $d\ge1$ and an integer $c_0$ satisfying

```math
 q+1\le c_0\le\lfloor P/(16w)\rfloor .
```

Every positive has at least $P/16$ ports even after $Q$, so there are no positives in the deleted initial bins $K\lt c_0$. Define one ordered scalar $S$, represented by all its cuts. Give it value zero in these initial bins. For $K\ge c_0$ put

```math
 \begin{aligned}
 S&=2\big(K-c_0+dh+u'\big)+b,\\[0pt]
 (u',b)&=
 \begin{cases}
 (d\lfloor t/d\rfloor,\ \bigvee_{i\ {\text{active}}} B_i)& z\in\mathcal H,\\[0pt]
 (t,\ f)&z\notin\mathcal H .
 \end{cases}
 \end{aligned} \qquad (10)
```

Its parity decides both closures. Indeed $Q$ maps each promised sign to a fixed point of that sign. In the active case every included answer there is correct. Otherwise the original pair suffices off $Z$, with $G$ correct on the rest by (9). Low weight forces rejection only where no positive exists.

Here is a positive implementation including every transition, without getting complementary flags as inputs. Try each formal count $0\le j\le q$, gating that proposal by $[h\ge j]$. Represent the complement of any particular flag by the threshold $j$ on the sum **omitting that flag**. For $h=j$ this is correct even at zero. Form active flags by $A_i$ and the proposed complement of $D_i$. Form the fallback flag by AND over $i$ of the proposed complement of $A_i$ OR $D_i$. Use the same OR of gated answers at each cut. For a local answer supply the cuts of $2(K+d\lfloor t/d\rfloor)+B_i$ by adding unary arrays, selecting the multiples of $d$ from the existing $t$ thresholds and using $K+B_i$. For the fallback use the signed cuts above. Apply the shift $2(dj-c_0)$ by wiring the indices, guarding also at thresholds below one. OR over the proposals at each index and gate by $[K\ge c_0]$.

For $j\lt h$ **every** answer of a proposal is bounded above by $2(K-c_0+dj+t)+1$ on the retained bins, even if several inconsistent masks are true. The proposal at $h$ is at least $2(K-c_0+dh+t-d+1)$. This dominates all the lower ones strictly. Higher proposals are disabled. Thus (10) is positive with the same ordering on every input. No negative wire has been used in the construction. Merely rounding $t$ and switching without the offset can fail when entering the active set near the top of a transcript interval.

## Heights, trajectories and the grid

Count **changes**, not points. On a comparable positive sequence read in increasing order, $t,K,h$ are nondecreasing. The flags can change only at a rise in $h$, since they are individually increasing. Also $b=1$. Thus

```math
 H_+(S)\le (N-1)+(R-1-c_0)+q\le N+R-2 .
```

On all raw words in the retained bins, when $t,K,h$ are fixed only the final bit can change. It is increasing there. Thus $2(t+K-c_0+h)+b$ strictly increases at each change of $S$ on a raw chain, since a rise in any count allows even a reset of the bit. Including one entry from the deleted initial bins gives

```math
 H_{\rm raw}(S)\le 2(N+R-2-c_0+q)+2\le 2(N+R-1)-1.
```

For any subsequence of positives on which $Q(x)\in\mathcal H$, the total number of changes **along that subsequence** is at most

```math
 R-1-c_0+q+\lfloor(N-1)/d\rfloor . \qquad (11)
```

The proof counts $K,h,\lfloor t/d\rfloor$ only there. It does not sum independent budgets over patches or orders. The analogous negative bound adds at most one entry for low weights. A mixed chain has at most twice the count bound plus a constant by monotonicity within a fixed bin and fixed flags. The same estimates hold in descending order by reversal.

On the seven-rank grid a charged positive-to-negative step with nondecreasing scalar forces its integer half to rise. The [definition of the charge](../l3-many-levels/paths.md#fixed-comparison) then gives

```math
 F(S)\le N+R-1-c_0+dq . \qquad (12)
```

Take $d=\lceil N/R\rceil$. For **fixed** $q$ and $N\le 2P$, $c_0=dq+1$ is allowed eventually, since $d=O(\ell+1)$ and there are $\Omega(P/\ell)$ positive-free bins. Thus (12) is no larger than the original $N+R-1$, while (11) is at most $2R$. The same holds whenever $dq+1\le\lfloor P/(16w)\rfloor$. For $q=O(P/\ell)$ reduce the fixed $c$ in $w$ if necessary, and take $c_0=q+1$. Both height ceilings are unchanged and $F=O(N+R)$, since $d\le1+N/R$. In particular $N=o(P)$ gives near-total grid loss even with this many cases whenever $R=o(P)$.

The maxima here retain the **numerical ceilings of the signed conversion at the same $w$**. We do not assert equality with the unknown realized height of an arbitrary monotone observer. In contrast, composing a supplied observer with the subword filter of [the hidden-order test](hidden.md) preserves its actual height upper bound without assuming signed origin.

## Physical gates and both directions

Each application uses the original labels and charge, with only binary AND, binary OR and unary NOT charged per physical gate, fan-out free. All approximations here are gate estimates. Answers on the indicated promises are exact.

For $q=O(P/\ell)$, $N\le 2P$ and the above choice $d=\lceil N/R\rceil$, the length of the unary record is $O(P)$. Per decision the hypotheses hold for $O(P^4)$ gates in the two tests, including all shifted cuts and raw flags. Even charging the decisions separately costs $O(P^5)$. Omission counts by independent prefix counting cost $O((q+1)^3)$. Unary additions at $O(P^2)$ gates each and the gated lookups at every proposal and index fit within $O(P^4)$ more. Use one circuit for $Q$ of size $s_Q$, for instance $O(P^7)$ for the enlarged filters of [the order test](hidden.md). Including the optional seven-rank implementation as in [the prior grid price](../l3-moving-schedules/fusion.md#grid-activated-switches-and-literal-costs) gives positive cost

```math
 \sum_{j=0}^k2^j u_j+O(P^7+s_Q). \qquad (13)
```

Indeed the old grid's $O(P^7+P(N+R))$ estimate only needs the order of the record length here. The supplied observation may consist of **just** $S$, with all its cuts. An ordinary parity readout by the even cuts and the selected odd cut takes $\lceil\log_2 M\rceil$ NOTs and $O(M)$ gates for $M$ possible integer halves starting at zero, if desired. All raw gates of (13) are charged before such a readout. At the signed cap $u+k\le P^8$, the leading cost is at most $NP^8$. The literal ninth power therefore suffices for $N\le P/2$ and $s_Q=O(P^7)$ eventually. Above that split the lower endpoint already holds. A literal eighth power for the **positive** implementation needs slack, for example $\sum_j2^ju_j\le(1-\epsilon)P^8$ with a fixed $\epsilon\gt0$ and the stated preprocessing. For $k\le\ell-L/2+O(1)$ the upper bound in (13) is $O(P^9/\sqrt\ell)$, and for $k\le\ell-L+O(1)$ it is $O(P^9/\ell)$.

In particular take [the reviewed seven-rank separator](../l3-review-windows/review.md) at `1f42985a23d9f3b842688c7f2759ab1c7040c197`. It has $O(P^6)$ size and $k\le\lceil\ell\rceil-17$. This gives a full positive observer at $O(P^7)$ with the trajectory bound $O(P/\ell)$ at bounded peripheral scale and only an $O(P)$ bound globally. If a signed source had $N=o(P)$, the **same** trajectory estimate would hold with sublinear global ceilings and $F=o(P)$. This implication needs no restriction on the source's producers or decoder and applies on any specified subsequence.

For a **signed** decision on (9) first build an enlarged pair $F'_\pm$ using the active answers for both bits when available and otherwise the respective original bits. The needed common rank is only $K+h$. To see this, in each formal proposal $j$ use the same masks as in (10), now with $K+B_i$ and $K+F_\pm$ and with shift $j$. Lower proposals give at most $K+j+1\le K+h$ and higher proposals are disabled. Thus all cuts of $K+h+F'_\pm$ are positive. The thresholds of $K+h$ are positive too. These computations cost $O(P^5)$ including the original pair, for all allowed $q$ above. There are $R+q$ possible ranks. A common selector recovers both bits at that rank. The enlarged pair retains both one-sided guarantees and decides both signs wherever a decision is active.

Apply the [reviewed merger](../l3-review-residual/review.md) at `370ca1ba12b282a265fe9eb1c84a5bdfb12cf9b1` with rank $K+h$ and the actual $G$ on the **formal** input $z$. The proof there uses the rank only through its bound, positive thresholds and the selected positive entries. It therefore applies to this correlated rank with $R+q=O(P)$, with a constant change in the bound on the padded length. Substitute $Q$ once. With $k\le\lceil\ell\rceil$ and $k'=\max(k,\lceil\log_2(R+q)\rceil)$, the answer $F'_-\lor(F'_+\land G)$ on $Q(x)$ costs at most

```math
 k'+3\quad\text{NOTs},\qquad
 (2\lceil\log_2(k'+1)\rceil+3)u+O(P^5+s_Q)
 \quad\text{total gates}. \qquad (14)
```

This transfers either upper target at bounded peripheral scale if $u+k=o(P^8/L)$ and $s_Q=O(P^7)$. At saturation the bound by itself gives only $O(P^8 L)$. No charge is omitted for reading a flag or recovering the rank. Without $G$, the same enlarged pair already decides all active promised words jointly using $\ell-L+O(1)$ NOTs there.

## Checks

[Plateau.lean](Plateau.lean) verifies omission, stride domination, rounding, the raw count potential and numerical height and grid bounds. [plateau.py](plateau.py) checks 9,216 codes with 16,128 incorrect provisional flag evaluations, 23,795 raw transitions, 5,680 positive transitions and 1,885 transitions wholly in active cases. A failed control permits the active answer to reset when only $t$ rises, giving codes five then four. This would invalidate the argument for arbitrary extra signed answers. Here $K+B_i$ is increasing, so such a reset with fixed flags and fixed $K$ is impossible. The switch without an offset is also tested. The circuit construction, asymptotic bounds and uses of earlier results remain hand proofs.
