# A sharp whole-trial count at bounded information per trial

Work on [exactly (1)](matrix.md#promise). For
```math
 u=\lceil\log_2(2M+2)\rceil,\qquad
 \max(g,\lceil\sqrt{20u}\rceil)\le R=O(u)                         \qquad (11)
```
with $R$ integral, use $`O(R)`$ auxiliary lists of $`O(R)`$ directions each and $`O(R)`$ label maps of $`O(R)`$ output bits each, shared among lists. Require the [three sufficient properties](../l3-joined-weights/supplier.md#the-true-sets-for-the-analysis) at all live prefix counts of a successful trial, with allowable rank loss $`O(R)`$. The minimum number of whole trials sufficient in the worst case to certify all masks, by at least one success per mask, is

```math
                       \Theta(M/R^2).                            \qquad (12)
```

In fact the upper construction makes a strict majority successful on every mask. The constants in the lower bound depend on the dimension and bit budgets. It follows from either [terminal obstruction](terminal.md#whole-trials-and-the-effect-of-sharing), even if the orders vary. The [indispensable-operand version](cover.md) tests the need for separate right sides within a fixed scan. There is a way to obtain the same order of lower bound even for this latter test, as given below.

The proof uses [the joined-weight supplier](../l3-joined-weights/supplier.md) at `bef9da7ab8d39e91a80e31a690f671b8fd67a8e5` and [residue sharing](../l3-joined-weights/packing.md) at `adc74c64a55af2b82e0eced3c945867b1d66b938` as candidate inputs. What changes here is the balance between per-mask failure, number of simultaneous choices in a trial, and size of the fixed cover. No independent review is asserted.

## Simultaneous success at one mask

Use their $`n=2M`$ and $`A=M+g-1`$. Replace the parameters of a trial by

```math
 b=7g+R,\qquad e=b+R,\qquad q=g+b+e+R,\qquad p=4R+1.             \qquad (13)
```

Here $e$ denotes the width of an auxiliary list, called $d$ in the supplier. Independently choose a uniform binary $A$ by $m$ change of equations, $p$ uniform $A$ by $e$ auxiliary matrices, and $p$ uniform label maps from $`n+e`$ bits to $q$ bits. Each common choice is used for **all** prefixes, anchors, counts and right sides of the trial.

Fix a promised mask and a prefix with $s$ enabled columns, at any count $w$ with $`w\le s\le w+g-1`$. The change of equations uses its first $w$ rows here. It suffices to consider at most $`2^{2u}`$ such pairs of prefix and count, since the guard for any anchor enforces these inequalities. This includes all the live counts on higher inputs against each lower guess.

1. Before projection the enabled prefix has rank at least $`s-7g`$. On a basis of its image the projected entries are independent fair bits. The probability of rank below $`w-b`$ is at most $`4\cdot2^{-R^2}`$. Indeed on a rectangle with smaller dimension $l$ and larger dimension $a$, rank loss at least $R$ requires an $R$-space killed after orienting the map from the smaller dimension. When $`R\le l`$ there are at most $`4\cdot2^{R(l-R)}`$ such spaces by counting bases, using $`\prod_{i=1}^R(1-2^{-i})\ge1/4`$ by separating the first factor. Each is killed with probability $`2^{-aR}`$. When $`R\gt l`$ that loss is impossible.
2. Condition on the change of equations satisfying the bound. The quotient still to be covered has dimension at most $b$. A list of $e$ fresh columns fails to span it with probability at most $`2^{b-e}=2^{-R}`$, by union over nonzero annihilators. Failure of all $p$ lists costs at most $`2^{-pR}`$ per pair. No choice of a common good list across pairs is required.
3. For each individual list, including one failing to span, the supported coefficient kernel has dimension at most $`s+e-(w-b)\le g-1+e+b`$. A fresh label fails injectivity there with probability at most $`2^{-R}`$ by union over nonzero kernel vectors. Independent labels therefore fail to have a strict good majority with probability at most $`2^p2^{-pR/2}`$. Condition here on all the column data. The same labels can be reused across every pair and list.

A union bound now gives
```math
 2^{2u}\left(4\cdot2^{-R^2}+2^{-pR}+p\,2^{p-pR/2}\right)
 \ \le\ 2^{-R^2/2}                                                \qquad (14)
```
for large $M$. Indeed $`p(R/2-1)\ge R^2`$ eventually, $`2u\le R^2/10`$ and $`\log_2(p+5)=o(R^2)`$. There is no union over the members of a fiber. Injectivity on its kernel works simultaneously at all its right sides.

## From one mask to fixed wiring

Take the least odd $`N\ge 16M/R^2`$ independent whole trials. At a fixed mask the probability of no strict majority of fully successful trials is at most

```math
 2^{N-NR^2/4}\le 2^{-NR^2/5}\le 2^{-16M/5}.
```

Union over at most $`2^{2M}`$ masks leaves a fixed bank. This is a nonuniform existence argument for one matrix at a time, not the use of random inputs at evaluation. Once fixed, the entire bank precedes the mask. No individual kernel or basis is supplied. In particular, proving only (14) would have left the uniform cover unresolved.

We use the supplier's two guarantees on its tables of presence and coordinate signs. To specify the dependency precisely, on a good trial at live states the computed bits are bounded above by the exact fiber tables on the actual enabled prefix. On the exact anchor layer equality holds. The proof there uses only the three properties above, the linear labels, the odd vote count and the [positive update](../l3-joined-weights/supplier.md#changing-the-auxiliary-columns-in-a-single-step). On a good label, a complete row is genuine because every vector in its fiber with that label is the same. Sums retain this statement at intermediate right sides. The vote precedes the union over old lists. This preserves the upper bound, and one onto old list supplies all necessary summands on the exact layer. The [final check](../l3-joined-weights/supplier.md#the-one-final-decision) uses the original equations and zero auxiliary coefficients. On negatives no lower guess can pass on a good trial, while on positives the exact anchor passes. Thus a majority of final answers is correct on both signs. These uses do not require certification of a trial by the circuit itself.

## Physical count

Use the [one collection per live residue](../l3-joined-weights/packing.md#one-table-per-live-residue) implementation. For each anchor the possible live counts span fewer than $g$ steps. The actual count guards select a unique live value per residue, with distinct source and destination tests on skip and include. The positive count and selector wires are computed internally. The quoted per-name charge allows all enumerated auxiliary coefficients, both labels at each addition and routing step, and all lists and votes. With (13) they give $`M u^{O(1)}2^{e+2q}`$ binary gates per name. There are $`O(M)`$ names, since $`pe=O(u^2)`$, and $`O(g^2M)`$ table collections. Selected equation coefficients for all names at one prefix and anchor cost $`O(M^2)`$, and thresholds, initialization, final checks, anchor ORs and the internal positive votes fit this estimate. Hence

```math
 \begin{aligned}
 e+2q&=37g+10R,\\[0pt]
 s_1&=O\left(M^3 u^{O(1)}2^{37g+10R}\right),\\[0pt]
 s&=O\left((M/R^2)s_1+(M/R^2)^2\right).                         \qquad (15)
 \end{aligned}
```

Here $`s_1`$ is one trial's physical price and $s$ is the deterministic stand-alone supplier size. The extra square allows a direct positive threshold table for the final majority. One may share identical wires, but this upper bound even pays for each trial separately. The gain in (12) is in **trial count**. Increasing the auxiliary and label widths can cost more gates than the saved repetitions. In particular (15) gives no smaller leading power than the existing residue implementation.

## Strengthening the individual-term count

In [the matrix](matrix.md) one can replace just the first $`V_1`$ dimension $d$ by $r$. Replace $`gd`$ in $K$ and the remaining dimension by $`D_*=(g-1)d+r`$, using $`16r`$ early and $`3r`$ late positions for that group. Replace $`18gd`$ in $F$ by $`18D_*`$. The count and rank identities are unchanged since the earlier hyperplane dimension and unit count change by opposite amounts. The only inequalities in the completion are still true since $`D_*\le2P/256`$. The same hyperplane argument works. The first cut alone now requires projected dimension $`r=\Theta(M)`$ to provide the individual term forced by the first enabled position. Thus the $`O(R^2)`$ contribution per trial forces (10) also for this weaker rule in the specified order, with all other directions still available for the simultaneous tests. The fully successful upper cover supplies these terms as well.
