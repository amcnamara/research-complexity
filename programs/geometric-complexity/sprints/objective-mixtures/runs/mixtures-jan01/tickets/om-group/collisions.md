# When a group can identify different columns

**GROUP · Author extension of [the encoding bound](cliques.md).** Keep the same scaled pair permutahedron in addition to an arbitrary base. Keep the tests in [equation (1)](group.md#the-test-and-its-cost), including column-dependent translations and hit-only loss bounds. Drop **all** injectivity and literal requirements. Allow every group to map its columns to words differently, even sending many columns to the same word. If the number of varying displayed positions in each group is at most $`(1+1/128)m`$, then for all sufficiently large $m$ the group count satisfies

```math
                                \log_2 L> 2^{-20}m .                  \qquad (7)
```

This rules out subexponential menus with this length cap. The rate is weaker than the injective rate and need not exhaust the reviewed grouped estimate for every exponential menu. The loss of injectivity is the only issue addressed here.

## A swap after hiding coordinates

Use base-two entropy. Let $`\mathcal A`$ be a nonempty family of $h$-subsets of $`[l]`$, $`0\lt h\lt l`$. Suppose

```math
       p=h/l,\qquad lH_2(p)-\log_2|\mathcal A|\le \Delta l.
```

Draw $B$ uniformly from it. Choose a uniform $t$-subset $T$ of $`[l]`$ independently, $`2\le t\le l`$, then distinct ordered positions $`i,z`$ uniformly in $T$. Ask whether there exists a member of $`\mathcal A`$ with **the same trace as $B$ off those two positions within $T$**, containing $i$ but missing $z$. There is no restriction outside $T$. The probability of nonexistence is at most

```math
 \frac{2\Delta l}{(l-t+1)\log_2(1/(1-p(1-p)))}.                     \qquad (8)
```

Indeed let $`E_j`$ be the average entropy of $B$ restricted to a uniform $j$-subset, with $`E_0=0`$. The increments $`e_j=E_j-E_{j-1}`$ are expected conditional entropies of a fresh bit given $`j-1`$ distinct earlier bits with indices specified. They decrease by conditioning, by coupling the fresh index to be the same and extending a random list of earlier indices. Also $`e_1\le H_2(p)`$ by concavity. Summing all deficiencies $`H_2(p)-e_j`$ gives at most $`\Delta l`$. Hence $`H_2(p)-e_t\le\Delta l/(l-t+1)`$.

Condition on the indices and the trace on $`T\setminus\{i,z\}`$. Compare the conditional law on $`(i,z)`$ with two independent bits of bias $p$. Its average relative entropy is $`2H_2(p)-(E_t-E_{t-2})`$, since both unconditional inclusion probabilities are $p$ and the average conditional entropy is the difference of the two projection entropies. If the pattern $`(1,0)`$ is missing, the relative entropy is at least $`-\log_2(1-p(1-p))`$ by restricting and normalizing the comparison law on the other patterns and dropping the remaining nonnegative divergence. This proves (8), without any independence among the bits of $B$.

## A late row with many different hit words

Suppose (7) fails. As in [the counting proof](cliques.md#using-the-lemma-on-one-order), take rows $`A=\{1\}\cup B`$ with $`h=\lfloor m/10\rfloor`$ other positions among $`l=m-1`$. One group covers a family $`\mathcal A`$ of at least $`\binom lh/L`$ such $B$. The same statement follows by averaging for a fractional cover. Since $`\log_2\binom lh\ge lH_2(h/l)-\log_2(l+1)`$ (the mode has mass at least $`1/(l+1)`$), we may take $`\Delta=2^{-19}`$ for large $m$.

Use [the group's common permutation](group.md#one-order-for-a-group) from the column $`\{1\}`$. Order the rows by the last significant pair, earliest first, ranking a row with no significant pair before the others and resolving ties arbitrarily. Call the last $`\lceil|\mathcal A|/2\rceil`$ rows late. Apply (8) with $`t=\lfloor31l/32\rfloor`$. For large $l$, $`p\ge0.098`$ and $`-\log_2(1-p(1-p))>1/8`$ since $`p\to1/10`$. The probability of nonexistence is at most $`2\cdot2^{-19}\cdot32\cdot8=1/1024`$. The event that $B$ is late and $`z\in B`$ has probability at least $`p/2\ge0.049`$, since $z$ is uniform independently of $B$. Thus there exist a late $`B_0`$, a set $T$ and a position $`z\in B_0\cap T`$ for which fewer than a $`1/50`$ fraction of the choices $`i\in T\setminus\{z\}`$ fail. This uses $`1/(1024\cdot0.049)<1/50`$.

Let $S$ be the successful $i$ outside $`B_0`$. It has size at least $`t-h-(t-1)/50`$. For each $`i\in S`$ there is a witness row in the same group whose intersection with $`S\cup\{z\}`$ is exactly $`\{i\}`$. Now use the columns

```math
                  Y=\{z\}\cup J,\qquad J\subseteq S.
```

These are all hits for $`A_0=\{1\}\cup B_0`$. Any two different $J$ are separated by a witness row at a differing bit. One target loss vanishes and the other is positive. Therefore the columns have **distinct displayed words**, no matter what the negative translations do.

## Charging the earlier half

For the row $`A_0`$ there are at least $`2^{|S|}`$ distinct hit words. With $v$ varying positions, their deficiency is at most

```math
 v-|S|\le (1/128+1/32+1/10+1/50)m+O(1) \lt 0.160m
```

eventually. Every significant pair of every row up to and including $`A_0`$ occurs with positive probability in this anchor row. Indeed its last significant pair is at least as late as theirs. The [clique lemma and its mask truncation](cliques.md#using-the-lemma-on-one-order) now bound the log width of the truncated target table of **all these earlier rows on all columns** by $`(9/4)0.160m+o(m)`$. The distinctness argument used the later rows too, but their width is not charged. The rectangle bound then gives at most $`2^{0.460m+o(m)}`$ earlier rows including the anchor. There are at least $`|\mathcal A|/2\ge2^{(H_2(1/10)-2^{-20})m-o(m)}`$, a contradiction.

No injectivity on a chosen subcube was assumed. The point $`q_{\{1\}}`$ carries the order, while the distinct columns used for counting do not contain 1. This distinction is necessary because every row in the chosen family contains 1. The argument uses only elementary entropy identities in addition to the earlier hand proof. Arbitrarily many varying positions or positive target losses on hits remain outside this argument.

**Verification.** Run `python3 -B test_collisions.py` in this directory. The [test](test_collisions.py) checks (8) after exponentiating and clearing denominators, for every nonempty family on the second layer of four and five positions and every admissible $t$. Across 1,086 families it counts 828,416 draws and checks separation on 156,288 sets of available swaps, plus the rate arithmetic. The entropy argument, choice of anchor and asymptotics have no formal or independent check here.
