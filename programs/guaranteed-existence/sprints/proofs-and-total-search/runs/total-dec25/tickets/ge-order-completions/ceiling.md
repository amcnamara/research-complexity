# A quarter ceiling for every completion near the row threshold

**Candidate theorem.** Let $`L=\log_2 n`$ and $k\to\infty$. Take $m\le n$, $`m\ge 2^k b_k-1`$, with $`2\le b_k=o(k)`$ integral. Use the [canonical marked rank marginals](deficit.md) at `6b41fcf543c6435aa603ae0229508cc1fa07824c`, with $`b_i=2^{k-i}b_k`$. For **every** signed tournament completion of these marginals through $k$ rows, delete sources and place on $m$ uniform leaders above a transitive tail. The resulting mass-one functional $Y$ satisfies

```math
\boxed{\displaystyle
\max_{W\text{ refining a directed triangle}} |Y(W)|
\ \ge\ 2^{-k\log_2(n/m)-O((b_k+\log k)L)}
\ \ge\ 2^{-L^2/4-o(L^2)} .}
\qquad (7)
```

No norm or symmetry requirement on the uncovered moments is needed. In particular the assertion covers $`m=2^{k+1}-1`$, $`b_k=2`$, where the error in the exponent is $O(L\log L)$. The [row threshold argument](../../reports/2026-12-26-050558-row-covers.md) at `acb5817c2d2818bc8bedafd2ea5b4e2fceb60efb` identifies this size as the first possible one for a measure annihilating every violation on $k$ rows. The ceiling assumes specific marginals and does not assert uniqueness of the row laws at that threshold.

## Random leaf groups

We prove a more explicit inequality. Use any $s=t+1\le k-1$, $t\to\infty$, with $`b=b_s\ge4096\ln(t+2)`$, and set $a=t+b+1$. Write $\Delta$ for the maximum in (7). Then for sufficiently large $t$,

```math
\Delta\ \ge\space
\frac{(m)_a}{(n)_a}\frac{1}{2(2b)^t\,2^{b+1}}.
\qquad (8)
```

Take the fixed centers and set $S$ of size $b+1$ from [equation (6)](deficit.md#placement). Independently assign each of the other $n-a$ labels to one of the $t$ centers with probability $5b/(4(m-a))$ **per center**, or leave it unused otherwise. Each assigned label must lose to its center. Since $`m\ge 2^{t+1}b-1`$, the total assignment probability is below one for large $t$. This chooses a test independently of the input and the placement.

Conditional on all $a$ labels entering the block, the internal leaf counts $`h_i`$ are multinomial on $m-a$ trials with means $5b/4$. The total $H$ is binomial with mean $5tb/4$. The following estimates do not require independence between the counts.

```math
\begin{aligned}
\Pr(\exists i:\ h_i\notin[b,3b/2]) &\le 2t e^{-b/100},\\[0pt]
\Pr(H\gt 3tb/2) &\le e^{-tb/100}.
\end{aligned}
\qquad (9)
```

Indeed for binomial $X$ of mean $5u/4$, apply the exponential moment with parameters $\pm 1/10$. Using $`e^x\le 1+x+0.6x^2`$ at these values, the cost of the centered moment is at most $`e^{0.0075u}`$, while moving $u/4$ costs a factor $`e^{-0.025u}`$. Use the union bound for the first estimate.

For $H\le 3tb/2$ and $t\ge4$, $H+b\le7tb/4$. By [equation (4)](deficit.md#the-test) the response is then nonnegative and is at least $`(2b)^{-t}`$ if every count is in the specified range. On the remaining tail use [equation (5)](deficit.md#the-test). The conditional mean in (6), now including leaf allocation, is at least
```math
(1-2t e^{-b/100})(2b)^{-t}
-(b+2)2^{t+1}(t+1)!\,e^{-tb/100}
\ \ge\ \tfrac12(2b)^{-t}.
\qquad (10)
```

For the final inequality, the logarithm of the second term multiplied by $`(2b)^t`$ is at most
$-tb/100+(t+1)\ln(t+1)+(t+1)\ln(4b+8)$.
It tends to minus infinity uniformly since $\ln(t+1)\le b/4096$ and $\ln(4b+8)=o(b)$.

## From the average to an actual refinement

On $d\ge3$ labels the function $F$ indicating absence of a winner is a sum of at most $`2^d-2d`$ triangle refinements, counted with multiplicity. For clarity, separate two labels $u,v$ and call the rest $R$. On $u\to v$ use $F(R+u)$. Add one triangle term for each $w\in R$ beating the rest of $R$ with $w\to u\to v\to w$, precisely the case where the smaller tournament has a winner destroyed by $v$. Reverse $u,v$ for the other branch. Thus one uses two guarded copies on $d-1$ labels plus $2(d-2)$ terms starting from zero at $d=2$. This is the [Appendix C recursion](https://doi.org/10.4230/LIPIcs.ICALP.2024.117).

Multiplying by the fixed extra comparisons $U$ leaves actual triangle refinements. The averaged cost is still at most $`2^{b+1}`$ because the label allocation is a probability mixture. Its expectation is bounded below by (6) and (10). Some actual refinement in this finite list has at least the value in (8), even without absolute values.

To deduce (7), start at $s=k-1$ and decrease $s$ only as far as needed to reach $`b_s\ge4096\ln(k+2)`$. This takes $O(\log\log k)$ steps, so $t\to\infty$, $`b=O(b_k+\log k)`$ and $`a\le k+O(b_k+\log k)`$. The ratio in (8) is $`(m/n)^a(1+o(1))`$ since $`a^2=o(m)`$. The rest costs $O(k\log k)$ bits in its logarithm. Finally $`\log_2 m\ge k`$, whence $`k\log_2(n/m)\le k(L-k)\le L^2/4`$. This proves (7).

## Matching size and interpretation

For $`m=2^{k+1}-1`$ there is also a candidate matching example under these same marginals. Choose the completion with zero higher moments. For $n\ge10m$ the [supervisor's estimate (5)](../../reports/2026-12-26-053558-truncated-mass.md#two-estimates-on-the-same-restriction) at `b121d45f6e3cbf2fb67337acb04b9c3c9828c431` bounds the mean absolute pre-deletion value on every violation refinement, for uniform placement and uniform tail order, by

```math
D_k(10m/n)^{k+1},\qquad D_k=2^k k!\,[2(k+1)]^{4k}.
```

Indeed take the weight two version there and drop the matching decay. Deleting sources changes the value on any triangle refinement by the sum of at most $n$ source intersections, each itself a violation refinement or empty. Thus the post-deletion peak is at most $`(n+1)D_k(10m/n)^{k+1}`$. With $k+1$ nearest to $L/2$, the optimum peak over all completions is consequently $`2^{-L^2/4+O(L\log L)}`$, subject to both hand proofs. The upper example uses the supervisor's bound. The obstruction (7) does not.

The sum of the weights after placement is one, including after source deletion. A unit column budget therefore permits rescaling by at most the reciprocal peak. This is a limit on lower bounds witnessed by this family in the all-degree real coefficient problem. No upper bound on general proof cost is inferred. The proof fixes the canonical free entries in $`Q_i`$. It leaves other choices of the covered rank arrays open. Also, at $`b_k`$ of order $k$ the extra $b$ labels paid in (8) can already change the leading exponent. A failure at that width would not refute (7).
