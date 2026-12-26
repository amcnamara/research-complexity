# Tests of the hypotheses and the order of revelation

[Independent check code](check.py) · [Argument being tested](proof.md)

## Fixed topology versus a topology chosen from the control

Take $`W=2`$ and let a fair control bit choose the matching $`12,34`$ or $`13,24`$. Under either choice, generate one independent fair bit per pair and copy it to both leaves. The following exact calculations give a test with **both gaps positive**.

Across any nontrivial split the squared operator norm of the target square-root matrix is $`2^{-b}`$ for $b$ separated pairs, by the tensor product of normalized diagonal matrices and unsplit unit vectors. A singleton split always has $`b=1`$. A two-versus-two split puts both pairs together for at most one control. Thus the largest mean squared norm is $`(1+1/4)/2=5/8`$.

Remove the output leg from a rooted tree and suppress degree-two vertices. The four leaves force a two-versus-two edge. In the original tree cut on its corresponding path, keeping the output on whichever side contains it. When both pairs cross, the squared affinity is at most $`2/4`$ by the amplitude rank bound. To see that tracing the terminal leg is allowed here, put it on the column side of the flattened amplitude $F$. In the projection argument replace the scalar phase by the unit vector along $`F_{ij,*}`$, zero for a zero vector. The resulting block matrix with entries $`B_{ij}F_{ij,*}/\|F_{ij,*}\|_2`$ on nonzero blocks still has operator norm at most $`\|B\|_{\rm op}`$, by Cauchy–Schwarz against each block of a test vector.

Hence every fixed rooted tree has mean squared optimal affinity at most $`(1+1/2)/2=3/4`$. This is attained on the tree pairing the first matching. For the matching that fits, generate its two independent copies exactly. For the other, pin one pair to zero and retain the other fair pair by routing one bit on its connecting path. This is the target conditioned on an event of probability one half. Thus $`\alpha=\ln(8/5)`$ and $`\beta=\ln(4/3)`$ work, even allowing the optimal entries to vary with the control.

If the control could choose the topology inside a term, the correct matching could be used every time. With the true fair control distribution this would give affinity one even for a single copy and one term. The prohibited change replaces the maximum of the averages by an average of maxima. Merely changing the candidate control marginal on a fixed topology cannot have that effect, by [Prefix.control](Prefix.lean).

## A comb where order matters

Group six consecutive leaves into the three consecutive pairs of a comb. Carry one fair bit between positions one and three and a fresh fair bit between four and six, fixing positions two and five at zero. The amplitude has modulus one half on these four words and zero elsewhere. Local phases can be arbitrary products of phases of the two bits. This is a width-two scalar train, hence a width-two comb by attaching the physical variables via identity tensors.

Exposing the middle pair first gives a flattening of rank **four** because the middle bits have four distinct orthogonal exterior records. The argument that a single bond separates this pair from both other pairs would fail. With the last pair exposed first, its flattening has rank two and each slice fixing the last pair leaves middle rank at most two. This tests the proposed factorization of the actual amplitude. It gives no lower bound against redesigning a rooted probability law for that marginal.

The exhaustive test uses all plane full binary shapes on two through eight ordered leaves and all set partitions of those leaves with no singleton, allowing unequal group sizes as a geometric stress test. For every mark it checks the cone after prefix restriction, then counts all choices of one child edge per mark. All 330,018 shape and grouping combinations and 948,946 cut choices pass. Separate 24-leaf tests force all twelve marks on a comb and just one mark for pairs crossing the root.

## Phases, thresholds and mixtures

On $d$ letters put $`u_j=e^{2\pi\mathrm{i}j/d}`$ and $`F_{ij}=(u_i+u_j)/(d\sqrt2)`$. This unit amplitude has rank two. For the uniform equality target, squared affinity is $`2/d`$, exactly the projection bound. Numerical ranks of the modulus are $`5,7,11,17`$ at the corresponding sizes. Using the rank of the modulus in place of the complex rank loses the estimate.

For two leaves carrying a uniform duplicated $d$-ary symbol, the parameters $`\alpha=\ln d`$ and $`\beta=\ln(d/W)`$ work when $`W\lt d`$. The rank argument with the output on one side applies to the leaf cut, and restriction to $W$ letters attains the bound. Restrict each of $s$ copies this way and use disjoint letter sets on the first copy for different terms. Each term is uniform on a set of target mass $`p=(W/d)^s`$, and each admits a width-$W$ tree joining the independent pairs by scalar edges. For term weights $`w_j`$ the overlap and squared affinity are respectively

```math
 1-\mathrm{TV}=\sum_j\min(p,w_j),\qquad
 A^2=p\left(\sum_j\sqrt{w_j}\right)^2 .
```

Equal weights attain the mixture factor relative to the individual squared affinities. The script checks 48 cases with equal, uneven and zero weights at width one and at $`W=2`$, $`d\in\{255,256,257\}`$ around $`8\ln W=\alpha`$.
