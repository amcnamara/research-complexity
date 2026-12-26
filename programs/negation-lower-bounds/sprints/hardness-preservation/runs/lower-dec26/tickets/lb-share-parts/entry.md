# An entrywise obstruction to using the mixture literally

The [common mixture](mixture.md) passes the averaged label inequality at every bias. A deterministic match cannot even preserve the conditional tree probability it prescribes at **one** of the first rejecting graphs for all tree biases. There is also an orbit test that works after aggregating entries of an entire graph layer.

## A single entry

Use the first possible number $u$ of missing edges at which HALF-CLIQUE rejects. The [extremal count (6)–(7)](https://github.com/amcnamara/research-complexity/blob/1ecfc70aa47636039f0c2403cbb6a1db28584135/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-symmetry/ends.md) gives $`u=w/2+O(1)`$ and $`p_u=\exp(-w+o(w))`$. These graphs are complements of disjoint unions of pairs and one or two triples, using the exact balanced part sizes there. Thus $`0\lt p_u\lt B=w^{-3t}`$ eventually, so the averaged graph response on **every** labeled assignment of this size is just $`p_u`$.

Fix such an assignment. At tree bias $q$ the mixture rejection probability is
```math
U(q)=z(q)^2+2z(q)(1-z(q))p_u,
```
where $z$ is one branch failure probability. Its first nonzero coefficient at zero is at degree $`t=jb`$ and equals $`\lambda=2M p_u`$, where $M$ counts minimum branch failure words. Indeed a word with $t$ zeros contributes $`q^t(1-q)^{r/2-t}`$, and $`1\le M\le r^t=\exp(o(w))`$. Therefore $`0\lt\lambda\lt1`$. The first nonzero coefficient of a Boolean event under independent common bias must instead be a positive integer. This also violates a necessary **pointwise** entropy inequality for an increasing event. With length fixed and $`q\downarrow0`$,
```math
q\ln(1/q)U'(q)-H(U(q))=q^t(\lambda\ln\lambda+o(1))\lt0 ,
```
where $`H(v)=v\ln(1/v)`$. The derivative term here varies only the tree bias for that single fixed graph. Averaging with the common graph bias as in (14) does not imply this test.

## Aggregating over all graph labels on a pair of ranks

Switch to ones and acceptances. Put $`e=\binom{\lceil w/2\rceil}2`$, $`N=\binom w{\lceil w/2\rceil}`$, and let $`t_+`$ and $`M_+`$ be one branch's minimum accepting weight and number of such words. At tree weight $`t_+`$ and graph weight $e$, K3 has precisely $`2 M_+ N=\exp(O(w))`$ winners. This is positive and $`t_+\le jm`$. The averaged table has the same number.

In any partition with a bounded number of classes of sizes $`N_i`$, a single winning pair here forces at least
```math
\prod_i\binom{N_i}{s_i}
```
winners, where $`s_i`$ are its class counts. For classes of size $`\Theta(Q)`$ this forces $`\min(s_i,N_i-s_i)=O(w/\ln w)`$ by Stirling or the binomial product bound. Thus when all classes are linear in $Q$ apart from $`O(1)`$ positions, some subset sum of class sizes must be within $`O(w/\ln w)`$ of $e$ to match even this pair of ranks.

For two nearly equal classes no such sum exists, since $`e/Q\to1/4`$. For the partition of the common mixture the same impossibility holds for **every fixed** $D$. If $D$ is not divisible by four there is a linear gap in $Q$. If it is, the only nearby sums equal $`Q/4+O_D(1)`$, while $`|e-Q/4|=w/8+O(1)`$ by the parity cases. Thus even preserving graph averages separately at every tree weight would fail for those partitions.

In fact for nearly equal halves any actual match must move the first positive crossings to much higher tree weights. By the named graph pins, the first winning crossing total is $`e+t_+`$ with $`2eM_+N`$ oriented incidences. Both classes are larger than this total by $`\Omega(Q)`$. A crossing at this total brings its full orbit with a crossing per word. The same estimate therefore bounds **both** class counts by $`O(w/\ln w)`$, forcing tree weight at least $`e-O(w/\ln w)`$. This is compatible with the total-weight condition. The prescribed pins allow exchanges between different pairs of tree and graph weights on one diagonal. These entrywise obstructions do not settle unrestricted deterministic feasibility.
