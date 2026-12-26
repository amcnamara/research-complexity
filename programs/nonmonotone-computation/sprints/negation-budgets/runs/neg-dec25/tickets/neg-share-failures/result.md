# Randomized tournament selection with arbitrarily many flags on failures

**SHARE · reuse · candidate.** The optimal worst-input success for logarithmic flag cones is $`\Theta(1/\log\log n)`$. The lower construction uses only conjunctions of input literals. In particular no such distribution can have success at least $`2/3`$ on each input. On $n$ vertices, with probability at least $`1/6`$ over the circuit draw there must be at least $`c' n^{7/3}`$ oriented triangle flags each with **more than** $`c n^{1/9}`$ distinct binary ORs and nonliteral NOTs in its cone. Here $`c,c'\gt 0`$ are absolute constants and $n$ is sufficiently large. This holds even with no bound on the total number of gates. The same gate can be in all these cones. The conclusion does not multiply their costs to deduce a total-size bound.

Use the [model and accounting in (1)](cones.md). The same input-independent law of Boolean DAGs must succeed with probability at least $`2/3`$ on **every** orientation of one independent comparison per unordered pair. Success means that exactly one flag in total is on, and it names a winner or an oriented cyclic triangle correctly. On other draws all bits may be arbitrary. The proof even allows invalid flags in addition to one valid flag on successful draws, by testing after validity filtering. No bound on the mean, tail or conditional size of an erroneous output is imposed.

## One input distribution for all circuits

Take the parameters of [the persistence lemma (3)–(7)](persistence.md), with $`t=2r+1`$ for an integer threshold $`r\ge0`$. Let

```math
H_L=\sum_{s=1}^L\frac1s,\qquad A_n=2\binom n3 .
```

Sample the pool, outside order and disjoint blocks as there. Independently take a uniform permutation of the $L$ block indices. Let $`I_s`$ be the set of its first $s$ indices. Draw $s$ independently with probability $`1/(s H_L)`$ and output $`X_{I_s}`$. Denote this distribution on tournaments by $`\mathcal D`$. The order in the permutation determines **which** blocks appear. The order on the board remains increasing by block index regardless of their arrival times. In particular $`\mathcal D`$ depends on the chosen parameters and is common to all circuits.

For a fixed circuit $D$ let $`a(D)`$ count its oriented cycle flags with $`r_w\gt r`$. Then

```math
\Pr_{x\sim\mathcal D}[D\text{ succeeds on }x]
\ \le\ \frac1{H_L}+\delta+2\binom m3\frac{a(D)}{A_n}. \qquad (8)
```

Here $`\delta`$ is (4). There is no restriction on winner flags. First discard the event that the pool contains the three vertices of any over-budget flag. Each is included with probability $`\binom m3/\binom n3`$, giving the last term. Equivalently, replace every such output by zero and retain the original DAG elsewhere. On pools avoiding them the filtered outputs are identical on every board in the proof. We may thus prove (8) for a circuit whose cycle flags satisfy the cap.

## Counting successes on nested inputs

For fixed nonempty $I$ call a success protected if the **filtered** output on $`X_I`$ consists of one flag, that flag is a triangle in a block with index in $I$, and it stays asserted on every $`X_J`$ for $`J\supseteq I`$. Its block index is then determined by $I$, the board data and $D$. The persistence lemma gives

```math
\Pr[X_I\text{ has filtered success without protection}]\le\delta .
```

There is no union bound over subsets here. For each $s$, condition on $`I_s`$ and all the board data. Whether this success is protected is known. The last arrival in $`I_s`$ is still uniform on $`I_s`$. Thus

```math
\Pr[X_{I_s}\text{ has protected success in the last arrival}]
=\frac1s\Pr[X_{I_s}\text{ has protected success}].
```

These last-arrival events are pairwise disjoint on a single chain. Indeed an earlier such flag remains on forever along that chain. A later last arrival belongs to a different block and would require a different, uniquely asserted flag. This is impossible. An intervening failure with an arbitrary number of flags makes no difference.

Summing these probabilities gives at most one. Divide by $`H_L`$ to recover the distribution of $s$. The average probability of unprotected filtered success is at most $`\delta`$ by conditioning on the active set. Original success implies filtered success. This proves (8).

For comparison, [the harmonic equalizer, Lemma 4.1](https://hexagonmath.org/pdf/2612.03796v1#page=9), gives exactly $`1/H_L`$ for isolating one element of any fixed nonempty subset by this random choice of $I$. For a fixed subset it is also immediate from the chain argument. Exactly one step first reaches that subset. Here the circuit can change the set of firing blocks depending on the active blocks and their comparisons. Persistence of only the selected flag on protected successes suffices.

## Consequences at two thirds

Take $`L=3`$, so $`1/H_L=6/11`$. For example choose $`\rho=1/200`$, $`r=\lfloor c n^{1/9}\rfloor`$ and $`R=2400(r+1)`$. Then $`m=6(1+R+R^2)`$, $`8m\le n`$ eventually and $`u/r\to2`$. In (4) the winner term tends to zero, the last term tends to $`12/2400`$ and the pool term tends to an absolute constant times $`c^9`$. Fix $`c\gt 0`$ small enough that $`\delta\le1/40`$ eventually. Since $`m=O(n^{2/9})`$, choose a fixed $`c'\gt 0`$ small enough that the last term of (8) is at most $`1/40`$ whenever $`a(D)\le c'n^{7/3}`$. These choices precede the draw of the circuit.

Such circuits have success at most $`6/11+1/20\lt 3/5`$ on $`\mathcal D`$. Let $`\theta`$ be the probability of drawing any other circuit. Averaging the pointwise success condition over $`\mathcal D`$ and using independence of the circuit draw gives

```math
\frac23\le (1-\theta)\frac35+\theta,\qquad \theta\ge\frac16 . \qquad (9)
```

This also rules out a logarithmic **expected maximum** of the cone counts over the random draws. No independence between outputs or gates is used.

## Other success levels

For any fixed $`p\gt 0`$ take fixed $`L\ge2`$ with $`1/H_L\lt p`$. With no over-budget flags, choose $`\rho`$ small, then $`R=C(r+1)`$ with a sufficiently large integer $C$. Take $`r=\lfloor c n^{1/(4L-3)}\rfloor`$ with $`c\gt 0`$ sufficiently small. The pool term is $`O_L(C^{4(L-1)}c^{4L-3})`$ asymptotically, the final error tends to $`12/C`$, and the winner term tends to zero. This excludes every subpolynomial cap at fixed pointwise success.

In particular, for $`r=O(\log n)`$ one gets worst-input success at most $`O(1/\log\log n)`$. For large $n$ take

```math
L=\left\lfloor\frac{\ln n}{20\ln\ln n}\right\rfloor,\qquad
R=\lceil(\ln n)^2\rceil,\qquad \rho=1/\ln n .
```

Then $`m\le n^{1/10+o(1)}`$, $`u=O(\ln n)`$, and the sum of winner probabilities is at most $`L(3R)2^{1-3R}`$ since $`s\,2^{1-s}`$ decreases for $`s\ge2`$. The errors in (4) are $`O(1/\ln n)`$ and $`H_L=\Theta(\ln\ln n)`$.

Conversely a simple zero-cost control for this **cone count** attains $`1/H_{n+A_n}`$ on every tournament. Sample a subset of all the labels by the harmonic rule on $`n+A_n`$ elements. Output the bare validity conjunction at each sampled label and zero otherwise. The valid set is nonempty, since a tournament without a cyclic triple is transitive. Exactly one valid label is sampled with the claimed probability. The total DAG uses $`O(n^3)`$ gates including input complements. Outputting **all** bare tests instead gives certain coverage with the same cost and fails uniqueness, for example on a winner above a triangle. A stronger [weighted sampling construction](weights.md) gives $`\Omega(1/\log\log n)`$ on every input with the same zero cone charge. It uses polynomial total size and matches the order of the upper bound.

The proof uses no hypothesis from the earlier uniform-error signed identity candidate. Its subject is an input-independent randomized law of many-output circuits. There is no conclusion here for single-output decision complexity or for unrestricted encodings of a selector.
