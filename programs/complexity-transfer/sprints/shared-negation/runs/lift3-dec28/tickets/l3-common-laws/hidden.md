# When individually cheap law pairs are incompatible

**PRODUCT · circuit · candidate restriction.** For the [same middle problem](host.md#exact-supplier-at-the-prescribed-scale) we construct many law pairs on **one fixed admissible** $`[B\mid t]`$. Each pair has a positive $`O(M^3)`$ perfect test using one omitted block of $`g-1`$ positions. At growing width, a producer exposing only polynomially many answers of that type can require a private circuit of size $`\Omega(M)`$, even when given the block at design time. With a small linear raw observation budget, the number of such common answers needed has logarithm $`\Theta(g\log_2 M)`$. The lower estimate also covers larger weighted adaptive omissions and arbitrary partial computations satisfying a reversal condition. The [common construction](laws.md) is unrestricted in the information carried by its labels. This test explains why a menu of exterior guards alone behaves differently.

## The common matrix and the laws

Use the exact $`M,m,g`$ of the host note and put $`k=g-1`$. Fix a large constant $`C_1\ge 16`$, $`r=\lceil C_1\log_2 M\rceil`$, $`K=M/2`$, $`w=M-K-g`$ and $`N=2M-K-g`$. The first $K$ columns are units of a top coordinate space. The next $g$ have independent fair top parts and zero bottom parts. All these $`K+g`$ columns will always be present under the laws. Use $N$ independent fair columns in the full space as a pool and an independent fair mark.

Except with exponentially small probability this meets all global hypotheses. At most $`2^{M/3}`$ support patterns have weight at most $`M/32`$. Each possible nonzero dependence other than among units costs at most $`2^{-K}`$ by the top parts. For each nonzero row combination its values on the pool and mark are independent fair bits, so the row exception including loss of rank is at most $`2^{m+M/3-N-1}`$. For any subset ignore at most $g$ special nonunit columns and quotient its $i$ units. On the other $j$ columns we have a fair $`(m-i)\times j`$ rectangle including the mark if selected. A loss above $`\lceil3\sqrt M\rceil`$ anywhere costs at most $`4\cdot 2^{2M+1-\lceil3\sqrt M\rceil^2}`$ by the kernel-subspace union bound. This suffices even with the ignored columns.

Choose disjoint pool sets $`A,S`$ uniformly of sizes $`k,w-r`$. Require the bottom vectors of $`S,A,t`$ together independent. Quotient the bottom space by the vectors in $S$, leaving dimension $`D_1=r+3g`$. The pool $`U_0`$ outside $`S,A`$ has size $`M+r-k`$. Choose independent uniform $r$-subsets $`I,J`$ there subject to the following separate conditions in this quotient.

* $I$ is independent and **all** its vectors sum to the marked vector.
* $J$ together with the mark and $A$ is independent.

We also require the good-pair conditions on $`(A,S)`$ below, imposed before these draws. Put $`X=S\cup I`$ and $`Y=S\cup A\cup J`$ in pool notation, always inserting the $`K+g`$ fixed positions in a full mask. They have weights $`M,M+k`$, both nullities exactly $g$, and opposite answers. Conditional on the block $A$, their marginal laws are the two laws for that block. All but a vanishing fraction of blocks occur. The two overall marginals also give a single mixed pair of laws. We will retain the coupling through $`A,S`$ only as an analysis tool.

**If the block is known before the producer.** Erase its positions and test weight of the remainder. Return zero below $M$, one above, and actual span on the remainder at equality. This is a positive circuit. At equality a threshold at $M$ on all other remaining entries supplies each opposite value flag. Each signed gate in ordinary binary row reduction can be replaced by its pair of truth tables. One fixed implementation updates a full array at each pivot, selecting the first available row by prefix flags and eliminating the pivot by row additions, in $`O(M^2)`$ binary operations per column. Guard the equality calculation with the two positive weight thresholds as in [the earlier one-step test](../l3-distinguishing-span/compression.md#a-diagnostic-at-one-step). This gives $`O(M^3)`$ gates. The success is unchanged, deletion preserves failure, and both remaining weights equal $M$. No promise at the smaller nullity after deletion is needed.

## Relative uniformity at a fixed block and base

Here are the good-pair conditions and their simultaneous meaning. Conditional on the independent vectors $`S,A,t`$, initially leave the rest of the matrix random. The independence requirement itself fails with probability at most $`2^{k+1-D_1}`$. For either side let $p$ be the chance that a fixed $r$-set satisfies its condition. The two respective values obey

```math
 \begin{aligned}
  p_X &= 2^{-D_1}\prod_{i=0}^{r-2}(1-2^{1+i-D_1})
                       \ge 2^{-D_1-1},\\[0pt]
  p_Y &= \prod_{i=0}^{r-1}(1-2^{1+k+i-D_1})\ge 1/2 .
 \end{aligned}
```

For $X$ require the first $`r-1`$ vectors independent with the mark, then the last one is prescribed. Every proper subset of a successful set is independent with the mark, since the representation by all $r$ independent vectors is unique.

Let $`t_0=\lfloor r/1024\rfloor`$. For any fixed $`H\subseteq U_0`$ of size at most $`t_0`$, write $`Z_H`$ for the fraction of $r$-sets containing $H$ that meet the condition. Then

```math
                    \mathbb E (Z_H/p-1)^2\le 2^{-r/3}                 \qquad (17)
```

eventually. Indeed, draw two sets independently among those containing $H$. For overlap $`l\le r/2`$, first expose the shared positions. They must be independent with the mark on the success side, and with the mark and $A$ on the failure side. This event has probability $`\theta\ge1-2^{l+k+1-D_1}`$. Given it, each completion has conditional probability $`p/\theta`$ by invariance under changes of basis fixing the required distinguished vectors. The disjoint remainders are independent. Thus the relative second moment is $`1/\theta`$ on this choice of sets. An overlap above $`r/2`$ requires at least $`\lfloor r/3\rfloor`$ additional coincidences. Its probability is at most $`2^r(r/(|U_0|-t_0))^{\lfloor r/3\rfloor}`$. Even multiplied by $`p^{-2}\le2^{2D_1+2}`$ this is $`2^{-\Omega(r\log M)}`$. This proves (17) even for the rare success.

Write $`P_0`$ for the uniform $r$-set law and $`P_1`$ for its conditioning after the matrix has been fixed. Require for both signs

```math
          \sum_{|H|\le t_0}2^{|H|}P_0[H\subseteq I]\,|Z_H/p-1|
                            \le 2^{-r/10},                             \qquad (18)
```

using a generic fresh set $I$ in this display. The weights sum to $`\sum_{i=0}^{t_0}2^i\binom ri\le 2^{r/40}`$ eventually. By (17), Cauchy-Schwarz and Markov, failure costs $`2^{-\Omega(r)}`$. Thus after fixing a typical admissible matrix, independence and (18) hold on a $`1-2^{-\Omega(r)}`$ fraction of pairs $`(A,S)`$, by another application of Markov. Fix such a matrix and sample uniformly from just these good pairs. Their empty terms give $`Z_\varnothing\ge p/2`$. Normalization gives for each sign

```math
    \sum_{|H|\le t_0}2^{|H|}
      \left|P_1[H\subseteq I]-P_0[H\subseteq I]\right|
       \le 2(1+2^{r/40})2^{-r/10}\le 2^{-r/16}.                        \qquad (19)
```

Importantly there is **no** further exceptional pair in the support of the experiment.

For any good pair, (19) permits every adaptive tree of $`J_*=\lfloor M/2^{20}\rfloor`$ raw probes on $`U_0`$, with transcript error $`2^{-\Omega(r)}`$ against the uniform law. Here is the [multiplicity argument](../l3-distinguishing-span/linear.md#how-many-times-does-a-set-occur) at this smaller $r$. Pad to distinct probes. Put $`q_0=\lfloor t_0/2\rfloor`$, $`p_0=r/|U_0|`$ so $`J_*p_0\le q_0/100`$ eventually. Reaching the $`q_0`$-th one has ordinary probability at most $`\binom{J_*}{q_0}p_0^{q_0}`$. Under conditioning add (19), since the positions of these ones determine the whole path up to that response by simulation. On each shorter-positive transcript with ones $`B_0`$ and zeros $`E_0`$ use inclusion-exclusion for the zeros through order $`q_0-1`$, with remainder bounded by the order $`q_0`$ sum. A set $`H=B_0\cup C`$ with $`C\subseteq E_0`$ occurs at most $`2^{|H|}`$ times. Specifying $`B_0\subseteq H`$ determines the path and then $C$. Thus all discrepancies in the sums and remainder bounds cost (19). Twice the ordinary remainder costs at most $`2\exp(J_*p_0)(eJ_*p_0/q_0)^{q_0}=2^{-\Omega(r)}`$. This proves the assertion uniformly, including for a tree that knows the base, block and matrix.

## A lower bound on advance choices

Fix $`h_0`$ common Boolean signals $`H_i(T)`$ on this matrix before knowing the block $A$. Allow arbitrary internal computation and sharing. For each signal let two rules, reading respectively the whole $X$ alone or the whole $Y$ alone, assign position loads in $`[0,1]`$ of total at most $Q$ on each side. They may depend on the matrix and the **entire family** of laws. Require that whenever this signal is one on $X$ and zero on $Y$ in the experiment, its combined loads on $`Y\setminus X`$ total at least $`b_0`$. The rules may be different for all signals. No block or base is supplied to the rules. Take $`b_0`$ a fixed positive fraction of $k$ or $k$ itself.

After learning $A$, use **any** receiver $`G_A(T,z)`$ increasing separately in the mask and the vector of signals, with the following raw budget. For every fixed $z$ and $S$ it can be evaluated on the two ordinary fresh slices by a tree of depth $`J_*`$ on pool entries, allowed even to know $`A,S`$. It suffices to allow separate trees on the two slices since monotonicity on the raw mask is still required. In particular all positive private circuits with fewer than $`J_*`$ binary gates qualify. There are at most one more distinct source wires than gates in a connected binary output cone. There is no common constraint on how the different receivers are selected.

Put $`j=\lfloor b_0/4\rfloor\ge 1`$. The advantage averaged over blocks, **even maximizing separately for each block**, is at most

```math
     4h_0\left(\frac{32 Q(r+k)}{b_0 M}\right)^{j/2}
                  + 2^{-\Omega(r)} .                                 \qquad (20)
```

In particular the same bound holds for the single mixed law pair with one receiver. The error outside the first term is independent of $`h_0`$.

### Why one endpoint cannot predict the block cheaply

We first bound reversals for a fixed signal over the whole experiment. Given a fixed admissible matrix, compare the joint law to the reference law on uniform disjoint $`A,S`$ with independent uniform $`I,J`$ in $`U_0`$. Good pairs have relative density at most two. On each good pair the failure conditioning has density at most four by (18) and $`p_Y\ge 1/2`$. The success conditioning can be rare. It costs at most $`2/p_X`$ times the indicator of the success event. That event depends on $`S,I`$ and the matrix **only**, since the mark and independence test use no block.

* For loads chosen at $X$, dominate by $`16/p_X`$ times the reference measure restricted to the success event. Conditional on $`S,I`$ in that reference measure, $A$ is uniform outside $`S,I`$ and $J$ is uniform outside $`S,A`$. For any $j$ distinct positions of $`Y\setminus X`$ requested in advance, partition them according to whether they land in $A$ or $J$. A specified $i$-tuple for $A$ costs at most $`(k/M)^i`$ because $`N-|S|-r=M`$. Given such a block the other positions for $J$ cost at most $`(r/M)^{j-i}`$. Summing gives $`((r+k)/M)^j`$. Positions outside the pool or in $X$ can simply be dropped from the loads. To integrate this estimate one must control the total reference mass of success. For the fixed matrix this mass is at most $`2p_X`$ by the extra typicality argument just below.
* For loads chosen at $Y$, integrate out $I$ in the actual experiment first. Its conditional probability sums to one. The remaining law of $`A,S,J`$ is dominated by eight times the reference one. Given $Y$ under that reference law, $`Y\setminus S`$ in the pool is uniform of size $`r+k`$ within the $`w+k`$ enabled pool positions. Enlarge $`Y\setminus X`$ to these positions. Any $j$ prescribed distinct hits cost at most $`((r+k)/(w+k))^j\le(3(r+k)/M)^j`$.

**Extra typicality for the first dominance.** The possible loss on the success side would matter if we merely discarded all bad pairs for free and then multiplied their probability by $`1/p_X`$. Here one can impose an extra condition on the fixed matrix. Define success in the reference experiment to require $S$ independent with the mark in the bottom space as well as the fresh condition. Conditional on these base vectors its expected fraction over the remaining random columns is exactly $`p_X`$. Consequently the total unconditional reference mass has expectation at most $`p_X`$. Markov gives the additional condition of mass at most $`2p_X`$ with probability at least $`1/2`$. Intersect with the earlier typicality and global events to choose one matrix. All successes on our good pairs satisfy this definition. This is an existence argument. It has no factor depending on the number of banks.

For either load vector sum the products of weights on ordered distinct $j$-tuples hit. A load of at least $`b_0/2`$ leaves at least $`b_0/4`$ after any $`j-1`$ choices, hence gives product sum at least $`(b_0/4)^j`$. By the two estimates and $`\sum c_i\le Q`$ the reversal probability is bounded by

```math
      32\left(\frac{4Q(r+k)}{b_0 M}\right)^j+
       8\left(\frac{12Q(r+k)}{b_0 M}\right)^j .                        \qquad (21)
```

For $`j\ge 1`$ this is at most $`16(32Q(r+k)/(b_0M))^j`$.

### Freezing after the block is known

Conditional on $`A,S`$ the two masks are independent. Let $`p_i`$ be the probability $`H_i(X)=1`$ and $`q_i`$ the probability $`H_i(Y)=0`$ there. Freeze the signal to one if $`p_i\ge q_i`$, otherwise to zero. The two adverse changes have combined probability $`\min(p_i,q_i)\le\sqrt{p_i q_i}`$. Applying the union bound and monotonicity in the signals, then averaging and using Cauchy-Schwarz, charges at most the sum of square roots of (21). This step is valid for every receiver chosen **after** learning $A$. There is no independence across signal wires.

At the frozen vector replace each fresh law by its ordinary law using (19) and the transcript bound. Under the ordinary laws use identical $r$ fresh positions on both sides. The failure mask has the additional set $A$, so monotonicity on raw permissions gives nonpositive advantage there. This proves (20). The uniformity of the frozen comparison is important. Taking a union over all candidate private receivers would give a different cost.

## Consequences

For an arbitrary set $E$ of at most $Q$ positions clip an answer using a threshold $a$ on $`|T\setminus E|`$. Require zero below $`a-l`$ and one at or above $a$, allowing arbitrary answers on the $l$ intermediate weights. A reversal requires at least $`k-l+1`$ positions of $`Y\setminus X`$ in $E$. This includes the block-specific perfect test with $`l=1`$ and $`a=M+1`$. The proof also allows adaptive weighted charges on interacting partial computations, for example the [maximum of records with positively witnessed terms](../l3-distinguishing-span/dispersion.md#examples-and-scales) at `78af04988c394aacc113a1a3e5aae390815cff9f`. A winning record on $Y$ assigns each term's weight to each member of one forcing set. Every lost term loses at least one such member. Sums of these charges at each position must obey the cap and total. This condition tests only reversals, allowing unrestricted dependence on all raw bits within the guard.

Fix any desired inverse power accuracy $`M^{-a_0}`$ and choose $`C_1`$ sufficiently large for the last term of (20) to be $`o(M^{-a_0})`$. Then for $`Q=k`$, $`b_0=k`$, any fixed polynomial bank fails to achieve this advantage on most blocks as $g$ grows. In fact to cover all blocks even at this advantage requires

```math
                 \log_2 h_0\ge \Omega(g\log_2 M)
```

by (20), since $`r+k=O(\log M)`$ and $`j=\Theta(g)`$. Conversely a test per block gives $`\log_2 h_0\le\log_2\binom Nk=O(g\log_2 M)`$. If one first receives advice choosing a polynomial bank, take the union over all advices. Thus the same order of **bits** is necessary and sufficient for this kind of selection. These are logarithms of counts of distinct exposed signals. Each distinct nonconstant signal in a physical bank requires its own gate output or an input. The statement does not charge each signal for a disjoint full private calculation.

At $`g=\Theta(\ell)`$ the exclusion in (20) even permits $`Q=\epsilon M`$ for a sufficiently small fixed $`\epsilon\gt0`$ depending on the degree, the required inverse power and the fixed width fraction. For slower divergence one may take $Q$ up to $`b_0 M\, 2^{-C_2\ell/g}/(32(r+k))`$ with large enough fixed $`C_2`$, still $`M^{1-o(1)}`$. For each such polynomial bank most blocks require at least $`J_*=\Omega(M)`$ private binary gates for that advantage. One may take $`a_0=2`$ to include the earlier target $`1/(Mg^{1/3})`$ and of course constant advantage. This holds for every growing admissible width at all sufficiently large orders. The block-specific cubic test remains available. The obstruction constrains the **exposed information** and raw bypass. It gives no such lower bound when a positive circuit shares unguarded partial image data, or when a private calculation can read all raw bits.
