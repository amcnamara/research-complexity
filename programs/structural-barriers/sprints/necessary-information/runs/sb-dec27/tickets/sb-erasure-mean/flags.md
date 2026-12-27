# A fixed-pattern guarantee via nested outside observations

**Candidate.** The [redraw inequality](fibers.md) holds for **every** fixed reception pattern with at most four receivers over any finite field. Consequently it holds for every law of erasures independent of the row values in that range, including all the unequal and endpoint probabilities in the question. Here is a sufficient condition for any number of receivers.

First remove the all-receiver rows, reserving their common span. Among the remaining occurrences, perform these operations on the incidence pattern.

1. Delete rows with no recipient. Turn each row with two recipients into two private rows, one for each recipient.
2. Choose a receiver, called the pivot. Consider shared rows missed by the pivot. For each other receiver take the subset of those rows that it gets. Require these subsets to be totally ordered by inclusion.
3. Delete the pivot and repeat from step 1. A row received by everyone remaining at a later stage counts as shared. Do not reserve such rows again.

If there is an order reaching one receiver, the inequality holds. With four or fewer receivers, after step 1 each shared row missed by a pivot must reach everyone else, so any order works. More generally this works if every row outside the reserved set is seen by at most two or missed by at most one, with no bound on the number of users. For at most three transmitted rows the inequality also follows directly. A receiver seeing at least two misses at most one and can be removed by this rule. Stop immediately if a receiver cannot succeed. When all remaining receivers see just one row apiece, the distinct shared rows are independent and repeated demands can be dropped with their success probabilities bounded by one.

## Proof of the probability comparison

Condition on the reserved rows and pass to the quotient by their span. The remaining rows are still independent uniform vectors in a space of dimension $d$, with the specified sharing. Let $s(b,d)$ denote the probability that $b$ independent uniform rows span in this dimension. Our target is the product of these probabilities at the remaining individual counts. This is exactly the conditional redraw probability, including when $d=0$.

**Two recipients.** Conditional on all other row values, suppose a row goes to exactly two receivers. If some uninvolved receiver has failed, both joint probabilities vanish. Otherwise a recipient either already succeeds, cannot succeed, or needs the new row to avoid a hyperplane. For two hyperplanes the probability of avoiding both is the product if they are distinct, since their defining forms are independent. It is at least the product if they coincide. Thus making two independent copies cannot increase simultaneous success. Iterate. This uses the two-event statement only when no other event depends on the row.

**A pivot.** Let $X$ be the matrix of all $t$ rows received by the pivot, including its private rows. If $t\lt d$ the product bound is zero. Otherwise view $X$ as a uniform linear map from $V=\mathbb F_q^d$ to $W=\mathbb F_q^t$. The pivot succeeds exactly when this map is injective.

Fix the values of the shared rows outside $X$. For each other receiver $i$, let $D_i\subseteq V$ be the subspace annihilated by its fixed outside rows. These subspaces form a chain. Write $P_i$ for projection of $W$ to the positions of $X$ received by $i$. Before adding the remaining private rows of this receiver, its rank deficiency is

```math
\dim D_i-\dim P_i X(D_i).
```

This follows by restricting its remaining kernel to the kernel of the outside rows. Given $X$, its private completion succeeds with probability $s(b_i,\dim D_i-\dim P_i X(D_i))$ for $b_i$ remaining private rows. These completions are independent across receivers. Each probability increases weakly when the projected dimension increases, by projecting uniform rows onto a lower-dimensional space.

The following coupling therefore suffices. Couple uniform $X$ with a uniform injection $Z$ such that $X(D_i)\subseteq Z(D_i)$ simultaneously. The probability of every other receiver succeeding is then at least as large conditional on the pivot succeeding as unconditionally. The pivot is independent of the outside rows, so averaging the fixed values preserves the comparison. This factors off a lower bound $s(t,d)$ times the actual unconditional joint probability on the remaining pattern. Deleting the pivot preserves their law. Induct, then average over the reserved rows. No conditional pairwise association assumption on a third event was used.

## Coupling all images in the chain

Adjoin the zero subspace to the chain. For any deterministic map $X$ with nonzero kernel choose a nonzero $x$ in it. The largest chain member avoiding $x$ admits a linear functional $\phi$ vanishing on that member with $\phi(x)\ne0$, by basis extension. Choose $y$ outside the image of $X$ using $t\ge d$. Replace $X$ by

```math
U(v)=X(v)+\phi(v)y.
```

The new kernel is the old kernel intersected with $\ker\phi$, of strictly smaller dimension. On members avoiding $x$ the map is unchanged. For any member containing $x$, the vector $v-\phi(v)x/\phi(x)$ in that member maps to $X(v)$. Thus no image shrinks by inclusion. Repeat to obtain an injection $Z_0(X)$.

Now take $X$ uniform and apply an independent uniform invertible map $G$ of $W$ to both $X$ and $Z_0(X)$. The first map $GX$ is uniform among all maps by invariance. Conditional on $X$, the second map $G Z_0(X)$ is uniform among injections since every basis of a subspace extends to a basis of $W$, so the group acts transitively. The inclusions survive, giving the required coupling.

[Flag.lean](Flag.lean) proves the separating functional and deterministic simultaneous enlargement over a field with the dimension assumption. The uniform group action, private completion, reduction and induction are hand proofs.

## Controls and scope

[patterns.py](patterns.py) enumerates every matrix at $(N,K)=(4,2)$ and $(5,3)$, records which subsets span, and sums over all supersets of each family of requests. For distinct sets of size at least $K$, the nestedness check succeeds on 2015 of 2047 and 48703 of 65535 nonempty families respectively. No checked family satisfying the condition violates the bound. In both spaces the first violations by receiver count occur at six. The check uses the first available pivot and does not assert optimality of the order.

The six-pair example in [the parent](../sb-volume/decoder.md#the-fixed-pattern-product-inequality-fails) has no admissible pivot. Once a pair is chosen, two different rows are missed, and the outside singletons on those rows are incomparable. In general a kernel vector can lie outside two subspaces yet inside their sum, so no functional vanishing on both separates it. The coupling uses the nesting essentially. This theorem gives no deduction for arbitrary many receivers with independently generated patterns unless the averaging step is justified separately.
