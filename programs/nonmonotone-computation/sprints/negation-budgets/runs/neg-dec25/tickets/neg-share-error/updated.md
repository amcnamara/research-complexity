# Error budget of the newer exact mass bound

The [receiving report on exact mass](https://github.com/amcnamara/research-complexity/blob/cd7ffd2eb0da1519de9d264502921a074d51979c/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-083558-tournament.md) adopts the [review of (40)](https://github.com/amcnamara/research-complexity/blob/3ea46ef2d1480e6d754ac92f6c79df35fd3e2c9f/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-thirteen/review.md). Its leading constant for the logarithm of minimum **exact** mass is $`1/2`$ in units of $`(\log_2 n)^2`$. This sharper input raises the same tolerance issue as [the earlier pin](tolerance.md).

I used the following two files at `1364ef00983c603e3b6993c044db6d13605d8f88`.

* [Insertion (31)–(39)](https://github.com/amcnamara/research-complexity/blob/1364ef00983c603e3b6993c044db6d13605d8f88/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-order-local/insertion.md), SHA-256 `50b42a46d494e1d9d872b7be272b4998e5187be50bf5eccdad20efebaefa4dfe`.
* [Mass (40)–(44)](https://github.com/amcnamara/research-complexity/blob/1364ef00983c603e3b6993c044db6d13605d8f88/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-order-local/mass.md), SHA-256 `773c3e6146826c94dff6d25b33b5bc42fe751f96de1665b2d6cec2d684e2799c`.

## One and two marks suffice

Use their $m$ and $`k=\lfloor\log_2(m+1)\rfloor-1\ge2`$, and put $`b=b_1=2^k`$. Thus $`2b-1\le m\le4b-2`$. Equation (42) gives exact agreement with the chosen permutation laws on up to $k$ rows. For one mark (33)–(34) give $`d_1(a)=1/a`$ through $`a=b`$ and zero afterwards. By (31),

```math
P_1(z)=\sum_{j=0}^{b-1}\binom m{j+1}z_0^{m-1-j}(z_1-z_0)^j.
```

Thus a marked label in any permutation with nonzero one-mark weight beats at most $`b-1`$ other labels. For two marks, a nonzero $`d_2(a_1,a_2)`$ has $`a_1+a_2\le b+b/2`$. Indeed if the empty subset is eligible the sum is at most $b$. Otherwise a singleton must be eligible. The omitted group has size at most $`b_2=b/2`$, and the retained mark has to beat every other label of its own group, forcing size at most $b$ by the one-mark constraint. With no eligible subset the coefficient is zero.

In the substituted polynomial $`Q_2`$ the exponent of $`y_0`$ on any nonzero term is therefore at least $`m-b-b/2\gt 0`$. Upon return to ordinary coordinates, $`y_0=z_0`$ stays a factor. No permutation with its first rank marked can receive nonzero two-mark weight. This verifies precisely the extra fact needed for the sink event to survive source deletion. Bare star mass zero alone would not suffice.

Consequently the [same sink test](tolerance.md#cost-of-the-reviewed-law) gives signed value $`1-\binom{m-1}{b}`$ after deletion by the alternating binomial sum, using even $b$. The internal sink is still visible by its $`m-1`$ losses on the full tournament. Relabeling symmetrization preserves the event. For the resulting functional $Y$,

```math
V(Y)\ge 2\binom{m-1}{b}-1,\qquad
\epsilon\lt 1/V(Y)\ \Longrightarrow\space
\epsilon\lt \frac1{2\binom{m-1}{b}-1}. \qquad (15)
```

The exact threshold before optional symmetrization uses (2) with the moments in (42). After symmetrization use (2) with those moments averaged under relabeling, transporting the edge signs. The necessary bound (15) is exponentially small in $m$ since $b$ and $`m-1-b`$ are both at least a fixed positive fraction of $m$.

## Why direct error reduction loses the bound

[Göös et al., Section 4.1, (4)](https://arxiv.org/pdf/2205.02168v3#page=13) use the same pointwise residual and explain error squaring. More generally $`G=1-(1-F)^d`$ for an integer $`d\ge1`$ has error at most $`\epsilon^d`$. Every nonvanishing product still implies a violation. Full expansion and merging give the budgets

```math
T(G)\le(1+T)^d-1,\qquad M(G)\le(1+M)^d-1
```

for the resulting list. At fixed $`0\lt \epsilon\lt 1`$, certifying $`\epsilon^d V(Y)\lt 1`$ from this error guarantee needs $`d\gt \log V(Y)/\log(1/\epsilon)=\Omega(m)`$ by (15). The pin takes $`m=\lfloor n/(\log_2 n)^{100}\rfloor`$. Even a lower bound of $`2^{C(\log n)^2}`$ for fixed $`C\gt 0`$ on the expanded mass, combined only with the expansion budget above, would give a lower bound on $`1+M`$ tending to one after taking the $d$-th root. This explains the failure of this particular transfer of the exact result. It does not rule out cheaper error reduction or a different functional. [The constant-error theorem](result.md) constructs a different functional.
