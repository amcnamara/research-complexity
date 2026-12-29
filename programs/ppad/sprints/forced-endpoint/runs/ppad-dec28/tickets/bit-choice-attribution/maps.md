# What the fixed map family buys

[Physical price and packed columns](price.md) · [Counting step](Groups.lean) · [Parameter checks](budget.py)

**Nonuniform consequence.** The [candidate's fixed family](https://github.com/amcnamara/research-complexity/blob/c40eaa38f1502ad1c5944b91869e67a36e0a1338/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-growing-choice/transfer.md#a-fixed-family-of-blocks) can also be used with the [short identifier identity](price.md#account-for-identifiers-and-coordinates-together). With the same four premises as in [that comparison](price.md#four-premises-and-their-jobs), put $`a=\lceil\log_2(R+1)\rceil`$ and $`l=\lceil\log_2(m+1)\rceil`$. For $`m\ge2`$, fixed $`K\ge2`$, $`1\le R\le C l`$, $`M\ge c_{K,C}m`$ and $`R'\ge R`$, this gives

```math
W_K(m,R)\ \le\ O_C\left(\frac{m^3 R^3 a\,16^R}{l^2}\right)F_2(M,R')
+\big(N_K(m)+N_2(M)+2^R\big)^{O_{K,C}(1)} .
```

The displayed separator coefficient improves the $`O(m^3R^5 16^R)`$ upper estimate in [equation (1)](https://github.com/amcnamara/research-complexity/blob/c40eaa38f1502ad1c5944b91869e67a36e0a1338/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-growing-choice/transfer.md#domains-prices-and-the-width-change) by a factor of order $`R^2 l^2/a`$ in the logarithmic regime. This compares two sufficient budgets. It gives no ratio between minimum circuit sizes. For three endpoints the [earlier special comparison](https://github.com/amcnamara/research-complexity/blob/424c4b7d9ae7bacd2ad66410c5ddf25f6c81867b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-prefixes/unrestricted.md) uses many fewer copies. The [explicit point family](price.md) avoids choosing the binary matrices below. The [advice calculation](advice.md) uses a separate uniform construction.

## One matrix family for the whole input length

Use the least power of two $`\mu\ge4a`$ for the identifier width, with

```math
H=1+\left\lfloor\frac{mR}{2a}\right\rfloor .
```

A uniform binary $`\mu`$ by $m$ matrix maps a fixed nonzero difference to zero with probability $`2^{-\mu}`$. Thus on any particular set of at most $R$ words, failure of injectivity has probability at most $`\binom R2 2^{-\mu}\le2^{-2a}`$. Among $H$ independent choices, some matrix is injective on each such set simultaneously in the following sense. There are at most $`2^{mR}`$ nonempty sets by repetition in ordered tuples, and the probability that even one set has no good matrix is at most $`2^{mR-2aH}\lt1`$. Fix the resulting family before the graph input is known. The successful matrix can depend on the set. All $H$ are used.

This is the same pair count and union bound as in the candidate, with a larger alphabet and so a smaller failure probability per matrix. Charge $`H m\mu=O(m^2R)`$ fixed bits. A direct use of one marked block per possible identifier would be expensive here. [The column proof](price.md#account-for-identifiers-and-coordinates-together) uses only $`2R\mu`$ blocks even with this larger alphabet. Its hypotheses need only one map injective on the actual words. Substituting $`c(x)=Ax`$ for the evaluation identifier preserves them. The grouped linear cost still holds because $`\mu\lt8a=O_C(l)`$.

## Rounding the second field

Keep $`\varepsilon=2^{1-R}`$, $`k=2R\mu(1+\lceil m/h\rceil)`$ and the least positive $h$ with $`q=2^h\ge64k/\varepsilon^2`$. As in the [distance calculation](price.md#check-the-sign-and-the-length), $`q\lt256k/\varepsilon^2`$ and $`h=O_C(l)`$. For these shorter identifiers the lower estimate on $h$ needs a change. Now $`q h\ge m`$ and $`h\le q`$, giving $`h\ge(\log_2 m)/2`$. Consequently

```math
k=O_C(mRa/l),\qquad q=O_C(mRa4^R/l),\qquad
H q^2=O_C(m^3 R^3 a\,16^R/l^2).
```

The copy count follows by using all $`q^2`$ binary positions per matrix. Each compiled label has width $`O_{K,C}(m)`$ and exactly the original endpoint count. Include the matrices, the cost of generating every print, all list work and original checks in the additive polynomial as in [the physical accounting](price.md#physical-price-of-a-label). The matrix family is fixed nonuniform information. Its existence gives no logarithmic advice bound for describing it.

## How far this map count can be reduced

The sufficient property used here requires a family of $H$ maps such that every set of at most $R$ words from the **entire** $m$-bit universe admits an injective map in the family. This is a perfect hash family. For $`2\le R\le 2^m`$, [Blackburn, Etzion, Stinson and Zaverucha, Theorem 1, p. 1247, and §4](https://etzion.net.technion.ac.il/files/2016/02/P72.pdf#page=2) already give

```math
2^m\le(R-1)\,2^{\mu\lceil H/(R-1)\rceil}.
```

Take all $R$ weights equal to one in their separating family theorem. The universe size is $`2^m`$ and the alphabet size is $`2^\mu`$. The grouping of maps is also in [their §2 proof, pp. 1249–1250](https://etzion.net.technion.ac.il/files/2016/02/P72.pdf#page=4). For the present $`\mu`$ and $`2\le R\le Cl`$, the bound implies $`H=\Omega_C(mR/a)`$ for large $m$.

For completeness the following weaker elementary count suffices here and admits a short formal check. If $`H\le\lfloor R/2\rfloor\lfloor(m-1)/\mu\rfloor`$, group the maps into $`\lfloor R/2\rfloor`$ batches of size $`\lfloor(m-1)/\mu\rfloor`$ by adding dummy maps. Each combined map has fewer than $`2^m`$ values. Pick one colliding pair per batch. The union has size at most $R$, and every map fails on this set. Thus already this argument gives the same order of growth for $H$ at the stated key width.

This limitation concerns universal injectivity alone. It would be an extra premise to require every separator or joint choice circuit to carry such maps. The bad set in the counting argument need not be realizable by any of the graphs. Nor does the argument require payment for different copies if a redesigned circuit shares them.

## Checks

[Groups.lean](Groups.lean) proves the grouped collision implication from the joint range inequality. Lean 4.19.0 reports `propext`, `Classical.choice` and `Quot.sound`. [budget.py](budget.py) checks 3,838 integer parameter pairs for the failure exponent, both map inequalities and field rounding, with a coarse copy estimate on the indicated subrange. Uniform construction of the fixed family, the probabilistic existence proof and the full cost calculation are outside the formal result. Use the [pinned mathlib](composition.md#verification-boundary).

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-choice-attribution
python3 -B -Werror "$d/budget.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Groups.lean")
```
