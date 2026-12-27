# Comparisons crossing a prescribed pairing

Use the [same model and notation](converse.md). For each fixed integer $`b\ge1`$ we will attain a leading coefficient at most $`1+1/b`$ using only comparisons within blocks of size $b$ and singleton reads. We take length to infinity at fixed slack and block size, then decrease slack. The unrestricted bound follows by taking the infimum over these constants.

## A test for one block

Join the $b$ positions and one known zero by the complete graph. An edge to zero means a singleton read, so every measurement is legal. Query each of the $`M=b(b+1)/2`$ edges once per round in fixed order. At the end of each round compare likelihoods of the $`2^b`$ possible block words. Stop at the first round $`\tau`$ when one word leads **every** rival by at least

```math
D=\left\lceil\log_3\!\left(\frac{16\cdot 2^b}{\eta}\right)\right\rceil
```

in base-three log likelihood. Use that word as the private estimate. This finite comparison costs only the reads. For a fixed truth and a fixed wrong winner, each of its terminal prefixes has probability under the truth at most $`3^{-D}`$ times its probability under that winner. The terminal prefixes are disjoint. Summing and then taking a union over wrong winners bounds block error by $`(2^b-1)3^{-D}\le\eta/16`$.

An alternative changing $s$ of the physical bits changes the replies' noiseless values on exactly the edges crossing its cut. Even the simultaneous flip of the entire block is separated, by the edges to zero. The number of changed measurements per round is

```math
k=s(b+1-s)=b+(s-1)(b-s)\ge b \qquad (1\le s\le b).
```

Generate the fixed rounds indefinitely for analysis. At round $r$ the lead of truth over this alternative is the sum of $rk$ independent signs, each with mean $1/2$. If the test is still running, some such lead is below $D$. For any fixed $`\epsilon\gt0`$ and $`r\ge 2(1+\epsilon)D/b`$, Hoeffding and a union bound give

```math
\Pr(\tau\gt r)\le (2^b-1) \exp\!\left(-\frac{\epsilon^2 rb}{8(1+\epsilon)^2}\right).
```

Indeed the shortfall from the mean is at least $`rk\epsilon/(2(1+\epsilon))`$. Thus the test ends almost surely, the variance is finite at fixed parameters, and summing the tail gives

```math
\limsup_{\eta\downarrow0}\frac{\mu_b}{L}\le\frac{2M}{b}=b+1, \qquad \mu_b=\max_{x\in\{0,1\}^b}\mathbb E_x[M\tau] . \qquad (6)
```

Here $`D=L+O_b(1)`$ and we send $`\epsilon`$ down to zero after taking the upper limit. Independence between the leads of different alternatives was never used.

## A hard cap and one report

Split the transformed word (defined below) into $`n=\lfloor m/b\rfloor`$ full blocks and $`u=m-bn`$ leftover positions. Use the size-one test independently for each leftover. Set the **global** maximum to

```math
T=\lceil n\mu_b+u\mu_1+m\rceil .
```

Finite upper approximations to the means within one read, obtained by summing the explicit tail after any large finite prefix, work equally well. For any transformed word the uncapped total has mean at most $`T-m`$ and variance $`O_{b,\eta}(m)`$ by independence. Stop before any read exceeding $T$ and send a fixed valid report on timeout. By Chebyshev the timeout probability is at most $`\eta/16`$ for sufficiently large $m$, uniformly in the transformed word. On the uncapped experiment each position has error at most $`\eta/16`$ in the private estimate. These are per-position bounds. We need no event on which all blocks are correct.

Take $`p=1/3-\eta/4`$ and $`j=\lfloor mp\rfloor`$. Cover the entire binary cube by balls of radius $j$ with at most

```math
K=\left\lceil (m+1)2^m/\binom{m}{j}\right\rceil
```

centers. Independent uniform centers miss each point with probability at most $`e^{-(m+1)}`$, so a fixed covering exists. By the binomial estimate $`\log_2 K\le m(1-H_2(p))+O(\log m)`$. The derivative of $`H_2`$ is at most two between $p$ and $1/3$, leaving at least $`m\eta/2`$ bits before rounding and overhead. Thus $`\lceil\log_2 K\rceil\le q`$ eventually. On success send only a fixed-width index of a covering center for the private estimate. Use the same length on timeout. The graph is fixed in the transformed coordinates. The reader receives no test decisions, durations, set of errors or separate failure flag.

For each physical word first apply a public uniform permutation of the coordinates and an independent uniform XOR mask. Read transformed coordinates by asking the corresponding original query and correcting the response by the known mask bit or mask parity. This preserves independent noise. Use a fixed internal protocol in the transformed coordinates and undo the transform at decoding. For each fixed input and index the transformed word is uniform independently of the image of the index, which is itself uniform. Thus each pointwise error is bounded by the expected fraction of mismatches. By the covering guarantee, the private estimates on the uncapped paths and the timeout bound this is at most

```math
p+\eta/16+\eta/16=1/3-\eta/8 .
```

If only a fixed finite number of fair coin flips is allowed, round the permutation law to a dyadic distribution within total variation $`\eta/16`$. The remaining margin suffices. All paths obey the same report and read caps.

## Order of limits and the comparison

Let $`T_m(\eta)`$ be the minimum cap and $`t(\eta)=\lim_{m\to\infty}T_m(\eta)/m`$. This limit exists for every slack considered. Costs are finite for all sufficiently large lengths by the construction. Concatenating two independent protocols adds their caps, the floor budgets fit, and each question uses the corresponding fixed substring. For any feasible tile size, repeat it leaving a remainder in a fixed finite interval of feasible lengths. Dividing by $m$ and taking the infimum over tile sizes proves the assertion. The same reasoning works on multiples of a fixed block size with comparisons restricted to the prescribed blocks.

At each fixed $b$ the asymptotic cost per position is at most $`\mu_b/b+1`$ using the displayed cap. For disjoint pairs this gives coefficient at most $3/2$, strictly below the fixed two-measurement coefficient $14/9$. For every fixed odd size $b$ the [orientation bound](converse.md#what-stays-expensive-in-fixed-blocks) gives equality in the leading coefficient $`1+1/b`$. Size five already gives $`6/5\lt23/18`$, beating even the lower bound for the disjoint model with both singletons. For a restriction to a prescribed partition the physical relabelling can permute equal blocks and positions within each block, still acting transitively when $b$ divides $m$.

For unrestricted pair reads take the infimum over fixed $b$ in (6) after the two limits. Together with (5) this proves

```math
\boxed{\displaystyle\lim_{\eta\downarrow0}\lim_{m\to\infty} \frac{T_m(\eta)}{m\log_3(1/\eta)}=1.}
```

The order of decisions matters. If the observer already knows the index, one read of that position and one report bit give error $1/4$ whenever $`q\ge1`$. With zero reads the same distribution would have to answer both possible bit values.
