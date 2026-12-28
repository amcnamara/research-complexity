# The cost of suppressing repeated CLOCK measurements

CLOCK · [Decision](../../../../../../OBLIGATIONS.md) · [Finite charge](Windows.lean) · [Checks](windows.py)

**Conditional obstruction for the paired windows.** With the unchanged pointwise guarantee at coefficient $b$, a single polynomial batch can make every sufficiently wide table show just the computable short-history contribution. This holds at all visible offsets and all horizons together. It includes different spellings, copies at other data lengths and both terms of a shifted subtraction. The leading width cutoff in a band is

```math
 \frac{q}{3-\mu},\qquad
 q=b(\log_2\ell)^\alpha+O(1),\qquad
 \mu\simeq0.96576.
 \qquad (1)
```

Here $`\ell`$ is the number of bits following the sentinel in the index. I give matching upper and lower orders through the square-root correction for suppressing **all** those window measurements. The lower cost bound already holds on many spellings of an arithmetic waiting test. This is a limitation of recovery from repeated observations. The existence of a different computation of the answers remains open.

## Premise and coordinates

Use [the pointwise premise at cd05a4807](https://github.com/amcnamara/research-complexity/blob/cd05a48079fd381b8d155aea9722578d464a61a5/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-point/batch.md#conventions) with fixed rational $`0\lt\alpha\lt1`$ and rational $`b\gt0`$. The [exact image](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#transfer-to-one-graph-size) under [the reviewed layout premise](https://github.com/amcnamara/research-complexity/blob/3d7716e17bb40eb0935bfe503e2a9d3b9e0b287c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-layout/review.md) is assumed throughout. At size $n$, a positive answer requires one simple undirected graph of maximum degree three with exactly half of its singleton markings successful for the fixed sentence. Count sizes once. The only possible positive sizes are

```math
 S(i)=2c(2i+4+(i+2)^d)^2,\quad i\ge1,\quad p=2d,\quad \rho=1/(2p).
```

For the canonical binary numeral $1y$ of $i$, parse $`y=P(e)P(w)1^a`$ with $`P(v)=1^{|v|}0v`$. Use [the literal grammar and legal paths](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language). Invalid inputs reject. An external word $w$ contributes one if some path accepts initially or through tick $`H=2^a`$, including every read and boundary check at the last move. Write $`k=|e|`$, $`n'=|w|`$ and $`\ell=2k+2n'+a+2`$. For band $`[J,2J)`$ of indices, $`J=2^\ell`$, put

```math
 W_\ell=2^{\ell/2}/\sqrt{\ell},\quad L(s)=(\log_2 s)^\alpha,\quad
 q=q_\ell=\lfloor b\lfloor\log_2\ell\rfloor^\alpha\rfloor,\quad
 \varepsilon_\ell=W_\ell 2^{-q_\ell}
 \quad (\ell\ge1).
```

One deterministic machine receives $`1^X`$ and writes all integer estimates $`A_X(t)`$ of the true inclusive prefix $`C(t)`$ through $t$, for $`0\le t\lt X`$, in total time polynomial in $X$. Success at zero is excluded. At every sufficiently large $h$, $`X=2^h`$, require

```math
 E(h)=X^{-1}\sum_{t\lt X}|A_X(t)-C(t)|,\qquad
 z_h=\sqrt h\,2^{-\rho h}E(h)=O(2^{-bL(h)}).
 \qquad (2)
```

No agreement between horizons, image constraint on the estimates, randomness, advice or supplied graphs enter the premise.

Treat $`(k+1)H\le\ell`$ exactly by [the short-history calculation](https://github.com/amcnamara/research-complexity/blob/aaf0162b402d2512ded54f3cad21c1728e96e53d/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-scale/mass.md#a-polynomial-size-bound-on-all-short-histories). There are at most $k$ rows and at most $`(k+1)^H\le2^\ell`$ padded lists including a stop, checked jointly for each word. All candidate words, parsing and checks together fit $`2^{O(\ell+1)}`$. Call the resulting computable prefix $`B(t)`$. The **residual** means the contributions outside that region. For a table in a band, let $`T_e`$ denote just its residual total. For any nonempty subset of the residual pairs of data length and deadline at this table, the [geometric bound](https://github.com/amcnamara/research-complexity/blob/cd05a48079fd381b8d155aea9722578d464a61a5/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-point/batch.md#charging-every-literal-spelling) is

```math
 \sum 2^{n'} \le 2^{n_*+1}
 = W_\ell 2^{-k}\sqrt{\ell/H_*}
 \le W_\ell 2^{-k}\sqrt{k+1}.
 \qquad (3)
```

Here $`n_*`$ is the largest data length, with least deadline $`H_*`$. There is only one exponent per length. This bound is on all available positions even when every word succeeds and the same answer is used many times.

## A charge on actual endpoints

For a feasible valid table, the prefix $`1P(e)`$ of the numeral occupies a bin $`[I,I+D)`$ with $`D=2^{\ell-2k-1}`$. Every valid description ends in zero. The next bin has the **same width** and its literal ends in one, so it is invalid. Each pair of bins lies inside the strip for its own $k$. The strips for different $k$ are disjoint by the unary length delimiter. The first quarter of the valid bin has no success since a word frame starting with two zeros would leave a forbidden zero after the empty word. With $`D\ge4`$ take [the extraction windows](https://github.com/amcnamara/research-complexity/blob/cd05a48079fd381b8d155aea9722578d464a61a5/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-point/residue.md#spending-the-full-error-of-one-array)

```math
 x=S(I),\quad y=S(I+D),\quad Q=DJ^{p-1}/4,\qquad
 (x+i,y+i),\quad 0\le i\lt Q.
 \qquad (4)
```

Adjacent sizes in this band are between $`J^{p-1}`$ and $`O(J^{p-1})`$ apart, by the fixed polynomial. All pairs across all tables and bands use distinct positions. The true difference right minus left, after subtracting $B$, is $`T_e`$ at every offset. The case $`D=2`$ has just an empty word and exponent zero, hence only the short part.

At any horizon take **all distinct** desired pairs with $`y+i\lt X`$, including partially visible windows. Denote their upper positions by $U$ and the partner map by $f$. For $`A=A_X`$ put $`A'(j)=A(j)`$ off $U$ and

```math
 A'(j)=A(f(j))+B(j)-B(f(j))\quad (j\in U).
```

Every selected residual difference is zero, independently of the supplied values. Write $`\|G\|_1=\sum_{0\le j\lt X}|G(j)|`$. If $`Q_e'`$ counts the visible offsets selected from a bin, the exact surcharge against true prefixes and a bound for general inputs are

```math
 \sum_e Q_e' T_e
 \ \le\ \|A'-C\|_1
 \ \le\ 2\|A-C\|_1+\sum_e Q_e' T_e .
 \qquad (5)
```

The sum indexes bins, including their band. For the lower bound, the errors at each pair have absolute sum at least the change in difference. This also applies if only each **mean** residual difference is forced to zero, by summing before taking absolute values. For the upper bound each changed position pays one old error at its partner plus $`T_e`$. The partner is used at most once. Starting with true prefixes attains the lower bound exactly. The true array need not be computable for the transformation on $A$ to work. [Windows.lean](Windows.lean) checks forcing, the disjoint charge and the upper bound on a full finite domain.

The same estimates price a single targeted entry in the mixed total if one specifies only the desired decrement there. For instance a change of $`2^{n'}`$ in the mean costs at least $`Q2^{n'}`$ in absolute error for the full pair, attainable by a shift on one window. With $`a=\log_2\ell+s`$, in units of $`J^p W_\ell`$ this is exactly $`2^{-3k-s/2-4}`$. Clipping to a visible subwindow multiplies this cost by $`Q'_e/Q`$. A common input to many labels, a repeated read or an offset reused by two subtractions only gives one observation there.


## Counting full and partial spellings

Let $`F(v)=v^3(1+v+v^2)/(1-v)^2`$ and let $z$ be its unique root of $`F(z)=1`$ in $`(0,1)`$ by strict increase. Put $`\mu=-\log_2 z`$. This is the [raw spelling rate](https://github.com/amcnamara/research-complexity/blob/d3071c7f6fefe476c6b5a1b960767eb9b6caca3c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-deficit/objects.md#raw-spellings), distinct from the predicate rate. We need the following strengthening to prefixes and the reverse bound at **exact length for one fixed behavior**.

1. Among valid literals of length at most a fixed multiple of $t$, the number of different length-$t$ prefixes is at most $`2^{\mu t-\Omega(\sqrt t)}`$. In particular this holds for the number $`n(t)`$ of full valid literals of length $t$.
2. At every sufficiently large exact length $k$, there are at least $`2^{\mu k-O(\sqrt k)}`$ different literals each accepting every word of length $`n'`$ exactly at time $`n'+1`$.

For the first statement, fix the four header integers with tape count $`d'`$ and row count $`s'`$. There are polynomially many choices. A cut within that header gives only one prefix per choice. For cuts later, weight each distinct prefix of length $t$ by $`v^t`$, with $`v=z`$ or $`v=13/25`$. Sum over possible locations within the field list, a polynomial number. A full unrestricted triple has mass $`F(v)`$ by summing both unary symbol indices and the three moves. Two full state names have mass $`v^2/(1-v)^2`$. An unfinished field or triple and at most one incomplete state pair have bounded mass depending only on $v$. Indeed partial strings inside a unary number are runs of ones, and full unary fields have convergent weight. Dropping all range restrictions increases the sum.

The header supplies at least $`d'+s'`$ bits. Pair one row-count bit with each completed state pair. With $`A(v)=v^3/(1-v)^2\lt1`$, the unused row-count bits cost $v$ each. The weight for one cut is bounded by a fixed constant times

```math
 v^{d'}\max(v,A(v))^{s'}F(v)^{d's'} .
```

Here $`F(v)\ge1`$. When $`d'+s'\ge\sqrt t/2`$, take $`v=z`$ to get a square-root saving. Otherwise $`d's'\lt t/16`$. Taking $`v=13/25`$ gives a linear saving, since

```math
 64/125\lt z\lt51201/100000,\qquad
 (51201/100000)^{16}F(13/25)\lt(13/25)^{16}.
```

These strict rational tests are in [Windows.lean](Windows.lean). Divide by $`v^t`$ and absorb the polynomial factors. This reasoning permits arbitrarily long unary fields within the total length bound.

For the second statement use states zero, one and two, with two the accepting halt. On either input letter advance right from state zero to zero and leave that letter unchanged. On the first blank stay and go to two. The auxiliary tapes stay on blank. Add $`s'`$ arbitrary rows from unreachable state one to one. The word count is unchanged, even with reordering or duplicate fillers. Draw each filler triple independently with probability $`z^{3+i+j+a'}`$ for read and write indices $`i,j`$ and move index $`a'\in\{0,1,2\}`$. Its cost has finite variance and fixed mean $`w_0`$. Use

```math
 d'=s'=\left\lfloor\sqrt{(k-C\sqrt k)/w_0}\right\rfloor .
```

With probability at least $`3/4`$ the total triple cost is within $`C_1\sqrt k`$ of its expectation by Chebyshev's inequality. The chance of any symbol exceeding $`C_2\log_2 k`$ is less than $`1/4`$ by a union bound on geometric tails, for fixed large $`C_2`$. The three reachable rows, both unary state fields per filler, the row-count and tape headers and a sufficient alphabet cost $`O(\sqrt k)`$ with constant independent of $C$. Choose $C$ last so that on the good event the length fits. Each such array has probability at most $`z^{k-O(\sqrt k)}`$. Increase the unary alphabet header to hit exactly $k$ bits. The original ordered triple list is readable, so padding has no collisions. This proves the lower bound, using the raw count argument with fixed executable rows. Membership in this family of waiting spellings can be tested by parsing. One may simply take **all** tables with the stated reachable rows and unreachable fillers.

## Sharp cost and horizons

For $`K\to\infty`$ with $`K=O(q)`$ the least full absolute error for suppressing all residual measurements at widths $`k\ge K`$ in a visible full band, divided by $`J^p W_\ell`$, is

```math
 2^{-(3-\mu)K-\Theta(\sqrt K)} .
 \qquad (6)
```

Indeed by (3)–(5) the upper bound is at most

```math
 \sum_{k\ge K} 2^{-3k-3}\sqrt{k+1}\ n(k)
 \le 2^{-(3-\mu)K-\Omega(\sqrt K)}.
```

For the lower bound take the waiting family at $`k=K`$ and choose $`a=\lceil\log_2\ell\rceil`$ or one more for parity. Then $`n'=(\ell-2k-a-2)/2`$ is nonnegative, the deadline suffices, and the whole term is residual. Its population is $`\Theta(W_\ell 2^{-k})`$. Use the lower bound of (5). This is a statement about the actual complete image. No independent truth values for aliases were assumed. More generally if only terms with $`a\ge\log_2\ell+s`$, $`0\le s=O(q)`$, are to be removed from the measured totals, the minimum cost against truth gains a factor $`2^{-s/2}`$ up to the same square-root uncertainty. Use the middle expression of (3) and increase the exponent in the waiting test to the next allowed parity. This last cost identity concerns a prescribed change of the means. It does not assume access to the unknown counts.

At $`h=p\ell+h_0`$ with fixed $`h_0`$ large enough for $`2^h\gt S(2J)`$, (2) allows $`O(J^p\varepsilon_\ell)`$ total absolute error. The additional charge in (5) fits for $`K=q/(3-\mu)+O(1)`$. It even fits at $`K=q/(3-\mu)-c_1\sqrt q+O(1)`$ for sufficiently small positive $`c_1`$. For $`K=q/(3-\mu)-c_2\sqrt q+O(1)`$ with sufficiently large fixed $`c_2`$, (6) costs an unbounded multiple of this allowance. In this latter case on the full family of waiting copies of width $K$ every admissible batch has average absolute error in the extracted totals $`o(W_\ell 2^{-K})`$. Indeed the sum of errors in their means times the common $Q$ is bounded by the entire array error. Thus the common positive contribution survives even if the errors concentrate on some of the copies. These bounds locate the transition for **simultaneous suppression**, without claiming an optimal constant for an arbitrary compiled gap test.

One can compute the cutoff in (1) to within a constant using integer operations. Bisect for $z$ to width $`(q+1)^{-2}`$, use the upper endpoint $`z_+`$, and for $`q\ge1`$ take the largest integer $j$ with $`2^j z_+^q\le1`$. Then $`j/q=\mu+O(1/q)`$. Use the ceiling of $`q/(3-j/q)`$, or additionally subtract a small rational multiple of $`\lfloor\sqrt q\rfloor`$ before rounding. All floors in $q$ use integer comparisons. Ignore finitely many small bands or impose a minimum cutoff of two.

For **every** horizon $`2^h`$ run the modification (5) on all bands reached. Only $`\ell\le h/p`$ are possible since $`S(i)\ge i^p`$. A partial band contributes at most its full surcharge. With $`M=\lfloor h/p\rfloor`$,

```math
 \sum_{\ell=1}^M 2^{p\ell}\varepsilon_\ell
   = O(2^{pM}\varepsilon_M)
   = O(2^h 2^{\rho h}2^{-bL(h)}/\sqrt h).
 \qquad (7)
```

On the upper half $`q_\ell=bL(h)+O(1)`$ uniformly and the exponential factors sum geometrically. The lower half is exponentially smaller, even after dropping all savings. This covers errors on one table across **all** lengths and common shifts without assigning a separate error budget to any read. The same operation can be used for other $X$ without any accuracy obligation. The listing, short part, position arithmetic and changes of binary integers take polynomial time in $X$ together with reading and writing the entire batch. A negative array entry is unnecessary if the initial estimates are clipped to nonnegative values.

## Checks and interpretation

[windows.py](windows.py) verifies the finite charges on 6,561 full arrays, and the geometry on 432 waiting spellings at three widths, 3,888 window pairs, 720 exact last-tick terms and 168 cuts including adjacent dyadic horizons. It sums runs of actual positions for $`c=d=1`$. The cutoff $`d'+s'\lt\sqrt t`$ would not give the displayed rational tilt with that choice of $v$. The tighter half factor used here passes both exact arithmetic checks. [Windows.lean](Windows.lean) reports only `propext`, `Classical.choice` and `Quot.sound` in union. Counting, limiting estimates, disjointness in this syntax, time bounds and interpretation are hand deductions for review.

The readout (4) can be biased cheaply even when a different endpoint just outside a changed interval reveals its previous value. Consequently (6) alone is not a bound for an extractor examining the entire batch. A bound on **all** observations has to account for what remains elsewhere in the prefix sequence.
