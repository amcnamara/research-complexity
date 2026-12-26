# Coverage, bounded multiplicity successes and unrestricted failures

The [earlier receiving control (1)](https://github.com/amcnamara/research-complexity/blob/3cd4c16d9b63a1425d8a61a0d912ee46cead8c95/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-090558-random.md#decision) uses a positive lower bound on coverage and a constant upper bound on the mean valid count at each winnerless input. It is conditional on an approximate signed row estimate. Here we give a direct extension by the [block argument](persistence.md), including the different hypothesis of **bounded multiplicity only when scoring success**. No signed-law premise is used.

As before let $Z$ count the valid active flags, with all other bits irrelevant. Fix $`0\lt s\le1`$, $`0\lt \xi\lt 3`$, and any nonnegative integer threshold $`r=r(n)`$ with $`\ln(r+1)=o(\ln n)`$. Call a triple expensive on a draw if at least one orientation has more than $r$ distinct ORs and nonliteral NOTs in its cone. Write

```math
\theta_n=\Pr_D[\text{at least }n^{3-\xi}\text{ triples are expensive}].
```

**Conclusion.** Either of the following pointwise guarantees on every winnerless input implies $`\theta_n\ge s-o(1)`$.

* **Bounded multiplicity on successes.** For any fixed positive integer $b$, $`\Pr_D[1\le Z\le b]\ge s`$. Counts outside this interval are unrestricted. The ticket's original success condition implies this for $`b=1`$, $`s=2/3`$.
* **Coverage with bounded mean.** We have $`\Pr_D[Z\ge1]\ge s`$ and $`\mathbb E_D Z\le A`$ for a fixed constant $A$.

In particular this applies with $`r=\lfloor C\log_2 n\rfloor`$ for every fixed $`C\gt 0`$. It implies the same lower bound for the number of triples passing the earlier weighted charge threshold, since $`o_w+u_w\le o_w\log_2 3+u_w`$. There is no inference summing overlapping cones into the global size.

## Winnerless inputs and a chosen flag

Use (1)–(7). Modify each original block that has a winner by replacing its internal tournament by a fixed winnerless one on those names, for example a directed triangle over a transitive remainder. Use these replacements consistently for all boards, so that every nonempty active set gives a winnerless tournament $`X_I^*`$. The probability of **any** replacement is at most the second term of (4), already charged there.

Whenever $`Z\gt 0`$ on $`X_I^*`$ choose the first valid asserted flag in a fixed ordering. The following version of persistence applies even with other flags on. For any fixed nonempty $I$ and circuit with $`a(D)`$ over-budget cycle flags, the probability of having a chosen flag that fails to stay asserted through all supersets is at most

```math
\delta +\binom m3 a(D)/\binom n3 . \qquad (13)
```

Indeed charge the pool meeting an over-budget flag, then pool failure (2) for the remaining flags. Charge the entire replacement event once. Off this event use the original boards and the first valid asserted triangle on $`X_I`$. The calculation of (6) was simultaneous for all candidate flags. Inequality (7) requires only that selection be determined before exposing unused memberships. To preserve that order of conditioning, bound the events of (6)–(7) on the original boards, ignoring whether unused blocks have winners. On the no-replacement event the selected triangle and every comparison agree with this coupling. There is no second winner charge. This also makes (8) and (9) valid when the success guarantee is required only on winnerless boards.

On a draw with fewer than $`n^{3-\xi}`$ expensive triples, the last term in (13) is at most

```math
\Delta=2\binom m3 n^{3-\xi}/\binom n3\le 2m^3 n^{-\xi}.
```

## Two counts using the same coupling

For the first premise take the [random arrival chain of (8)](result.md#counting-successes-on-nested-inputs) on the winnerless boards. Protect the chosen flag on each scoring board if it persists through all supersets. There can be at most $b$ arrivals along the chain that score, are protected, and choose the newly arrived block. Indeed at the **last** such step the flags selected at all these steps are simultaneously on and valid, and are in distinct blocks. At every stage the last arrival is conditionally uniform given the active set and board data. Applying the same harmonic averaging as in (8) gives

```math
s\le\theta_n+\delta+\Delta+\frac b{H_L}. \qquad (14)
```

The hypothesis only bounds the count on the scoring boards. At a nonscoring step every flag may fire.

For coverage alone, use each singleton active set $`\{i\}`$. With probability at least $`s-\theta_n-\delta-\Delta`$ the chosen flag on its board survives in the full stack $`X_{[L]}^*`$. Each survivor lies inside its own block and remains valid. There are at most $L$ such survivors and they are distinct. Thus, with the expectation over both the stack and the independent draw,

```math
\mathbb E\min(Z(X_{[L]}^*),L)\ge L(s-\theta_n-\delta-\Delta). \qquad (15)
```

Under the second premise this yields $`s\le\theta_n+\delta+\Delta+A/L`$. The truncation in (15) is just for the argument. It costs no gates and requires no expansion of a cap into products of flags.

Take $`R=\lceil(r+1)(\ln n)^2\rceil`$, $`L=\lfloor\sqrt{\ln n/\ln R}\rfloor`$, $`\rho=1/\ln n`$. Then $`L\to\infty`$, $`m\le6L R^{L-1}=n^{o(1)}`$, and $`\Delta=o(1)`$. In (4), $`tm^4/n=o(1)`$, the winner sum is at most $`3LR\,2^{1-3R}`$, and $`u=O(r+\ln n)`$ gives $`(4u+2t)/(R-1)=o(1)`$. Thus $`\delta=o(1)`$, proving both conclusions.

## What certain or constant coverage alone can hide

Suppose $`r=O(\log n)`$ bounds every cycle cone on every draw, with coverage at least $s$ on every winnerless input. Then (15) applies with $`\theta_n=\Delta=0`$ and with the larger $`L=\lfloor\ln n/(20\ln\ln n)\rfloor`$ and $`R=\lceil(\ln n)^2\rceil`$ of the main result. For each sufficiently large $n$ **some fixed winnerless input** satisfies

```math
\Pr_D[Z\ge \lceil sL/2\rceil]\ge s/2-o(1).
```

Indeed $`\min(Z,L)\le sL/2+L\mathbf 1_{Z\ge\lceil sL/2\rceil}`$, then average over stacks. Thus the multiplicity can be forced high with nonvanishing probability. The full bare cover has $`s=1`$ and zero special gates. Its ability to cover every input is consistent with this lower bound and offers no unique selection guarantee.
