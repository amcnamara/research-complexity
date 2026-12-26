# Bounding partner exchanges in a positive query

**Candidate counting lemma.** Let $Y$ be any monotone map of $n$ by $n$ boards to boards of the same shape. For a nonnegative integer $b$ assume

```math
|Y(x)\setminus x|\le b\qquad\text{for every board }x.             \qquad (1)
```

This is a pointwise cost. The location of every new cell may depend on the board. There is no circuit-size assumption. Let $`\pi`$ be a uniform permutation matrix. Count changes by the number of edges in a permutation $`\sigma`$ outside $`\pi`$. We ask whether **any** permutation contained in $`Y(\pi)`$ makes many changes. This is stronger than asking how close the nearest one must be. The estimate below is useful for $`b=o(n)`$ and even a small fixed fraction of $n$.

For $`1\le m\le b\le n/4`$ and $`0\lt\eta\lt1`$, let $E_m$ be the event that some such $`\sigma`$ makes exactly $m$ changes. Put

```math
p_\eta=\Pr[\mathrm{Bin}(n-1,\eta)\gt n/4].
```

Then

```math
\Pr[E_m]\le
\left(\frac{4b}{\eta n}\right)^m+2n\eta^{-m}p_\eta.                \qquad (2)
```

The case $`m=1`$ is impossible since a permutation cannot differ from another in just one row. For two changes, on a two by two board the constant off-diagonal permutation as $Y$ costs two additions and changes both partners of the identity. Thus a successful matching query need not retain the input permutation.

## Counting in a dense board

Fix a board $X$ of minimum degree at least $`3n/4`$ on both shores that contains some permutation. Sample uniformly among its contained permutations. If at most $`m-1`$ specified pairs have already been fixed, condition on any feasible such prescription. For a further pair $`(i,j)`$ on unused vertices the conditional probability of its inclusion is at most $`4/n`$.

Indeed, for each permitted permutation $`\rho`$ using this pair, choose an unpinned row $h$ with both $`(h,j)`$ and $`(i,\rho(h))`$ in $X$. Before removing pinned rows there are at least $`n/2`$ choices by intersecting two row sets of size at least $`3n/4`$. Thus at least $`n/4`$ choices remain, allowing $`h=i`$. Exchange the images of $i$ and $h$. The result stays permitted and determines the source and $h$, since $h$ now maps to $j$. This injection proves the conditional estimate, including when there are no sources.

It follows that any specified $m$ distinct rows map onto any specified $m$ distinct columns with probability at most $`m!(4/n)^m`$. Sum over the bijections and expose their pairs in order. Infeasible prefixes contribute zero.

## Sample the board after choosing the witness

Draw $`\pi`$ first. Keep all its pairs, and independently omit each other cell with probability $`\eta`$ to form $X$. Given $X$, the original $`\pi`$ is uniform among permutations contained in it. Indeed the likelihood for any of them is $`(1-\eta)^{|X|-n}\eta^{n^2-|X|}`$. The probability $X$ fails the degree condition is at most $`2np_\eta`$ by a union bound.

On $`E_m`$ fix a witnessing $`\sigma`$ as a function of $`\pi`$ alone. With conditional probability $`\eta^m`$ every member of $`D=\sigma\setminus\pi`$ is missing from $X$. Monotonicity and (1) then give

```math
D\subseteq Y(X)\setminus X,\qquad |Y(X)\setminus X|\le b.
```

The rows $I$ and columns $J$ used by $D$ satisfy $`\pi(I)=J`$. The common edges of the two permutations match the complementary rows onto the complementary columns. There is no requirement that the changed edges form just one cycle.

Now fix any good $X$. The set $`Y(X)\setminus X`$ is fixed too. It supplies at most $`\binom bm`$ possible $m$-edge sets $D$. Discard nonmatchings. For each remaining choice it is necessary that $`\pi(I)=J`$, which costs at most $`m!(4/n)^m`$ by the dense-board estimate. This bounds the joint event of success and all changes omitted. We do **not** assume that the permutation is still uniform after requiring a witness. Thus

```math
\eta^m\Pr[E_m]\le 2np_\eta+\binom bm m!(4/n)^m .
```

This proves (2). In a circuit, (1) is required only on actual executions. The proof evaluates one fixed query map on two ordinary inputs, $`\pi`$ and $X$, with all earlier replies recomputed at each. The bound would not follow just from (1) restricted to permutation inputs.

## Parameters used in repair

Let $`t\to\infty`$ with $`t\le n`$. Let $M$ denote the maximum possible number of changes, treating no matching as zero.

**Sublinear additions.** If $`b=o(n)`$, there are integers $`r=o(t)`$ such that

```math
\Pr[M\gt r]\le e^{-2t}                                             \qquad (3)
```

eventually, uniformly in $Y$. To see this take $`\eta=2^{-24}`$. A union over subsets gives $`p_\eta\le2^n\eta^{n/4}=2^{-5n}`$. Summed over $`m\le b`$, the exceptional-board terms of (2) total at most $`2nb\,2^{24b-5n}\le e^{-3n}`$ eventually. Put $`a=\ln(\eta n/(4\max(1,b)))`$, which tends to infinity. Choose $`r=\lceil 3t/a\rceil`$. The remaining geometric tail over $`m\gt r`$ is at most $`2e^{-3t}`$ eventually, proving (3).

**A linear allowance.** For $`b\le n/64`$ take $`\eta=1/8`$. By the exponential moment at base two, $`p_\eta\le(9/8)^n 2^{-n/4}`$. Consequently $`2nb\,8^b p_\eta\le e^{-n/60}`$ eventually, since $`\ln(9/8)-(\ln 2)/4+(\ln 8)/64\lt-1/60`$. The geometric base in (2) is at most $`1/2`$. With $`r=\lfloor t/4\rfloor`$ this gives $`\Pr[M\gt r]\le e^{-\Omega(t)}`$. This estimate will preserve the polynomial cutoff. It need not preserve the leading constant.

**Why the scale matters.** For $`b=n`$ take $Y$ constant equal to a fixed permutation. It satisfies (1). A uniform input permutation agrees in just one edge in expectation, so by Markov's inequality it changes at least $`n/2`$ partners with probability at least $`1-2/n`$. Thus (3) fails for arbitrary linear budgets even if $Y$ uses only constants. This example cannot repair the matching predicate by itself. It limits the counting lemma.
