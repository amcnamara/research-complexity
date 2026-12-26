# How many pairs survive a prescribed width?

There is a matching answer **on the supplied supports** throughout the range of lengths of the native examples. The positive direction works on arbitrary Boolean inputs. Its proof uses a different way of composing [moving windows](windows.md). The last test on one short block doubles as the first test on the next, without requiring any compatibility of the local constructions.

## Statement

Write $`m=2K`$ for the number of positions on $`n\ge2`$ input bits, with arbitrary domains $`X_i`$ as in [(1)](windows.md#positive-tests-and-implications). Suppose each domain meets at most $D$ weights. Take $`1\le D,W\le n+1`$. Without information on the supports take $`D=n+1`$. For each retained position allow an interval of $W$ consecutive integer weights. Put

```math
T=\lceil\log_2(n+2)\rceil,\qquad x=\frac{n+1}{KW},\qquad
u=\min(D,1+x),\qquad
r=\min\left(K,\left\lfloor\frac{T}{\log_2 u}\right\rfloor\right).
\qquad (20)
```

Use $`r=K`$ when $`D=1`$. Otherwise $`1\le r\le K`$.

**Guarantee.** Given price $s$ and inverse gap $`b\ge1`$, take $U$ from (3) for the full $m$ positions. Put

```math
S=(6K+1)2^{2+18T}\big(1+\max(2n^2,U)\big)+4n^2+2.
\qquad (21)
```

If a list has $`d_S\lt1/(2K-1)`$, one can retain **at least half of** $r$ **pairs** in order, with new laws on their respective original domains each in a window of width $W$, and with $`d_s\lt1/b`$ on the resulting list. Use its own supports as the domains if desired. For invariant native domains one may require invariant output laws. If $`m\le n^d`$, $`s\le n^A`$ and $`b\le n^J`$, an input price exponent above

```math
18+d+\max(2,A+1+d+2J,2+2d+4J)
```

suffices eventually, **uniformly in** $`K,D,W`$. The flexible loss in [(5)–(7)](windows.md#a-polynomial-number-of-schedules) is preferable when the width already permits a constant fraction.

**Sharpness.** Use the [same sparse matching premise and native convention as (13)](native.md#claim-and-quantifiers). For fixed $`A\ge4`$, $`B\ge2`$ there is a constant $`c_{A,B}\gt0`$. At every sufficiently large triangular length and for **every**

```math
1\le K\le c_{A,B} n/\log_2 n,\qquad 1\le D,W\le n+1,
```

there is an invariant alternating list of $K$ pairs with at most $D$ weights per position, price $`\lfloor n^A\rfloor`$ and gap at most $`n^{-B}`$. Every alternating list on the **union** of its supports with width at most $W$, gap at most $`n^{-2}`$ and price $`n^4`$ has $`O_{A,B}(r)`$ pairs. The examples can depend on all three parameters. To compare against (21), choose the fixed starting exponents first and then the range constant for $K$.

For example, at $`K=\Theta(n/\log n)`$ in this range, singleton weights always permit order $`\log n/\log\log n`$ retained pairs under the indicated change of price. This is best possible there with unrestricted starting supports. With two weights per starting position the order rises to $`\log n`$. At $`K=\Theta(n)`$ the guarantee would give order $`\log n`$ singleton pairs on any such hard list. We do not have sharpness or existence at this latter scale.

## Proof of the guarantee

If $`D\le1+x`$, take the first $r$ pairs. Split every position to individual weights. There are at most $`D^{2r}\le2^{2T}`$ leaves, including the case $`D=1`$. If every leaf failed the requested gap, solve each by (3), glue by (4) and extend the last zero test to the end. This contradicts the hypothesis. For a single weight an interval of at most $W$ always suffices.

Now $`u=1+x`$. Put $`H=\lfloor K/r\rfloor`$. Use the first $`Hr`$ pairs in $H$ consecutive blocks of $r$ pairs each. Partition all $`n+1`$ weights into $H$ consecutive intervals with lengths differing by at most one, starting at zero and ending at the exclusive upper endpoint $`n+1`$. Empty intervals are allowed. Assign one interval $`[a,b')`$ to the corresponding block, in order. **Restrict all its domains to this one interval.**

Suppose each restricted block has an implication chain $`C_0,\ldots,C_{2r}`$ as in (2). With $`T_j=[|z|\ge j]`$ replace every cut on that block by

```math
\widehat C_i=T_{b'}\lor (T_a\land C_i).
\qquad (22)
```

On the interval this is the original chain. Outside, all cuts agree. It thus has the required implications on **all** block domains. Its endpoints are exactly $`T_a,T_{b'}`$, including for an empty interval. This costs at most $`4n^2+2`$ more gates per cut. Concatenate these chains at the common tests and finish any unused pairs with zeros. The first test is constant one and the last is zero. This is a full chain. In particular the price per cut has no factor $H$.

Each nonempty interval fits in

```math
P=\left\lceil\frac{n+1}{HW}\right\rceil\le 1+2rx
```

bins of width at most $W$, using $`H\ge K/(2r)`$. Use (5) inside it with loss $`1/2`$. Thresholds use actual weight boundaries. For $p$ bins with $`1\le p\le P`$ and $l$ anchors, that procedure has $`l\le 2r`$ and $`l\le 2+8(p-1)`$. Its binomial factor is polynomial with an absolute exponent.

* For $`x\ge1`$ it is at most $`\binom{p-1+2r}{2r}\le(\mathrm e(1+x))^{2r}\le 2^{5T}`$, using $`r\log_2(1+x)\le T`$ and $`r\le T`$.
* For $`0\lt x\le1`$ use $`x\le\log_2(1+x)`$. Then $`p-1\le2T`$ and $`\binom{p-1+l}l\le 2^{2+18T}`$.

If no schedule on any block has the required list, (3)–(5) solve every restricted block. Empty intervals admit a constant chain. The resulting full chain by (22) fits (21), contradicting the gap as before. At least $`r/2`$ pairs survive in the successful block. Symmetrization under a group preserving the domains and weight works as in the original transfer.

## Matching native examples

Fix the host and the entire core of [(13)–(14)](native.md#packing-and-the-first-list). Write $`K_*`$ for the original slot count there. Take $`c_{A,B}`$ small enough that $`K\le K_*`$. Use the first $K$ slots, with later flags fixed low. Keep all data vertices, markers, addresses and pool vertices. This keeps their capacity and decoding estimates unchanged. In particular the count of data vertices is still $`\ell\ge\lfloor v/1024\rfloor`$. All examples have the central weights of that construction.

The following possibilities cover the whole parameter range. Write $`C=2^{24}`$ and $`z_0=n/(KW)`$, so $`z_0\le x\le 2z_0`$.

### One weight or very wide windows

For $`D=1`$ or $`W\gt n/8192`$ use the independent product list with no marker edges and the first $`2i+\sigma`$ optional positions high. Here $i$ is the zero-based slot and $`\sigma=0,1`$ denotes yes and no. These additional edges only increase over time. Thus (13) still bounds the gap after permutation averaging. Each position has a unique weight strictly larger than the previous one. The strict path argument of [(19)](native.md#why-no-long-reweighting-works-on-this-support) bounds the number of positions in any new list by $`2K`$. In this case $`r=\Theta(K)`$. Indeed either $`D=1`$ or $`\log_2 u\le x/\ln 2\le 16384/(K\ln 2)`$.

### Bounded ratio

Assume now $`D\ge2`$, $`W\le n/8192`$. If $`z_0\lt4C`$, use the binary construction of [(15)–(19)](native.md#auxiliary-vertices-for-the-second-list) with $K$ in place of $`K_*`$ in the block counts. Here $`p\ge1`$. Its capacity estimates still hold since $`pW\le n/4096`$, $`pq\le2K`$. The coding proof works also for small $p$. The probability bounds sum to at most $`3^p\exp(-M/(8n))+3^p 8^{-(p+1)}\lt1`$ eventually, and the long specification property is vacuous if $`p\lt r_1`$. We only need the unconditioned gap. The strict path has length at most $`4K`$ by counting all weights. The argument for (19) additionally bounds its length by

```math
O_{A,B}(q T)=O_{A,B}((1+1/x)T).
```

Indeed $`q\le 1+K/p`$ and $`\lfloor n/(4096W)\rfloor\ge n/(8192W)`$. Since $`0\lt x\lt8C`$, the product $`(1+1/x)\log_2 u`$ is bounded by an absolute constant. Taking the smaller bound and using $`T/\log_2 u\ge1`$ gives $`O_{A,B}(r)`$ positions.

### Many weight choices

It remains to handle $`z_0\ge4C`$, $`D\ge2`$. Put

```math
d'=\min(D,\lfloor z_0/C\rfloor),\qquad
M=2\lceil n^{A+2B+4}\rceil,\qquad
R_*=\lceil\log_{d'}(8Md')\rceil .
```

We have $`2\le d'\le u`$ and $`u\le (1+4C)d'`$ by rounding, so $`R_*=O_{A,B}(T/\log_2 u)`$. Give each message a symbol $`\beta_i`$ in $`0,\ldots,d'-1`$ at every slot. Use one distinct marker edge per slot and symbol. For each slot exactly the edge for its chosen symbol is high, throughout the trajectory. The $`Kd'\le n/C`$ pairs fit among the markers since $`\binom{\lfloor v/1024\rfloor}2\gt n/C`$ eventually. They can all be read positively by (18). In slot $i$ at sign $`\sigma`$ fill an optional prefix of length

```math
\big((2i+\sigma)d'+\beta_i\big)W.
\qquad (23)
```

This is below $`2Kd'W\le2n/C`$, within (16)'s available capacity. The core weights, ignoring constant edges, run through $`iz+y`$ then $`iz+z`$ as in (17), and hence are nondecreasing. The marker count is constant. Across every pair of consecutive positions even the smallest new prefix is at least $W$ longer than the largest preceding one. At one position distinct symbols are spaced by $W$ too. Thus a window of $W$ weights fixes **one position and one symbol** on the union of these supports. If we follow strictly increasing weights with alternating signs, at most one weight can be used per original position because all symbols of that position have the same sign and precede all symbols of the next.

Choose $M$ independent uniform words of length $K$ on this alphabet. There is a table in which any $`R_*`$ symbols on distinct slots restrict the set of agreeing messages to at most $K$. For a fixed specification the chance of at least $`K+1`$ agreeing is at most $`(M(d')^{-R_*})^{K+1}\le(8d')^{-(K+1)}`$. There are at most $`(1+d')^K`$ specifications. If $`R_*\gt K`$ nothing is required. Now fix the table. As in [the binary case](native.md#many-hard-links-and-a-short-list-of-consistent-messages), independently sample one slot trajectory for each message, and average over messages and permutations. The prefix in (23) increases. All symbols persist. Thus the same concentration argument, this time for just the full group, fixes trajectories giving the required hard list.

In a new list as in the sharpness statement use the strict path to bound the number $m'$ of positions by $`\min(2K,n+1)`$. If at least $`R_*`$ slots occur, record one forced symbol there per chosen slot. At its chosen position the OR of all **other** symbol indicators for this slot vanishes. Its probability under the first law is at most $`(m'-1)n^{-2}`$. All these ORs fit the test price. A union bound leaves probability $`1-O_{A,B}(T/n)`$ on at most $K$ messages, in the sense of the union of their orbits. The OR of matching certificates in [(19)](native.md#why-no-long-reweighting-works-on-this-support) now uses at most $`K^2`$ certificates and costs $`O(v^4+K^2h)\lt n^4`$. It violates the gap on the first link. Consequently $`m'\le2\min(K,R_*-1)`$, proving the bound.

## Checks

Run from this directory

```sh
python3 -B blocks.py
~/.elan/bin/lean +leanprover/lean4:v4.19.0 --trust=0 -DwarningAsError=true Blocks.lean
```

[Blocks.lean](Blocks.lean) checks the clipping identity and implications, joining on a shared predicate, and the digit spacing inequality. The three axiom reports use at most `propext`, `Classical.choice` and `Quot.sound`. [Finite replay](blocks.py) checks 128 abstract joins. Changing just the endpoints without clipping the interiors fails 112 times. It checks 14,850 direct and 113,932 interval counts and 39,204 ordered symbol tables. The extremal order, probability estimates, graph realization and circuit bounds are hand deductions, conditional where indicated. There is no priority or independent verification claim.
