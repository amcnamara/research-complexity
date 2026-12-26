# What a choice of blocks costs

Let $U$ be the fair law on $P$ independent bits, $`P=\Theta(k^2)`$, and take one fixed increasing conjunction. At a high word call a present label pivotal if deleting it breaks the conjunction. A zero certificate at the deletion is a set of absent labels whose continued absence forces a low value under every completion. One may always use the zeros in the support of a broken requirement. Conversely, to force the conjunction low one must force a member low, by testing the maximum completion. Such a certificate contains the deleted bit.

Write $`R=P/k`$ and $`D(A)=-\ln U(A)`$, with infinite deficit at zero mass. Write $E$ for the high words with at least $`P/8`$ pivotal labels.

## One partition or an indexed list

Fix constants $`C,\rho\gt0`$, $`h\ge1`$, and a partition into parts of size at most $`Ck`$. Call a high word good for the partition if at least $`\rho P`$ distinct labels have pivotal deletions with certificates meeting at most $h$ parts each. The choices of the broken requirements and certificates may all depend on the word. The following estimate uses only monotonicity.

```math
D(\text{good})\ge c_{\rho,C,h} R\ln k. \qquad (1)
```

Here is the argument extending [the length estimate (12)](https://github.com/amcnamara/research-complexity/blob/549e5a48a31a0f929469b7f3e20dc6e808f6a555/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-substitutions/single.md#short-certificates-in-blocks). Enlarge $C$ to at least one. Merge parts up to size at least $k$ and put any last short group with the preceding one. With $B$ groups the sizes $`n_i`$ lie between $k$ and $`C'k`$ for $`C'=C+2`$, and $`B\le R`$. Merging can only help.

Independently permute each group and realize its ones as a prefix of independent length $`L_i\sim\mathrm{Bin}(n_i,1/2)`$. Independently order the groups. Given any good word, the last present label of each nonempty group is uniform among its present labels. Each designated pivotal label has probability at least $`1/(C'k)`$ of being last in its group. Choose its certificate before the group order. With probability at least $`1/h`$ its group is revealed last among the groups of that certificate. Hence the expected number of such groups is at least $`\rho R/(C'h)`$.

Reveal the permutations and group order first. Predict the current length by the smallest length allowing a high completion of the revealed prefix, with automatic failure if none exists. At a counted group one step shorter makes the certificate effective. Thus the prediction is exact. For

```math
j=\lfloor\rho R/(2C'h)\rfloor
```

there are at least $j$ exact predictions with conditional probability at least $`j/B`$, by the expectation bound and the range. Under the unconditional fair experiment, however, the success chance given the past is at most $`2/\sqrt k`$ per step by the binomial maximum. Take a union bound over step sets to obtain

```math
U(\text{good})\le \frac B j\binom B j(2/\sqrt k)^j . \qquad (2)
```

This gives (1) for all sufficiently large sizes. For $`\rho\gt1`$ the event is empty.

For any list of $N$ partitions, subtract $`\ln N`$ from (1) for their union. More generally, on a subfamily $A$ choose a good partition according to **any** kernel depending on the word. Let $X$ be uniform on $A$, and $J$ the choice. Use nats. Against $U$ times the marginal law of $J$, the relative entropy of the joint law is

```math
D(A)+I(X;J)\ge c_{\rho,C,h} R\ln k. \qquad (3)
```

Indeed the joint law is supported on the good pairs and the reference probability of these pairs is bounded by (1). The entropy identity follows by factoring the likelihood ratio. In particular a short randomized description can be charged by information even when the list itself is large.

## Choices after seeing part of the word

A decision tree may first query arbitrary labels adaptively. Include any independent public randomness in its transcript $T$. Within a leaf choose a partition of the remaining labels. The success demand is still $`\rho P`$ **remaining** pivotal labels, now using certificates of the restricted conjunction. There is no need to pay for observing a label twice. The fair conditional law at that leaf is uniform on the remaining bits. Leaves with fewer than $`\rho P`$ bits cannot succeed. The same bound (2) holds with the original $`R=P/k`$ in $j$ since the expected number is still at least $`\rho R/(C'h)`$ and $`B\le R`$.

In (3) the information term can now be replaced by $`I(X;J\mid T)`$ if success holds surely on $A$. Use a reference experiment with a fair word, the same tree, and the law of $J$ given $T$ under the successful experiment. Extend that kernel arbitrarily on missing transcripts. The density of the tree's random seed cancels and the conditional likelihood for the choice gives the stated information term. This permits any number of partitions selected by the transcript alone at no extra cost. If the successful experiment has success probability only $`\delta`$, the right side of (3) becomes $`\delta c_{\rho,C,h} R\ln k-\ln 2`$ by the binary relative entropy bound.

## Certificates with scattered exceptions

Suppose a fixed partition works on a subfamily except that each certificate can also use up to $z$ arbitrary extra labels. Suppose $`0\le z\le k^{1-\epsilon}`$ for some fixed $`0\lt\epsilon\le1`$. The sets of exceptions may differ for every word and deletion. Then (1) still holds, with a constant also depending on $\epsilon$.

Retain each bit independently with probability $`p=1/(2(z+1))`$, expose all others, and intersect the merged groups with the retained set. A designated pivot survives and has every extra label other than itself exposed with probability at least $`p(1-p)^z\ge p/2`$. Its own group was included in the certificate or may now be added, using at most $`h+1`$ groups. Since $`pk=\Omega(k^\epsilon)`$, except with probability $`O(R\exp(-pk/12))`$ every group has between $`pk/2`$ and $`2pC'k`$ retained labels by binomial tails. Conditional on the word, count zero on this failure. The expected number of surviving designated labels is still at least $`\rho pP/3`$ for large $k$. The same permutation and order argument on these intersections therefore has at least $`\rho R/(6C'(h+1))`$ expected exact predictions, and its fair success chance at one step is at most $`2\sqrt{2/(pk)}`$. The logarithmic gain is proportional to $`\ln(pk)\ge\epsilon\ln k-O(1)`$. This proves the claim. It can be applied after the transcript in the previous test as well.

## Logical scope

The strict question about $`D(E)=o(R\ln k)`$ is equivalent to the universal lower bound $`D(E)=\Omega(R\ln k)`$ in the stated model. If a violating sequence existed, (1) would rule out the proposed common partition on **every** subfamily still having little-oh deficit. Conversely a universal lower bound excludes the premise. This uses subsequences, with the constants in the requested conclusion fixed along them. [The examples](separation.md) test how much this implication needs the little-oh premise.
