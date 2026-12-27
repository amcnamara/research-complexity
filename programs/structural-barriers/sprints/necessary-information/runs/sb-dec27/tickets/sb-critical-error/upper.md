# A parity inside each level of the scan

[REDESIGN](../../../../../../OBLIGATIONS.md) · Candidate upper bound

Fix an integer $`t\ge2`$ and set

```math
n=2^{4t},\qquad h=2^n,\qquad B=2^{n-t},\qquad s=B-1.
```

Compute $`[x=i]V_i`$ for every pair of $n$-bit words and binary table of length $h$. An independent public seed after the input is fixed chooses an acyclic binary branching program with one wire per nonterminal and no additional state. Each path tests all address wires once and at least $h-s$ distinct table wires without repeats. Order, runs and layers are unrestricted. Descriptions are free. Count all gates including terminals in the worst seed and allow arbitrary seed support.

**At pointwise error $`t^2/n^2`$, size $`O(ht/\log t)`$ is attainable.** In fact there are no false negatives. To see what sets the group width, keep the allowed error $`0\le\varepsilon\le1`$ as a parameter and put

```math
r=\max\big(\{0\}\cup\{j\in\{1,\ldots,t\}:t2^j\le n^2\varepsilon\}\big),
\qquad S=2^r .
\qquad (1)
```

We prove an upper bound of $`200ht/(1+r)`$. At the assigned error $`r=\lfloor\log_2 t\rfloor`$.

## Which checks must be carried?

The [one-stage scan](https://github.com/amcnamara/research-complexity/blob/9eab9d53cd3c8b62ac3d73db466125e209b26d73/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-rare-errors/upper.md) compares exceptional positions by a single parity. With a uniform sample of $c$ positions, the chance that two fixed differences both land in the sample is $`c(c-1)/(n(n-1))`$. This allows $c=t$ immediately. The earlier one-stage construction used $`3t^2 2^{t-2}`$ positions. Even changing their law cannot suffice there. On the all-one table, starting at $x=0$, two flips after the first sampled chunk preserve both the bucket and parity. The [pair average](https://github.com/amcnamara/research-complexity/blob/f180aa103edc65b022bed399d881e03479c184c7/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-unlimited-seeds/local.md#first-test-on-the-earlier-construction) gives error at least $`(c-t)(c-t-1)/(n(n-1))`$, exceeding $`t^2/n^2`$ for that value of $c$.

We use the [hierarchical scan](https://github.com/amcnamara/research-complexity/blob/a66bf941472ee92715a34b725cf758d95d13d45d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-missing-wires/upper.md#public-coins) with a different check at each level. Storing all earlier parities separately through subsequent scans would introduce a product of state counts. Instead **split each child by its own parity**. Only one parity needs to cross a rejection scan. A later membership check of one leaf verifies every earlier parity. The table sets at the next level are disjoint, so retaining this information in the choice of child costs no extra factor in later scans.

## Parameters and partition

If $`r\lt6`$ use the [exact sibling scan](https://github.com/amcnamara/research-complexity/blob/a66bf941472ee92715a34b725cf758d95d13d45d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-missing-wires/upper.md#exact-construction) at cost at most $`(8+2t)h-4\le6th`$. Otherwise put

```math
q=\lfloor r/6\rfloor,\quad R=2^q,\quad T=qR,\quad
g=qT,\quad p=\lceil t/q\rceil,\quad c=pg .
\qquad (2)
```

Take a uniformly random permutation of the $n$ positions. The first $c$ positions are sampled in $p$ successive groups of size $g$. Each group has $T$ chunks of $q$ bits. The public choice fixes the wire labels. The elementary bounds $`q\le2^q`$, $`p\le t`$ and $`t\le2^t`$ imply

```math
g^2=q^4 2^{2q}\le 2^{6q}\le S,\qquad
pg^2\le tS,\qquad c\le n/2,\qquad c^3\le ntS .
\qquad (3)
```

Indeed $`c\le t2^{t/2}`$ and $`c^3\le t^3 S^{3/2}`$ with $`t^2\sqrt S\le n`$.

Partition table indices recursively, starting with all $h$ indices. At level $a$ use group $a$. The first part of a child's label is the first all-zero chunk number, or $T+1$ if none. The second part is the parity of the **entire** group. Order children by this pair, with even before odd, omitting empty children. Later groups and the suffix are free. Within any parent, before splitting by parity, the successive fractions are

```math
(1-1/R)^{j-1}/R \quad (1\le j\le T),
\qquad (1-1/R)^T\le e^{-q}\le 2^{-q}.
```

Either parity part therefore occupies at most $`2^{-q}`$ of the parent. Every leaf has at most $`h2^{-pq}\le B`$ cells. There are at most $`2^c`$ leaves, since each contains a sampled prefix, and every internal node has at least two nonempty children.

## Program on one seed

1. Starting at the root, read the current group of $x$ in order, maintaining a running parity and testing a whole chunk at a time. On each nonzero chunk read and discard the **entire** table class for that chunk in this parent, both parity parts, then resume with the running parity. No cell of that class can still belong to the chosen child.
2. On the first zero chunk, read the remaining group bits for parity. If no chunk is zero, the current class is the last one. In either case, if the parity is odd, read and discard the even part of this class. Enter the child for the actual parity with a fresh parity accumulator for the next group. Empty scans are just edges. A missing parity part cannot be selected by a real group word.
3. On reaching a leaf, read the sampled positions of $i$ in a full binary tree dedicated to this leaf. At its end retain the actual sampled prefix when it belongs to the leaf. Otherwise redirect to one fixed allowed prefix in the leaf and clear an agreement flag. The flag starts true for a valid prefix. Checking membership uses the leaf of the binary tree and requires no new query.
4. Extend the retained prefix to a representative $j$ by reading the remaining bits of $i$ and $x$ in pairs. Always use the true bit of $i$ for the extension. Clear the flag on any mismatch. Read $`V_j`$ and retain its conjunction with the flag. Enter a common chain for that answer just after the selected leaf, reading and discarding all later leaves in order. Return the saved answer.

At each descent exactly the earlier siblings have been read, and the chosen subtree is untouched. Thus on reaching a leaf precisely the earlier leaves have been read. Every representative lies in the chosen leaf. The omitted cells are exactly its other cells, at most $B-1$. Even an invalid second prefix leaves a legal path. All address wires are read once. The scans and tests move forward, and the indicated flags, prefixes, classes and child choices are all gate identities.

## Error on a fixed input

On equal addresses every seed returns $`V_i`$. On unequal addresses acceptance requires agreement outside the sample and equal parity inside **each** group. Membership in the leaf enforces these checks on the true sampled bits before redirection.

* A single difference always fails.
* For exactly two differences, both must be in one group. Their ordered locations are uniform without replacement. The probability is $`pg(g-1)/(n(n-1))\le pg^2/n^2`$, using $`g\le n`$.
* For at least three differences, fix any three before drawing the permutation. All must be sampled. The probability is at most $`(c/n)^3`$ by sampling without replacement.

Both bounds are at most $`tS/n^2\le\varepsilon`$ by (1) and (3). Nothing is assumed about the table values. In particular, for two differences the error budget pays for a sum over groups, even when the overall sample is much bigger than $t$.

## All gates

Let $L$ be the number of leaves. There are at most $L-1$ internal nodes and fewer than $2L$ edges in the hierarchy.

| Gates | Bound per seed |
|---|---|
| Group tests on $x$ and finishing a group after success | At most $4g$ tests per internal node with the two flags, plus $2g$ per successful class to finish the parity. Each class has at least one child. Total at most $`8gL\le8h`$ since $`n2^c\le h`$. |
| Rejected classes and skipped even parts | At most $2h$ per level to discard failed classes with both running parities, plus at most $h$ per level to skip even parts. Each type counts disjoint sets across all parents and classes of that level. |
| Sampled part of $i$ | At most $`L(2^c-1)\le h`$ using $`2c\le n`$. |
| Remaining pairs and target | At most $`6\cdot2^c(2^{n-c}-1)\le6h`$ for pairs. Each valid sampled prefix belongs to one leaf, and for each flag there are one query of $i$ and two possible matching queries of $x$ per suffix node. There are at most $2h$ target gates. |
| Later leaves and terminals | At most $2h+2$ via two shared chains and two terminals. |

The total is at most $`(3p+20)h`$. Since $`q\ge r/12`$ and $`p\le 2t/q`$, this gives the stated bound. The parity split changes how many earlier checks are represented in the layout. It leaves the charge per level linear even on a seed with many possible parity histories.
