# Shared positive uses of many different signed tests

**Candidate obstruction and residual reduction.** Use [the fixed graph, signs and physical costs](bands.md#decision-and-intervals). There are two conclusions. Even with overlapping, changing locations, one physical order suffices to block the proposed packing gain throughout the class below. If the covered inputs include a specified down-set, one can also ignore **all** the exterior changes within it in a full positive observation and a full actual NOT word. The latter statements are about a new design, keeping the same original comparison.

## A network condition

Here is a larger class than a union of independently sound tests. A network consists of arbitrary positive gates and single-output calls in acyclic order. A call uses raw positive inputs, previous outputs **positively**, and its own marked vector $z$ in both polarities. It can be an arbitrary signed test on the marked bits, with signs pushed to those literals. Use [the budgets and slack](bands.md#physical-price) on each marked vector and on their joint price. Specifically, with $G=1+\log_2 J$, $J\ge1$, require

```math
 |z|\ \text{in number of positions}\le C\ell J^\gamma,\qquad
 dG=o(\ell),\qquad w=\lfloor c\ell/(dG)\rfloor.
```

Here $C,\gamma\gt0$ are fixed and $c$ is sufficiently small. The marker readouts are positive functions of raw data. For each call require positive cuts of $`E=d|x|-\sum z_i\ge0`$, with $d$ a common positive integer. The marker circuits and slack cost $O(P^7)$ jointly. Count literal circuit sizes plus $P^2$ per call, and include all other network gates, within $O(P^{13/2})$. Split outputs count separately unless shared explicitly. This covers, for example, a circuit with $O(P^3)$ overlapping $O(P^3)$-size calls of signed logarithmic support, with arbitrary positive feedback-free connections within that price.

At a word $x$ the ordinary evaluation uses the actual markers. An alternative evaluation at each call independently replaces its vector by **one arbitrary subvector** $z'\le z(x)$ with both signs supplied consistently there. Earlier outputs are reused under fan-out. The acceptance requirement uses just the ordinary evaluation. The rejection requirement is that **every** alternative evaluation rejects. This need apply only to the final answer. A sufficient local property is that every call be increasing in its marked bits for each fixed setting of the other inputs. The earlier outputs can then carry arbitrary joint decisions without requiring each one to separate the two signs on its own.

The alternative evaluations have a greatest vector of scalar outputs. Proceed in order, using the greatest preceding values and making the current output one if any allowed choice does so. This is attained simultaneously since choices are independent and earlier uses are positive. This assertion would fail for vector calls requiring a common inseparable choice, or when two separate calls must use the same cleared word. For instance take a present bit $z$, then the two calls $z,\bar z$ and their AND. The answer is always zero on consistent guesses. With separate choices both can be one. Already at width two starting at zero the clipping computation can return one for both.

## Price without a factor per layer

For all calls use the **same** target interval $[l,l+w-1]$ of [the actual word (2)](bands.md#decision-and-intervals). In (5) use the slack

```math
             E+d e=d p-\sum z_i.                                   \qquad (18)
```

Each call uses its own slack and local clearing recurrence (4). Hold the simulated earlier wires fixed throughout this call. No earlier computation is copied into a clearing state.

* At $p\ge l$ a call returns at least its usual output at these preceding wires, by the positive induction. Hence the network dominates the ordinary evaluation.
* At $p\lt l+w$ it returns at most the maximum over its own choices at those wires. If the maximum is zero, every proposed smaller vector fails with consistent signs and all further clearings still fail. Apply the negative induction and (18). By positive dependence on earlier wires the simulated vector is bounded by the greatest alternative evaluation.

Both directions use a single acyclic circuit even with shared earlier outputs. The dual construction uses complemented coordinates formally, replacing $p$ by $P+\max e-p$, and dualizes back. The needed bypass is $\max e-e$ expressed on complemented inputs by dual thresholds. Shift the start to $P+\max e-l-w+1$. This gives the other one-sided comparison. With the required guarantees on each side the uncovered-tail argument applies with the **same** labels and with price $P^8-O(P^7)$ after subtraction.

The cleared-set count is at most $P^{1/4}$ by the earlier estimate, even for width $2w$ on decreasing $c$ once. The sum in (18) takes $O((dP)^2)$ extra gates per call, absorbed by the $P^2$ allowance and $P^{o(1)}$. Thus a single start takes $O(P^7)$ gates. All $O(P)$ starts together take

```math
 O(P^7)+P^{1+13/2+1/4+o(1)}=o(P^8),                               \qquad (19)
```

since the marker circuits and slack are shared. In particular the same $O(PdG/\ell)$ integers hit every interval certified by any such network on the one-sided sets. The network may be chosen after the order, even separately for each proposed interval. At fixed $J,d$ this excludes every growing factor by this method. The test also works with an ordinary weight in place of (2).

For comparison, a higher-degree positive network can produce the **greatest** evaluation directly. For each call OR over all constant proposals, testing only their positive ones against the markers and using consistent constant signs inside the call. This costs $2^{O(t+\ell)}$ gates jointly for maximum marked length $t$. Hence two fixed networks with the one-sided guarantees give actual positive $M,N$ as in [the tour result](tour.md#statement), with the dual greatest-evaluation construction on the second side. They may be used to discard cases **before** testing a lower bound. Take $\sigma=O(t+\ell)$ large enough to pay for this and the fixed polynomial data. Still $\Omega(P/(t+\ell))$ intervals survive in the remaining fixed points at the original cap. In particular, for $t=O(\ell)$ the full baseline survives, whatever the fixed constants in the networks. Choose the new hard scale after them. This does not imply that a previously chosen small piece survives. It also rules out solving the **whole** residual in the stated regime merely by one such network.

## An observation constant on the exterior

Fix a set $I$ of raw ports containing all marked inputs in the following sense. In the slack assumption one can use $`|x_I|`$ in place of $`|x|`$ at the same price. In particular any subsets of the same region, even reused in arbitrarily many calls, work for distinct raw markers inside each call with $d=1$. The local slack condition suffices even when the markers depend on other raw ports. No locality condition applies to the **positive** uses.

Take a positive flag $D$ costing $O(P^7)$ and a network as above deciding both promises when $D=0$, with robust rejection there. Thus the active words form a down-set. Take $w$ also small enough for the original reviewed pair. Use the two counts

```math
 i=\left\lfloor\frac{|x_I|}{2w}\right\rfloor,\qquad
 K=\left\lfloor\frac{|x|}{w}\right\rfloor,\qquad R=1+\lfloor P/w\rfloor .
```

On inner bin $i=j$ use the simulated bit $B_j$ for the width $2w$ interval with start $2wj$ in the inner weight. It is positive on the cube. Write $B$ for the bit on the true bin. All thresholds of $i+B$ and $2i+B$ are positive by using $[i\ge j+1]\lor([i\ge j]\land B_j)$ for the threshold that needs the bit there. There is no sign claim about an inactive input.

Let the signed circuit $G_0$, of $u$ binary gates and $k$ NOTs with actual word $s$ and $N_0=2^k\le 2P$, be correct on **only** the original residual outside the down-set. It receives no other wires. Use $f=F_-\lor(F_+\land G_0)$ on the actual raw input. On $K=0$ return zero. On $K\ge1$ use

```math
 W=\begin{cases}
 2i+B & D=0,\\[0pt]
 2(K+s)+f & D=1.
 \end{cases}                                                      \qquad (20)
```

The first expression is always strictly smaller than the second on retained bins, since $i\le\lfloor K/2\rfloor\lt K$. Thus OR the first cut with the second cut gated by $D$, then gate by $[K\ge1]$. The first expression needs no complementary flag. Every positive has weight at least $P/16$. Both signs are correct by parity. In the full raw grid the largest possible value is $2(R+N_0-2)+1$. Hence the positive height is at most $R+N_0-2$ and the raw height at most $2(R+N_0-1)-1$. The entire original numerical range bound is retained. Throughout the down-set the integer half $\lfloor W/2\rfloor$ depends **only on the raw interior count**, even when the bit depends on the exterior. On each sign it follows that the full observation is constant along all changes leaving that count bin fixed.

Use [the ordered conversion](../l3-moving-schedules/fusion.md#positive-production-with-all-thresholds-shared) and (19). The total positive price is

```math
         \sum_{j=0}^k 2^j u_j + O(P^7)+P^{31/4+o(1)},             \qquad (21)
```

where $u_j$ counts physical gates by last NOT ancestor. For network budget $O(P^{11/2})$ in place of $O(P^{13/2})$ the last term is absorbed by $O(P^7)$. At $u+k\le P^8$ this fits literal $P^9$ eventually when $N_0\le P/2$. For $N_0\le P/\sqrt\ell$ and $N_0\le P/\ell$ the corresponding prices are $O(P^9/\sqrt\ell)$ and $O(P^9/\ell)$. Above $P/2$ the lower endpoint follows directly. The positive eighth power needs slack in the sum. With [the reviewed seven-rank source](../l3-review-windows/review.md) it fits. Select the integer half of (20) by its cuts and read the bit by the corresponding odd threshold. This gives a **full physical decision** with that actual NOT word at $\ell+O(1)$ NOTs and $o(P^8)$ total gates unconditionally. It can ignore all exterior changes there even though (2) sees every one. Outside the down-set its unconditional height can be linear.

For the signed direction put $K'=i$ on the down-set and $K'=K$ otherwise. On $K=0$ put $F'_\pm=0$. On other bins take the pair $(B,B)$ on the down-set and $(F_-,F_+)$ elsewhere. All cuts of $K'$ and $K'+F'_\pm$ are positive by the same maximum construction, now using $i+B\le K\le K+F_\pm$ when $K\ge1$. The low bin has rank zero. The new pair retains both one-sided guarantees, and its remaining disagreement on the promise is contained in the domain of $G_0$. Use the [reviewed merger](../l3-review-residual/review.md) at `370ca1ba12b282a265fe9eb1c84a5bdfb12cf9b1` with this rank, as in [the earlier use with a changed rank](../l3-moving-fixed/plateau.md#physical-gates-and-both-directions). Indeed its scan consumes raw rank cuts. The settled rank reads the two bits at the next threshold. The larger price of those shared cuts is added once. With $k\le\lceil\ell\rceil$ and $k'=\max(k,\lceil\log_2 R\rceil)$ this gives

```math
 k'+3\ \text{NOTs},\qquad
 (2\lceil\log_2(k'+1)\rceil+3)u+O(P^7)+P^{31/4+o(1)}
 \ \text{total gates}.                                            \qquad (22)
```

Thus at bounded $d,J$ either upper target transfers for $u+k=o(P^8/L)$. At saturation this estimate alone gives $O(P^8 L)$. Both directions permit first evaluating on the formal raw input and then substituting a common charged $Q$, if needed, so the remaining circuit need only work on deletion fixed points. Add its positive price once. No substitution of an enlarged word into a decision valid only on arbitrary simultaneous fixed points is presumed.

## Simultaneous application to the entire tour

Take $I$ to be the union of the independent hard pieces in [the traversal](tour.md#many-terminals-and-many-leaves), at $T=O(\ell)$ with an arbitrary fixed constant. Let $D$ detect any enabled exterior star outside the **all-off** exterior. Also detect any enabled interior star setting a crossing address other than the piece's own demand to one, counting crossings to other pieces too. Thus every exact trial has $D=0$. This includes arbitrary changes of the switches, individual independent changes to all the piece interiors respecting the pins, and all subwords.

For each piece and each of its two demand values take affine hull feasibility with other crossings zero. These are increasing signed tests on $O(\ell)$ marked positions per call at $O(P^3)$ cost each. For the exterior use only actual raw presences as follows.

1. Try both values of the copied core bit. Require presence of the prescribed core stars for that value, including the initial opposite connection, the fixed pin and the second demand requests. Test the second pieces at this value. Include all unused fixed stars outside the route as well.
2. Along the open route the internal edges of each block have a common bit. The two adjacent path ends can be arbitrary in the all-off word. For each possible block bit and assignment to these ends, check presence of all required stars on the block. At the initial end impose the opposite of the core bit. At a first demand test also the attached piece at the block bit, and require the stars along its permanent path.
3. Each arc between blocks gives a binary relation on its end values by composing the local tables for its path, including the two reserved core vertices when present. For the whole route compute existence by extending the allowed boundary values forward. Each new value takes the OR over the previous values of their reachability AND the corresponding entry. All non-path incidences of these vertices are pinned. Arc and block tables use whole enabled stars, so combinations at the same physical star are respected.

This positive use of the signed answers is increasing in every such output. Its ordinary bit, say $`B^*`$, rejects every $V$, since a pass gives a common hull assignment. At $D=0$ every coherent row supplies just such an assignment with actual exterior stars. Hence it accepts every $U$ there, and also all supersets of those positives by increase. The independent clearing condition holds even with exponentially many possible exterior settings and combinations of the different interior solutions. The dual of $`D\lor B^*`$ gives the other one-sided condition. There are $O(P)$ calls per installation and the network cost before clipping is $O(P^4)$. The marker and slack price fits even with separate quadratic counts for each call.

For this application $W$ and its actual selector on the reviewed source cost $O(P^7)$. Their active count is unaffected by **every** new join. The initial hard scale should be chosen for the original comparisons, since this design then uses that fixed scale in choosing the bin constant. One can use even a bank of $O(P^2)$ such installations with arbitrary overlaps. Take the AND of their $D$ flags and the OR of their $`B^*`$ bits, since each bit rejects all negatives. For a common $I$ take the union of all their interior positions. Only changes outside that union are now guaranteed invisible on the active set. The cost in (19) still fits. On (2), without specifying any installation in advance, the bound on certified intervals for these pooled comparisons remains $O(P/\ell)$, including comparisons against the full opposite side.

This yields a signed decision on the active promise itself at $\ell-L+O(1)$ by using the inner bins. For the single traversal this is also the correct order up to constants at the literal cap. Indeed the fresh pair argument of (16) applies inside the all-off down-set to any circuit correct there, since all trials remain inside it. Unlike the one fixed pair, the independent interiors together can require growing height even when the entire exterior is ignored in the label.

## Checks

[Networks.lean](Networks.lean) verifies a composition inequality, attainment for scalar choices, the incompatibility test, the two maximum identities, spacing and the grid range. [networks.py](networks.py) checks 124,416 overlapping uses of two signed calls and finds 7,486 in-bin false positives if one assumes rejection solely on consistent shared guesses. It compares 16,384 small path tables to enumeration and tests 50,880 transitions between the two branches, including 3,180 invalid switches without rank space. The arbitrary network, physical installation, signs and costs are hand arguments.
