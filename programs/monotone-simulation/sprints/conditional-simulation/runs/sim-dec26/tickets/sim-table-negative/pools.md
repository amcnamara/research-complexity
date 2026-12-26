# Even a large menu of coordinate exemptions

Use the [sparse matching premise, host and law (9)](lower.md). Use the complete $`b\times b`$ position sets (3) at $`u=\lceil c\log_2 N\rceil`$, or more generally $`u\to\infty`$ with $`u=o(V)`$. Give the template a uniform random permutation $`\pi`$ of its $V$ vertices, independently of the matching and its placement. Keep the same start $w$ and gap $`r-u`$ as in (11).

There exist fixed positive constants $`\varepsilon,\kappa,\xi`$ such that for any list $`\mathcal A`$ of at most $`\exp(\kappa V)`$ sets, each of at most $`\varepsilon N`$ physical edges, and any signed circuit $H$ of size at most $`2^{\lambda u/4}`$ rejecting every no graph at the **upper weight alone**,

```math
\Pr\left[\exists\,A\in\mathcal A,\ T\subseteq\bar Y:
  H(Y,T)=1,\ |T\setminus A|\le\xi N/u\right]
  \le 2^{1-3\lambda u/16}+\exp(-\kappa V). \qquad (12)
```

The list and circuit may be chosen together before the low graph is drawn. Both the winning proof and the exemption can be chosen after seeing the entire low graph, even the relabelling. No tester for membership in the list is wired into the positive circuit. The same distribution works for every preassigned list with the stated limits. It need not defeat a list chosen after the draw.

## Why the permutation suffices

Write $`U=\bigcup_i U_i`$ before permuting. Then $`|U|=rb^2`$ and its maximum degree is $b$. For fixed $A$, put $`Z=|\pi(U)\cap A|`$. By uniformity $`\mathbb EZ\le\varepsilon rb^2`$. Swapping two vertex images changes at most $`2b`$ contributions. Reveal successive images. At each step the completions after any two possible next images are paired by a swap, hence the conditional means differ by at most $`2b`$. In particular each increment of the conditional expectation has absolute value at most $`2b`$ and conditional mean zero.

For completeness, a zero-mean variable in $`[-d,d]`$ has exponential moment at parameter $s$ at most $`\cosh(sd)\le\exp(s^2d^2/2)`$ by bounding the exponential by its end chord and comparing series. Apply conditionally at every step with $`d=2b`$, multiply the bounds by iterated expectation and use exponential Markov at $`s=\varepsilon rb^2/(4Vb^2)`$. This gives

```math
\Pr[Z\gt 2\varepsilon rb^2]\le
\exp\left(-\frac{\varepsilon^2 r^2 b^2}{8V}\right)\le\exp(-2\kappa V) .
```

The last inequality holds for sufficiently small $`\kappa\gt0`$ since $`rb\ge V/512`$. A union bound handles the whole list. No independence of the edge images is used.

Take $`\varepsilon\le\min(\eta/8,\theta/128)`$ with the constants of (10) and (11). On a good permutation, any proof with $`|T\setminus A|\le\eta rB/4`$ has $`A_X(T)\le\eta rB/2`$. Its spare requests number at most

```math
\varepsilon N+\eta rB/4\le\theta F
```

eventually, since $`F\ge N/64`$ and $`rB=O(N/r)`$. For every fixed relabelling, (11) applies to the relabelled template, with the same distribution on matching inputs. Combine the two bounds, taking $`\xi`$ small enough by (3) and $`r\le3u`$. This proves (12).

## What this transfer changes

[ROOT's disclosed-pool lower bound](https://github.com/amcnamara/research-complexity/blob/2b8bef1139eef9cfef7921bf52ff814e9a4faa34/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-requests/requests.md) for the polynomial-image seed exposes a random positive observation on a small fraction of the positions and uses likelihood moments to retain a hard test. Its seed, alphabet and ambient size hypothesis differ. In (12) there is no assertion that the old matching is still hard **conditional on disclosing the matched edges**. That disclosure can reveal the entire matching. Instead the unknown positions of the *missing* edges are independent even after the disclosure. The positive circuit for each fixed placement must reject all false inputs. This lets us average over placements after applying (9), while the permutation deals only with the preassigned pools.

These quantifiers matter. A single tiny exemption chosen freely from **all** subsets after the draw could cover every absent data position, since they total at most $`rB=O(N/u)`$. A claim about every fixed pool separately would not justify (12). The menu bound uses the common layout, its permutation concentration and one proof event, so the small exceptional mass from (11) is paid just once.
