# At high rates direct responses without observations admit bounded lotteries

**VALUE · j20-value-plain · 20 December 2026 · scoped result.** Based on `4eeaa91c1`. For one consistent word without observations, fixed extra TV gives a support bound independent of alphabets at all sufficiently high rates. This includes the case of two fixed positions whenever a strategy of this form already works at the announced-pair price. It does **not** yet cover arbitrary joint decoding on the two selected records.

## Statement

Use [the consistent-word price (1)–(2)](j20-value-word.md) at `b15f44e97` with constant observation and baseline, any fixed $`k\ge1`$, finite state and report alphabets and target rows $`C_x`$. Alice sends one fixed-length message before any query, with unlimited shared and private coins. Bob precomputes a word. Test the joint law at any $k$ distinct positions in TV to the independent target, worst over inputs and positions, after all randomization. The limiting tolerance is $e$. Logs are binary.

Suppose at **each** full-support prior a lottery of channels $`P_{b,x}`$ with weights $`w_b`$ independent of the state has per-branch cost $`I(X;Z\mid b)\le R`$ with $`Z\sim P_{b,X}`$ and

```math
\max_{x_1,\dots,x_k}
\mathrm{TV}\left(\sum_b w_b\bigotimes_i P_{b,x_i},
                   \bigotimes_i C_{x_i}\right)\le e . \qquad (1)
```

This holds at the word price, since the local channel can output its answer directly. For $`0\lt\delta\lt1`$ let

```math
t=\delta/(8k),\qquad J=\lceil4/t^3\rceil,\qquad
H=\max\{1,(2+\log(J/t))/t\}.
```

**If $`R\ge H`$, then (1) holds with tolerance $`e+\delta`$ at the same cap with at most**

```math
1+\left((J+2)(1+\lceil(J+2)/t\rceil)^{J+2}\right)^k \qquad (2)
```

**branches, allowing redesign.** The bound concerns the lottery in the characterization, independently of the number of seed bits used for coding.

[The earlier list result](../information-dec20/i20-value-slack-lists.md) at `5a91e0659` required each row to have a bounded number of possible labels. [Paired recommendations](j20-value-recommendations.md) at `4e8cb61a1` allowed hidden labels under a useful-mass condition. Neither condition is used below. [Lipton and Young v1, Theorem 2](https://arxiv.org/pdf/cs/0205035v1#page=2) gives sampling with dependence on the number of opponent strategies. Here the number of state tuples and TV events is unrestricted.

## One reference measure for two different purposes

Fix a work prior $`\pi`$ of full support. Obtain a lottery with cap $R$ at $`\pi`$, tolerance $`e+kt`$, and a reference distribution $r$ with

```math
D\left(\sum_b w_b P_{b,x}\ \middle\Vert\ r\right)\le(R+1)/t \quad\text{for every }x . \qquad (3)
```

Indeed use [the mixed-prior argument](../information-dec20/i20-value-slack-capacity.md) at `254092d4d`. For arbitrary test prior $`\lambda`$, start at $`\nu=(1-t)\pi+t\lambda`$. Replace each output independently with probability $t$ by a fixed constant. This costs at most $kt$ in TV. Prior concavity of mutual information and data processing with the replacement flag give per-branch cost at most $R$ at $`\pi`$. At $`\nu`$ the new cap is also at most $R$. With reference the mixed output marginal at $`\nu`$, the mean row divergence of the mixed channel at $`\lambda`$ is at most $`R/t`$ by convexity and $`\nu\ge t\lambda`$. This strategy and reference work within the strict larger bound of (3) in a neighborhood of $`\lambda`$. All divergences are finite by full support. Take a finite subcover and use finite minimax against the states to mix the strategies with worst-state **average** divergence at most $`(R+1)/t`$. Mix the references with the same weights and use joint convexity. Retain the full branch index for (1).

Now use just one law

```math
q=\tfrac12 r+\tfrac12\sum_x\pi(x)C_x .
```

Discard letters null under $q$, also null for all used channels. For every state and letter put $`a(x,z)=\log\max\{1,C_x(z)/q(z)\}`$. Two estimates hold.

1. The probability of $`a(x,Z)\gt JtR`$ under the mixed original row from (3) is at most $t$ **at every state**. The $q$ mass of that event is at most $`2^{-JtR}`$. The binary divergence bound and $`q\ge r/2`$ give probability at most $`((R+1)/t+2)/(JtR)\le t`$.
2. In **each branch** the expected $a$ at prior $`\pi`$ is at most $`R+\log 3`$. Indeed for each fixed $z$,

```math
\sum_x\pi(x)2^{a(x,z)}
\le1+\sum_x\pi(x) C_x(z)/q(z)\le3 .
```

Compare the posterior of $X$ given $z$ in the branch with the normalized tilt of $`\pi`$ by $`2^{a(x,z)}`$. Nonnegative divergence gives posterior mean at most the posterior divergence to $`\pi`$ plus $`\log 3`$. Now average over letters. This is the variational inequality used for [the weak-signal comparison](../information-dec20/i20-value-relative.md) at `4148b2148`, here applied to an unbounded label score. The two halves of $q$ respectively control rare states and the cost paid after changing labels.

## Replace labels by finitely many cost levels

At state $x$ separately give letters with $`C_x(z)=0`$ a null slot, and those above the cutoff a tail slot. For the rest take the smallest $`j\in\{1,\ldots,J\}`$ with $`a(x,z)\le jtR`$. Write $`c_x`$ for the target slot law and $`p_{b,x}`$ for the branch slot law. Applying this deterministic map at each state preserves the error bound $`e+kt`$ by contraction. Charge slot $j$ the amount $`jtR`$ and both special slots zero. The second estimate gives branch mean charge at most $`R+\log 3+tR`$.

Group the states by rounding each of the $`J+2`$ target probabilities down on mesh $`t/(J+2)`$. There are at most $`G=(1+\lceil(J+2)/t\rceil)^{J+2}`$ groups, of TV diameter at most $t$. In each branch replace the slot row by its $`\pi`$-conditional average within the group. This preserves branch mean charge exactly. For any tuple these new product laws are averages over independently chosen states within each group, even for a repeated state or group. The target product changes by at most $kt$, so the mixed slot error is at most $`e+2kt`$. Mixed tail probability stays at most $t$ at each state.

Keep the full mixed table of slot probabilities on ordered group tuples, using Carathéodory on at most $`(G(J+2))^k`$ entries. This gives (2). Each retained branch still meets its mean charge bound. Marginalization preserves the mixed tail probabilities as well.

## Draw actual letters

In a retained branch at a given state, sample the new slot. For ordinary $j$ with $`c_x(j)\ge t/J`$ draw a fresh letter from $`C_x`$ conditional on slot $j$. Otherwise draw from $q$. The slot-to-letter rule depends on the true state, which is available at the **encoder** in the one-site channel. Bob receives the resulting answer in the direct-response model.

For each fixed tuple the overlap from all good slot tuples is preserved, by the common conditional product laws and disjoint supports. The loss on tail slots is at most $kt$ by supply. The loss on small ordinary slots is at most $kt$ by demand, and null slots have zero demand. Thus the error is at most $`e+4kt`$. A good conditional letter row has density relative to $q$ bounded by $`2^{jtR}J/t`$. Convexity and the branch mean charge bound give

```math
I_\pi(X;Z\mid b)\le\sum_x\pi(x)D(P^{\rm new}_{b,x}\Vert q)
\le R+\log 3+tR+\log(J/t)\le (1+2t)R .
```

Independently replace each output by a constant with probability $`2t`$. The branch cost is now at most $R$ by disclosing the flag. The extra error is at most $`2kt`$, proving (2) with room in the tolerance.

## Scope and checks

The charge here is for one definite local answer. A joint decoder could choose different useful outputs from the same record as the other record varies. Paying independently for all those outputs could multiply the cost. At small $R$ even the overhead for lifting one slot is too large for this proof. The [hidden observation obstruction](j20-value.md) at `25f91fea0` lies outside the theorem. There a branch can have low **conditional** information cost even when an actual answer has very large unconditional information.

Run `python3.13 -B metrics/information-dec20b/j20-value-plain-direct.py` for [rational checks](j20-value-plain-direct.py) of 180 posterior normalizations, 270 pooled masses and 750 pair comparisons with deliberately coarse bins and the actual error allowances. [Lean](j20-value-plain-direct.lean) checks `normalization`, `pooling` and `payment` in pinned project Mathlib with `--trust=0 -DwarningAsError=true`. The printed axioms are `propext`, `Classical.choice` and `Quot.sound`. Information inequalities, minimax, regrouping of tests and the asymptotic application remain hand arguments. This is author evidence with no claim of priority.
