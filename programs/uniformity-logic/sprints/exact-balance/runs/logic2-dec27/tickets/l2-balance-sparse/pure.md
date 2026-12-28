# A digit test for an arbitrary fixed number of framed areas

The [density argument](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/orders.md#why-the-second-test-works) for pure sums took convergent subsequences. Here a single block of digits gives both a rate and a direct membership test. No knowledge of the language recognized inside the frame is needed.

## Inputs and claim

Keep the [same binary format](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language) and [rescaling](https://github.com/amcnamara/research-complexity/blob/589d3badbb4d5987639004314620ca7bb60839bd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-scale/block.md). A framed index $i$ has numeral $`1f(e)f(z)1^a`$, where $`f(v)=1^{|v|}0v`$ and $`a\ge0`$. Allow every payload, including invalid descriptions. At height $y=i+1$ take

```math
A(y)=\big(1+L((y+1)^d+2y+1)\big)^2,\qquad P=2d,\quad d\ge2,\quad L\ge1 .
```

Fix any bound $q$ on the number of terms. The following cover in $`[0,2X)`$ includes every integer

```math
M=b+\sum_{\nu=1}^{t} A(y_\nu),\qquad 0\le t\le q,\quad -2\le b\le63181,\quad \sum_\nu A(y_\nu)\le2X+2 . \qquad (1)
```

The offsets include either neighboring count, a shift by two and the entire exceptional piece allowance. Repetitions are allowed. For

```math
J=(4P)^{2q+1},\qquad \delta=1/(2J),
```

the cover has $`O(X^{1-\delta})`$ integers, can be output as sorted disjoint intervals in $`O(X^{1-\delta})`$ bit time, and has direct membership in $`O(1+\log X)`$ bit time for fixed parameters. Even the enumeration of *intervals* before expanding their points has a smaller bound below. The constants are large.

## A cut shared across the sum

Let $`\lambda`$ denote positive binary length. Use

```math
n=\lceil\lambda(2X+2)/P\rceil,\quad Y=2^n,\quad B=2^P,\quad r_0=\lfloor n/J\rfloor .
```

Here $B$ is a digit base. All heights are less than $Y$ since $`A(y)\ge y^P`$. We have $`2X+2\lt 2^{Pn}\le 2^P(2X+2)`$. If $`r_0=0`$ take the full interval. This affects a bounded initial range for the fixed parameters.

Pad each index to $n$ bits with $o$ leading zeros. Write $`E=|e|`$ and $`m=|z|`$. Mark only the two endpoints

```math
b_1=o+2E+2,\qquad b_2=b_1+2m+1=n-a .
```

Among the $2q+1$ disjoint gaps $`(r,4Pr]`$ for $`r=r_0(4P)^j`$, $`0\le j\le2q`$, some gap contains no mark from any term. In particular $`4Pr\le n`$. At that common cut set

```math
G=2Pr,\qquad U=2^{P(n-2r)},\qquad S=L^2U .
```

Project $y$ to $u$ by these three rules.

* If $`b_2\le r`$, take $u=y$. The final ones give $`2^{n-r}\mid u`$ after adding one.
* If $`b_1\le r\lt b_2`$, fill everything after the description frame with ones before adding one. Again $`2^{n-r}\mid u`$. The first replaced zero is at column $v$ counted from one, with $`2v=b_1+b_2+1`$. Since $`b_2\gt2G`$, the increase is less than $`2^{n-v+1}\le2^{n-G}`$.
* If $`b_1\gt r`$, then $`b_1\gt2G`$. Fill the whole numeral with ones, leaving the pad zeros, and add one. This gives $`u=2^{n-o}`$. The first replaced zero has $`2v=o+b_1+2`$, giving the same error bound.

These use the [two concatenation equations](https://github.com/amcnamara/research-complexity/blob/02afaea362bc7ea1a7d1a7ff69cc16492eb2e79a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-sums/Frames.lean). The [previous projections](https://github.com/amcnamara/research-complexity/blob/72357104fcc0bbcffa59aeff4a95d4d0a25c9083/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-many/frames.md#projections-of-a-frame) also marked $o$. Here allowing a single power as an alternative to divisibility removes that mark. [Gap.lean](Gap.lean) checks the common gap and the two conclusions from the frame inequalities.

## What the cut reveals

Put $`C=(P+8)2^{P-1}`$. For $`0\lt y\le u\le Y`$ one has

```math
0\le A(y)/L^2-y^P\le CY^{P-1},\qquad 0\le u^P-y^P\le P\,2^{n-G}Y^{P-1}=PU .
```

For the first inequality expand $`((y+1)^d+2(y+1))^2`$ as an upper bound, use the unit-increment bound $`P(2Y)^{P-1}`$ and $`d+1\le P-1`$. The second follows by factoring the difference of powers for our projections. Also $`Y^{P-1}\le U`$. Each projected term $`u^P/U`$ now has one of three forms.

1. Divisibility by $`2^{n-r}`$ gives an integer multiple of $`B^r`$.
2. A whole-numeral completion with $`o\le2r`$ gives the single power $`B^{2r-o}`$.
3. For $`o\gt2r`$ that power is less than one. Discard it.

Let $Z$ be the sum after the discards and $`K=q(C+P+1)+63182`$. Then

```math
|M-SZ|\le KS,\qquad Z=k B^r+\sum_{\nu=1}^{t'} B^{j_\nu},\qquad k\ge0,\quad 0\le t'\le q,\quad j_\nu\ge0 .
```

Thus $`|\lfloor M/S\rfloor-Z|\le K`$. The sum of the lowest $r$ digits of $Z$ in base $B$ is at most $q$, since adding a single power raises that sum by at most one, including a carry beyond the block. [Digits.lean](Digits.lean) verifies this deduction for arbitrary lists of exponents, including coincident exponents.

**Definition of the cover.** For at least one listed cut require a nonnegative $Z$ within $K$ of $`\lfloor M/S\rfloor`$ with this digit sum at most $q$. This requires neither finding the cut of an unknown representation nor testing a machine.

## Size and algorithms

There are at most $`\binom{r+q}{q}`$ low words by distributing at most $q$ units over $r$ positions. In $`0\le Z\le\lfloor(2X-1)/S\rfloor+K`$ there are $`O(2^{Pr})`$ possible high parts since $`2X\lt 2^{Pn}`$. For each pair emit the inclusive interval

```math
[S(Z-K),S(Z+K+1)-1]\ \cap\ [0,2X-1] .
```

Each contains $`O(X2^{-2Pr})`$ integers. The whole union therefore has cardinality

```math
O\big((1+n)^q X2^{-Pr_0}\big)=O\big((1+\log X)^q X^{1-1/J}\big)=O(X^{1-\delta}) .
```

As $`Pr\le n/4`$, the number of emitted intervals is at most $`O((1+\log X)^q X^{1/(4P)})`$. Enumerate low words by adding units in nonincreasing positions, respecting the digit cap. Every partial sequence already gives a distinct word. Form the intervals and sort by a deterministic merge sort, then coalesce overlaps and adjacency. With $`O(1+\log X)`$ bits per endpoint, even schoolbook arithmetic and sequential merge passes have total cost $`O(X^{1/(4P)}(1+\log X)^{q+4})`$ for large $X$. If actual membership in a particular progression is needed, the points can also be expanded and filtered in the larger stated time bound by absorbing logarithms.

For a single query form the integer interval of possible $Z$ at each cut. It is enough to check a fixed number $`2K+1`$ of integers. Constant division by $`L^2`$, shifts, comparisons, and digit scans take linear bit time on a multitape machine with a constant number of cuts. [pure.py](pure.py) also avoids scanning the whole correction range. If it crosses a block boundary there is a zero low word. Otherwise take low endpoints $`l\le h`$. Test $l$, then if $`l\lt h`$ keep the common prefix, increase the first differing digit of $l$ by one and zero the suffix. This word fits and has minimum weight among words whose first differing digit from $l$ is at that position. A later first difference retains that digit of $l$ but adds at least one to the weight below it, so cannot do better.

The cover uses only the length convention and polynomial. In particular a positive test is completely compatible with **every** syntactically framed input being accepted, even those describing no valid machine.
