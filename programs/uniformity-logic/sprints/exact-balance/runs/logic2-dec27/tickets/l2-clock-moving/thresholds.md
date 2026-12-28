# A family of monotone threshold tests with separate error budgets

CLOCK · [Decision](../../../../../../OBLIGATIONS.md) · [Finite inequalities](Amplify.lean) · [Exact small examples](amplify.py)

**Claim.** Fix $`N=2^n`$ and $`q=2^b`$ with $`1\le b\le n`$. There is an explicit finite family of maps from Boolean strings of length $N$ to Boolean strings of length $N$. Each coordinate is a monotone threshold tree with at most $`q^4`$ leaf occurrences. Write $`\Delta`$ for relative Hamming distance. Then for **arbitrary** strings,

```math
 \Delta(x,y)\ge 1/q \quad\Longrightarrow\quad
 \max_F\Delta(F(x),F(y))\ge 2^{-32}.
 \qquad (1)
```

An index of $F$ costs at most $`20b+O(\log^2(n+2))`$ bits, with effective parsing and enumeration. For every $F$, each leaf at a specified place in its tree visits every input coordinate exactly once as the output coordinate ranges over the $N$ positions. This regularity will control labels near a free threshold. The identity is included. All logs are binary.

The maximum in (1) is essential. If every map is reported with error at most $`\epsilon\lt2^{-33}`$ on its own $N$ positions, then minimizing the **maximum** disagreement with the reports recovers the original string with error strictly below $`1/q`$. Compare any minimizer to the true string through the reports by the triangle inequality. One may enumerate all $`2^N`$ candidates. This bound fits the exponential time in the unary length here. No efficient local decoding is asserted.

## One step

Temporarily let a string have coordinates in $`\{0,1\}^m`$. Suppose two strings disagree on fraction $`0\lt p\lt 2^{-32}`$. Let $`D=2^j`$ be the largest power of two at most $`1/(4p)`$. Thus $`1/8\lt Dp\le1/4`$ and $`D\ge4`$. We give a test with $`m+4s`$ coordinate bits, where

```math
 s=j+\lceil\log_2 m\rceil .
```

On a coordinate $`(z,A,B,C,E)`$, the first field is an $m$-bit string and the other four are elements of $`\mathbb F_{2^s}`$. The following probability calculation takes a uniform coordinate. It ends in a bound on a deterministic list of outputs.

Use the [powering construction of Alon, Goldreich, Håstad and Peralta, section 5, Construction 3 and Proposition 3](https://johanhastad.se/almostindep.pdf#page=10) ([1992 article](https://doi.org/10.1002/rsa.3240030308)). For field elements $a,c$ let

```math
 \psi(a,c)_i=\langle \mathrm{bin}(a^i),\mathrm{bin}(c)\rangle\bmod 2,\quad
 0\le i\lt m .
```

Use one binary basis throughout, and $`a^0=1`$. For uniform independent $a,c$, a nonzero mask on the output has parity bias in absolute sign expectation at most $`(m-1)/2^s\le1/D`$. Indeed the mask gives a nonzero polynomial of degree below $m$. Except at a root, the dot product with uniform $c$ is fair.

For the first $D$ distinct field elements $u$ in binary order take the $D$ sample positions

```math
 Z_u=z\oplus\psi(A+uB,C+uE).
 \qquad (2)
```

Each is uniform. For distinct $u,v$ the two shift inputs are independent uniform pairs by invertibility of the two linear interpolations. The shared $z$ matters. The sample positions themselves need not be independent. For the indicator $g$ of any set of density $w$,

```math
 \mathbb E[g(Z_u)g(Z_v)]\le w^2+D^{-2}w(1-w).
 \qquad (3)
```

Indeed conditional on $z$ the expectation is the square of the mean after one shift. In the orthonormal basis of parity signs that averaging multiplies each nonconstant coefficient by a sign expectation of magnitude at most $`1/D`$. The sum of squares of the nonconstant coefficients of $g$ is $`w-w^2`$, proving (3).

Let $J$ count the disagreements in the sample **with multiplicity**. For $`t=Dp`$ we have

```math
 \mathbb E J=t,\qquad
 \mathbb E[J(J-1)]\le t^2+t/D\le t/2,\qquad
 \Pr[J=1]\ge t/2\ge 1/16 .
```

The last step uses $`J-J(J-1)\le\mathbf 1_{\{J=1\}}`$. If $X,Y$ are the counts of ones from the two strings and the first has density $w$, (3) gives

```math
 \mathrm{Var}X\le (D+1)w(1-w)\le D/2,\qquad
 \Pr[|X-Dw|\gt4\sqrt D]\le1/32.
```

Hence on at least $`1/32`$ of the coordinates the counts differ by one and $X$ lies in this central interval. There is then a separating integer threshold $`a'=\max(X,Y)`$, with $`1\le a'\le D`$ and $`X\le a'\le X+1`$. At most $`8\sqrt D+2\le 10\sqrt D`$ integer thresholds can occur there. For some **one** threshold the two output strings of the test “at least $`a'`$ ones” therefore have distance

```math
 p'\ge 1/(320\sqrt D)\ge 2^{-8}\sqrt p .
 \qquad (4)
```

No balance hypothesis, sign assumption on changes or independence of all the samples was used. In particular the count test costs only positive witnesses. Neither $p$ nor $w$ is given to the encoder or decoder. All allowed choices of $j$ and $`a'`$ are listed.

## Fitting the entire family

Iterate the step as long as the distance is below $`2^{-32}`$. With $`u=\log_2(1/p)`$ and $`v=\log_2(1/p')`$, (4) gives

```math
 u\gt32\quad\Longrightarrow\quad
 v\le u/2+8\le 3u/4,\qquad j+4v\le 4u .
 \qquad (5)
```

Starting at $`u\le b`$, at most $`4\lceil\log_2(b+2)\rceil`$ steps suffice, since $`(3/4)^4\lt1/2`$. The sum of the $j$ values is at most $4b$ by telescoping (5). Include every schedule with these length and sum limits, $`j\ge2`$ and any threshold between one and $`2^j`$ inclusive, also allowing the empty schedule. Each step acts on the full output string of the preceding step.

The coordinate width starts at $n$ and increases by $`4j+4\lceil\log_2 m\rceil`$ at each step. Thus the final width $m'$ satisfies

```math
 m'-n\le16b+O(\log^2(n+2)).
 \qquad (6)
```

For example, before a first crossing of $`32n`$ the ceiling terms cost $`O(\log^2(n+2))`$ together, which prevents that crossing for large $n$. There are at most $`\prod 2^j\le q^4`$ leaves. Listing all arities by their exponents and framing the schedule costs $`O(\log^2(n+2))`$ bits, and the thresholds minus one take at most $4b$ bits together.

For each schedule **fix the final coordinate suffix** of $`m'-n`$ bits in all possible ways. This leaves one $N$-position map per suffix. The mean of its distances over suffixes is the full distance just proved, hence at least one suffix attains the bound. The suffix and schedule take the stated number of bits. Fixing a suffix does not invalidate the leaf incidence assertion. From the outer step inward, for any fixed path, every operation takes the existing base string and adds a fixed binary shift by XOR, then the next operation reads its last four fields. Those fields are entirely outside the first $n$ bits, so they too are fixed for the given path and suffix. Each leaf address is therefore the original $n$ bits plus a constant by XOR, a permutation. This proves (1).

**Construction time.** Choose the first monic irreducible of degree $s$ over the binary field and the polynomial basis at each step. Existence follows, for example, by factoring $`X^{2^s}-X`$, whose distinct roots of degree properly dividing $s$ number at most $`\sum_{i=1}^{\lfloor s/2\rfloor}2^i\lt2^s`$ for $`s\ge2`$. Degree one is immediate. Enumerate monic candidates and try every monic divisor of positive degree at most half, costing $`O(2^{2s}\mathrm{poly}(s))`$ per step. This pays for finding the field before using it, independently of random choices. See also the [authors' addendum](https://www.csc.kth.se/~johanh/almostindepadd.pdf). Since $`2^s\le 2mD`$, even recomputing at nodes costs at most $`q^{12}\mathrm{poly}(n+1)`$ per output tree, using depth-first traversals with stacks of polynomial length in $`n+1`$. Indeed the number of nodes is at most twice the number of leaves and $`D\le q^4`$. The remaining field arithmetic has polynomial cost in the bit lengths per edge. Enumerating all schedules and suffixes needs $`2^{20b+O(\log^2(n+2))}`$ time apart from evaluating their outputs.

## Scope and checks

[Buresh-Oppenheim, Kabanets and Santhanam, ECCC TR06-154, Theorem 1 and section 3](https://www2.cs.sfu.ca/~kabanets/papers/NPAmp.pdf#page=6) bound minimum distance under **one** Hamming metric by a chain argument and study monotone codes on nearly balanced messages. [Gopalan and Guruswami, Theorem 4 and Definition 4](https://www.cs.cmu.edu/~venkatg/pubs/papers/det-NP-journal.pdf#page=3) ([journal version](https://doi.org/10.1016/j.jcss.2010.06.008)) give a deterministic local decoding comparison on balanced messages. Here a decoder may search all messages, measures the largest of several distances and only needs approximate recovery. Even the two neighboring messages attaining tiny distance in the chain bound need not be distinguished in (1). A change confined to one map could be invisible in a single mean over maps. The argument needs a uniform guarantee per map.

[Amplify.lean](Amplify.lean) checks the singleton inequality, the surviving mass given the moment and tail bounds, the threshold crossing, finite averaging and the logarithmic budget. [amplify.py](amplify.py) checked 3,036 parity bounds, all 1,048,576 coordinates at $`m=4,D=4`$ on 270 backgrounds with one bit changed, and 8,192 potential budgets. The smallest best-threshold distance was $`12989/131072`$. The example has $`Dp=1/4`$ and tests the one-step calculation, well above the iteration stopping distance. There were 342,016 rows with repeated samples and 38,568 rows where two opposing changes both occurred and cancelled. These tests do not establish the asymptotics. The construction, sampling law, iteration and resource interpretation are hand proofs.
