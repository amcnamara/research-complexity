# An exact advantage for a specified NOT budget

**SYNTH · saving.** Set $`p\ge2`$ and $`K=2^p`$ polynomially bounded in the data length $N$. For one total bit $f$ on the original inputs the following resources interconvert with polynomial overhead, including on a selected set of lengths.

**1.** An exact circuit using at most $p$ NOTs.

**2.** A finite input-independent external distribution over circuits, at most one NOT on **each** draw, with polynomial **mean** size and pointwise signed advantage at least

```math
\gamma_*=\frac{K+1}{K^2}. \qquad (1)
```

**3.** One polynomial-size DAG with at most one NOT **in total**, including on the coins, using at most $2p+1$ independent fair input bits and attaining (1).

The same comparison holds for polynomial maximum size in item 2. Signed advantage is twice the probability of a correct answer minus one, minimized over all data words. The excess over half is $`\gamma/2`$. Count binary AND and OR and unary NOT including input negations, at arbitrary depth and fan-out. Wires, inputs and constants are free. This is nonuniform gate cost, with no claim about finding the new circuit. No monotonicity or hardness assumption is needed.

The [strict-tape comparison](https://github.com/amcnamara/research-complexity/blob/dab3055f048090b2f44b79aaf80ba29b4f49f4b7/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-085058-strict.md#one-not-and-strict-majority) treats a one-vote excess on a dyadic grid. The point of (1) is to recover a **specified** exact budget on arbitrary sources. I use [SHARE's score and list calculation](https://github.com/amcnamara/research-complexity/blob/beb89e357aac099794c7f572a173fb3024c848a6/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-dyadic/capacity.md) and the [internal implementation](https://github.com/amcnamara/research-complexity/blob/dab3055f048090b2f44b79aaf80ba29b4f49f4b7/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-083558-fair.md#criterion). The [assigned dyadic review](https://github.com/amcnamara/research-complexity/blob/2f90744cff7ffeb096ca9557e533aaa64c9429f3/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-dyadic/review.md) concerns its stated assertions at success two thirds. It does not review this deduction.

## Exact to internal

A rank $v$ with values in $[0,A]$ is used through positive cuts of the integer $2v+f$. An exact circuit of size $s$ with at most $p$ NOTs gives $A=K-1$, with each cut costing at most $s$ gates. Read the **inputs** to the NOTs as a binary integer in topological order with leading zeros. [Fathi, Lemma 7](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8) uses the attained order. Keeping gaps also works. Freeze the NOT outputs to the complements of a comparison word. Sweep the frozen guard inputs backwards from the frozen answer for an odd cut, or one for an even cut. OR at a comparison zero and AND at a comparison one. The earliest disagreement decides correctly. This uses only the freed gates. Conversely bisection on $A+1$ ranks costs at most $`\lceil\log_2(A+1)\rceil`$ NOTs and $O((A+1)(s+1))$ gates at cut cap $s$. At each depth combine the active node flags masked by midpoint cuts, complement this single result, and route every node by the same two directions. Read the odd cut of the selected rank.

Take $`H=2^h`$ equiprobable words, $e$ permissible errors per data word, $`w=H-2e\gt0`$. Whenever $`wA\le H`$, read the uncomplemented coin bits as $Z$ uniform on $[0,H-1]$. Use

```math
U=wv+Z,\qquad g=[U\ge H],\qquad
Y=[w(v+f)+Z\ge 2H-e]\lor\bigl([w(v+f)+Z\ge H-e]\land\neg g\bigr). \qquad (2)
```

Since $`U\lt 2H`$, this tests $`(U\bmod H)+wf\ge H-e`$. In the low half an upper comparison cannot spuriously accept since $`w\le H-e`$. Each residue occurs once, so both answers have exactly $e$ errors. A comparison on $S=v$ or $v+f$ uses only the positive cuts for $`S\ge i`$ ANDed with the coin comparison at the corresponding offset, then ORed over $`0\le i\le A+1`$. Binary comparison to a constant uses at most $h$ positive gates by scanning from low to high. Hence total cost is $O((A+2)(s+h+1))$ including the one NOT. In particular the **mean guard** at a fixed input is $wv/H$.

For (1) take $`H=2K^2`$, $w=2(K+1)$ and $`e=K^2-K-1`$. Then $w(K-1)=H-2$. This proves item 3 and freezing the fair inputs gives item 2.

## External mean to exact

Here is the precise sampling boundary. Suppose an external law of mean size $s$ has signed advantage $`\gamma`$ satisfying

```math
\gamma\ge 1/K+\delta,\qquad \delta\gt0. \qquad (3)
```

Take $`J=\lceil 16(N+1)/\delta^2\rceil`$ samples. By the bounded independent sum inequality, the chance that any word's empirical signed advantage is below $`1/K+\delta/2`$ is at most $`2^N\exp(-J\delta^2/8)\lt1/4`$. The chance of total size above $4J(s+1)$ is at most $1/4$ by Markov. Fix a list meeting both requirements. Let $E$ be its maximum error count on any word and $W=J-2E$. Thus $`W/J\gt1/K`$. Applied to (1), the gap $`\delta=1/K^2`$ is inverse polynomial.

For each entry let $`g_i`$ be the guard or zero if no NOT, and $`y_i`$ its output. Set $`V=\sum g_i`$, $`Y=\sum y_i`$. The thresholds of $V$ and of $V+Y$ are positive at polynomial total cost. For the latter count the two odd cuts of $`2g_i+y_i`$, each obtainable by freezing the one NOT. A prefix counting table uses $`O(J^2)`$ binary gates besides the $O(J(s+1))$ gates for the list of local cuts. The rank $`\lfloor V/W\rfloor`$ has maximum at most $`\lfloor J/W\rfloor\le K-1`$. The even cuts compare $V$ to $jW$. The odd cut at $2j+1$ is

```math
[V\ge(j+1)W]\lor\bigl([V\ge jW]\land[V+Y\ge(j+1)W+E]\bigr). \qquad (4)
```

Inside the cell, $`Y\le E`$ on zeros and $`Y\ge E+W`$ on ones. This is [the finite-list identity](https://github.com/amcnamara/research-complexity/blob/beb89e357aac099794c7f572a173fb3024c848a6/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-dyadic/capacity.md#from-the-list-to-a-score). Share both tables across all ranks. Bisection gives size $`O(J(s+1)+J^2+K)`$ and at most $p$ NOTs. The degree is polynomial when $`\delta`$ is inverse polynomial, with no precision requirement on the original probabilities. The mean is over total gate count. Bounding only the **mean NOT count** would allow mixing an ordinary circuit with fair constants, a different resource.

## Why this grid

For a dyadic tape of $H$ words, a required advantage $`\gamma\gt0`$ becomes $w/H$ with $`e=\lfloor(1-\gamma)H/2\rfloor`$. With one NOT the score bound is $`D=\lfloor H/w\rfloor`$. Equality $D=K-1$ requires

```math
\frac1K\lt\frac wH\le\frac1{K-1}. \qquad (5)
```

For $`H\le K`$, strict success gives $`w\ge2`$ when $`H\ge2`$ and $D=1$ at $H=1$. For $`H\gt K`$, $H/K$ is even. Thus (5) forces $`w\ge H/K+2`$ and $`H\ge 2K(K-1)`$. The first power of two reaching this is $`2K^2`$, which works by (1). This is a minimum **for equality of these score bounds**. It is no tape lower bound on a particular increasing function.

At $`\gamma=1/K`$, $H=2K$, strict success gives only $D=K$. The list bound then permits $K+1$ records. The same width follows for an arbitrary external law at that advantage by using (3) with $K+1$ in place of $K$. At $K=4$ the first grid in (5) has $H=32$, $w=10$. The shorter grid $H=8$, $w=2$ admits odd weight on nine bits by (2) with $`v=\lfloor |x|/2\rfloor`$. Its four falls on a maximal chain defeat every exact two-NOT design by the rank bound. This last control is **outside** the increasing promise. It tests the rounding inference only.

For arbitrary real thresholds approaching $1/K$ from above, an exponentially small gap in (3) can make this sampling estimate exponential. The width calculation from an explicit polynomial-length list needs only strict inequality. For fixed-margin decisions one can leave a whole factor of two between the specified advantage and the crossing, avoiding this issue.
