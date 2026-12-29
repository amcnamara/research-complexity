# A single distribution against different circuit designs

Use [the same family](prints.md) with $r=2^{2t}$. Independently in every slot choose a star with probability $1/2$ and each of the three nonstars with probability $1/6$. Sample a uniform address with those parities. Independently choose each $x_i$ by a fair coin. This law on **actual prints** is fixed before choosing any circuit.

**Claim.** Take the [bank task](gates.md#the-fixed-task) and $A=2^b$ shared summary values. Suppose $A\log(R+1)=o(\sqrt r)$ and $R\lt 2^{m-1}$. For any fixed $\eta\in(0,1)$, every joint Boolean proposal DAG of size

```math
g\le (1-\eta)rt/2
```

has success probability $o(1)$ under this law, uniformly over the designs. This includes unrestricted gate sharing, all mixed completions within the physical circuits and arbitrary summary functions. Success means all surviving projections are valid and their number of unmatched names is at most $R$. On failure there is no cap or validity condition. This strengthens the exact physical bound for small summaries to a distributional bound.

One may mix the circuits with any input-independent random seed. Each seed may choose a different layout, set of bits to read, summary function and strategy, subject to the same size bound. The average success is still $o(1)$. Even a fixed positive average success probability on the displayed law therefore requires $\Omega(N)$ gates in this model. The same holds for fixed positive worst-case success. The [deterministic upper bound](gates.md#attaining-the-order-by-changing-pairs) works on every row.

## A chain whose marginals stay close

Fix a deterministic design. If it succeeds nowhere there is nothing to prove. On **one** successful input use the [bank injectivity argument](gates.md#counting-physical-gates-including-the-direct-output-wires). The resulting limit on direct print wires holds for this entire wiring. At most $2g+2c$ underlying address bits are in its fixed support. Hence at least

```math
u\ge r-(2g+2c)/t\ge\eta r-2c/t
```

slots have an unused bit in each group. Fix such a set of $u$ slots and one such bit per group. All other positions, including the other addresses, will be frozen along a chain. The proof can choose this set separately for each deterministic design. Its **reference distribution** is the same for all of them.

Let $L,k$ be positive integers with $Lk\le u/8$. Start from the reference law conditioned on at most $3u/4$ stars in these $u$ slots. At each of $L-1$ steps choose $k$ uniform remaining nonstars among them and turn them into stars by changing the designated bits as necessary. On every chain the entire fixed support is constant. Summaries may vary.

Let $B$ be the initial unconditioned star count in these slots. Its distribution is binomial with parameters $u,1/2$. Conditional on a count, the positions of the stars are a uniform subset, the rest are independent uniform nonstars and each slot's address is uniform within its parity class. This last property persists when the two designated bits do the switching. For any fixed old state the switch is a bijection from its class to the star class, and the uniform distribution on the new class is independent of that old state. Thus at level $j$ the only change to the reference law is the count distribution

```math
(B\mid B\le3u/4)+jk,\qquad 0\le j\lt L .
```

In particular the prior nonstar states on the newly erased slots are still independent uniforms given a later print and the erased index sets. The conditioning on the initial count does not concern which nonstar state was present.

Every level is within total variation

```math
\Delta=4/u+ Lk\sqrt{2/u}
```

of the reference law. Indeed conditioning costs at most $4/u$ by the variance $u/4$ and Chebyshev's inequality. Translating the unconditioned count by one costs its maximum mass by unimodality, summing successive differences. At $u=2n$ this mass is $\binom{2n}{n}4^{-n}\le 1/\sqrt{n+1}$. To see the inequality, square the successive ratios $(2j-1)/(2j)$ and use $(2j-1)^2/(4j^2)\le j/(j+1)$ for each $j\ge1$. An additional fair bit for odd $u$ cannot increase maximum mass. Translating by $jk$ then costs at most $jk\sqrt{2/u}$. Passing through the same conditional sampling rule given the count preserves the upper bound.

## Repeats only at good levels

Call a level good if the circuit succeeds on its print. At each good level choose one unmatched name. On the actual chain all raw inputs to both proposals at any fixed name stay fixed except for the summary. Only two old-role tests are needed to certify the unmatched name. A positive product test persists. For each negative test choose a violating position. The probability that this position is erased later, conditional on the current print, is at most $8Lk/u$, since at least $u/8$ nonstars remain. Outside a bad event of probability at most $16Lk/u$, the name therefore stays unmatched at any later good level with the same summary.

On every chain at most $A$ good levels are **last good occurrences** of a summary. At every other good level there is either the bad event just counted or a later good level with an accepting name projecting to an earlier answer. By the reverse estimate (3) in [the transport proof](transport.md#a-random-increasing-chain), the sum of the latter probabilities over all later levels for each fixed earlier level is at most $R\theta/(1-\theta)$ for $\theta=(2/3)^k$. To apply that estimate, select the at most $R$ reported words on a later **good** print and the empty list on a later bad one. There is no conditioning on joint success and no count of names on a bad print.

If $p$ is success on the reference distribution, linearity of expectation now gives

```math
p\le \Delta+\frac{A}{L}+\frac{16Lk}{u}
+\frac{R\theta}{1-\theta}.
\qquad (8)
```

Choose $w$ tending to infinity slowly enough that $w^2 A\log(R+1)=o(\sqrt r)$, and take $L=\lceil wA\rceil$, $k=\lceil w\log_{3/2}(8R)\rceil$. Then $Lk=o(\sqrt r)$, $u=\Omega(r)$, and all four terms tend to zero with bounds independent of the particular design. This proves the claim. For fixed $A$ and logarithmic $R$, one can for example take $k=\lceil\log_{3/2}(r)\rceil$ and $L=\lceil r^{1/4}/\sqrt{\log_2 r}\rceil$ to obtain $O(\sqrt{\log r}/r^{1/4})$.

A shared random seed does not supply print-dependent advice. Arbitrary information computed afresh from the print still crosses the stated summary or is charged in the physical circuit. As in the deterministic case, a linear lower bound on an explicit input is compatible with polynomial matching production.
