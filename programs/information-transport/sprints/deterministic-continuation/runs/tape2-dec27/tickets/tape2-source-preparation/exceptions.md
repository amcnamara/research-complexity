# How often a common negative survives the fast test

For the [eight readers](uniform.md), let $E$ be the event, under the original seed distribution, that **some genuine NO** within $33Z$ suffix positions preserves both observed quantities on all readers for some allowed common partitions. Each partition is common to the two words for one reader. Fix arbitrary finite width coefficients and positive time coefficients. For all sufficiently large even exponents,

```math
2^{-C q^3/m}\ \le\ \Pr(E)\ \le\ 2^{-c q^3/m} \qquad (9)
```

for positive constants $`c,C`$, where $`m=\lfloor\log_2 q\rfloor`$. The upper bound covers arbitrary changed words. The lower bound gives at least $`2^{30Z}-2^{8Z}`$ distinct NOs for every reference in an explicit event, even with the departure **cells** and the two filtered crossing states at **all** work edges fixed. This is specific to these readers. It quantifies the cost in exceptional probability of using the input to select their checks. It places no universal lower bound on preparation.

## Discarding a failed level

Use the [bounded-independence lift](table.md) with exactly the same description and physical graph. The following modification affects only its proof. At a step, check conceptually whether every test in the proof of (6) has $`Y\lt T`$, using the ranks maintained so far. A successful step updates ranks by (5). If any test fails, keep all actual edges, but copy the old rank to **every** child edge on the entire level. Neither action is executed by a reader.

The inductive rank property holds even after a failed step. For a set of children, the number of its internal edges from each old edge is bounded by the minimum of the two child counts, by matching. Sum the old threshold bound on the parent sets at each positive count, as in the [one-step proof](table.md#counting-small-sets). This uses no estimates on the new shifts.

The decision to discard the step depends only on the graph through that step, since the tests range over all allowable cost histories. Conditional on the entire past, the ranks on a given set still need just the paths' costs to be specified. Previous discarded levels are fixed by the past. The remaining new polynomial is independent of that past. Thus the same estimate (6) and union bound give a conditional chance at most $`\rho=2^{-\Omega(q^2)}`$ of discarding the next level, **after every history**.

Let $`h'`$ be the number of successful levels. If fewer than $h/32$ levels are discarded, the [selected-edge argument](table.md#what-this-guarantees-at-depth-h) still applies with

```math
0\le W(q+3h-fh'+2\log_2 W)+fh\,2^b v_* .
```

Indeed each discarded update has increment zero. The remaining updates pay $1-f$ before endpoint costs and the floor charge. The total path costs and number of possible floor charges are bounded using all $h$ levels. For $`W\le(p+1)V_0`$ the coefficient of $W$ divided by $q$ is at most

```math
1+\frac98-\frac{31}{32}\cdot\frac{19}{8}+o(1)
=-\frac{45}{256}+o(1)\lt-\frac16 .
```

Hence again $`W\le15\cdot 2^b v_*`$, impossible with all used degrees above $p$. A graph failing the required small-set property needs at least $`\lceil h/32\rceil`$ discarded steps. The probability of discards on any specified set of $k$ levels is at most $`\rho^k`$ by successive conditioning. A union bound costs at most

```math
2^h\rho^{\lceil h/32\rceil}=2^{-\Omega(q^3/m)}.
```

For any successful graph the [two intersecting groupings](uniform.md#excluding-a-small-common-change) rule out all nonidentity changes in the radius once the observed description is fixed. The initial letters are uniform and the marker test fixes them on a match. This proves the upper bound without conditioning the input law on success.

## An exception with genuine nearby NOs

Take $l=512p$. Eventually $`2l\lt K`$. At each depth of the graph require zero shift only for the following $`l^2`$ parent names. The block pair is $`(u,u+t)`$ with $`0\le u,t\lt l`$, and every earlier left digit is zero. These names are fixed before seeing any letters. They are distinct at the given depth and $`l^2\le k_0=2^{b-1}V_0`$ eventually. Thus [polynomial independence](table.md#ordered-lifts-and-a-bounded-amount-of-independence) gives this event probability exactly

```math
J^{-h l^2}=2^{-mh l^2}=2^{-\Theta(q^3/m)}
```

since $`J=2^m`$, $`h=\Theta(q/m)`$ and $`p=\Theta(q/\sqrt m)`$. All the unmentioned shift values may be arbitrary. In each specified block pair the site of digit string zero on the left maps to the site of digit string zero on the right.

In any group after the initial one, vary just the rows $`(t,i,x,y)`$ with $`t,i\lt l`$, $x$ the zero-digit left site of block $`u\lt l`$ and $y$ the zero-digit left site of block $`v\lt l`$. Indices start at zero. This gives $`l^4`$ rows. In the four layouts their affected zones have the following upper bounds, omitting the zero digits.

| Layout | Site labels that can occur | Number at most |
|---|---|---|
| First left | $`(i,u,v)`$ | $`l^3`$ |
| First right | $`(i,u+t,v)`$ | $`2l^3`$ |
| Second left | $`(i+t,u,v)`$ | $`2l^3`$ |
| Second right | $`(i+t,u,v+t)`$ | $`4l^3`$ |

There is no wrap on these indices. At most $`9l^3`$ sites give linear conditions. In particular the copies on which (7) relies can now be small.

By the [binary constraint count](shifts.md#a-common-change-of-the-actual-input), at a site there are at most $2pH$ binary constraints including both row and bit reports. With the description held fixed, they are linear in the changes. Thus at most $`18pl^3H\le l^4 H/16`$ constraints suffice to preserve every report on these $`l^4H`$ positions. The schedule through the first group is unchanged. Later data and window passes use the prescribed padded paths with the same pieces, so keeping the reports fixes the exact advance cells. All gaps emit the same bit sequences. Differing fallback work emits neither of the filtered signals.

Use $`\lceil32Z/(l^4H)\rceil`$ groups other than the first. This is $`O(Q)`$ groups, available because $`T_*\le Q^{15}`$ and $`B\gg Q^{16}`$. Also $`l^4H=o(Z)`$. The groups vary disjoint positions, and the check values use only raw data from their own groups. Window letters on other readers are stored separately. The total number of positions lies between $32Z$ and $33Z$, and the allowed binary differences have dimension at least $30Z$. The protected input portion was never touched. Subtracting the YES catalogue proves the stated lower bound on the number of genuine NOs. No algorithm for finding any of them is required.

In particular a universal bound of $`2^{-\Omega(Q)}`$ on the mass **admitting** joint replay would be false for these readers. The bound on the mass **preventing** replay already suffices to rule out a high-success common replay law.
