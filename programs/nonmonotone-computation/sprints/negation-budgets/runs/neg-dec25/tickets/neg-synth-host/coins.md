# Which coin budget matters for the lower bound?

The published list theorem already gives a second route to the matching bound at any fixed pointwise error $`\varepsilon\lt1/2`$. It works for the complete blocks of [HOST](https://github.com/amcnamara/research-complexity/blob/8892938698443ba16858689bf392edb177df112d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/prefix.md), including EVEN with its own block cost. No relation between the graphs at two different scales is needed here.

## Direct use of the list theorem

Use [Fathi, §6](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8) for transcript counts and [§10, Lemma 12, Theorem 13 and the minimax argument](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=12) for the following implication. Restrict the target by constants and wires to an AND of $b$ independent copies of an increasing, endpoint-preserving function on $m$ bits $h$. Let $S$ be a size cap and $`0\lt\eta\lt1`$ rational. Write $M(h)$ for minimum exact monotone size with free constants. Suppose

```math
M(h)\gt TS+2T^2,\qquad T=\lceil32(m+1)/\eta^2\rceil.
```

Minimax then gives yes and no laws with directed distinguishing gap below $`\eta`$ against all monotone tests of size at most $S$. The AND is a quota with threshold $b$. For any input-independent distribution over circuits of size at most $S$, if the pointwise error is at most $e$ and there are at most $j$ NOTs per circuit, use its entire list of attainable transcripts. Membership has probability one and the list has size at most $`2^j`$. Theorem 13 yields

```math
1\le 2e+2^j(1/b+\eta). \qquad (1)
```

HOST counts constants, so its circuits fit Fathi's convention directly. A monotone test in the other direction needs at most two more gates for shared constants. Neither changing convention nor restricting the wires incurs a NOT. The same restriction works for every coin outcome. This argument does not require a single coin outcome correct on all inputs.

For size degree $A$ choose $`S=N^{A+1}`$ and $`\eta=N^{-2}`$. On HOST's layout take $m=3B'$ for the complete blocks of a sufficiently large **fixed** group $i$. The block cost yields $`M(h)\gt2^{2B'/P}-3B'-2`$. Here $`B'\ge2^i(j_0+1)`$ for the last complete interval index $`j_0`$ and $`\log_2 N\lt j_0+4`$. Since $`m=O_i(\log N)`$, the required threshold is

```math
TS+2T^2=O_i(N^{A+5}\log N+N^8\log^2 N).
```

Taking $`2^{i+1}/P\gt\max(A+5,8)`$ suffices eventually. The group supplies $`b=\Omega_A(N/\log N)`$ disjoint copies. With $`e=\varepsilon`$, (1) already gives the claimed worst-case lower bound. The same calculation for a single linear block uses an extra observation. If $j=0$, (1) alone is vacuous at $b=1$. Instead the yes and no laws give average gap below $`\eta`$ for any mixture of monotone tests, whereas pointwise success gives gap at least $`1-2\varepsilon`$. Taking fixed rational $`\eta\lt1-2\varepsilon`$ forces $`TS+2T^2\ge M(h)`$, hence exponential size when $M(h)$ is exponential in $N$.

## A consequence for the lower tail

Let $s$ and $Q$ be the random size and NOT count, respectively. The following is a deduction for the same target, with no worst-case size assumption. Put $`p=\Pr[s\le S,\ Q\le j]`$. If $`p\gt2\varepsilon`$, conditioning on this event gives a circuit law with pointwise error at most $`\varepsilon/p`$. The event is fixed independently of the input. Multiply (1) by $p$ and use $`p\le1`$. The result also holds trivially for smaller $p$.

```math
\Pr[s\le S,\ Q\le j]\le 2\varepsilon+2^j(1/b+N^{-2}). \qquad (2)
```

Suppose $`\mathbb E s\le N^A`$. Then $`\Pr[s\gt S]\le1/N`$. Write $`\delta=1-2\varepsilon`$. A cap $`Q\le q`$ forces $`2^q(1/b+N^{-2})\ge\delta-1/N`$, retaining the leading coefficient one. For **expected** NOTs, take $`k=\lfloor\log_2 b\rfloor`$ and sum the bounds on $`\Pr[Q\gt j]`$ for $`0\le j\lt k`$.

```math
\begin{aligned}
\mathbb E Q
&\ge k(\delta-1/N)-(2^k-1)(1/b+N^{-2})\\[0pt]
&\ge\delta(\log_2 N-\log_2\log_2 N)-O_A(1).
\end{aligned}
```

The last line uses $`b\le N`$. The leading coefficient is sharp across polynomial size budgets. With probability $`\delta`$ run an exact polynomial-size circuit using at most $`\lceil\log_2(N+1)\rceil`$ NOTs. With probability $`\varepsilon`$ each, output constant zero or constant one. Success is $`1-\varepsilon`$ on each input and the expected charge is at most $`\delta\lceil\log_2(N+1)\rceil`$. In particular at two-thirds success the leading coefficient falls to one third. This leaves a second-logarithm gap for the expectation.

For completeness, the exact branch uses [Fischer's inversion bound](https://doi.org/10.1007/3-540-07407-4_9). Compute all weight thresholds monotonically by the recurrence for at least $t$ ones in successive prefixes. Recover the binary weight from high to low. For each already known prefix of the weight bits, test the threshold for the first weight with that prefix and next bit one. Gate by equality to the prefix using its available bits and complements, OR the results, and complement this new bit once. There are only $O(N)$ prefix values. Given the weight, the complement of input $`x_a`$ is the OR over $`0\le t\le N`$ of weight equality to $t$ AND the threshold at $t$ on inputs other than $`x_a`$. All other gates can now maintain both polarities at polynomial cost by De Morgan's laws. This uses only the polynomial circuit premise for the fixed language. The specialization and tail bounds are hand deductions. No priority claim is made.
