# One star forest at logarithmic support

**Supervisor candidate for [reuse and obstruction](../../../../../OBLIGATIONS.md).** At main e0eab7b0245dc0f7007da7379069730883efddb1, [TABLE (26)](../tickets/sim-table-policy/larger.md) used support at least $`\lceil(\log_2 N)^5\rceil`$. I get the same conclusion with $`A\log_2 N`$ for a sufficiently large fixed coefficient. A small independent chance of sampling outside the preferred set lets the proof spend its error budget on a few groups. The result is at the **larger** rejection gap and uses the same sparse matching premise. The square-root logarithmic gap remains open.

## Quantifiers and consequence

Use labelled HALF-CLIQUE on $`V`$ vertices, $`N=\binom V2`$ edges, threshold $`\lceil V/2\rceil`$ and any integer $`N/3\le w\le 2N/3`$. For each fixed size exponent $`C\gt0`$ and tail exponent $`D\gt0`$ take $`u=\lceil c\log_2 N\rceil`$ for a sufficiently large fixed $`c`$. There are constants $`A,\kappa\gt0`$ such that for every star forest $`F`$ at every large order there is **one law** on true graphs $`Y`$ of weight $`w`$, chosen before the set and circuit, with the following property. For each fixed $`E\subseteq F`$ of size $`m\ge A\log_2 N`$ and each signed answer $`H`$ of size at most $`N^C`$ rejecting every false graph at $`w+2u`$,

```math
 \Pr_Y[\text{some genuine proof of }H(Y)=1
       \text{ requests at most }\kappa m\text{ negative labels from }E]
 \le N^{-D}. \qquad (1)
```

Use positive binary DAGs on edge and complement rails. Count AND, OR and unary NOT gates including input inversions once, with free constants, wires and fan-out. A proof keeps both inputs to each used AND and one true input to each used OR. Count distinct negative labels. No individual completeness premise is needed.

Consequently polynomially many such answers on one forest with **superlogarithmic minimum support** cannot supply a cheap winner on every low true graph. Choose $`D`$ above the list exponent and take a union bound. For full-cube answers the rejection condition is automatic. For two-layer answers the rejection gap must be chosen with the specified dependence on the size and list degrees. The [random forest calculation (25)](../tickets/sim-table-policy/reach.md#large-sets-even-with-many-alternatives) also gives [TABLE (27)](../tickets/sim-table-policy/larger.md#arbitrary-sets-and-the-remaining-range) for arbitrary sets of size at least $`8VA\log_2 N`$ after increasing $`A`$ as necessary.

For comparison assume ordinary polynomial size. On any **one** set of $`m=O(\log N)`$ labels a full-cube answer can avoid all negative requests there. Write the ordinary circuit on two rails by computing both signs per gate. For each subset of the set, pin the set to its indicator and AND the output with the positive test that the subset is present. OR over subsets. Each substituted word lies below the actual input whenever its test passes, and one equals the input. The factor $`2^m`$ and all subset tests are polynomial. The degree can grow with the support coefficient. Thus the distinction for full-cube lists at some fixed degree is logarithmic versus superlogarithmic support, subject to the stated premises.

## Common experiment

Assume [the sparse host bound and hard law](../tickets/sim-table-diffuse/obstruction.md#external-input-and-quantifiers). For fixed $`0\lt\lambda\lt1`$, use a host of side $`u`$ with $`u\lt r\le3u`$ edges. There is a law on its perfect matchings under which any positive circuit of size at most $`2^{\lambda u/2}`$ rejecting all false words accepts mass at most $`2^{-\lambda u/4}`$. This is the only hardness input.

As in [the larger-gap construction](../tickets/sim-table-policy/larger.md#the-common-reference), extend the forest first if necessary by pairing isolated vertices, so it has at least $`(V-1)/2`$ edges. Independently put each edge in the reserve with probability $`p/2`$ and in each of $`r`$ data groups with probability $`p/(2r)`$, otherwise leave it unused. Take $`p`$ a sufficiently small fixed positive constant. Over $`2pV`$ used edges, an empty group or a reserve smaller than $`3u`$ costs $`o(N^{-D})`$ by binomial tails. In failure cases use a fixed low true graph.

Use the same record placement and central pins. The linear-size counting trees, guessed matching records and used centers fit by the choice of $`p`$ since $`r^2=o(V)`$. Group $`i`$ of size $`b_i`$ has threshold $`t_i=\lfloor b_i/2\rfloor+1`$. Sample a perfect matching $`x`$ from the hard law. In each group choose $`t_i-1+x_i`$ uniform high positions independently. Set the reserve low. The number of ones pinned outside the groups and reserve is $`w-u-\sum_i(t_i-1)`$. The graph is true at weight $`w`$. This experiment uses neither $`H`$ nor $`E`$.

## A small uniform component

Choose $`0\lt\theta\lt1/2`$ with $`3H_2(\theta)\le\lambda/8`$ for binary entropy $`H_2`$. Choose $`0\lt\delta\lt\theta/16`$ and then $`0\lt\eta\lt\theta/16`$ so small that

```math
 3\big(-\log_2(1-\eta)+2\eta\log_2(1/\delta)\big)\le\lambda/16 .
```

For the comparison draw at fixed $`E`$, write $`k_i`$ for each group intersection size. Choose a uniform live position from the intersection with probability $`1-\delta`$ and from the whole group with probability $`\delta`$, using the whole group if the intersection is empty. Pin $`t_i-1`$ other positions uniformly high. Use live rails $`(x_i,0)`$. Choose $`3u`$ uniform distinct reserve positions in $`E`$ with both rails zero, using genuine rails elsewhere. Discard partitions with fewer than $`pm/4`$ eligible reserve positions. Take $`A`$ large enough that $`pm/8\ge3u`$.

As in [the mask argument](../tickets/sim-table-policy/larger.md#a-safe-circuit-for-a-fixed-actual-draw), OR copies over all masks of at most $`\theta r`$ live positions, replacing each masked pair by $`(0,1)`$. Deleting ones keeps every false old word false. The reserve raises it to weight $`w+2u`$ while dominating both supplied rails. Thus each fixed draw is safe on every false word. Its positive size is at most $`(N^C+1)2^{rH_2(\theta)}\le2^{\lambda u/2}`$ for large enough $`c`$.

## Paying for atypical groups

Let $`S_i`$ be positions with reference value $`x_i`$ and $`p_i=|S_i|/b_i\ge1/2`$. Call a group good if

```math
 k_i\ge pm/(4r),\qquad
 |S_i\cap E|\ge(1-\eta)p_i k_i .
```

Except for reference probability $`o(N^{-D})`$ at most $`2\eta r`$ groups fail, and the reserve test passes. Here are details allowing $`m`$ as small as a constant times $`\log N`$.

* The reserve fails with probability at most $`\exp(-pm/16)`$. For any $`l=\lceil\eta r\rceil`$ specified groups the total eligible count has binomial mean $`lpm/(2r)`$. Failure of the first test in all costs at most $`\exp(-lpm/(16r))`$.
* Fix the partition and matching. In a group passing the first test the eligible count of the required value is hypergeometric. The second test fails with probability at most $`\exp(-\eta^2 k_i/4)`$. Indeed for the number $`Z`$ of misses in $`k_i`$ draws, expanding $`e^{tZ}`$ in products of the miss indicators at $`t\ge0`$ bounds its mean by $`(p_i+(1-p_i)e^t)^{k_i}`$, since each joint miss probability is at most the product. Apply the binomial lower tail to hits. These failures are independent across groups. Failure on $`l`$ specified groups passing the first test costs at most $`\exp(-\eta^2 lpm/(16r))`$.

Each union costs at most $`2^r`$. Since $`r\le3u`$ one fixed $`A`$ after $`c,p,\eta,D`$ suffices.

Given the partition and matching, the group likelihood ratio of the comparison to reference word is

```math
 R_i=\delta+(1-\delta)\frac{|S_i\cap E|}{p_i k_i}
```

when $`k_i\gt0`$ and one otherwise, by counting possible live choices. It is at least $`1-\eta`$ on good groups and at least $`\delta`$ everywhere. Thus the joint density on the retained event is at least $`(1-\eta)^r\delta^{2\eta r}\ge2^{-\lambda u/16}`$. Ignoring the bad groups without the uniform component could give density zero.

For any fixed cheap proof given that word, on a good group the posterior chance of using the uniform component is $`\delta/R_i\le2\delta`$. In the preferred component the live position is uniform on $`S_i\cap E`$, of size at least $`k_i/4`$. Summing these probabilities and allowing all bad groups, the expected number of live negatives requested is at most

```math
 (2\eta+2\delta+16\kappa/p)r\le\theta r/2
```

for sufficiently small $`\kappa`$. With probability at least half a paid mask restores them all. They were zeros, so the proof loses no positive leaf. Independently the reserve avoids the proof with probability at least $`(1-8\kappa/p)^{3u}\ge2^{-\lambda u/16}`$ by decreasing $`\kappa`$. The hard-law upper bound on acceptance therefore bounds the retained cheap reference probability by $`2\cdot 2^{-\lambda u/8}`$. Choose $`\lambda c/8\gt D+1`$ as well. Adding the exceptional probabilities proves (1).

[Finite checks](forest_support.py) test the mixture posterior, likelihood ratio and subset expansion. The asymptotic argument is a hand proof. The independent check of the earlier small-gap transfer does not cover this extension. Priority open.
