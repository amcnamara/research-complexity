# Arbitrary strengths on a word of shears

**COINS · cr-words · 26 December 2026 UTC · simulation.** On each of $n$ bits, either update can have its own arbitrary real strength. The tables are chosen for the source and fixed across all words. At position $t$ the choices are

```math
(a,b)\longmapsto (a+\ell_t b,b)
\quad\text{or}\quad
(a,b)\longmapsto (a,b+h_t a),
\qquad \ell_t,h_t\ge 0 .
```

Starting at $`(1,1)`$ and returning $`a+b`$, **every such source admits a polynomial-size exact sum of compatible real squares**. The polynomial is independent of the sizes, ratios and precision of the strengths. Another consequence covers every constant-width train with any fixed number of distinct transition matrices, even if their entries change arbitrarily with horizon. The chronological tree suffices throughout.

This extends [the first construction](words.md) at `eda58162255407edd832231d67d923a100fa4992`. Two changes matter. Each step has its own locally payable share of the final mass. This lets us keep only the **directions** of the rounded vectors as discrete labels. The two omitted scales become products of singleton factors on the labeled transitions.

## Local shares

Use the scalar ends and notation of (2)–(4) in [the variance argument](words.md#the-two-rounded-messages). All that proof needs of the two messages for its row identity is

```math
T_t f_{t-1}\le f_t\le\lambda T_t f_{t-1},
\qquad T_t^\top b_t\le b_{t-1}\le\lambda T_t^\top b_t,\qquad
\lambda=1+1/(2n),
```

with nonnegative entries and $`f_0=b_n=1`$. At step $`1\le t\le n`$ write $`M_t=\sum_i f_{ti}b_{ti}`$, $`J=\sum_{i,j} w_{ij}`$, $`D=\sum_i d_i`$ and $`C=\sum_j c_j`$. Recall $`w_{ij}=b_{ti} T_t(i,j) f_{t-1,j}`$, with $d$ and $c$ the respective row and column deficits to the new and old cut masses. Thus $`M_t=J+D`$, $`M_{t-1}=J+C`$ and $`0\le D,C\le J/(2n)`$.

Set $`\alpha_t=t/n`$. Replace just the slack $`s_t`$ by

```math
\begin{aligned}
s_t^\prime
&=\alpha_t M_t-\alpha_{t-1} M_{t-1}-D\\[0pt]
&=J/n-(1-\alpha_t)D-\alpha_{t-1} C\ge0 .
\end{aligned}
\qquad (5)
```

Indeed the multipliers of the two deficits are nonnegative and sum to $`1-1/n`$. If $`R_t^\prime`$ is the new sum of local squares then exactly the same expansion gives

```math
R_t^\prime=(\alpha_t M_t-E_t)-(\alpha_{t-1} M_{t-1}-E_{t-1}),
\qquad E_t=\sum_i f_{ti} b_{ti}(1-z_{ti})^2 .
```

Both terms of the potential vanish at the start. Since $`M_n=f_n`$ and $`M_n z_n=P`$, the final identity becomes

```math
2P=M_n z_n^2+\sum_t R_t^\prime. \qquad (6)
```

This argument includes zero output and uses no global rounding-error budget.

## Removing the scales

Store only two direction labels $`p_0=q_n=1`$ at the respective ends, using the following recurrences. For the forward direction take $`u_t=\max_i(T_t p_{t-1})_i`$, replaced by one for a zero vector. Divide $`T_t p_{t-1}`$ by $`u_t`$ and apply the [dyadic rounding](words.md#the-two-rounded-messages) with mesh $`2^k/(2n)`$ on each bin $`[2^k,2^{k+1})`$. This gives $`p_t`$, either zero or with maximum coordinate one. The backward rule uses $`T_t^\top q_t`$ with maximum $`v_t`$ similarly treated, giving $`q_{t-1}`$. Define

```math
A_t=\prod_{s\le t}u_s,\qquad B_t=\prod_{s\gt t}v_s,\qquad
f_t=A_t p_t,\qquad b_t=B_t q_t .
```

They satisfy the required inequalities by multiplication by the positive scales. For each bit and adjacent pair of labels all local weights $`w_{ij},d_i,c_j,s_t^\prime`$ contain exactly the same factor $`A_{t-1}B_t`$. For example, after removing it, the transport weight and the two masses are

```math
q_{ti}T_t(i,j)p_{t-1,j},
\qquad u_t\sum_i p_{ti}q_{ti},
\qquad v_t\sum_j p_{t-1,j}q_{t-1,j}.
```

For a square indexed by step $t$, use the square roots of these reduced coefficients as prescribed by (3) with (5), including the factor $`1/\sqrt 2`$ from (6). Multiply the earlier labeled transitions by $`\sqrt{u_s}`$ and the later ones by $`\sqrt{v_s}`$. To evaluate the affine form at $t$, carry the exact scaled forward vector $`g_s/A_s`$ using $`T_s/u_s`$ together with a constant coordinate. The transition multipliers apply to this entire register including that coordinate. Dividing the scaled vector entries by $`p_{si}`$ reproduces $`z_{si}`$ before those common multipliers, with value zero at a zero denominator. This is a linear readout with coefficients fixed by the labels, even for $`z_t`$ itself using the current bit. For the terminal term use the factors $`\sqrt{u_s}`$ throughout and coefficient $`\sqrt{p_n/2}`$ on $`z_n`$.

If each direction at each cut takes at most $K$ values over all words, the finite label pair has at most $`K^2`$ possibilities. Generate its sets by forward and backward recursion separately. As in [the fixed-table realization](words.md#paying-for-the-whole-word), enforce the two recurrences locally with zero entries for failures. Exactly one label path survives. For a fixed pair of labels on neighboring cuts, the scales and reduced coefficients at that transition are just tables of the one bit. No prefix or suffix function is introduced as a free input. The register costs at most $`r+1`$. Thus bound (1) holds with

```math
W=(r+1)K^2 . \qquad (7)
```

This includes $`1+n(r+1)^2`$ or fewer real amplitudes, one common tree, the explicit compiled squares and all output links.

## Counting directions without a magnitude bound

For a fixed prefix let $`L_i`$ be the largest weight of a partial path to state $i$, taking zero if none exists. Apply the same definition to suffixes with the transposed tables. At any one cut and in a given direction, consider the positive quotients $`L_i/L_j`$ from the **same** partial word, over all partial words and state pairs. Let $H$ bound the number of dyadic bins they occupy, maximized over cuts and directions, with $`H\ge1`$.

**Sufficient condition.** For fixed $r$, polynomial $H$ implies polynomial size, without any bound on individual weights. More precisely one may take

```math
K\le 1+r\big(1+O(Hn^2(1+\log_2 r))\big)^{r-1}. \qquad (8)
```

For a prefix, the exact sum lies between $`L_i`$ and $`r^n L_i`$. Rounding increases this by a factor at most $`\lambda^n\lt2`$. For a nonzero direction choose a maximizing coordinate $j$ of the rounded vector. Every positive $`p_{ti}=f_{ti}/f_{tj}`$ is within a multiplicative factor $`2r^n`$ of $`L_i/L_j`$. Each bin for the latter expands to at most $`O(n(1+\log_2 r))`$ consecutive bins for the former. Each bin has at most $`2n`$ grid values. Allow zero, choose $j$ and count the remaining coordinates, adding one all-zero vector. The reverse calculation is identical. No separation between near-equal real weights is needed. This is a counting criterion. One need not enumerate all paths to construct labels when (8) is small.

**Shears.** With all-ones boundaries, each interior maximum-path ratio $`\rho=L_1/L_2`$ updates by

```math
\rho\longmapsto\max(\rho,\ell_t)
\quad\text{or}\quad
\rho\longmapsto\min(\rho,1/h_t) . \qquad (9)
```

The right update with $`h_t=0`$ leaves the ratio unchanged. Both coordinates are positive by the two stays. After folding the endpoints, the first table gives just two possible starting ratios, $`1+\ell_1`$ or $`1/(1+h_1)`$. Each later interior step either preserves the old ratio or replaces it with one of two fixed numbers. The terminal scalar has only the quotient one. In reverse, transposition exchanges upper and lower shears and the same reasoning applies. Including reciprocals still gives $`H=O(n)`$, hence $`K=O(n^3)`$ and $`W=O(n^6)`$ by (7)–(8). For example, the deliberately loose separate compilation bound (1) is $`O(n^{27})`$. Every strength may depend on its time and on the horizon. No selection of an amplitude after seeing the word occurs.

**Fixed menu.** If all positive entries are from a set of size $k$, each maximum is a monomial with nonnegative exponents totaling at most $n$. The quotients have exponents between $`-n`$ and $n$, so $`H\le (2n+1)^k`$. This includes time-homogeneous finite alphabets at fixed width, as well as arbitrary schedules of a fixed menu. On larger explicit alphabets give each singleton its full table. The counting proof is unchanged. Scalar multiples common to a whole symbol matrix cancel from the ratios. Fixed endpoint vectors can be folded into the first and last tables, adding only constantly many weights on a fixed alphabet at fixed width.

## A failure even with every transition positive

Exponential growth of this label set does not imply hardness. On $k$ interior bits let $`u_t=16^{-2^{t-1}x_t}`$ for this example only. With diagonal transitions $`\mathop{\mathrm{diag}}\nolimits(1,u_t)`$ and all-ones boundaries the function is $`1+\prod_t u_t`$. Two product amplitudes suffice. The following change of internal bases gives **strictly positive** tables with the same behavior of the label count.

Put $`\epsilon_k=16^{-2^k}`$ and $`\epsilon_{t-1}=\epsilon_t 16^{-2^{t-1}}/2`$. Define

```math
S_t=\begin{pmatrix}1&\epsilon_t\\[0pt]\epsilon_t&1\end{pmatrix},
\qquad T_t=S_t\begin{pmatrix}1&0\\[0pt]0&u_t\end{pmatrix} S_{t-1}^{-1}.
```

Take initial column $`S_0(1,1)^\top`$ and final row $`(1,1)S_k^{-1}`$ as two constant symbol tables on two additional bits. They are positive and the basis changes telescope. Up to the positive divisor $`1-\epsilon_{t-1}^2`$, the diagonal entries are $`1-\epsilon_t\epsilon_{t-1}u_t`$ and $`u_t-\epsilon_t\epsilon_{t-1}`$. The off-diagonals are $`\epsilon_t u_t-\epsilon_{t-1}`$ and $`\epsilon_t-u_t\epsilon_{t-1}`$. All four are strictly positive by the recursion.

Write $`U=\prod_t u_t`$. Immediately before the final row the exact ratio of second to first is $`(U+\epsilon_k)/(1+\epsilon_k U)`$, between $U$ and $`(17/16)U`$ since $`\epsilon_k\le U/16`$. The rounded ratio lies between $`U/2`$ and $`(17/8)U`$. The $`2^k`$ possible products differ by factors at least $16$, so those intervals are disjoint. Hence this forward labeling really needs $`2^k`$ directions, while the same function has squares of the constant one and $`\prod_t\sqrt{u_t}`$ padded on the two exterior bits. This checks a failure of necessity even on a train with a split and a merge in every interior table.

## Scope and replay

This leaves arbitrary position-dependent nonnegative trains of fixed width and unbounded ratio complexity unresolved. A separation by that route would have to survive changes of internal representation such as the one above. [Question 1](https://arxiv.org/pdf/2408.11778v3#page=6) also permits more general structured sources. Neither a resolution nor a priority claim follows. The external and historical comparisons in [the first note](words.md#what-this-changes) apply unchanged.

[Local.lean](Local.lean) checks the local slack inequality, the telescoping implication and a scalar factorization step. The earlier [Variance.lean](Variance.lean) checks the weighted variance algebra. Path counting, the change of scale on the linear registers, edge bounds and the counterexample are hand arguments. With the [same pinned build](words.md#verification), substitute `Local.lean` in that command. The three reported declarations use only `propext`, `Classical.choice` and `Quot.sound`.

Run `python3 -B directions.py` in this directory with [check.py](check.py) from `d67fd4d6e9909a6019281dd5f04ddf9142a3972e`. The [rational replay](directions.py) constructs the two local label recurrences independently of the word. It accumulates squared contributions using the products of removed prefix and suffix factors, checking nonnegativity and uniqueness. This evaluates the identity on the specified examples. The linear representation of signed amplitudes is justified above.

* All words of weighted lengths $4$, $7$ and $9$ passed, including zero strengths. The maximum forward and backward label counts were respectively $`(2,5)`$, $`(4,11)`$ and $`(4,15)`$.
* All words of 24 seeded sparse five-bit trains through width three passed. Single alternating words with independent strengths at lengths 48 and 96 also passed.
* The diagonal case produced 1,024 directions after ten bits. The strictly positive realization produced 64 forward directions after six interior bits, with all 64 products agreeing exactly with the two-term formula.
