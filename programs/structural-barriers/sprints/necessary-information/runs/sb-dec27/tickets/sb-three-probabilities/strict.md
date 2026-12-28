# A positive contribution from two nonfull masks

The [case analysis](result.md) gives a stronger property than $T\ge R$. Conditional on the identities of the receivers with **full masks**, the comparison still holds after averaging all the other masks and the values. Indeed all full masks give equality. Otherwise deleting the full receivers preserves actual success, leaves the common set unchanged and can only increase the redraw probability. The remaining independent laws are truncated to nonfull masks. The two-law, small-group, small-dimension and count-based arguments used here allow these laws, and the other bounds were proved directly after this truncation.

This gives a strict boundary under the assigned assumptions. Let $D=N-K$. For $D=0$, success requires all masks to be full, and the experiments agree. For $D\gt0$, put

```math
A=\prod_{l=0}^{K-2}(1-2^{l-K}),\qquad
w_{ij}=p_i^K(1-p_i)^D p_j^K(1-p_j)^D
     \prod_{h\notin\{i,j\}} p_h^N .
```

Here the indices are individual receivers. Then

```math
T-R \ge
\binom NK K D\sum_{i\lt j} w_{ij}
\frac{A}{4}\left[1-(1-2^{-(D+1)})^{L-2}\right] \gt 0 .
```

To see this, keep the branches in which exactly two receivers $i,j$ are nonfull. **Every fixed mask tuple in these branches has nonnegative gap.** On deleting the full receivers, the two remaining ones share exactly their intersection and all other occurrences are private in both experiments. So we may retain just the following masks within those branches.

Give $i$ a set of $K$ positions and obtain the set for $j$ by replacing one of those positions with one outside. There are $\binom NK K D$ ordered choices, each with probability $`w_{ij}`$ including the full masks. The common $K-1$ rows must be independent, with probability $A$. Each nonfull receiver must then complete one dimension, giving probability $1/4$ together. This suffices for every full receiver in the actual experiment. In the redraw, each of the $L-2$ full receivers must also complete this dimension from $D+1$ private rows, independently. This proves the bound. In particular the gap is an **averaged** statement even though we extracted a positive contribution on specific masks.

[strict.py](strict.py) checks the mask count and gap on the indicated intersection size by the [parent inversion](../sb-erasure-mean/fibers.md), and checks the inequality against the exact total averages at $(N,K,L)=(4,4,6),(5,4,6),(6,4,6),(5,4,9)$ with equal multiplicities of $1/3,1/2,3/4$. The uniform argument above uses only the preceding case analysis and elementary counting.
