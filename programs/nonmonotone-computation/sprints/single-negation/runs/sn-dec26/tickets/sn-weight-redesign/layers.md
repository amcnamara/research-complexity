# Different restriction lengths inside a shared encoder

The [pivotal-edge argument](pivots.md) also bounds **paths through a DAG**. There is one distribution of restrictions for the entire collection. A gate need not use the same scale as other gates at its depth. The proof charges the number of gates, with no factor for the number of paths through fan-out.

## What counts as an allowed separator

Use the live pairs (4) of [the extraction](pullback.md) or (8) of [the shared-signal version](cuts.md). Each pair needs an increasing separator equal to one on its specified winners and zero on its specified losers. We use $L$ for the number of label occurrences across the cells or patterns.

Allow two types of separators, mixed freely.

* A direct separator may have either certificate bound at most $`M/32`$ as before, including one built from semantic witnesses.
* The other separators may be outputs of one shared DAG of $J$ gates on the raw inputs. A gate $v$ may compute **any** increasing function $`\phi_v`$ of its own incoming bits. For the next definition consider those bits independent. The arity is unrestricted. Count a raw output as a unary identity gate if necessary.

These descriptions are evidence for simplifying the labels after restriction. The gate functions may be expensive. We do not grant extra unit-cost operations in the resulting positive circuit or the supplied one-NOT source.

Take $`h\ge2`$ with $`8^h\ge4(J+L)`$ and $`r\ge16h`$. For each gate put

```math
\begin{aligned}
w_v&=\max(1,\min(C_0(\phi_v),C_1(\phi_v))),\\[0pt]
b_v&=1\text{ if all inputs are raw or constant, and }h\text{ otherwise},\\[0pt]
d_v&=\lceil\log_3(32 b_v w_v)\rceil,\qquad
D=\lfloor\log_3 M\rfloor .
\end{aligned}
\qquad (13)
```

If on every directed path the sum of $`d_v`$ is at most $D$, then **(5) and (9) remain valid** in their respective settings. For instance it suffices that every path have $`\prod_v(96 b_v w_v)\le M`$, taking just the gates on that path. No common orientation or common product of layer maxima is required. The direct separators do not need this rounding to powers of three.

## Random triples with one final law

Independently within each raw majority block make the following restrictions.

1. Keep $`3^D`$ positions, assigning the others balanced constants, uniformly over these choices. This is possible because both sizes are odd.
2. At each of $D$ rounds uniformly partition the still free variables of the block into triples. Keep one variable per triple and assign a zero and a one, uniformly among the six orders, independently across triples. Regard the new variables as indexed by their groups.

Every round restricts majority to majority of the free variables. At the end the restriction has exactly one free position and equal numbers of ones and zeros in each original block. The experiment is invariant under any permutation within an original block. As the permutations act transitively on those restrictions, the final law is precisely the law in [the single step (1)](pivots.md#a-restriction-bound-in-either-direction).

We also need an intermediate statement. Condition on the history through a fixed round $s$ after step 1. Consider the next $d$ rounds and group the current variables according to which final group of that interval contains them. Condition **only** on that resulting unordered partition into sets of size $`3^d`$, not on the internal triples. Inside each set there is one survivor and an equal number of zeros and ones. Permutations within any one set preserve the conditioned partition and the transition law from the current variables. The product of these permutation groups acts transitively on the Cartesian product of the balanced singleton restrictions. Hence the distribution given this partition is uniform on that product, in particular independent between its parts. The same argument applies simultaneously to all blocks. Renaming remaining variables does not affect decision depth. This proves the intermediate statement without conditioning on any future success events.

## Applying the intervals gate by gate

Give a raw wire finishing time zero. For each gate let $`s_v`$ be the maximum finishing time of its predecessors, using zero if needed, and give it finishing time $`e_v=s_v+d_v`$. These times are fixed before the experiment. The path bound gives $`e_v\le D`$.

Suppose that at time $`s_v`$ every incoming wire of $v$ has decision depth at most $`b_v`$. Call this event $`B_v`$. This holds automatically with raw inputs. At that time the function of $v$ on the remaining variables has one certificate bound at most $`w_v b_v`$. Indeed take the short certificate on its incoming bits and certify each cited bit by the path taken in a tree for that bit. All cited paths agree on their common input. The choice of certificate side is that of $`\phi_v`$ on the independent cube.

Let $`H_v`$ be the depth at time $`e_v`$. Conditional on the past to $`s_v`$ satisfying $`B_v`$, apply the intermediate statement and (1) for the next $`d_v`$ rounds. Each new group has size $`3^{d_v}\ge32b_v w_v`$. Consequently

```math
\Pr[B_v,\ H_v\ge j]\le8^{-j}\quad(j\ge1),
\qquad
\mathbb E[\mathbf 1_{B_v}2^{H_v}]\le 7/6 .
\qquad (14)
```

If some gate finishes at depth at least $h$, then the first such gate in topological order has $`B_v`$. This uses only that restriction cannot increase decision depth. Hence the probability that **any** gate fails at its finishing time is at most $`J8^{-h}`$. Overlapping intervals do not need independent successes.

Let $S$ be success of all these gates and of the direct separators at the final restriction. By the single-step law for the latter, $`\Pr[S]\ge3/4`$. Write $`H'_i`$ for final depth at each of the $L$ requested outputs. For a layered output $i$ of gate $v$, on $S$ we have $`B_v`$ and $`H'_i\le H_v`$. Thus (14) bounds its contribution to

```math
\mathbb E\left[\mathbf 1_S \sum_{i=1}^L 2^{H'_i}\right]\le(7/6)L .
```

Direct outputs use (1) without any conditioning. This is a truncated expectation, so failed intermediate computations cannot cost large trees in this estimate. Markov's inequality gives some successful restriction with total leaf charge at most $`(7/3)L`$. As in (2), monotone reconstruction costs at most $5L$ binary gates. The rest of the proof of (5) or (9) is unchanged.

## Consequence for all representations on the price example

Take [the same family as (11)–(12)](cuts.md#a-quantitative-distinction-on-the-same-functions), with $`l=K^{1+o(1)}`$, $`M=l^{1-o(1)}`$, $`r=\lceil\log_2^2 K\rceil`$. Assume the same external sparse matching input for this application. Let $`t\le l^{\alpha+o(1)}`$ with fixed $`1\le\alpha\lt2`$ be the total price of any successful representation. Suppose a bank $W$ of shared signals has $`v+b\le O(t)`$. Choose the separators of (8) using at most polynomially many unbounded fan-in positive AND and OR gates together, allowing other labels to use the direct option.

If $`\nu\le l^{2-\alpha-\eta}`$ for fixed $`\eta\gt0`$, every such implementation must have depth at least

```math
(1-o(1))\frac{\log_2 l}{\log_2\log_2 l}.
\qquad (15)
```

Indeed $`h=O(\log l)`$ suffices and $`d_v\le\lceil\log_3(32h)\rceil`$ at those gates. If the longest path paid at most $D$, (9) would yield $`S_0(f)\le l^{2-\eta+o(1)}+O(K)`$, contradicting the original price. Thus the length exceeds $`D/\lceil\log_3(32h)\rceil`$, giving (15). In particular this holds with no extra bank and with the actual encoder as the separator. It still holds if one first contracts runs of like binary gates into unbounded fan-in gates. Each gate can point directly to its first unlike descendants, raw inputs or constants, retaining one node per old gate. This last contraction measures depth only. The gate costs in (5) and (9) are still binary.

The depth requirement concerns positive **preprocessing**, even when the new clips have unrestricted depth. The theorem allows a separate DAG per pattern and even semantic replacements of the features outside the required pairs. These are stronger allowances than freezing a particular prescribed guard.
