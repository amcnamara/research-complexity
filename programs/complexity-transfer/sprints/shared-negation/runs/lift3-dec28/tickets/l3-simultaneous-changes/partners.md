# Different partners for each successful trial

The price for passing **all** pairs is sharp by [the lower bound](squares.md) and [the selector](selector.md). There is a further obstruction to passing a large proportion. Use [the same experiment](pool.md#fixed-experiment), including the three lower premises. For one matching of $r$ supplies assume the honest decision and every single test with either constant pass. Work even on the residual. Put the supplies in increasing order of their targets.

For $c=0,1$ join an earlier pair $p$ to a later pair $q$ in a graph $G_c$ if the joint change succeeds with constant $c$ at $p$ and **some** choice at $q$. That choice may depend on both pairs. Write $E_c$ for the number of these edges. With $`R=2^k\ell/P`$ we claim

```math
                 \min(E_0,E_1)=O(r R^{2/3}).                    \qquad (11)
```

In particular at $`k\le\ell-L+\log_2 r+O(1)`$ one **common** earlier constant fails with both choices of later constant on all but $O(r^{5/3})$ pairs. Throughout $`k\le\ell-L+\tfrac32\log_2 r-\omega(1)`$ this exception is $o(r^2)$. The worse constant may depend on the circuit, matching and order. This does not imply that almost all pairs fail with every choice of both constants. The [earlier all-four result](../l3-essential-arcs/joint.md) uses a particular implementation.

## A pool with individual partner lists

Pay for the honest decision, all singles and all successful joint trials in the [common chain construction](pool.md#one-chain-paid-at-a-fixed-polynomial-price). There are at most $`1+2r+4\binom r2`$ versions, still with price at most $3s$ per guard and a fixed polynomial threshold for the auxiliary tasks. Write $`\rho=N/|S|`$. Then $`\rho=O(R)`$ and $`r\le67\rho`$ by [the single-change bound (4)](../l3-essential-arcs/matching.md#a-finite-inequality) on this very chain.

Take a block of early pairs and any selection of $a$ of them, with a fixed first constant $c$. For each selected pair fix a list of $b$ distinct partners **after the block**. Require success of the corresponding joint tests at some fixed second constant $e$ common to this pool. There is no common-list requirement. We need the following version of [the pooled estimate](pool.md#pool-all-first-trials) in the range $a=O(b)$,

```math
                 |T_c|=O(N/b).                                  \qquad (12)
```

Here the pool contains the effective first changes at the selected pairs only. Consider the prefix through the last target of the block. For any two pool incidences with the same prefix, the ordinary producer vectors on it are comparable, since the common prefix fixes every earlier supply and the raw points are ordered. Each differs from that prefix in exactly one place from $c$ to $1-c$. Thus the prefix determines the **first pair** by equal weights. A prefix outside the pool may be left unassigned. This argument is about the observed prefix only. It does not require knowing the raw point before the prediction.

Run the one rule for $e=1$, or the complemented rule on the reversed chain for $e=0$. At any later target first read the prefix to determine the list. Abstain outside that list. On the list, use witnesses from the **entire** pool, including pairs with other lists. This is a prediction on the whole cube using only earlier bits. At an error on the pool the required second trial is among the successful ones, and both changes are effective by the original comparison. For $e=0$ the later raw point is the zero witness, so the other supplies at the earlier point are dominated by its supplies. The fixed signs give the same injection because the ordinary weight change is $`(1-2c)+(1-2e)`$. Thus there are at most $N$ errors and at most $3N$ hits by conserved expectation.

For a double $e$ on the assigned list where the rule abstains, erase the source in the oriented word. The original erasure injection works across **different** lists since the test for a witness uses the whole pool. Only erasures on a word's own list are counted. There are at most $N$ of them. Thus all words in the pool together have at most $4N$ assigned double $e$ pairs.

On the uniform cube, for each fixed list the probability of fewer than $b/8$ double $e$ pairs is at most $`2^{b/8}(7/8)^b`$ by averaging two to the negative count. This is exponentially small. Union over the $a$ lists **before** restricting to the pool. Conditional independence given the assigned prefix could be false since partner sources might occur before it. We obtain

```math
                |T_c|\le 32N/b + Na\,2^{b/8}(7/8)^b ,
```

which proves (12).

## Two high-degree sets can have disjoint members

Let $n$ be the largest integer such that in **each** graph there are at least $n$ pairs of outdegree at least $n$. We show $`n=O(\rho^{2/3})`$. This already holds if $`n\le r^{2/3}`$, or $n$ is bounded. Otherwise fix $n$ such pairs per graph. Partition all $r$ pairs in target order into consecutive blocks of length at most $`\lfloor n/2\rfloor`$, using $O(r/n)$ blocks.

For each selected pair at least $n/2$ of its partners lie after its block. Choose $`b=\lfloor n/4\rfloor`$ of them with one common successful later sign for this pair. Within each block and each first constant split the selected pairs by that later sign. Use (12) in each resulting pool. For each sign the number of effective first incidences on the selected pairs, hence of honest prediction errors there, is at most

```math
                        O(Nr/n^2).                               \qquad (13)
```

Now sort the **union** of the two selected sets by source. Among its first $`\lfloor n/3\rfloor`$ pairs take a subset $A$ of size $`\lfloor n/7\rfloor`$ selected for one common sign. If this sign is zero complement all honest words, exchanging the roles of zero and one. Among the remaining pairs take disjoint sets $D_1,D_0$ each of size $`\lfloor n/7\rfloor`$ selected for their respective signs in these coordinates. This is possible since at least $2n/3$ of each selection remain before taking either set. Overlap of the original selections is harmless.

Apply [the three quotas and square charge](squares.md#many-usable-pairs-despite-actual-direct-paths) using sign one on $A,D_1$ and sign zero on $D_0$. In detail, with $`h=\lfloor n/7\rfloor`$, each of the three double-bit counts is at least $h/8$ off an exponentially small fraction of the cube. For each sign predict only on its selected indices in these three sets. By (13) fewer than $h/64$ errors occur per sign outside $O(Nr/n^3)$ words. Losing the quota of $h/16$ through hits there gives capital at least $`(3/2)^{h/32}`$. This discards only an exponentially small additional fraction. In the charge take $`D=D_1\cup D_0`$. The first source is in $A$, the down step at $y$ uses $D_1$ and the up step uses $D_0$. No comparison in that proof requires both signs available at the same index. Total charge $O(N n^{3/2})$ against $`\Omega(n^3)`$ triples per good word gives

```math
                 |S|/N=O(n^{-3/2}+r/n^3)=O(n^{-3/2})
```

by $`n\gt r^{2/3}`$. This proves the asserted bound on $n$. By maximality, for at least one sign at most $n$ vertices have outdegree above $n$. Counting at most $r$ edges from each of those and $n$ from each other vertex yields (11).

Thus even positive density of successful pairs **for each first sign separately** already costs the full additional $`\tfrac32\log_2 r-O(1)`$. The same fixed decision and matching are essential. No averaging across redesigns enters this statement.
