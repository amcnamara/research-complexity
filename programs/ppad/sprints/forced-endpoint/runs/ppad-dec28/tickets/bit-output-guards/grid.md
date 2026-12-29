# A varying-colour family that absorbs the cost of protection

Keep the **same** total sparse rule, operating on columns indexed by the full promise. Restrict only the inputs on which the ordinary and prefix answers are required. For a subfamily $X$ let $`C(X)`$ be minimum ordinary size and $`U(X)`$ minimum size with output stability in every order on $`X\setminus T'`$. The ordinary obligation includes all of $X$. Both allow arbitrary redesign and completions on every other row. The [basic and delayed variants](https://github.com/amcnamara/research-complexity/blob/90fcafbbd474108f2c84d584852fa9257830e2a2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-guards/comparison.md) give the same results below.

We construct an explicit family $X$ containing the **entire** [common error set](https://github.com/amcnamara/research-complexity/blob/90fcafbbd474108f2c84d584852fa9257830e2a2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-guards/law.md#common-errors-on-sensitive-pairs) $E$, with

```math
3N/2-O(m)\ \le\ C(X)\ \le\ U(X)\ \le\ 3N/2+O(m). \qquad (7)
```

In particular $`U(X)-C(X)=O(m)=o(N)`$. Yet [on the common errors alone](switch.md#what-changes-when-only-the-error-rows-are-required) the additive gap is $`N/2+O(m)`$. Both comparisons charge a single physical circuit and leave all unprescribed answers free. The extra prints force work that can double as protection.

## Two groupings of the same physical bits

Take $`r=w-4`$ and $`s=4^{\lfloor w/6\rfloor}`$ for sufficiently large $w$. We will use a set $H$ of noncolour output indices of cardinality a multiple of $`2s^2`$, with $`m-|H|=o(m/w)`$. The reserved positions are specified below. Use each list, each name slot and each low digit $`0\le d\lt r`$ as a separate bank. In one bank take the corresponding bit at each index of $H$, pairing consecutive members of $H$ in increasing order. Call the first bit in each pair its representative. Put

```math
k=2r|H|,\qquad 2k=N-O(m).
```

Make one physical OR gate per pair. In each bank arrange these results in consecutive $`s\times s`$ arrays in row-major order. Each row forms one group, each column another. Group identities include the bank and array. Two distinct representatives in the same row are necessarily in different columns. We use two ordinary computations on these $k$ values.

* The row outputs are ORs of their groups.
* Each column output is the root of a balanced binary tree on that group with OR on the bottom level, AND on the next, alternating upwards. Its height $`\log_2 s`$ is even.

Besides $E$, the family contains the following small Boolean subcubes. Each specified position varies as an independent raw bit with its partner zero. All other bits, including all headers, record types, tables, and selector and address information, are fixed **within** that test.

| Test | Varied representatives | Required bit | Ordinary way to supply it |
|---|---|---|---|
| Union | Any two | Their OR | OR of all row outputs |
| Across rows | Any two or three in distinct rows | Their AND | AND of the selected row outputs |
| Within a row | Any two in one row | Their AND | AND of the two selected column outputs |

For the first two tests all unused low digits in the arrays are zero. In the last test, in each selected column follow the varying leaf to its root. Set every leaf of each sibling subtree to the neutral value at the parent on that path, zero at OR and one at AND. This works because a constant input to every leaf gives that same constant at every node. Use the representative for the assigned value, keeping its partner zero. Leave all other leaves zero. Only one bank is involved. Each selected column output is now its designated bit in ordinary computation.

In particular any triple of representatives from distinct rows can be selected, with all eight possibilities on the actual raw positions. They can change places between tests and need not even have three distinct record indices. The tests prescribe one answer per print, with no list of internal signals the implementation must expose.

## Printing the tests

We show that those small subcubes occur on real legal inputs. No advice or alphabet extension is used. Coordinates zero, $t$ and $h$ are colour, phase and a copy of the phase. Reserve three further feedback coordinates, two marker coordinates, mode bits and one selector coordinate per row or column group. At a marker, mode or selection position $a$ storing bit $`d_a`$ use a nullary $`S_a=d_a`$ and $`P_a=d_a\land y_h`$, reduced to a zero or unary rule. Use both markers equal to one in all three tests. They are distinct noncolour indices. On $E$ at most one noncolour successor has first truth entry one, so the marker conjunction distinguishes the branches. The mode and selection bits encode just which test and groups to use.

For the two name slots in every record indexed by $H$, use as low digits exactly the array values prescribed above, with their free bits. At most three digits of **any** name can be one. A measured slot is one containing at least one of the designated varying bits. Assign the measured slots distinct high prefixes among $1,2,3$ in fixed print order. Every other slot has prefix $4$ in the first position and $5$ in the second. Reserve the addresses with each of those five prefixes and low Hamming weight at most three. They avoid colour, and the two names of every record are distinct. Each record at an index of $H$, on either list, uses the ordinary two-input OR table, including records with two unmeasured slots.

These allocations fit without circular choices. The five address sets have total size $`O(w^3)`$. Reserve enough other indices disjoint from them for the constant roles above and at least $`\lceil4wm/s\rceil`$ group selectors, an upper bound since there are $`2k/s`$ groups. Choose $H$ from the remaining noncolour indices in order, rounding down its size to a multiple of $`2s^2`$. The total loss $`O(w^3+wm/s+s^2)=o(m/w)`$ gives the claimed size. The grid and all reserved indices are fixed at each width, before choosing a test.

Let $b$ be one in the union test and zero in the two AND tests. For each measured slot define a table $D$ on its possible low addresses. It is the OR of the designated digits there for the union test, and the OR of their **negations** for an AND test. Thus an entry equal to one reports a failed condition for the further edge below. This table is fixed while the designated digits vary. Implement its entries by the following individual coordinate records, for each address $a$ in that slot's reserved set, writing $`D_a`$ for its entry.

| Slot measured on | $`S_a(x)`$ | $`P_a(y)`$ |
|---|---|---|
| Successor side | $`D_a`$ | $`D_a\land y_h`$ |
| Predecessor side | $`D_a\land x_t`$ | $0$ |

Use the reduced unary or nullary record according to the constant. Unused addresses have both proposals zero. In particular both unused slot prefixes always give zero at both ends of a mutual edge.

The fixed phase and colour rules are

```math
S_t=\neg x_t,\quad S_h=x_t,\quad S_0=x_t\mathbin{\mathrm{xor}} b,\qquad
P_t=y_h,\quad P_h=0,\quad P_0=b\land y_h .
```

For each measured record (one or both of its slots measured) assign a separate reserved feedback coordinate $v$. If both lists are measured at the same index they use different feedback coordinates.

| Measured record | $`S_v(x)`$ | $`P_v(y)`$ |
|---|---|---|
| Successor $j$ | $`x_t\land\neg x_v`$ | $`y_j\land y_v`$ |
| Predecessor $j$ | $`x_j\land\neg x_v`$ | $`y_v`$ |

All remaining coordinates are nullary zero. Tables in the print use the displayed argument order and zero padding. In particular only the designated bits change in each test, even when they are in the same slot.

## All possible tails

Let $`A=S(0)`$. Then $`A_t=1`$, $`A_h=0`$ and $`A_0=b`$. The zero predecessor conditions hold at zero and $A$. At any mutual tail write $`u=x_t=y_h`$. The phase equation is automatic, $`x_0=bu`$, $`x_h=0`$. The data coordinates are forced by the table above. Each measured successor value $`y_j`$ and each measured predecessor value $`x_j`$ is exactly $u$ times the OR of the relevant failure bits in that record. Unmeasured records at indices of $H$ give zero. All feedback equations reduce to

```math
x_v=u\land \text{failure in its record}\land\neg x_v .
```

At $`u=0`$ this leaves just the source. At $`u=1`$ all failures must vanish. In that case every feedback coordinate and every tail coordinate in $H$ is zero. The remaining forced coordinates give exactly $A$. In particular, $`P_a=d_a\land y_h`$ at every mode or selector coordinate and both markers restores the first head value at phase one while vanishing at zero and $A$.

The extra head has colour $`1-b`$ and differs from zero and $A$ by the phase coordinates. Thus no other endpoint can occur. In the union test, failure means at least one selected bit is one, so the terminal colour is the OR. In the other tests the extra edge occurs exactly for all selected bits one, giving AND. Both colours occur in every test. No marker, public constant or unvarying slot supplies the required answer.

## Why the ordinary circuit pays for a second use

Call a vertex a fork if it supplies at least two binary input ports in the signed output cone. This includes raw terminals and parallel uses. Trace each representative forward through its unique uses until the first fork or the root. No two representatives can have the same stopping vertex.

Indeed, if two such paths meet, take their first merge. Each branch supplies a fixed sign of its one varying bit whenever the restricted output depends on both bits. To see this, all other inputs to the two paths are fixed in that test, and each gate on a unique path either kills the bit or passes its literal with the fixed edge signs. A side input depending on the other bit earlier would already be a merge. After the merge the output is a unary function of its value, since neither bit has a bypass. For dependence on both this unary function is identity or complement. Therefore all essential restrictions on this pair must be the same two-input function up to **output** complement. The union and the applicable AND test contradict this. They may use different fixed values on all other bits, which is allowed by this argument.

There are consequently at least $`k-1`$ different forks, allowing one representative to reach the root without a fork. Let $l$ be the number of distinct terminals in the cone and $a$ the binary count. There are $`2a`$ ports and $`a+l-1`$ nonroot vertices supplying at least one each. Every fork costs at least one more. By the common pairs $`l\ge L=4(m-2)w`$. Thus

```math
a\ge L+k-2=3N/2-O(m).
```

The [timed joint circuit](switch.md) attains the leading coefficient in every freezing order. This proof makes the positions of the two aggregate computations irrelevant to the lower bound. It counts the first physical uses of compulsory raw inputs in **any** redesign.
