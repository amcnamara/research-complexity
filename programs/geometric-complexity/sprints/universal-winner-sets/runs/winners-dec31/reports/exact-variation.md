# The contact variation tradeoff on genuine pairs

**Supervisor result · faces · candidate.** The [hour-two question](2026-12-31-192418-hour-02.md#new-supervisor-test-and-hour-three-gate) is equivalent, at each fixed exponent, to the lower bound it was meant to prove. The upper direction works starting with **any** supplied admissible pair. It retains both inclusions of the original promise everywhere required, and a full sum if given. It uses the actual projected body, including its reverse face inclusions. The price is a common addition and an extra description whose outputs are equated to those of the original lift on a face. No cheap initial pair is assumed.

## Resource and conclusion

For sufficiently large $n$ put $`d=n-2\lfloor\log_2 n\rfloor-1`$. Fix one prescribed list and its [CONES projection](../tickets/uw-cones/cones.md#3-getting-a-full-identity-without-assuming-one-at-the-limit). Use $`b_X=(1,c_d(X))`$ with singles and unordered pairs. The lift images after exposure at $u$ and projection by $P$ are
```math
 H=P(R^u)=K+J,\qquad J=P(Q^u),\qquad
 K=\mathrm{conv}(\{0\}\cup\{b_X:X\subseteq[d]\}).
```
This premise follows by continuity from eligible perturbations, without assuming the ambient identity at $u$. Let the given positive and negative lifts cost $b,a$, with $B=a+b$. Use all real data, affine outputs, free equations, changing optimizers and possibly unbounded fibers. Count each physical inequality once.

Use the [contact test](contact-variation.md#what-survives-deletions) at $`z_C=(-1,w_C)`$ with singles one in $C$, pairs minus two within $C$, zero elsewhere. Thus $`-z_C\cdot b_X=(1-|C\cap X|)^2`$. At each singleton hit $`|C\cap X|=1`$ select an actual crossing in the face exposed by $`z_C`$, two lifted points over a positive-rise subsegment and divide their slack differences by the rise. Weighted by an optimal dual fixed once at $`z_A`$, these give the payment vector for probe $`(A,X)`$ as $C$ varies. Use nonempty $A$ disjoint from $X$. All references to dimension below concern affine dimension of the vectors on the charged coordinates. Zero multipliers can be dropped.

For every integer $`1\le q\le d`$ put $`m=\lceil d/q\rceil`$. There is an admissible replacement of total cost at most
```math
             B+a+O(d^2+m2^q)                                          \qquad (1)
```
with dimension at most $`m-1`$ on every such probe with nonempty $X$, **even with no deletions**. The same dual at each measurement and same choices per hit work across all probes. In fact one unit subsegment on **each** crossing of that label in the contact face can be included. This is an existence statement for choices. It gives no all-preimage or all-dual upper bound.

## Proof on the true sum

Let $Z$ be the horizontal moving box and $L$ the auxiliary positive body of [block contacts (C)–(D)](block-contacts.md#the-lift-and-the-shared-coordinates), with blocks of length at most $q$ in place of the logarithmic length there. It has at most $`O(d^2+m2^q)`$ rows, contains $`K+Z`$ and has identical support at each $`z_A`$. Its additional winners do not matter for the following equality:
```math
            (H+Z)\cap(L+J)=H+Z .                                      \qquad (2)
```
Indeed $`H+Z=K+Z+J\subseteq L+J`$. Use the product lift of $H+Z$ and attach the lift of $L+J$ by a common output equation. This latter lift consists of the block description and a copy of the negative lift restricted to the first face. At $`z_A`$ both descriptions have the same optimum. Use only the dual of the latter description, extending by zero on the true-sum rows. In that dual use exactly the block certificate and any optimal certificate on $J$. This is legitimate also when two different optimal decompositions of an output are available. Nonnegative dual slack identities on the restricted domain certify the same bound.

To see location and orientation explicitly, let $`N=\{z:z\cdot b_Y\le0\ \forall Y\}`$. A vertex is marked if it wins inside $N$, and a crossing is an edge from a marked to an unmarked vertex. At $`z_C`$, $Z$ wins uniquely at the binary corner $Z(C)$. For a hit choose a price arbitrarily near $`z_C`$ keeping $`b_X`$ at zero and making every other base score negative. Indeed perturb by a tail price strictly exposing $X$ with its maximum subtracted in height. Generic choice in this open patch of $`b_X^\perp`$ avoids ties of all pairs of vertices of $J$ with difference nonparallel to $`b_X`$. Thus the exposed edge of $H+Z$ is
```math
             Z(C)+J^v+[0,b_X],                                       \qquad (3)
```
where $v$ denotes the chosen price and $`J^v`$ is a point or a parallel segment. All winners stay in the contact face by the finite vertex gap. Decreasing the height price slightly exposes its lower endpoint inside $N$. Its upper endpoint loses to the lower throughout the interior. This proves existence at every hit.

Conversely, any such crossing in the contact face can be exposed alone arbitrarily close to $`z_C`$, by adding a sufficiently small positive multiple of an exposing price. This price lies in $N$ because a marked vertex belongs to $`Z+J`$ and permits a positive move along each $`b_Y`$. It cannot be interior since an unmarked endpoint wins. The base part of its winning face contains the apex and at least one base label. Since the sum face is an edge in direction $`b_X`$, only $X$ is possible, giving (3) again. This is also the geometry of [boundary (3)](../tickets/uw-cones-boundary/boundary.md#1-exact-recovery).

Fix any $`j\in J^v`$. Take the unit-rise segment with endpoints $`Z(C)+j`$ and $`Z(C)+j+b_X`$. In the attached description keep a single lift of $j$ at both ends. The remaining two points use the block witnesses at corner $C$ over the apex and the word $X$. In the true-sum lift choose any preimages of the two outputs. All these choices can be made before the disjoint probe. Even a parallel exposed segment on $J$ causes no extra payment. Its chosen lift is stationary, and the true-sum dual weights are zero.

For clarity, in the block certificate the pivot is the unique element of $`C\cap X`$. At a disjoint measurement $A$, all charged pairs of word bits vanish, all charged oriented debits vanish, and the interval and missed-bit terms agree at the endpoints. The only weighted change is one unit in the slot indexed by the pivot block $D$ and $`A\cap D`$. Thus for fixed $A,X$ there are at most $m$ coordinate units, proving the bound. The extra points in $L$ that violated a triangle in the earlier example have no effect on (2).

## Paying in the original coordinates

There is a linear right inverse $T$ of $P$ into $`\ker u`$ by the [published transfer](../tickets/uw-cones-boundary/boundary.md#3-which-costs-survive). Add $TZ$ to both original bodies, costing $2d$ inequalities on each. The full face formula for sums preserves both inclusions at every eligible price and preserves a full sum if given. Write $`R'=R+TZ`$. Then $`P((R')^u)=H+Z`$.

The attached description need only constrain this face. For output $`y\in R'`$ and independent auxiliary output $`v\in L+J`$ impose
```math
        \|Py-v\|_\infty\le M\big(h_{R'}(u)-u\cdot y\big).               \qquad (4)
```
On the first face this identifies the two outputs as required. Every vertex there already has the needed auxiliary witness by (2). For each remaining vertex, one fixed auxiliary point works simultaneously at some finite $M$ by the strictly positive gap and finiteness. Convex combinations give all of $R'$, even with unbounded original fibers. This adds twice the projected dimension in rows and proves (1). At the first face the auxiliary equality follows from (4). Any free multiplier on this equality can be represented by the difference of two nonnegative multipliers on those opposite rows modulo the face equation. Both slacks vanish over the whole face, so their differences contribute zero. Nothing requires a bit bound for $M$. The test concerns the projected price on the exposed lift. No new eligibility assertion is made at an ambient tie.

## What this decides

Let $`0\lt\alpha\lt1`$ be fixed. Consider the following two statements for all sufficiently large lengths, or on the same specified unbounded set of lengths.

1. $`W(n)\ge2^{\Omega(d^\alpha)}`$.
2. For every admissible input pair of supplied cost $B$, replacement at cost $`(B+d)^{O(1)}`$ can give dimension at most $`d^{1-\alpha}`$ on at least one tenth of the $`3^d`$ disjoint probes. Allow the [hour-two deletions](contact-variation.md) of fewer than $`2^{\lfloor d/8\rfloor}`$ hit rows per probe, one fixed dual per price and fresh choices per probe. The exponents and constants in the cost are uniform over inputs.

**These statements are equivalent.** Under the first, take $`q=\lceil d^\alpha\rceil`$. Then $`m-1\lt d/q\le d^{1-\alpha}`$ and (1) is polynomial in $B+d$. Nonempty disjoint probes have fraction tending to one. For the converse take an input realizing the minimum. If the replacement has $b'$ positive rows put $`h=\lfloor d^{1-\alpha}\rfloor+1`$. By [the earlier rectangle bound (A)](contact-variation.md#what-survives-deletions),
```math
 1/10 \ \le\ \left(1+4\cdot 2^{\lfloor d/8\rfloor}(b'+1)^h\right)(2/3)^d .
```
Here $`\sum_{i\le h}\binom{b'}i\le(b'+1)^h`$ by padding sorted indices. Consequently
```math
 h\log_2(b'+1)\ \ge\ (\log_2(3/2)-1/8)d-\log_2 50 .
```
Since $`h\le2d^{1-\alpha}`$ this gives $`\log_2(W(n)+d)=\Omega(d^\alpha)`$. The $d$ term is absorbed. The same argument applies separately when both input and replacement must be full sums, using that minimum throughout. Word length is $`d+O(\log d)`$, independent of display count and input bits.

At polynomial budgets, choosing $`q=\lfloor\log_2 d\rfloor`$ already matches the $`\Omega_C(d/\log d)`$ necessary variation in order on genuine pairs, conditional on a pair of polynomial size being given. Thus the two earlier restricted examples can be strengthened without losing a single required face. The hour-two premise has the full difficulty of the desired bound. It supplies no route past a fixed power on its own. Reopen on a geometric reason for the smaller dimension at a lower cost than (1), or a different simultaneous measurement that cannot move into the attached description. Both unrestricted minima remain open.

## Attribution and scope of checks

Compared published main `69cd3799ea453b57559112a445b3334c3f34e072`. [The pivot identity](../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-entropy/translations.md) and [winner variation](../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-095327-winner-variation.md) precede this argument. [Additive sections after redesign](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/paired-columns/redesign.md) use a common addition and a sandwich for translated points. Here the affine quantity is read on actual crossing differences inside a true sum with a shared auxiliary dual. [CONES (23)](../tickets/uw-cones-boundary/result.md) is a separate equivalence for charging the hull of projected directions. The lower direction above inherits the [Kaibel–Weltge rectangle estimate](https://arxiv.org/pdf/1307.3543v6#page=3). Priority and independent review open.

[Finite replay](exact_variation.py) checks 2,004 walls, 119,072 unit vectors, 4,752 probe and block choices, 693 budgets and 306 face restrictions. [Six Lean lemmas](ExactVariation.lean) check the face allowance, mixing, cancellation, parallel segment and scalar budget steps. They use only standard axioms. The polyhedral transfer, counting and asymptotics are hand arguments.

```sh
d=programs/geometric-complexity/sprints/universal-winner-sets/runs/winners-dec31/reports
python3 -B "$d/block_contacts.py"
python3 -B "$d/exact_variation.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/ExactVariation.lean"
)
```
