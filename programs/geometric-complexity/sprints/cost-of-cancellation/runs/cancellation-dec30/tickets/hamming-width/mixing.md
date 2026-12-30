# A constant-cost redesign on all pairs, including every Hamming interval

Use [(6)–(10)](completion.md). The following is a control for a proposed lower bound using exact Hamming payments. It starts at the **minimum** $s$ with the repeated maps and keeps both equations on **all** ordered pairs with one choice of factors. It neither finds the order of $s$ nor assumes a small solution.

For any fixed integer $`k\ge2`$, $`N=tp\ge k`$, and any $`0\lt\theta\lt1`$, width $O(k s)$ suffices with the following properties.

* Every slot has complete supports. There are no intermediate tuples at which both sides of a factor vanish.
* Every slot used to transmit the signed maps pays a positive constant times a directed Boolean cut $C(A)(1-C(B))$. Its bit changes on flipping **any** of at least $`N-\lceil N/k\rceil`$ fixed input positions. On any face with more than $`\lceil N/k\rceil`$ free bits each of its two states occurs exactly half the time. Even fixing any fewer than $`N-\lceil N/k\rceil`$ bits leaves this balance.
* On every directed cube edge, the entire map comes from the same two groups of $q(t+p)$ slots, one for each parity orientation. The applicable group pays exactly $`\theta`$ of the unit distance, equally across its slots. These groups also give the full map for every pair at odd distance. The remaining map slots work on even pairs only.
* All interval compensation for the directed cuts can therefore take place in the positive **magnitudes** of slots carrying no maps. On every two-edge geodesic some such slot must change one of its positive values by a ratio at least $`1/(1-\theta)`$. There is no uniform control on this ratio as $`\theta`$ tends to one.

Here $k$ counts blocks, separate from the minimum finite-kernel rank denoted by that letter in [the supervisor comparison](../../reports/2026-12-30-075327-hamming.md) at `ff6899888e36814958d2dd2fe5b50cc579904cb4`.

## The signed rows

Use an admissible mask vector $C$ for the $s$ original slots, computed by one output lift of size at most $4s+4N$ as in (9). Partition the $N$ input positions into $k$ nonempty blocks as evenly as possible. Write $`A_b`$ for the original size matrix keeping block $b$ and setting the other bits to zero. Let $`\pi(A)`$ be total parity. Use the following additional output bits, with $`\oplus`$ denoting addition modulo two,

```math
 J_{b\ell}(A)=\pi(A)\oplus C_\ell(A_b).
                                                                    \qquad (11)
```

Each of these bits toggles under every flip outside its block. For any fixed choices leaving one such position free, that flip is a bijection between the two states.

For the two orientations of $`\pi`$ use the common ordinary factorization with $`d_0=q(t+p)`$ rows on each side,

```math
 L_A X=(X,M_A X),\qquad R_B Y=(-M_B^\top Y,Y).
```

For orientation $`a\in\{0,1\}`$ put $`L_A`$ on the row side when $`\pi(A)=a`$ and $`R_B`$ on the column side when $`\pi(B)=1-a`$, with zero rows otherwise. Pairing gives $`M_A-M_B`$ exactly on odd-distance pairs, zero elsewhere, after summing the two groups. This uses $`2d_0`$ slots physically. There is no multiplication by the number of right labels beyond what is already in $`d_0`$.

For each block and original slot take two orientations of the cut (11). When both parities are zero we want the original product on the two block inputs. For this use the orientation $J(A)=1,J(B)=0$, putting the old signed row at $`A_b`$ only if $`\pi(A)=0`$ and the old signed column at $`B_b`$ only if $`\pi(B)=0`$. By (7) they already vanish off their permitted states. Use the reverse orientation when both parities are one, with the individual tests changed accordingly. Thus opposite parities give no product here, and equal parities give

```math
 \sum_{b=1}^k (M_{A_b}-M_{B_b})=M_A-M_B .
```

The signed maps use only the appropriate side of each pair. The mask bits specify where nonzero values are **allowed**. A signed row may vanish also inside its permitted set.

## Paying for the same slots

For binary inputs compute (11) and $`\pi`$ jointly by $k$ copies of the lift for $C$, substituting zero on the other input bits in each copy. Add a tree of $N-1$ XORs for parity and $ks$ further XORs. Each uses the four inequalities of the convex hull of the binary triples $`a,b,c=a\oplus b`$, equivalently

```math
 c\ge a-b,\quad c\ge b-a,\quad c\le a+b,\quad c\le2-a-b.
```

This forces the correct output for binary inputs. The projected output and input coordinates are boxed, including fractional inputs. Denote the outputs at any feasible point over $x$ by $`z_\pi,z_J`$. For every binary $B$,

```math
 |z_\pi-\pi(B)|\le h(x,B).
```

This follows up the tree because the output discrepancy at an XOR from its value on a fixed binary pair is at most the sum of the two input discrepancies. It holds at all four vertices and is an affine inequality against a fixed reference bit.

Use a small positive $`\delta`$ so that the affine test

```math
 h(x,B)-\theta |z_\pi-\pi(B)|-\delta h(z_J,J(B))                   \qquad (12)
```

is nonnegative, with optimal face exactly the whole fiber over $B$. The first two terms together are at least $`(1-\theta)h(x,B)`$. Now use the finite vertex argument for (10), applied to the bounded projection including all output bits. A single $`\delta`$ works for every $B$. Strict complementarity gives complete factors for the values of (12), at most one per defining inequality, with both signed rows set to zero. Add back the parity distance using weight $`\theta/d_0`$ per oriented slot in the appropriate group. Add back the other distances with weight $`\delta`$ on each oriented slot of (11). Each product uses its state indicator on one side and the opposite indicator on the other, with the payment coefficient on just one side. These are exactly the slots reserved above. All supports are complete, all payments are nonnegative, and their sum is exactly $d(A,B)$ at every pair. Total width is at most

```math
 k(4s+4N)+4(N-1)+4ks+2d_0+2ks .
```

There is no lower bound required on $`\delta`$. By giving a smaller positive coefficient to the parity term too, all transmitting products can instead have the **same** payment coefficient, sacrificing the specified edge fraction. This alternative follows directly from (10).

## What happens in an interval

For any product $P(A,B)=f(A)g(B)$ compare $P(A,Z)+P(Z,B)$ with $P(A,B)$ when $Z$ is on a shortest path. A constant directed cut always satisfies the triangle inequality. If positive at the endpoints it contributes exactly that much on one of the two legs, according to the intermediate bit. If the endpoints agree on that bit and the middle differs, the two orientations together have a positive excess. In a general complete product positive at the endpoints, exactly one leg is positive, but the positive amount may differ.

For such a nonzero complete product put

```math
 \Gamma(P)=\max\left\{
   \frac{\max f}{\min_{f\gt0} f},\space
   \frac{\max g}{\min_{g\gt0} g}\right\}.
```

This is invariant under reciprocal rescaling of the factors. By the preceding observation,

```math
 P(A,B)\le\Gamma(P)(P(A,Z)+P(Z,B)).                               \qquad (13)
```

Consider a geodesic of length two. Its endpoints have equal total parity and the intermediate has the other parity. The sum of the two leg payments from the parity groups is $`2\theta`$, with zero endpoint payment. The other directed cuts have nonnegative excess. Let $v$ be the sum of the two leg payments from the residual lift. We have $`v\le2(1-\theta)`$ and its endpoint payment is at least $`v+2\theta`$ by equality of the total charges. Consequently $`v\gt0`$ by completeness, and (13) forces some residual product to have ratio at least $`1+2\theta/v\ge1/(1-\theta)`$. This applies on **each** such geodesic of the same representation.

The conclusion concerns supports of the factors actually paying the distances. A cut with a broad permissible set need not use every permitted direction. For the parity groups alone there is a stronger option. Replace $`L_A,R_B`$ by $`T L_A,T^{-\top}R_B`$ with one invertible $`d_0`$ by $`d_0`$ matrix $T$. Choose it so every scalar coefficient in the permitted rows is nonzero. This avoids finitely many proper algebraic zero sets, since each column of both original maps is nonzero. One can also require that no nonempty proper subset of a parity group have zero total signed contribution on any applicable pair. Indeed its partial sum tests $`R_B^\top T^{-1}D T L_A`$ for a nontrivial proper diagonal coordinate projection $D$. Given nonzero columns $x,y$ of the two maps, some projection of the specified rank sends $x$ to a vector $u$ with $`y^\top u\ne0`$. Choose $u$ independent of $x$, put $u$ in the image and $x-u$ in the kernel and extend to a basis. This proves the nonvanishing polynomial test after clearing determinants. The full contribution is nonzero at odd distance. This option changes no distance payment or support.

## Consequence and boundary

A proposed gain over $`D\log D`$ from (6) would have to survive the preceding class even with fixed $k$ and fixed $`\theta`$, for instance $k=3$ and $`\theta=9/10`$. All tested maps are present, including at the ends of long intervals. The existence of mixed transmitting rectangles need not force even one skipped intermediate. Exact additivity of distance does not imply termwise additivity, even on the coordinates that carry the full edge maps.

This is a constant-factor statement at the optimum after arbitrary redesign. It does not claim that every minimizing presentation has the displayed structure. Neither a proof charging the residual magnitudes nor one using simultaneous signed directions on even pairs is excluded. No extra scalar comparisons are postulated. The passage from (6) to the finite kernel may use a much smaller positive perturbation.
