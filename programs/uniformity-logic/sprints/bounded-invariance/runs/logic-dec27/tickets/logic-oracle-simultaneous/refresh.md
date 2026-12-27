# A hidden clique after adaptive summary questions

Use the [component parameters](component.md#parameters-and-statement), with exactly $D$ vertices per part. A block has two settings, determined by the following finite random data.

1. For each vertex independently, mark it with one of $`N=T^{12}`$ component indices, each with probability $`a=T^{-40}`$, or leave it inactive with probability $`1-Na`$. Independently give each marked vertex a uniform color among $K$. In the graph $G$ join vertices in different parts if and only if they are in the same marked component and have distinct colors. Thus $G$ is $K$-colorable.
2. Independently select a uniform tuple $z$. If all its vertices are inactive, the second graph $G^+$ adds just $`C_z`$ to $G$. Otherwise define the second graph equal to $G$ and mark a failure of the block. This failure has probability at most $`kNa`$.

Consider at most $T$ successive binary questions. At each position the program is an arbitrary function of the **earlier reply bits**. Each possible program meets the length, width and signed-test conditions of the component lemma. The functions themselves are fixed independently of the random data in this block. Write $`Y(G)`$ for the resulting answer vector.

**History lemma.** The probability that $`Y(G^+)\ne Y(G)`$ is at most $`T^{-6}`$. The estimate pays for the number of questions on one history. Enumerating all possible reply vectors in a union bound would not give this estimate.

## Refresh one component

Choose $j$ uniformly among the $N$ indices, independently of $G$ and its marks. Keep exactly the marks and colors of the other components. Conditional on them, each remaining vertex independently belongs to $j$ with probability
```math
p=\frac{a}{1-(N-1)a}\in[T^{-40},2T^{-40}].
```
Resample these memberships and colors independently with this law to obtain $G'$. The pair $`(G,G')`$ is exchangeable, as the old and fresh draws are conditionally independent with the same law.

For every yes on the original history choose one accepting path. If the first difference is an old yes changing to no, that path must lose a literal. At most $`2T^2`$ endpoints occur on the selected paths combined. Conditional on the original data, each endpoint has probability at most $`1/N+2a`$ of belonging to the old or fresh component $j$. If none does, every tested answer on these paths is unchanged. Exchangeability bounds the opposite first difference by the same probability. Thus

```math
\Pr[Y(G')\ne Y(G)]\le 4T^2(1/N+2a).
```

No independence of a chosen path from the original assignment was required. The index is drawn after those paths are fixed.

## A dense negative answer would be unstable

Except with probability $`2kNa`$ or less, at least $D/2$ vertices in each part are inactive. This follows by Markov's inequality on marked counts and a union bound. Call this the size condition.

For a no on the actual history, fix its program $P$ with the earlier answers as constants. Call the no dense if more than a $`T^{-8}`$ fraction of **all** tuples $x$ have inactive vertices and make $P$ accept $`G\cup C_x`$. This definition fixes the earlier answers even on the modified graph.

Fix original data satisfying the size condition and having a dense no. Choose the first such no before sampling $j$. For each of its successful tuples select an accepting path. Deleting the edges of component $j$ can spoil this path only if one of its at most $2T$ endpoints is in the deleted component. Averaging the fraction spoiled **among the successful tuples** over $j$ gives at most $2T/N$. Except on a fraction at most $4T/N$ of indices, at least half of the successful tuples retain their paths.

For each remaining index fix all other components and let the available vertices be those initially inactive or in $j$. The available part sizes lie in $`[D/2,D]`$. Keep $P$ fixed, replacing probes outside pairs of available vertices by their constant answers. There are no edges from the other components to available vertices in either experiment. After the deletion at least $`T^{-8} D^k/2`$ pure tuples on the available vertices are accepted. Their fraction among available tuples is at least $`T^{-12}`$.

At this point $P$ may depend on the entire original block through the old history. The **fresh** component on the available vertices is still an independent draw with the stated probability $p$. By the [component lemma](component.md), the frozen $P$ accepts $G'$ with probability at least $`1-T^{-29}`$. If earlier replies change, the history already differs. If earlier replies agree, this question itself changes. Thus on every original draw under consideration, the conditional probability of a history difference is at least
```math
(1-4T/N)(1-T^{-29})\ge 1/2 .
```
Combining the two bounds shows
```math
\Pr[\text{any dense no}]\le 2kNa+8T^2(1/N+2a).
```

## Switch the block

On a history with no dense no, the independent tuple $z$ can change an old no at the first disagreement with probability at most $`T\cdot T^{-8}`$ in total. For old yes answers select the same kind of paths as in the refresh calculation. The probability of touching their endpoints with $z$ is at most $`2T^2/D`$. Therefore

```math
\Pr[Y(G^+)\ne Y(G)]\le
2kNa+8T^2(1/N+2a)+T^{-7}+2T^2/D\le T^{-6}.
```

The argument concerns the true adaptive history. Only the one-question programs used in the intermediate calculation see frozen answers.

**Direct observations.** In addition, run at most $T$ deterministic experiments, each taking at most $T$ steps, with access to the history and individual edge answers. All data outside this block are fixed. Run them first on $G$. Except with additional probability $`2T^2/D`$, their direct edge probes miss all vertices of $z$. If the history also agrees, deterministic replay preserves all transcripts, including any timeouts. Here there is no bound on the workspace of an experiment.
