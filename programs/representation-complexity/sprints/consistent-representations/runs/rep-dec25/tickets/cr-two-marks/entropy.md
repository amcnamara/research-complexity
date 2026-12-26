# Entropy of the same global label

Hand proof. Use [the setting and full product estimate (11)](product.md) at `6c8cbb8285bd7143e23ab6545c28192e712507d1`. Optimize Shannon entropy in bits separately from the number of labels. At the assigned error $`\epsilon=1/100`$,

```math
 \inf H_2(\text{label})=(1/2-2\epsilon)\log_2 n+O(1). \qquad (16)
```

Thus the leading coefficient for entropy is $`0.48`$, whereas fixed addresses have coefficient one.

## Two scales of clipping

Put $`t=(9/4)4^{-n}`$, $`a=(9/4)b_n`$, $`d=(9/4)b_n^2`$. For one weighted component $`f=wq`$ put $`c=\min(f,t)`$ and

```math
 z=2\sum_{++} c - 2\sum_{--} f .
```

The sum of these $z$ over the list is at least $`2(9/16-\epsilon)-2(1/16+\epsilon)=1-4\epsilon`$, by the same overlap and total excess argument as in (10). Each term obeys

```math
 z\le\min(2w,\,w+d,\,2a)
 \le\min(w,2a)+\min(w,d). \qquad (17)
```

The first bound is immediate from the mass. For the second use (11), which gives $`\sum_{++}c\le w-\sum_{++}f+d`$. Add $`\sum_{++}c\le\sum_{++}f`$. For the third,

```math
 z\le 2\sum_{++} c -2\sum_{--} c=\sum_x(X(x)+Y(x))c(x)\le2a.
```

Here each of the two signed sums separately uses [ABFR and layer integration](../cr-reuse/reuse.md#how-to-compute-a-threshold-bound), conditioning on the other block under the fair law. All inequalities concern the very same weighted component. The last inequality in (17) follows by separating $`w\le d`$, $`d\lt w\le2a`$ and $`w\gt2a`$.

Uniformly for large $n$ and $`0\le w\le1`$,

```math
 -w\log_2 w\ge \tfrac12\log_2 n\,(\min(w,2a)+\min(w,d))-O(w).
```

Indeed by concavity it suffices to check the endpoints $`0,d,2a,1`$. At zero use continuity. At $d$ divide by $d$ and use $`d=\Theta(1/n)`$. At $`2a=\Theta(1/\sqrt n)`$ divide by $`2a`$ and use $`(d/a)\log n=O(1)`$. At one use $`a\log n=O(1)`$. Summing proves the lower bound.

## A list for the entropy upper bound

For sufficiently large $n$ move $`\epsilon'=\epsilon-1/n`$ of the target probability from the first cell to the last, keeping conditional uniformity. The resulting law is the mixture

```math
 (1/4+4\epsilon')A+
 (1/4-2\epsilon')A(\cdot\mid X=1)+
 (1/4-2\epsilon')A(\cdot\mid Y=1)+
 (1/4)A(\cdot\mid ++).
```

Within each term, index by all the counts whose parities were fixed. Each index is a single visible quadratic component in closure, and the global label includes the choice of term. Finite penalties can use the TV slack $`1/n`$. This construction may use quadratically many labels, which is permitted for the separate entropy objective.

Each parity-conditioned fair count has second moment about $`n/2`$ at most $`n/2`$ since the conditioning event has probability one half. Its entropy is at most $`\tfrac12\log_2 n+O(1)`$. For example, compare to integer masses proportional to $`\exp(-(j-n/2)^2/n)`$ by nonnegativity of relative entropy, using a normalizing sum of order $`\sqrt n`$. Pay at most two bits for the term and at most this count cost for each indicated block. The mean number of indexed counts is $`1-4\epsilon'`$, giving (16). No normalization time or cost of private sampling is included.
