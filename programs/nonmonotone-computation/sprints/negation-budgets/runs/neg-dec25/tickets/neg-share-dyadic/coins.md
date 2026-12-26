# When the sampler may stop early

The [gate bound](price.md) holds at a worst-case cap on fair bits, even for the mean number of gates. Here we keep the source exact with two NOTs, one NOT on each target draw, and success at least $`2/3`$ at each input. The bit count $T$ is the stopping depth of an **external**, input-independent sampler of circuits, driven only by independent fair bits. Allow an unbounded tape and assume termination almost surely. Every realized circuit has the specified cap unless we explicitly consider mean gates.

## The tail of the bit count

On the three-block examples of (4), suppose the gate cap is at most $`s^{1+o(1)}`$. For every fixed $`0\lt\delta\lt1`$, eventually at all integers $`0\le j\le (1-\delta)\log_2 s`$,

```math
\Pr(T\gt j)\ \ge\ \frac{2^j\bmod 3}{2^j}. \qquad (8)
```

Thus the sampler must have mean bit cost at least $`8/3-o(1)`$. Both bounds are attained asymptotically. Rejection sampling for a uniform choice of three circuits attains equality in (8) at **every** depth and uses $`8/3`$ bits on average, with no worst-case bound. Even with a finite cap one can approach this mean while keeping the largest draw small.

Indeed, at depth $j$ write $`H=2^j`$, and pad all leaves already stopped to that depth. Let $S$ count those completed prefixes, including repeats. There are at most $`e=\lfloor H/3\rfloor`$ wrong answers among the completed prefixes at each input, even if the remaining subtrees never err. If $`S\gt3e`$, the $S$ rows by themselves have $`3(S-2e)\gt S`$. The integer block argument of (6) therefore gives

```math
M(g)\le O\left(\sum_{\text{completed rows }i}(u_i+1)+S\log^2(2S)\right).
```

For the stated depths this is at most $`s^{2-\delta+o(1)}`$, a contradiction. The same reasoning works if just the **mean** number of gates is bounded by $`s^{1+o(1)}`$, since the displayed sum is then at most $`H(s^{1+o(1)}+1)`$. So $`S\le3e`$ and (8) follows. Sum the tail probabilities from zero. The right sides for $`j=2i,2i+1`$ both equal $`4^{-i}`$, giving the asserted limit.

## A finite construction for increasing targets

A loss of one vote at the last leaf can be repaired. Suppose $F$ is increasing and has a cover $`F=\bigvee_{i=1}^t P_i`$ by positive circuits of size at most $P$. Take the [three-row simulation](capacity.md) from a source of size $s$. Choose even $h$ such that

```math
2^h=3L+1,\qquad L\ge t.
```

Use $L$ triples of those three circuits and one extra constant-zero row. In triple $i$ for $`1\le i\le t`$, OR **each** row with $`P_i`$. The gate cap is $`O(s+P+1)`$ and no new NOT is used. On a no input each triple has at least two correct rows and the last row is correct. On a yes input all triples still have at least two correct rows, and one triple has all three correct. Thus there are at least $`2L+1`$ successes on every input, exactly the minimum required. A cover by upper approximations with AND in place of OR works dually.

For a bound independent of the structure of $F$, fix $`0\le d\le n`$ and split the input into $`x,y`$ of lengths $`n-d,d`$. Use one term per fixed prefix $z$,

```math
P_z(x,y)=[x\ge z]\land F(z,y).
```

The order here is coordinatewise. Monotonicity gives soundness, and $`z=x`$ gives completeness. A positive circuit on $d$ bits with arbitrary increasing truth table costs $`O(2^d)`$ by recursively ORing the zero cofactor with the bit AND the one cofactor. Hence $`t=2^{n-d}`$, $`P=O(n+2^d)`$ and one can take $`h\le n-d+3`$. With $`d=\min(n,\lfloor\log_2(s+1)\rfloor)`$ this gives cap $`O(n+s+1)`$. One may first delete irrelevant inputs, leaving at most $`s+1`$ inputs reachable in the fan-in two DAG, for a bound linear in the supplied size alone. The construction uses nonuniform advice for the small truth tables. It need not find a circuit description in polynomial time.

For the bit mean, first try up to $J$ independent two-bit rejection rounds. On their common failure run the whole finite construction with $h$ new bits. Both branches have the success guarantee. The bit cap is $`2J+h`$ and the mean is

```math
\frac83(1-4^{-J})+4^{-J}h. \qquad (9)
```

For instance $`J=\lceil\log_2(h+2)\rceil`$ gives $`8/3+o(1)`$ as $h$ grows. On the hard family the gate cap is linear and (8) is exact up to depth $`2J`$ less one. Taking larger $J$ preserves equality to any desired finite depth. Bounded expected time for sampling thirds and an actual cap on the number of fair bits are different resources.

## How many bits as a function of the input length?

The following strengthens the bit lower bound on **unpadded size scales**. For every fixed $`1\le\alpha\lt2`$ and every sufficiently large $n$, there is an increasing function on $n$ essential bits with a two-NOT source of size at most $s$ such that

```math
2^h(\bar u+1)\ \ge\ s^\alpha\,2^{\Omega_\alpha(\Phi_\alpha(n))},
\qquad
\Phi_\alpha(n)=
\begin{cases}
n/\log_2 n & \alpha=1,\\[0pt]
n^{1-\log_2\alpha} & 1\lt\alpha\lt2.
\end{cases} \qquad (10)
```

Here $s$ may be exponential in $n$, the target is a list driven by at most $h$ fair bits and the functions may depend on $`\alpha`$. For gates bounded by $`s^\alpha`$ times any fixed polynomial in $n$, the bit cap must be $`\Omega_\alpha(\Phi_\alpha(n))`$. In particular the universal cost for linear gate overhead lies between order $`n/\log n`$ and order $n$ in the worst case over supplied circuits. These are bounds on **the cap**. The mean can be bounded by (9).

Use the [sparse premise and interval tree](price.md#a-family-of-increasing-outputs) with $`m=2^\ell-1`$ maximal subject to $`3m\le n`$. Thus $`m=\Theta(n)`$. On the path obtained by taking a costliest child, write $`M_i`$ for positive size from leaf at zero to root at $`\ell`$, and $`L_i=\log_2(n^2+M_i)`$. Then $`L_0=O(\log n)`$ and $`L_\ell\ge cm`$. If $`D=\max_{i\lt\ell}(L_{i+1}-\alpha L_i)`$, substitution gives

```math
cm\le \alpha^\ell L_0 + D\sum_{i=0}^{\ell-1}\alpha^i .
```

The first term is $`o(m)`$. The sum is $`\ell`$ at one and $`O_\alpha(n^{\log_2\alpha})`$ above one. Thus $`D=\Omega_\alpha(\Phi_\alpha(n))`$. At a maximizing step take the parent as $g$. Its two children and its split threshold cost $`O(n^2+M_i)`$ each, so the three-block construction has source cap $`s=\Theta(n^2+M_i)`$. Remove irrelevant inputs and require fresh bits by conjunction to reach $n$ as in the proof of (4). The extra $`O(n)`$ gates fit. Since $D$ dominates $`\log n`$, subtracting $`n^2`$ from $`2^{L_{i+1}}`$ still gives $`M(g)\ge s^\alpha 2^{\Omega_\alpha(\Phi_\alpha(n))}`$. Use (6) and absorb the sorting factor for $`h\le n`$. For $`h\gt n`$, the positive truth-table bound $`M(g)=O(2^m)`$ suffices. This proves (10) under exactly the same external premise.

## A comparison only for mean gate cost

On these three-block examples the mean gate tradeoff can be measured directly against $`M(g)`$. Run at most $`\lfloor h/2\rfloor`$ rejection rounds, then on total failure use the exact positive circuit for the three copies. The mean is $`O(s+2^{-h}M(g))`$ since the fallback probability is at most $`2^{1-h}`$. The fallback costs $`O(M(g)+n)`$ in the worst case. Conversely (6) yields $`\bar u+O((h+1)^2)\ge\Omega(2^{-h}M(g))`$. This accounts for the expensive rare draw explicitly. It gives no such gate **cap** in the rare branch.

## The remaining polynomial question

For any total bit, polynomial-size one-NOT trials with $`h=O(\log(n+s+2))`$ fair bits can be replaced by trials with **two fair bits** and success $`3/4`$ with polynomial overhead in $`n+s+2`$. Indeed (1)–(3) give width at most two with polynomial-size cuts. The converse table with four rows and at most one error per column realizes this width. The denominator cannot be discarded in this reasoning when $h$ is larger.

In particular the following universal simulations on increasing outputs are equivalent, always measuring a fixed polynomial in input length and supplied size.

1. Eliminate the last NOT exactly.
2. From an exact two-NOT source obtain one-NOT trials with the logarithmic bit cap above and success at least $`2/3`$.
3. From such a source obtain one-NOT trials with two fair bits and success at least $`3/4`$.

For the first implication, the four ranks of an exact source give four positive odd cuts. Clip the function to a consecutive interval of ranks, making it zero below and one above. These functions stay increasing. Merge adjacent intervals by selecting the upper child's value above their boundary and the lower child's value below it, using one NOT on the rank threshold. Apply the hypothetical elimination at each of two levels. For the converse, start with an arbitrary increasing nonconstant one-NOT function $g$. Form the exact two-NOT OR on three private copies using its width-one cuts. A logarithmic fair-bit simulation would give a polynomial-size positive circuit for $g$ by (6). Constants are immediate. Thus (4) constrains the degree of a possible polynomial. Existence of such a polynomial remains open.
