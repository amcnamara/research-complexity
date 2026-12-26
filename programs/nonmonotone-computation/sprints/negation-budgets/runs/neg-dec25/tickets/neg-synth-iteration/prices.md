# What every compatible route has to pay

**Input.** I use [CHECK's verdict on the HOST schedule](https://github.com/amcnamara/research-complexity/blob/e01b75a2b5c729205a7c7b29f0e980a2262d03b3/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-uniform/review.md) at `e01b75a2b5c729205a7c7b29f0e980a2262d03b3` under its external premises. This is the exact deterministic instance of EVEN on the $N$ independently selectable edges of one degree-three bipartite graph. Every input is essential. For the input length chosen first put

```math
L=\lfloor\log_2 N\rfloor,\qquad p=\lfloor\log_2 L\rfloor,\qquad K=2^p,\qquad
R=K/(p+1).
```

At **every sufficiently large length**, the reviewed source has exactly $2p$ NOTs and at most $2N$ gates including constants. The least total size at at most $p$ NOTs satisfies $`\log_N u=\Theta(R)`$ over all DAGs. There is a matching upper order with zero NOTs. The external torus, separation and vertex splitting results enter through this lower bound. I use no randomized transfer. Here constants, wires and inputs are free and each binary AND, binary OR and unary NOT including on inputs is charged. Freeing two constants leaves the size order unchanged.

## Sequences, including fresh designs

Consider any sequence of exact circuits for that same bit on the same inputs, starting at size at most $`N^a`$ for a fixed $`a\ge1`$ with at most $2p$ NOTs, and ending at at most $p$ NOTs. Use $p$ slots for the deletions, inserting idle slots for skipped budgets. Let $`S_i`$ denote the total charged size at slot $i$ plus $N+2$ for $`0\le i\le p`$. The offset keeps logarithms positive even for a small core. Completely different gate lists at neighboring slots are allowed.

At an active slot choose any topological order, positive producer, one language shared across all occurrences and one permissible table per physical gate as in [transfer (7)–(9)](https://github.com/amcnamara/research-complexity/blob/d0df0b59d09178c47b79b656cfde1475f31d56b6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/transfer.md#two-kinds-of-table). The answer is increasing, so the required order within a retained history always holds. The chosen language must be sound on all realizations and cover the pivotal positives. Let $`b_i`$ count the producer's binary gates, $`w_i\ge1`$ the table cap and $`t_i`$ the number of missed prime parent columns at ANDs with two column children, counted once per gate and column. Each choice may change after a deletion. From [price (14)](https://github.com/amcnamara/research-complexity/blob/d0df0b59d09178c47b79b656cfde1475f31d56b6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/price.md), with $`M(w)=\binom{w}{\lfloor w/2\rfloor}`$, take one absolute constant $C$ and set

```math
A_i=b_i(w_i^2+w_i^3)+ C t_i M(w_i),\qquad
0\le t_i\le b_iw_i. \qquad (5)
```

This **upper** charge is in addition to the current binary count. The construction retains at most the current NOT count minus one. In particular there is a successor of size $`S_{i+1}\le S_i+A_i`$ in the offset convention. The same inequality holds after any redesign within this bound. For an arbitrary larger choice record the extra amount $`E_i=\max(0,S_{i+1}-S_i-A_i)`$. Write $`P_i=A_i+E_i`$, with zero price on idle slots. A proposed compiler that changes its input before retabling must include the change in the account. Otherwise it has only bounded some *other* successor. No assumption is made about the time to find the languages or designs.

## Three necessary prices

With $`S_0=N^{O(1)}`$, the following bounds hold on **every** such route at every sufficiently large $N$, uniformly for a fixed starting degree.

```math
\begin{aligned}
\sum_{i\lt p}P_i &\ge S_p-S_0\ \ge\ N^{\Omega(R)},\\[0pt]
\sum_{i\lt p}\log_N(1+P_i/S_i)&\ge \log_N(S_p/S_0)\ \ge\ \Omega(R),\\[0pt]
\prod_{i\lt p}\frac{\log(S_i+P_i)}{\log S_i}
&\ge \frac{\log S_p}{\log S_0}\ \ge\ \Omega(R).
\end{aligned}\qquad (6)
```

These follow by addition and telescoping, using $`S_{i+1}\le S_i+P_i`$. Using the actual increments and ratios gives equality in the first comparison on each line. Thus the final implementation forces real size growth even if the table estimates are loose. In particular some actual size ratio is at least $`N^{\Omega(K/(p(p+1)))}`$, and at some possibly different step

```math
S_{i+1}\ \ge\ S_i^{\,2^{\,1-(\log_2(p+1)+O(1))/p}}
= S_i^{\,2-o(1)}. \qquad (7)
```

If only the number of distinct physical binary gates across a shared implementation is charged, every gate of the final output must still be present. Starting with polynomial hardware therefore requires $`N^{\Omega(R)}`$ new distinct gates, even with unrestricted sharing. Sharing a gate specification while charging none of its new evaluations on different wires would change the model. A bound for a certificate's bit length alone implies no gate count without a decoding bound.

**A common budget before choosing the implementations.** Define $`m_h`$ as $N+2$ plus the minimum total size of any exact DAG for this bit with at most $h$ NOTs. Apply the same telescopes to $`m_{2p},\ldots,m_p`$ without assuming that a table compiler links successive optimizers. For each large $N$ there is one $h=h(N)$ in $(p,2p]$ with $`m_{h-1}\ge m_h^{2-o(1)}`$. It is independent of the particular source implementation. Every implementation at budget $h$ and offset size $`\le m_h^{1+o(1)}`$ must actually use $h$ NOTs. For every order, producer, sound covering language and permissible choice, (5) at that source must satisfy

```math
b(w^2+w^3)+CtM(w)\ \ge\ m_h^{2-o(1)}. \qquad (8)
```

Indeed a successor of offset size at most the source plus the displayed charge exists. The common little-oh bounds on source size must be fixed before ranging over designs. If $`b\le m_h^{1+o(1)}`$, zero misses force $`w\ge m_h^{1/3-o(1)}`$. Even allowing repairs, $`w\ge(1-o(1))\log_2 m_h`$ since $`t\le bw`$ and $`M(w)\le2^w`$. At subcritical width $`w\le m_h^{1/3-\epsilon}`$ with fixed $`\epsilon\gt0`$, the repair term alone must pay $`m_h^{2-o(1)}`$. These deductions mirror [the receiving input's (21)](https://github.com/amcnamara/research-complexity/blob/d0df0b59d09178c47b79b656cfde1475f31d56b6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/redesign.md#consequence-that-permits-redesign-before-choosing-the-tables) at a budget selected by this all-length profile. They do not locate a prescribed step or constrain a large rewrite that already paid the gap.

## Which upper hypotheses are strong enough?

In each row the guarantee must supply **one linked sequence**. Existence of such a sequence suffices even without an efficient discovery procedure. Separate promises on specially supplied circuits at each budget do not give a chain unless the next source is reached or its new price is accounted for.

| Promise at each step or on the full route | Consequence |
|---|---|
| $`\sum P_i\le N^{O(1)}`$, or the multiplicative bound $`\sum\log_N(1+P_i/S_i)=O(1)`$ | Polynomial final size. Either would contradict HOST. The multiplicative bound is only sufficient since intermediate sizes can drop. |
| All producers and all widths polynomial in the **original** $N$, no misses, no unpriced change | The sum is polynomial. This remains true with polynomial total repairs. With $`w_i=O(\log N)`$ arbitrary eligible misses fit. |
| Width polynomial in $N$ without misses and $`b_i\le S_i N^{O(1)}`$ | For $`E_i=0`$, size at most $`N^{O(p)}`$. Although this calculation need not give a polynomial, even this weaker bound contradicts (6), since $p=o(R)$. Logarithmic width in $N$ with arbitrary misses gives the same contradiction. |
| Width polynomial in current $`S_i`$, $`b_i=O(S_i)`$, no misses | A fixed power of the *current* size per step. [An actual legal path](path.md) satisfies this on HOST. |
| $`w_i=O(\log S_i)`$, $`b_i=O(S_i)`$, arbitrary misses | The possible cost $`t_i M(w_i)`$ is polynomial in $`S_i`$ with unspecified degree. The estimate alone cannot rule out repeated squaring. This is a numerical limitation of (5), without a construction of that specific repair path. |
| Width one, all rows, fresh producer size polynomial in the current size | A [next implementation on the same retained prefix](path.md) can itself supply such a producer. Uniform width without a producer price cannot suffice. |

**Useful thresholds.** Suppose the charge relative to the current size obeys

```math
1+P_i/S_i\le C' S_i^{\epsilon_i},\qquad \epsilon_i\ge0,
```

with $C'$ absolute and at least one. Taking logarithms and using $`S_i\ge N`$ bounds the product in (6) above by $`\exp(\sum_i\epsilon_i+O(p/\log N))`$. Hence $`\sum_i\epsilon_i=O(1)`$ would imply a polynomial simulation. For example with linear current producers and $`E_i=0`$, no misses and $`w_i\le S_i^{O(1/p)}`$ suffice, as does $`w_i=O(\log S_i/p)`$ with arbitrary misses. A second sufficient regime for a polynomial upper is $`1+P_i/S_i\le N^{O(1/p)}`$ at every step.

More sharply, if $`S_{i+1}\le C' S_i^{\gamma_i}`$ with $`\gamma_i\ge1`$, the necessary condition is $`\prod_i\gamma_i=\Omega(R)`$ by the same calculation, factoring out $`1+O(1/\log N)`$ at each step. Thus even a fixed per-step exponent $`2-\delta`$ for $`0\lt\delta\lt1`$ is impossible along an entire route. This follows since $`(2-\delta)^p=o(2^p/(p+1))`$. With $`b_i\le S_i^{1+o(1)}`$ and $`E_i=0`$, either $`w_i\le S_i^{1/3-\delta}`$ without failures, or $`w_i\le(1-\delta)\log_2 S_i`$ allowing all failures, would be impossible for the same reason. By contrast a fixed quadratic estimate is compatible with the entire profile in the sense made precise in [the construction](path.md).

**Shared accounting.** A single [suffix certificate](suffix.md) replaces all these steps with one charge. Alternatively one may charge a common positive DAG of new binary gates used by many stages and sum the remaining gate bills, provided the actual inputs of each identified gate and its output agree, the union is acyclic, and the final reachable graph still respects the retained NOT cap. A polynomial such charge would be impossible here. Local table counts do not certify either kind of sharing. In particular, applying a width theorem on the first supplied DAG does not bound a single width on a changed producer or on a joint proof language.
