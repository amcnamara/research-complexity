# Transferring the crossing by a weighted count

SYNTH · [Common clock and notation](event.md) · [Recurrence proof](Cost.lean) · [Exact arithmetic](cost.py)

## A second sufficient condition

Under the same sparse scalar premise, bounded exceptions and ordinary fractions at most half, assume the [expected log trace condition](event.md#question-and-result) on the ordinary family itself. Write $`J=\log_2 N`$.

**If there are at most $`C J^2`$ distinct ordinary sets for fixed $C$, the uniform conclusion follows without any joint pattern bound or shared error assumption.** This covers arbitrary groups up to this count subject to the trace hypothesis. Across one word there may be up to $`2^{C J^2}`$ patterns. The earlier walk estimate applied to that whole partition would lose control.

Here is a more general sufficient assumption. For each rational threshold $`\theta\in(1/2,1)`$ take some fixed $`\tau\in(1/2,\theta]`$. For arbitrarily large fixed sample counts $k$, eventually on the qualifying blocks let there be nonnegative weights summing to one on ordinary lengths and $`1\le L\le C_k J^2`$ such that on **every** ordered list of $k$ words, with $`a_i`$ the empirical hit fraction at ordinary length $i$,

```math
\max_i a_i\ge\theta\quad\Longrightarrow\quad
X=\sum_i w_i{\bf1}_{\{a_i\ge\tau\}}\ \ge 1/L.
\qquad (1)
```

The constant may also depend on the two thresholds. The weights may depend on the block and the class. They are fixed before seeing the tuple. Neither weights, $L$ nor the lower threshold need be computed by the procedure. With $M$ distinct sets choose one representative each, weights $`1/M`$ on those representatives and $`L=M`$.

## Price of a moment

Fix $k$ and power $p$. Use the [same walk](event.md#proof-of-the-crossing-estimate) with one common $4N$-bit seed. Write $`\mathbb W`$ for its law, $`\mathbb I`$ for independent sampling, $`\lambda=(B-1)/H`$ as there, and $`E=(k-1)\lambda^p/2`$. Let $`\mathcal D f=\mathbb E_{\mathbb W} f-\mathbb E_{\mathbb I} f`$. For all integers $`i\ge0`$,

```math
|\mathcal D X^i|\le E\,2^{i/2}\le E\,2^i .
\qquad (2)
```

Indeed $`X^i`$ averages intersections of $i$ specified passing events by independently drawing $i$ labels with replacement from the weights. Those labels have at most $`2^i`$ possible membership patterns on one word. By [sequence replacement on this small partition](https://github.com/amcnamara/research-complexity/blob/b1885c6b0eb4dd1769ac086ed0ee4090ce35f2ab/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-traces/entropy.md#charging-the-common-computation), even the joint test of all their thresholds has absolute probability discrepancy at most $`E\sqrt{2^i-1}`$. The bound is valid for growing $i$ and may exceed one. For $`i=0`$ the discrepancy is zero. Neither a product of independent walk tests nor the number of monomials enters (2).

## Approximation with a lower threshold

This adapts the [information transport overlap estimate](https://github.com/amcnamara/research-complexity/blob/69ae7622a47c0fd22e3cd7c13768db5643584959/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-source-union/union.md#overlap-estimate). That proof uses a common discrepancy for all intersections. Here the discrepancy increases with the order, the weights may be arbitrary and the two sides can use different thresholds.

Let $`T_j`$ be the first-kind Chebyshev polynomial, $`q=1/L`$, $`c=1+q`$, $`W_j(x)=T_j(c-2x)`$ and $`R=T_d(c)`$ for an integer $`d\gt 0`$. The [pinned recurrence](https://github.com/amcnamara/research-complexity/blob/69ae7622a47c0fd22e3cd7c13768db5643584959/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-source-union/Overlap.lean) gives $`|T_d(y)|\le1`$ for $`-1\lt y\lt 1`$ and $`R\ge1+d^2/L`$. Also $`T_d`$ increases on $`[1,\infty)`$, by induction on the polynomials and their first differences in the index. Thus

```math
0\le R-W_d(x)\le R+1\quad (0\le x\le1),\qquad
R-W_d(0)=0,\qquad
R-W_d(x)\ge R-1\quad (1/L\le x\le1).
```

In particular small positive weights below the cutoff cannot contribute a negative term.

For $`m_{j,i}=\mathcal D(X^i W_j(X))`$, the recurrence gives

```math
\begin{aligned}
m_{1,i}&=c m_{0,i}-2m_{0,i+1},\\[0pt]
m_{j+2,i}&=2c m_{j+1,i}-4m_{j+1,i+1}-m_{j,i}.
\end{aligned}
```

By (2) and $`c\le2`$, induction yields $`|m_{j,i}|\le E\,2^i13^j`$. In the second line the costs after removing $`E2^i`$ sum to at most $`12\cdot13^{j+1}+13^j\le13^{j+2}`$. In particular $`|\mathcal D W_d(X)|\le E13^d`$. [Cost.lean](Cost.lean) uses the exact old recurrence and checks the new price, monotonicity, pointwise bounds and final division.

Let $`P_\theta`$ be the walk probability of any ordinary crossing at threshold $`\theta`$ and $`Q_\tau`$ its independent counterpart at threshold $`\tau`$. Taking the two expectations of $`R-W_d(X)`$ and using (1) gives

```math
P_\theta\le \frac{(R+1)Q_\tau+13^d E}{R-1}.
\qquad (3)
```

The independent upper bound uses just $`X=0`$ when there is no crossing at $`\tau`$.

## Limits and the common exponent

Fix $`\theta,\tau`$. Choose $k$ from the allowed subsequence large enough that the independent probability has block limsup below $`1/32`$ by [the finite entropy bound](https://github.com/amcnamara/research-complexity/blob/b1885c6b0eb4dd1769ac086ed0ee4090ce35f2ab/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-traces/entropy.md#independent-samples) and Markov's inequality. Now choose a fixed integer $`t\ge1`$ with $`t^2\ge C_k`$, use $`d=tJ`$ in the proof, and take any fixed power $`p\ge4t+1`$. Then

```math
R-1\ge t^2/C_k\ge1,\qquad
13^d E=O_{k,p}\big(N^{t\log_2 13-p}\big)=o(1).
```

Equation (3) gives limsup below $`3/32`$. A fixed cap at least the number of exceptions therefore gives overflow below $`1/4`$ eventually. There is no assertion of zero limiting discrepancy for each fixed power at the quadratic boundary. With equal thresholds and a positive weight floor on every crossing, both directions of (3) hold. For $`L=o(J^2)`$ one gets vanishing discrepancy at fixed $k$ even at $`p=1`$ by taking $`d=\lfloor J/5\rfloor`$. For $`L=O(J^2)`$ any fixed accuracy is possible by increasing $t$ and then the fixed power.

The degree, weights, and all intersections are analytical. **No branch checks $d$ labels.** Only the original fixed threshold test and the bounded list measurements are compiled. They obey the [universal calibration, caps and charges](event.md#uniform-implementation), including the same scalar lengths below $27N$. Every fixed test used in this proof eventually appears. The uniform procedure recovers positive excess and hence all promised bits.

If all that is known is $`L=N`$, this argument would use degree on the scale $`\sqrt N`$ for a constant margin. No fixed walk power absorbs the resulting recurrence cost. This is a gap in the estimate alone.
