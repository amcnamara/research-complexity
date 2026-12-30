# CHECK · Selecting whole modes on independent real inputs

Both bounds hold. For each fixed $`0\lt\eta\lt1`$ and allowed $k$, the graph is fixed before the common reference and the entire probe list. Its scalar answer is exact on **every** input. Only the rank guarantee uses the probe restriction.

| Assignment | Verdict | Physical maxima | Rank of $Z$ |
|---|---|---|---|
| (i) At most two close modes | Confirmed | $`4G+O(D\log D)`$ | $`2L+O(L/p)`$ at most |
| (ii) At most $k$ close modes, $`1\le k\le\ell`$, $`q=k(k+1)/2`$ | Confirmed separately | $`(q+k+1)G+O(D\log D)`$ | $`qL+O(qL/p)`$ at most |

I checked the complete published [adaptive-references](../adaptive-references/result.md) pin `0f8a285888c5de3e74e594e385eb1804f06609de`. The source of (i) is [modes, §2, (22)–(26)](../adaptive-references/modes.md#2-no-change-of-prices-in-the-tested-regions). The source of (ii) is [rounds, (27)–(28)](../adaptive-references/rounds.md), using the same decoder. [Evidence and limits](evidence.md) records the dependencies, previous exposure, formal checks, numerical tests and prior art separately.

## Setting and what can go wrong

Use $`D=n(n+1)/2`$, $`\ell=\lceil\log_2 n\rceil`$, $`E=\Theta(\ell^3)`$, $`z=\Theta(n/\ell^4)`$, $`p=\lfloor z/\ell\rfloor`$ and $`m=2Ez`$ for large $n$. Group $s$ has $`(s-1)m`$ modes for $`2\le s\le\ell`$. The table dimension is $`L=(\ell-1)Ep^2`$.

Write $`B=\ell-1`$ for the number of groups with tables and $`W=\ell(\ell-1)Ez+2`$ for the number of modes **including** the two scalar endpoints. Label them from $1$ to $W$. A mode in group $s$ has value

```math
 f_i=a_i+\sum_{e=1}^E\max_{0\le u,v\le p}
     (X_{ieu}+Y_{iev}+C_{seuv}).
```

Use the zero borders, independent real coordinates and exact supplied graph for $`F=\max_i f_i`$ of the question. Each change of offset adds exactly that change to its own score, even at internal ties. No selection of a winning cell is needed. Write $`H_0`$ for the private sup norm including offsets, $`H=\max(H_0,\lVert C\rVert_\infty)`$, and $`S=\{i:f_i\gt F-\eta H\}`$ for the original scores. A probe has $`H_0\gt0`$ and $`\lvert S\rvert\le k`$.

A secant need not identify an active mode. For instance fix $`H=1`$ and take scores $`f_1=1/4`$, $`f_3=1/4-\epsilon`$ and all others $`-7/8`$. Zero private lists and a single negative unit table entry allow this. After adding $`i\epsilon`$ to the offsets, the increase of the maximum is $`2\epsilon`$ for either small positive step used below. The reading names mode $2$, which loses. A proof requiring all readings to identify winners would fail.

## A common verification step

For each reading $y$, put

```math
 \begin{aligned}
 t_i&=[H/2-\lvert y-iH\rvert]_+,& b_i&=\min(H,4t_i),\\[0pt]
 P&=\max_i t_i-H/4,& d_i&=[t_i-3H/8]_+ .
 \end{aligned}
```

Here $`[x]_+=\max(0,x)`$. For $`H\gt0`$ at most one tent is positive. When $`P\gt0`$, exactly one flag is $H$ and the rest vanish. Every positive charge $`d_i`$ implies $`P\gt H/8`$ and selects $i$. Exact equality $`y=iH`$ gives $`d_i=H/8`$.

Use [the read in secants (15)](../adaptive-references/secants.md#3-a-decoder-with-at-most-one-private-switch-exposed-at-any-reference) with two distinct physical hinges

```math
 R(x,b,U)=[x+c]_+-[c]_+,\qquad c=4(2b-U).
```

For $`U\gt0`$, $`\lvert x\rvert\le U`$ and $`b\in\{0,U\}`$, both gaps are strict with equal bits. This passes zero or $x$ respectively. At zero scale and zero data it returns zero.

For each private field of mode $i$, read with $`b=\min(b_i,H_0)`$, $`U=H_0`$. Sum the resulting records within each group, coordinate by coordinate. Evaluate its one gathered record with **all** the original table entries, giving $`v_s`$. Use $`K=3E+2`$ and form

```math
 \begin{aligned}
 g&=\text{sum of endpoint reads}
       +\sum_s R\left(v_s,K\sum_{i\text{ in }s} b_i,KH\right),\\[0pt]
 c_*&=-KH+24K[P]_+,\qquad \widehat g=g-[g-c_*]_+ .
 \end{aligned}
```

With discrete flags, every group has either one genuine record or the zero record. Each value has magnitude at most $`(1+3E)H`$, including groups where a zero record still profits from a table. The outer read removes precisely those unwanted groups. Thus for $`P\gt0`$ the value $g$ is the original score of the named mode. If $`d_i\gt0`$, the cap exceeds $`2KH`$ and $`\widehat g=f_i`$. For $`P\le0`$ and $`H\gt0`$, the cap is below $F$ even if the records are fractional. For $`H=0`$ every candidate and charge is zero.

Save every $`\widehat g`$. Accumulate the nonnegative charges on each offset in $`r_i`$, initially zero. Return the maximum of the saved scores and a final supplied call computing

```math
 F^\circ=\max_i(f_i-r_i).
```

Every argument is at most $F$. An uncharged winner remains in the final call and any charged winner is present at its original score. This proves global equality. Since the mode set is finite, strict rejection $`F^\circ\lt F`$ is equivalent to positive total charge on **each** original winner.

## (i) Two sides of the original price

Take the supplied graph at the initial price and at offsets changed by $`\pm i\epsilon H`$ with $`\epsilon=\eta/(2W)`$. Read $`(F^+-F)/\epsilon`$ and $`(F-F^-)/\epsilon`$. The relative shift of any two names is strictly smaller than $`\eta H`$. A mode exactly on the excluded boundary cannot win either call.

Fix **any** original winner $w$. If neither reading equals $`wH`$, its line loses strictly at both shifted samples. At the positive sample a winning line then has larger label, and at the negative sample a winning line has smaller label. These and $w$ are three distinct members of $S$, impossible. Hence each winner receives a charge of at least $`H/8`$. This proves strict rejection with three sampling calls and one final call. It handles two tied modes in one group with disjoint maximizing cells.

## (ii) Descending rounds

For $`h=k,k-1,\ldots,1`$, hold the current $r$ fixed throughout the round. Sample

```math
 V_j=\max_i(f_i-r_i+j\epsilon_h iH),\quad 0\le j\le h,\qquad
 \epsilon_h=\frac{\eta}{16Wh}.
```

Read all $h$ consecutive differences divided by $`\epsilon_h`$. Gather from the original data and add the round's charges only after forming its samples. This takes $`q+k`$ sampling calls, $q$ readings and one final call.

Suppose one original winner never pays. All samples are then at least $F$, and each nonnegative shift is at most $`\eta H/16`$, strictly below both $`\eta H`$ and $`H/8`$. Every sampled maximizer belongs to

```math
 T_h=\{i\in S:r_i\lt H/8\}
```

at the start of that round. This uses the *total* deduction, so accumulated partial charges cause no problem.

Initially $`\lvert T_k\rvert\le k`$. When $`\lvert T_h\rvert\le h`$, choose any maximizing label at each of the $`h+1`$ samples. A label repeats at two indices $`j\lt j'`$. Its affine line dominates every other one at those two points. By linear interpolation it also dominates at $`j+1`$, including equality at either endpoint. Thus $`V_{j+1}-V_j=\epsilon_h iH`$ for that label $i$. It pays a full $`H/8`$ and leaves the set. No label reenters. After round one the set is empty, contradicting the unpaid winner. This discrete proof allows arbitrary additional false charges and arbitrary choices among tied lines.

## Why the copies have zero adjoint

Construct separate supplied copies, with no exits from their internal hinges except through their scalar outputs. Share computed norms and the indicated affine signals. The final maximum can use a tree of binary comparisons. On a generic branch its load reaches one maximizing leaf. For a gap vector $`Uw+Nh+c`$ in the notation of the assignment, the adjoint of a hinge output is the direct coefficient plus all contributions from later gaps, each multiplied by that later bit. Equivalently

```math
 A_i=o_i+\sum_{j\gt i}N_{ji}u_j A_j .
```

Eliminating affine wires gives exactly this sum by the distributive law. It includes signed reuse, skips and raw bypasses. Zero **net** load on the only exit of a copy therefore zeros every internal adjoint by backward substitution, regardless of the copy's ties or biases.

On each probe, strict rejection and $`H_0\gt0`$ persist in an open neighborhood by continuity. The close set itself need not persist. On any neighboring generic execution the selected candidate must reach $F$, so $`P\gt0`$ and $`g=F`$. A strictly binding cap would give less. At persistent equality use bit zero in the displayed cap hinge, as in the pin. Thus no load reaches the cap computation. Count the cap hinge itself.

For a read with output load $a$, the two hinge adjoints contributed are $a$ and $`-a`$. The load on the common control is

```math
 a\big(\mathbf 1_{x+c\gt0}-\mathbf 1_{c\gt0}\big)=0
```

on each loaded discrete read. First apply this to the group reads, then to every private field, including endpoints. A read with zero output load also contributes zero. This cancels all control contributions to the flags and scales, even when several records feed one sum. The two physical read hinges can individually have nonzero adjoints. They require the distinct reference argument below.

Work back from the rejected final call. Once later calls carry zero load, a round's only possible remaining loads come from the saved candidates. The calculation above stops them before every tent, reduction and sampling call. Induction proves silence of all supplied copies and of the auxiliary controls in the two schedules. No inference from a small output derivative to a small internal adjoint is needed.

The persistent equality convention is allowed by the question. There is also a way to dispense with that particular convention. Replace $`24K`$ by a common real coefficient in $`(20K,24K)`$. No charge or future sample uses the cap. On the finitely many full-dimensional affine cells of the pre-cap quantities, for each reading with $`P\gt0`$ at most one coefficient makes the cap identically $g$. Exclude those finitely many coefficients. A positive charge still gives a cap above $`KH`$. This optional variant leaves the counts unchanged.

## The same columns work for every probe pair

For any one reference, use its **single** coherent generic branch, including at the origin. On the open cell giving that branch, $`H\gt0`$ and at most one tent per reading can be positive. Refine by all comparison bits. Every other private flag is identically zero there, even if a tent argument is persistently zero. Its shortened flag is zero too. The two private read gaps then use just the private field and $`H_0`$, so both have zero table derivative on that branch. The one possible exceptional label uses at most $`2(1+2Ep)`$ read hinges. It can vary with the reference, but the reference is common to the rows.

Put $`T=BE((p+1)^2-1)=L+2BEp`$. This counts all pair comparisons per reading, including borders. With $a$ readings, where $`a=2`$ in (i) and $`a=q`$ in (ii), the number of potentially nonzero retained columns is at most

```math
 a\big(T+2(1+2Ep)+2B+2\big)=aL+O(aL/p).
```

The other terms count the exceptional record, two hinges per group, one cap and one final comparison per reading. All remaining hinges have either zero table gap derivative at the reference or zero adjoint on every probe. Hence each retained vector $`((u_i-t_i)A_i)_i`$ and every difference is supported there. This proves the rank bounds directly. Bounding only the rank after multiplication by the table slopes would not suffice.

## Cost and uniformity

There are $`J=(W-2)(1+2Ep)+2`$ private inputs. Compute both norms with $`2(J+L)-1`$ comparisons. Per reading each name uses an absolute value, a tent, a flag, a charge and a shortened flag. The maximum of the tents and the positive part of $P$ take another $W$ comparisons together. The other costs are two hinges per private field, the group tables, two hinges per group, the cap and the final maximum over all candidates and the last call. The extra count is at most

```math
 2(J+L)-1+a(6W+2J+T+2B+2).
```

Indeed $`p=\Theta(n/\ell^5)`$, $`W=\Theta(n\ell)`$, $`J=\Theta(D/\ell)`$ and $`L=\Theta(D/\ell^6)`$. Thus $`a=O(\ell^2)`$ gives the asserted additive $`O(D\log D)`$ uniformly. Only affine coefficients depend on the step sizes. The estimates charge all copies, including silent ones, and use no randomness, bit budget, depth restriction or extra observation.

These verdicts concern the independent chart and one fixed common reference at a time. Many more nearly tied modes can leave a winner uncharged. Neither bound prices the supplied graph itself or controls the switched rank on unrestricted prices.
