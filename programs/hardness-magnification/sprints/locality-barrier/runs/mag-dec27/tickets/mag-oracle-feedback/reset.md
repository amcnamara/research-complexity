# One recorded bit even when a fresh input can be erased

**ORACLE · locality · candidate.** Use the [exact projection task](../mag-oracle-incidence/incidence.md) at $`N=2^n`$, $`s=n^2`$, $`B=2^m=\Theta(n^4\log n)`$, $L=N/B$, $`t=\lfloor s/32\rfloor`$ and $T=Lt$. Logs are binary. The inner circuit pays one for each binary AND, binary OR, NOT and constant. Inputs, fan-out and output designation are free. A block word is live if it is the projection of some accepted table onto the block of addresses with its given prefix. The outer circuit decides exact MCSP and has fixed local lists on every input, identifying each live word or absence, of total width $d=o(N)$. In particular the observations together are injective on the product of live sets. The witnesses for different blocks can differ.

Count each physical ordinary binary gate once, allowing arbitrary truth tables and free fan-out. The question has $`S\le2N+o(N)`$, $Q$ arbitrary one-bit gates of arity $O(B)$, nesting $`O(n/\log n)`$ and $O(QB)$ query pins. The following test gives

```math
 Q=\Omega(T\log\log n)
 \qquad (1)
```

if a positive fraction of the inputs belong to the configurations below. There is **no ancestry bound**, even through formal answers. The test itself uses only recovery and permits arbitrary query arity, fan-out and nesting. It does not sum costs over blocks or charge a reused gate per invocation.

## Where the ordinary simulation stops

Cut the inputs of all queries and regard the answers as formal sources. Attach separate sinks to the observations and keep their ordinary ancestors. Follow the [single-exit compression](../../reports/2026-12-27-085444-reuse.md#count-the-places-where-information-can-branch) of the supervisor at `9595e720bf8442041afebf4a21374a16e0298b76`, based on [Zhang v1, Section 4.1](https://zenodo.org/records/25438060/files/paper_cc_journal_zenodo.pdf#page=8). Keep branching vertices with at least two exits and the sinks. A raw input is private to the first such vertex it reaches, possibly itself. An exit goes to the next kept vertex. Count multiplicity. Single-exit gates between vertices are included in the functions at their destinations. Thus with answers fixed an owner with one private input computes

```math
 y_i=F_i(x_i,u_i),
 \qquad (2)
```

where $`x_i`$ is that raw input and $`u_i`$ comprises earlier values and any answers used on the way in. No other kept function uses $`x_i`$ directly. Signs can be absorbed in the functions. The supervisor's unrestricted count, using [CHARGE's pairing](../mag-charge-hybrid/pairs.md), implies that a putative bounded ratio forces $N-o(N)$ owners with one private input and exactly two exits. Below we assume the specified configurations directly.

Consider distinct owners $i,r,h$ with one private input each. The only two exits of $i$ go to $r$ and $h$. Write the incoming arguments there as $`(y_i,w_r)`$ and $`(y_i,w_h)`$. Call the exit to $r$ additive if, for some arbitrary function $G_r$,

```math
 F_r(x_r,y_i,w_r)=G_r(x_r\oplus y_i,w_r).
 \qquad (3)
```

This identity concerns the designated occurrence. The other arguments can include values computed along paths from the other exit. In particular $`G_r`$ may itself erase the XOR. Take the identity on all argument settings. Use either of the following tests.

1. **Both exits additive.** Require (3) also at $h$. There is no condition on $`F_i`$.
2. **One additive exit and a conditional erasure.** Require (3) at $r$. For every setting $u$ of $`u_i`$, either $`F_i(0,u)\ne F_i(1,u)`$, or their common value $c$ satisfies

```math
 F_h(0,c,w)=F_h(1,c,w)\quad\text{for every }w .
 \qquad (4)
```

In particular any owner reversible in its private bit qualifies for the second test given one additive exit and a second exit to a different owner with a private bit. The other exit can be fully nonlinear. The condition on $h$ in (4) asks only for erasure of its **private bit**. Its output need not be a constant.

**Claim.** If there are $`\alpha N`$ vertex-disjoint such triples for fixed $`\alpha\gt0`$, then (1) holds. Interleaving and paths between different triples are allowed. If a linear number of distinct sources qualify with both destinations of bounded compressed indegree then greedy packing suffices. Each vertex occurs as source at most once and as destination at most its indegree times in that family.

## A change chosen before seeing any answers

Assign to each triple an independent bit $a$ in one raw position, called the head. Two other positions are both set to a bit $z$ that will be sparsely varied. Other raw inputs can be fixed arbitrarily for the simulation. Select any subfamily of triples in advance. For **every** fixed formal answer string, one additional bit per selected triple determines all observations jointly, as follows.

* In test 1 set $`x_i=a`$ and $`x_r=x_h=z`$. Record $`y_i\oplus z`$. Skip the output of $i$ in the simulation. The record gives the first argument of each successor's function in (3).
* In test 2 set $`x_h=a`$ and $`x_i=x_r=z`$. When the simulation reaches $i$, it knows all of $`u_i`$. It can determine whether the two values of $`F_i`$ agree before needing either private bit.
  * If they differ, $`y_i=z\oplus F_i(0,u_i)`$. The first argument in (3) is now $`F_i(0,u_i)`$. Record the **output at** $h$ and use it at that vertex.
  * If they agree, the output of $i$ is known. Record $z$ instead. This permits evaluation at $r$. At $h$ use (4), substituting zero for $a$.

To check the induction, process kept vertices in topological order. An omitted source output is needed only on its two designated exits. At either destination the above rule either supplies the output, supplies the XOR in (3), or permits ordinary evaluation with its known private bit or the dummy from (4). Other predecessor arguments have already been computed since a skipped source cannot have a third exit and triples are disjoint. No ordering of $r$ versus $h$ is required. Even the meaning of a recorded bit can depend on earlier reconstructed wires. There is no branch flag to send.

The answer string itself costs $Q$ bits. Record the **true** answers of each input and use the simulation with that string. Its correctness does not require a change of the raw input to preserve those answers. A query can inspect all three private bits or directly read a skipped value. That is precisely where the ordinary two-exit induction would fail if queries were reattached without recording their answers.

## Sampling two sparse partners per head

We extend the [one-partner slice count](../mag-charge-hybrid/pairs.md#making-one-endpoint-fully-variable) at `0345c16cba57bc4415808b39d9eb3345cea0df74`. Let $H$ be the largest power of two at most $`s\log s/128`$. In each block independently permute the suffixes by a uniform invertible affine permutation and take the inverse image of the first $H$ positions. Keep triples with head on its block's slice. Each triple survives with probability $p=H/B$. Distinct survivals have nonpositive covariance, by uniformity on ordered pairs of distinct positions within each block and independence across blocks.

For each block $b$ let $`X_b`$ count surviving triples with **either** partner there, counting just once if both are there. Before sampling at most $B$ triples touch that block as partners. Thus $`\mu_b=\mathbb E X_b\le H`$ and $`\mathrm{Var}(X_b)\le H`$. Delete all triples touching any block as partners with $X_b\gt 2H$. The expected number lost is at most

```math
 \sum_b \mathbb E[X_b\mathbf 1_{X_b\gt 2H}]
 \le \sum_b \frac{2}{H}\mathbb E[(X_b-\mu_b)^2]\le 2L,
 \qquad (5)
```

since $`x\gt 2H`$ implies $`x-\mu_b\gt x/2`$. Fix a choice with $`P\ge\alpha LH-2L=\Omega(LH)`$ remaining triples. Each block sees at most $2H$ partner triples. A partner on a slice is permitted.

Give all $P$ heads arbitrary bits. Choose the $z$ bits independently with probability $`q=t/(16H)`$ of one. The number of ones has mean $Pq=\Omega(T)$ and exceeds $Pq/2$ with probability tending to one by the variance bound. In any block the count $Z_b$ of activated partner triples has $`\mathbb E 2^{Z_b}\le\exp(2Hq)`$. The probability any count exceeds $t/2$ is at most $`L\exp(t/8)2^{-t/2}=o(1)`$. Hence some family of at least $`q^{-Pq/2}/2`$ activation vectors obeys both bounds, by the maximum probability of one such vector. At most $t$ partner positions are one in each block.

All inputs are live blockwise, setting other positions to zero. For completeness, in a block ignore the prefix. Compute the affine permutation and slice predicate for $`O(m^2)`$ paid gates. Store the head bits on the slice with zeros in the other entries. Split the $H$ entries into chunks of length $w$ equal to the largest power of two at most $`\lfloor\log n\rfloor`$. Generate chunk indicators by shared prefix conjunctions for at most $2H/w+O(m)$ gates. Group these indicators by their entire $w$-bit contents, using at most $H/w$ OR gates. OR the groups for each desired bit and select the bit by the within-chunk address for $O(n\log n)$ further gates since $2^w\le n$. Mask by the slice predicate. Separately test the at most $t$ active partner addresses by splitting the original suffix into at most five chunks of width at most $`\lfloor\log n\rfloor`$, sharing equality indicators at $O(n)$ cost, and using at most $5t+1$ more gates. OR both results. The total is at most

```math
 3H/w+5t+O(m^2+n\log n)\le n^2 .
 \qquad (6)
```

The heads and all partner positions are disjoint. Thus these choices give distinct raw words. By recovery and the simulation,

```math
 2^{P+Q}\ge 2^P q^{-Pq/2}/2,
 \qquad Q\ge(Pq/2)\log(16H/t)-1=\Omega_\alpha(T\log\log n).
 \qquad (7)
```

This proves (1). The slice pays for the full bit at each triple. Keeping both partner occurrences under the block cap is necessary even if the two exits go to distant blocks.

## Long dependencies and the first sign failure

For example, start with two seeds and repeat

```math
 y_j=(x_j\oplus y_{j-1})\land y_{j-2}.
 \qquad (8)
```

Each interior state has two exits, one additive and one controlling. A failure of reversibility gives zero, erasing the fresh input two steps later. Every interior triple away from the ends qualifies for test 2, including with arbitrary starting states obtained from answers. Fixed-length end effects can be discarded. This recurrence uses two gates per step and one fresh input. Almost every reused nonlinear output has growing raw ancestry on a long chain. Thus the obstruction applies far outside the bounded-ancestry test, even with the same source participating indirectly in both successor computations. Additional ordinary and query processing of a boundary is allowed subject to the two exits at the selected vertices and the original observation requirement.

Replacing the last argument in (8) by $`\neg y_{j-2}`$ makes the default zero **enable** its successor. For instance if $`y_{i-2}=1`$ and $`y_{i-1}=0`$, then $y_i=0$, $y_{i+1}=z$ and $`y_{i+2}=a\oplus z`$ under test 2. There are four different successor pairs. This refutes the local one-bit simulation on those arguments. It does not yet establish that the four patterns survive a longer segment, or that a bounded-ratio circuit recovers the lists.

The comparison is to the [incidence upper bound](../mag-oracle-incidence/incidence.md), independently [checked](../mag-check-projection/review.md) at `a77fab2752678eaed3272ccf2134feeaa545c504`. That construction has $`S\le2N+O(N/D)`$ and $`Q=O(T\log D)`$ for any integer $`D\to\infty`$ up to $`\sqrt n`$, with the required query prices and exact decision. Its ordinary forest has no linear packing as above. Equation (1) is conditional on the extra configuration, and is stronger in order than needed there. The [decision-only bound](../../reports/2026-12-27-083944-decision.md) does not supply the lists. There is no conclusion here for arbitrary two-exit sharing without the local identities.
