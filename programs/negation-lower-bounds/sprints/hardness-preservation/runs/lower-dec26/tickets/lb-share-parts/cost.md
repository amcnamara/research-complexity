# The averaged label entropy passes at every bias

Use the [common mixture](mixture.md). Write $`h(Z)`$ for the rejection probability of its graph vote on the labeled missing graph $Z$, averaging both the designated class and the threshold. Let $`q\in(0,1)`$ be any common zero probability. Denote one branch failure probability by $z$, the graph failure probability by $`C=\mathbb E h(Z)`$ and $`D_0=2z(1-z)`$. The averaged conditional rejection probability of the whole output is
```math
U(Z)=z^2+D_0 h(Z).
```
Put $`H(v)=v\ln(1/v)`$, $`H(0)=0`$. Let $`G_T=2z'(z(1-C)+(1-z)C)`$ be the target tree pivotal sum, where the prime differentiates the branch bias. Then, uniformly for all interior biases for sufficiently large lengths,
```math
\mathbb E H(U(Z))\le q\ln(1/q)G_T. \qquad (14)
```
This is the **averaged** label inequality that a deterministic count rule would have to satisfy. It is stronger than first applying isoperimetry to each randomly chosen rule and then averaging the bounds, because $H$ is concave. The conclusion addresses this comparison only.

## 1. Loss on the selected class

Write $`S=|Z|`$. For $`p_s\ge e^{-2L}`$,
```math
\mathbb E[H(h(Z))\mid S=s]=O_D(p_s). \qquad (15)
```
For $`p_s\ge A/2`$ this is immediate, so take $`p_s\lt A/2`$. At fixed remainder count the upper quantile $f$ in (13) has mean $`r_s=(p_s-B)/A`$ under $`P_h`$, bounded below by $`e^{-2L}`$ eventually. Its threshold index $k$ is at most $`2h/D`$, since the moment bound in (12) gives exponentially small upper tail beyond this point, with $D$ fixed and $`h=\Theta(w)`$. The ratio
```math
\frac{P_h(k+1)}{P_h(k)}
=\frac{(N-k)(h-k)}{(k+1)(M-N-h+k+1)}
```
is bounded below by a positive constant there. Thus the full mass at the possibly fractional point is $`O(r_s)`$, since the next point is included fully. In particular $`\mathbb E_h H(f)=O(r_s)`$. In this region the average over the classes has the form $`h(Z)=B+\sum_i(A/D)f_i`$. Use subadditivity of $H$ on sums in the unit interval and $`H(cv)=cH(v)+vH(c)`$. The floor contributes $`H(B)=3Le^{-3L}=o(p_s)`$, proving (15). In this calculation the subscript $h$ of $`P_h`$ counts the missing edges outside the remainder.

For $`0\lt p_s\lt e^{-2L}`$ Jensen gives the bound $`H(p_s)\le2L e^{-2L}`$, and a nonzero layer requires $`S\ge w/3`$. Consequently
```math
\mathbb E H(h(Z))\le O_D(C)+2L e^{-2L}\Pr(S\ge w/3). \qquad (16)
```

## 2. A spare term from the branches

For $`q\le32/w`$, write $`M_0=t\ln(1/q)`$. Uniformly there,
```math
q\ln(1/q)z'/z\ge M_0-o(1),\qquad
\ln(1/z)\le M_0-(j-2)\ln 2+o(1). \qquad (17)
```
For the first inequality, an increasing event of minimum weight $k$ on $n$ bits, with probability $`P(v)`$ at bias $v$, satisfies
```math
vP'(v)/P(v)\ge k(1-v)^n .
```
Indeed the sum of $`v^{|W|}`$ over its minimal winning sets $W$ bounds $P$ above. The disjoint words with exactly those sets each have at least $k$ downward pivots, and contribute at least $`k(1-v)^n`$ times the same sum to $`vP'`$. Apply this first to a seed, of failure probability $y$ and minimum weight $b$, then to the branch as a function of its $`2^j-1`$ seed failures, of minimum weight $j$. The two relative derivatives multiply. We have $`y\le(mq)^b`$ by choosing $b$ zeros and $`b=\Omega(\sqrt m)`$ by disjoint translates of the identity witness. Thus $`M_0(mq+2^j y)=o(1)`$ uniformly, since $`q^a\ln(1/q)`$ for $`a\ge1`$ is increasing throughout this interval for large $w$.

For the second inequality, at least $`2^{j-2}`$ distinct sets of $j$ seed failures force branch failure. Descend either child with the fresh seed at each higher majority and take two prescribed seeds of the last triple. Exact occurrence of these sets and no other seed failures gives $`z\ge2^{j-2} y^j(1-y)^{2^j}`$ with $`y\ge q^b`$. Also $`z M_0=o(1)`$ uniformly, since a failure needs at least one failing seed.

The last error in (16) is $`o(z)`$ here. For $`q\ge w^{-3/2}`$ use $`z\ge q^t\ge e^{-3L/2}`$. For smaller $q$ use the binomial subset bound $`\Pr(S\ge w/3)\le (2ewq)^{\lceil w/3\rceil}`$, which is $`o(q^t)`$ uniformly.

By subadditivity and (16),
```math
\mathbb E H(U)\le 2z^2\ln(1/z)+D_0 C\ln(1/D_0)+D_0\mathbb E H(h(Z))
\le 2z(z+C)(\ln(1/z)+O_D(1)).
```
On the other hand the right side of (14) is at least $`2z(z+C)(M_0-o(1))`$ since $`z(1-C)+(1-z)C=z+C-2zC`$ and $`zM_0=o(1)`$. The growing term in (17) proves (14).

## 3. All larger biases

Put $`U_0=z^2`$ and $`U_1=2z-z^2`$. An entropy bound for mixing the two gives
```math
\mathbb E H(U)\le (1-C)H(U_0)+C H(U_1)+H(C)+H(1-C).
```
Indeed apply subadditivity to $`(1-h)U_0+hU_1`$, then Jensen to the mixture terms. The standard biased inequality $`q\ln(1/q)z'\ge H(z)`$ yields the needed $`H(U_0)`$ exactly after multiplying by $`2z`$. At the other endpoint it gives the additional margin
```math
2(1-z)H(z)-H(2z-z^2)\ge z^2(1-z)^2/2.
```
To verify it, put $`v=1-z`$ and expand $`H(1-v)=v-\sum_{k\ge2} v^k/(k(k-1))`$. The difference on the left is $`v^2\sum_{k\ge2}(1-v^{k-1})^2/(k(k-1))`$. Keep just the first term.

For $`q\ge32/w`$ the union bound over possible cliques gives $`1-C\le2^w(1-q)^e`$ with $`e=\binom{\lceil w/2\rceil}2`$. Thus $`C\to1`$ uniformly. The binary entropy error is $`O(\sqrt{1-C})=o(z^2(1-z)^2)`$, using $`z\ge q^t`$, $`1-z\ge(1-q)^{jm}`$ by forcing an accepting path, and
```math
2^{w/2}(w/32)^{2t}(1-32/w)^{e/2-2jm}=o(1).
```
This proves (14) throughout the other range.

## 4. Resources and limitation

In the notation of [the count-vector test](directions.md), division of (14) by $R$ gives exactly its tree entropy upper bound for the averaged table, since every graph having the same count vector has the same $U$. This holds even though the entropy is taken **after** averaging. Thus matching all the numerical pins together with this necessary label entropy inequality at all biases does not by itself contradict the possibility of a fixed number of classes.

For each fixed draw the graph rule has a single positive circuit of size $`O(Q^3)`$. Precompute every threshold on each of the three disjoint groups consisting of the designated class, all other large classes together and the remainder. A prefix recurrence costs $`O(Q^2)`$ binary gates. For each accepting triple of counts take the AND of its three lower bounds and OR these terms. Order makes this exact, and there are at most $`(Q+1)^3`$ triples. Exchange AND and OR to dualize back to ones. With the original tree votes, a direct positive upper bound per draw is $`O(Q^3+2^j m 2^m)`$ using a seed truth table, with unrestricted reuse of intermediate values. This upper bound is not polynomial in the length. It makes no assertion of optimality. Only graph cost is guaranteed polynomial by this implementation. Each physical binary AND or OR is charged once, with free constants, wires and fan-out. No negations are needed for a fixed draw.

The independent draw is extra randomness. The observation constraints for the assigned problem are integer equalities on one exact output. The mixture provides equalities of averages, with no method here to implement that averaging by one Boolean output on the same cube.
