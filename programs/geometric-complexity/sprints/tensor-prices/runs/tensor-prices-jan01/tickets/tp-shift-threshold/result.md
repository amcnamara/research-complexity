# Seven blocks are necessary and sufficient for a fixed power gain

**Author candidate under transfer.** For the grouped square the first possible gain $`N^{1+\Omega(1)}`$ occurs at **seven** equal blocks. With seven, almost every Boolean table of the counts forces at least $`\Omega(N^{7/6})`$ per copy. Through five the worst cost is linear. The first **strictly** superlinear cost, allowing subpower factors, is either six or seven. The open six-block case is [equivalent to a sharp bound for every unrestricted Boolean square](boundary.md). No named explicit hard predicate in $`\mathrm{NP}`$ has been obtained.

## Test and estimates

Fix $d$ disjoint blocks of $m$ bits, $N=dm$ and $`M=(m+1)^d`$. Each nonconstant labeling $F$ of the count grid defines its own accepting-by-rejecting Hamming table $L$. Write $J$ for all ones. Charge the minimum number $r$ of exact nonnegative real products, with completely arbitrary functions on each grouped side. Take

```math
 C_p(F)=\inf_{0\lt e\le1}r\big((L-eJ)^{\otimes p}\big)^{1/p},\qquad p=1,2.
```

The two copies share the same shift. Neither approximation nor randomness is available. The factorization can depend on the full table. All tiny products count. For fixed $d$ and growing $m$,

```math
\begin{aligned}
 \max_F C_1(F)&=\Theta_d(N+M^{1/3}),\\[0pt]
 \Omega_d(N+M^{1/6})\ \le\ \max_F C_2(F)
 &\le O_d(N+M^{1/6}\sqrt{\log(m+1)}).
\end{aligned}
```

The lower bounds hold for all but a $`2^{-\Omega_d(M)}`$ fraction of labelings. In particular the worst and typical square prices have the same power $`\max\{1,d/6\}`$ in $N$. The [sum of count disagreement indicators](disagreement.md) obeys the same estimates for $`d\ge2`$ even before the bit-level costs are added.

| Equal blocks | Square price per copy | Decision |
|---|---|---|
| Three | At most $`4N+10(m+1)`$ at $`e=4^{-(m+1)}/m`$ | Linear even before arbitrary sharing |
| One, two, four and five | $`\Theta_d(N)`$ in the worst case | No superlinear growth |
| Six | Between $`\Omega(N)`$ and $`O(N\sqrt{\log N})`$ in the worst case | No fixed power gain |
| Seven and higher | Between $`\Omega_d(N^{d/6})`$ and $`O_d(N^{d/6}\sqrt{\log N})`$ in the worst case | Existence by counting |

## How the estimates fit together

1. [Three addresses, (1)–(4)](packing.md) store all third-letter signs in one odd integer for each pair of first letters. Two endpoint prices handle a hybrid pair. Folding the integer pays for the sign at one chosen address. The result costs $`7K`$ products for three disagreements on alphabets of size $K$ at shift $`4^{-K}`$. Grouping digits across blocks balances the three alphabet sizes.
2. [Counting and grouping, (5)–(7)](prices.md) restrict to a grid of representatives varying in only $`O_d(\log(m+1))`$ binary coordinates. A finite real sign count with zeros controls all shifts and all factorizations. Taking one slice of any grouped square preserves the resulting one-copy obstruction. For the reverse bound the squared count differences cost only logarithmically many products before shifting. Pair them with the expensive shifted list and pay separately for the remainder.
3. [The obstruction, (8)](intermediate.md) explains why making just that positive intermediate table cheaper cannot remove the logarithm on hard cuts. The [change of distance, (10)–(12)](boundary.md) isolates exactly what remains. A uniform $`O(N)`$ bound per copy at six is equivalent to $`O(2^{n/3})`$ **total** products at a common positive shift for every $n$-bit Boolean square.

## Significance and verification

At one copy, splitting arbitrary $n$ bits into thirds gives $`10\cdot2^{\lceil n/3\rceil}`$ products at a very small positive shift. Together with the earlier minor count this gives worst price $`\Theta(2^{n/3})`$ and the same order for Boolean separation complexity by the published comparison. See [precise sources, prior guarantees and coverage gaps](comparison.md). The upper exponent improves on the named $`1/2`$ comparison. Priority remains open.

[Verification and replay](verification.md) separates the Lean-checked three-address theorem, grouped price identities and restriction from the mathematical counting and application arguments. The exact finite tests passed. The result is ready for independent review, starting with (1) on arbitrary tables and its bit specialization. The remaining mathematical decision is whether any six-block cut forces unbounded cost divided by $N$, or a grouped decomposition always achieves $`O(N^2)`$ total products.

This concerns the finite positive-shift circuit price alone. There is no deduction of a circuit upper bound, an explicit circuit lower bound, a lower bound on the infinite-copy price, or a bound on the geometric minimum of the sprint.
