# How many sampled odd witnesses reveal enough coordinates?

**SUPPORT · circuit · candidate hand theorem.** At the assigned dimensions the worst-case number of independent witnesses needed for inverse polynomial advantage, **ignoring the size of the readout**, is

```math
 \Theta(P/\log_2 P).
```

Even an arbitrary joint monotone function of all the exposed bits can fail below this scale. Neither individual overlap counts nor a separate response for each sample is required. For the law giving the lower bound, a linear number of binary gates suffices at this scale. The universal upper bound is about information. Pricing the readout on every law is a separate problem.

## Experiment

Keep the [complementary test at `fbb8ebc3faa931178eea409e656ea0255df6c483`](https://github.com/amcnamara/research-complexity/blob/fbb8ebc3faa931178eea409e656ea0255df6c483/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-basis-gap/duality.md). Put $`P=16v`$, $`g=\lceil\log_2\log_2 P\rceil`$, $`d=g+1`$, $`H=3P+2d+1`$, $`q=2H+d-1`$. In a binary matrix $`[A\mid F\mid t]`$ of full row rank $`H+d`$ and twice as many columns the rows are mutually orthogonal, including self-pairings. The last $`d+1`$ columns are independent. Treat $F$ as both its $d$ columns and their span. A positive $X$ consists of $H$ variable columns forming a basis with $F$, with a representation of $t$ using $X$ alone. Write $`Z_X\subseteq X`$ for its unique expression. The negative paired with $X$ is its complement on the $q$ variable positions. Since the row space equals the kernel, two expressions with $t$ adjoined are orthogonal. Thus $`|Z_X\cap Z_Y|`$ is odd for every two positive words, even equal ones.

For a law $`\mu`$ on those positives, the score is

```math
 \Delta_\mu(T)=\mathbb E_{X\sim\mu}\big[T(X)-T(\bar X)\big].
```

Take $s$ independent samples from $`\mu`$ before the fresh input, and expose $`U=\bigcup_{i=1}^s Z_{X_i}`$. Allow an arbitrary monotone circuit reading **every labelled input bit in** $U$. Its design may know the matrix, the law, the full samples and their expressions. The only restriction is which fresh bits it can read. This includes arbitrary adaptive manipulation of all overlap information inside $U$, including bits revealed by cancellations among expressions. In the lower bound even the choice of the samples can be optimized over the support. There is no sample generation oracle in a circuit. All choices can be fixed nonuniformly. Binary AND and OR gates are charged once including all shared computations, with constants, inputs, wires, reuse and depth free. No input complements are supplied.

## Exposure upper bound for all laws

Let $`p(S)=\Pr[Z_X\subseteq S]`$. For any $`0\lt\delta\lt1`$ and $`s\ge1`$,

```math
 \Pr\left[p(U)\lt(\delta\,2^{-q})^{1/s}\right]\le\delta . \qquad (1)
```

Indeed for a fixed prospective union $S$ all samples must be contained there, of probability $`p(S)^s`$. Sum over at most $`2^q`$ possible sets. This is the standard finite-class consistency argument with the exact power retained, as in [Shalev-Shwartz and Ben-David, Understanding Machine Learning, Section 2.3, equations (2.7)–(2.8)](https://moodle2.units.it/pluginfile.php/757668/mod_resource/content/1/Shalev-Shwartz%20and%20Ben-David%20-%20Understanding%20Machine%20Learning.pdf#page=37).

Take the OR of conjunctions over all distinct law-supported expressions contained in $U$. No negative can contain even one of these expressions, by odd intersection. Every fresh positive with expression in $U$ passes. In fact two positive expressions with one contained in the other must coincide by independence. Consequently this test has score $`p(U)`$. It costs at most $`\sum_Z |Z|-1`$ binary gates for a nonempty list, taking each conjunction once, or zero for the empty case. The list may be exponential. At $`s=\lceil(q+1)/\log_2 P\rceil`$ and $`\delta=1/2`$ the score is at least $`1/P`$ with probability at least one half.

## An admissible law with scattered relevant positions

Choose integers $`m,K\ge1`$ with $`3mK\le P`$. We first build the independent-set instance at parameter $`h=P`$ of the [parent reduction](https://github.com/amcnamara/research-complexity/blob/fbb8ebc3faa931178eea409e656ea0255df6c483/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-basis-gap/dense.md#two-independent-sets). For each of $m$ groups and each of $K$ locations within it use three coordinate vectors $`u_{ij},v_{ij},w_{ij}`$. Use one further direction $`\theta`$, $g$ dummy directions $`f_a`$ and $`P-3mK`$ filler directions. The target and designated columns are

```math
 t=\sum_{ij}u_{ij},\qquad F=\{t+\theta,f_1,\ldots,f_g\}.
```

At each location give three **pairs** of variable positions, labelled

```math
 (u_{ij},u_{ij}+v_{ij}),\qquad
 (v_{ij},v_{ij}+w_{ij}),\qquad
 (w_{ij},w_{ij}+\theta).
```

Use each filler direction twice and each dummy direction once as variable columns. This gives $`2P+g`$ positions. In particular $`F,t`$ are independent and the matrix has full row rank $`P+d`$.

Let $`J_i`$ be independent uniform addresses in $`[K]`$, $`c_{ij}=[j=J_i]`$ and $`b_{ij}`$ independent fair bits, independent of the addresses. Use $`W`$ for the word selecting **one** position per pair according to $`c_{ij},b_{ij},c_{ij}`$, respectively, where one selects the second position. Select one fixed occurrence of each filler direction. Leave the $g$ dummy columns low. Define

```math
 z=\sum_i b_{i,J_i}\pmod 2 .
```

The $P$ selected columns are independent by successive pivots. In the combination matching the ordinary coordinates of $t$ the coefficients on the three selected positions at a location are exactly $`1,c_{ij},c_{ij}b_{ij}`$. Thus their sum with those coefficients is $`t+z\theta`$.

* At $`z=0`$ the selected columns span a complement to $F$ containing $t$. Among the middle pairs its target expression uses just the chosen position at $`J_i`$ in each group.
* At $`z=1`$ also enable the $g$ dummy columns, obtaining $Y$. It is independent and spans a hyperplane through $F$ missing $t$. Its normal with value one at $`\theta`$ has values $`c_{ij},c_{ij}b_{ij},c_{ij}b_{ij}`$ on $`w_{ij},v_{ij},u_{ij}`$, respectively, and zero on fillers and dummies. It takes value one at $t$. On each middle pair its values are zero on the chosen position and $`c_{ij}`$ on the other.

Apply the [orthogonal augmentation](https://github.com/amcnamara/research-complexity/blob/fbb8ebc3faa931178eea409e656ea0255df6c483/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-basis-gap/duality.md#extending-arbitrary-lists-by-fixed-positions). To recall its exact effect, for the full matrix $G$ before augmentation of rank $`r=P+d`$, put $`[G\mid G\mid0]`$ in the top rows, append bottom rows lifting an orthonormal basis of the orthogonal quotient of these rows, then append $`2r+1`$ identity pivots on the bottom rows. The copied block and single zero-top column are low and the pivots are high in the substitution $E$. Contraction of the pivots gives back the original columns. The variable basis parameter becomes $`P+2r+1=H`$. Use the fair mixture

```math
 \mu:\quad E(W)\text{ conditional on }z=0,\qquad
 \overline{E(Y)}\text{ conditional on }z=1.
```

Both cases are positive. In the first, the expression on original positions is unchanged. In the second, extend the indicated normal by zeros on bottom rows. Its row combination vanishes on $`E(Y)`$ and $F$ and takes value one at $t$. It is in the kernel by self-orthogonality. Removing the target position therefore gives precisely the expression on $`\overline{E(Y)}`$. **Every supported witness sees exactly one middle position per group**, at its own address. The added variable positions are fixed on each of the two orientations.

## Lower bound even with unrestricted processing of the exposure

Allow as extra inputs every position **except** the original middle pairs. Suppose that in group $i$ the test also sees either or both positions of the middle pair at each address in a fixed set $`S_i`$. Then

```math
 \Delta_\mu(T)\le\prod_i\frac{|S_i|}{K}. \qquad (2)
```

For the proof, on the unconditioned random data let $`D_0=T(E(W))`$ and $`D_1=T(\overline{E(W)})`$. Write $`\mathbb E_z`$ for conditioning on parity. Since $`W\subseteq Y`$ on odd parity, monotonicity gives

```math
 \Delta_\mu(T)\le\tfrac12\left(
 \mathbb E_0 D_0-\mathbb E_1 D_0+
 \mathbb E_1 D_1-\mathbb E_0 D_1\right).
```

The address law is unchanged by either conditioning. Unless every $`J_i\in S_i`$, flip one unseen addressed bit. This pairs opposite parities without changing a single observed bit in either evaluation. On the remaining addresses each difference is at most one. This proves (2), requiring monotonicity only for the dummy changes.

Any union of $s$ supported witnesses has $`|S_i|\le s`$. The bound applies to the **entire** computation on that union, including all shared subcircuits. Take $`K=2s`$, $`m=\lfloor P/(6s)\rfloor`$ for $`1\le s\le P/6`$. Even with all the extra positions its score is at most $`2^{-\lfloor P/(6s)\rfloor}`$. Together with (1), this gives the order $`2^{-\Theta(P/s)}`$ for the worst optimal exposure score in this range. In particular no $`s=o(P/\log P)`$ can guarantee inverse polynomial advantage, at any gate price. For a single sequence of laws with the same threshold take $`m=\lceil\log_2 P\rceil`$ and $`K=\lfloor P/(3m)\rfloor`$. Then $`(s/K)^m=P^{-\omega(1)}`$ whenever $`s=o(K)`$.

The sample count is a restriction on information available about the **fresh** input. A test that reads all raw variables can identify addresses from the fresh word itself. A choice of which witnesses to request based on these addresses is outside (2).

## Linear monotone size on this same adverse law

Use $`m=\lceil\log_2 P\rceil`$ and $`K=\lfloor P/(3m)\rfloor`$. A sample of the first orientation, $`E(W)`$ with even parity, exposes the second position of the first pair at its addressed location in every group, and the first position at all other locations. It also exposes the corresponding selected position of the middle pair at the address. For group $i$ keep the addresses $`C_i`$ where **both** middle choices are exposed by first-orientation samples. At a fixed group, address and middle choice, the probability a single draw supplies this evidence is $`1/(4K)`$. Indeed on at least two groups, conditioning on even parity preserves each individual addressed bit's fair marginal.

If $`|C_i|\lt K/2`$, at least $`\lceil K/2\rceil`$ addresses each miss a specified choice. There are at most $`3^K`$ ways to prescribe these addresses and missed choices. A single draw has probability at least $`1/8`$ of hitting some such prescription, because within one group the prescribed hits are disjoint. Thus after $`s=32K`$ independent samples the chance of any deficient group is at most

```math
 m\,3^K(7/8)^{32K}=o(1).
```

Fix samples with $`|C_i|\ge K/2`$ everywhere, at least three for large orders. On each retained address both positions of the **first** pair are exposed too, because samples exist at two different addresses. We can compute the following by positive gates alone.

1. In one group inspect the first-pair choices at three distinct retained addresses. On ordinary words at least two first positions are present and at most one second. On complemented words the roles reverse. Use two separate two-of-three tests, each at most five gates, to signal the orientation.
2. For the ordinary orientation use the second position of the first pair as address indicator, and the two middle positions as the zero and one indicators. For the complemented orientation interchange both pairs' roles internally. For each group and each bit value OR, over its retained addresses, the AND of the address indicator and the indicated middle bit. For the correct orientation this supplies both signs of the addressed bit if present, and two zeros otherwise. This costs at most $`4\sum_i |C_i|`$ gates per orientation.
3. Accumulate both parity signs by sum of products, two ANDs and one OR per sign per step. A missing group annihilates both outputs. Select even for the ordinary orientation, odd for the complemented orientation. Conjoin the respective flags and OR the two answers.

The price for the entire single output is at most

```math
 8mK+12(m-1)+13=O(P).
```

All signs used above are distinct exposed positive bits or charged gate outputs. The test never accepts a paired negative. Its advantage is $`\big(\prod_i |C_i|\big)/K^m\ge 2^{-m}\ge 1/(2P)`$. Thus it attains $`\sigma=1,\eta=1`$ on this law and uses only the sampled union. With all raw bits take all addresses for an exact answer on the support. The family therefore witnesses the exposure threshold without implying any lower bound on unrestricted joint test size.
