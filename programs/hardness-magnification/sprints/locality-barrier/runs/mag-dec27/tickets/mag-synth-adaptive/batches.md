# A fixed batch followed by adaptive inspections

Here is a more precise comparison on the **same** [ordinary redesign](redesign.md). It applies to the promised product $A$ with at most one 1 per bucket. All lower bounds therefore apply on the full accepted set. The upper bounds here only cover $A$.

Use $t$ balanced buckets, $q$ groups in each, $`g=tq`$ groups in all, of sizes between $`m=\lfloor N/g\rfloor`$ and $`M_0=\lceil N/g\rceil`$. A balanced allocation is possible by dividing each balanced bucket as evenly as possible. Split the within-group trees recursively in halves rounded either way. Allow $d$ inspections chosen **before** seeing any values, followed by adaptive one-wire queries. For $`0\le d\le N`$ write $`a(d)`$ for the minimum additional worst-case depth on $A$. Then uniformly in these parameters

```math
a(d)=(g-d)_+ + t\log_2\!\left(\frac N{\max(g,d)}\right)+O(t).
```

The error is between $-t$ and $2t$. This counts questions, allowing arbitrary free processing of their answers. It measures exact worst-case identification.

## Until every group can be covered

For $`d\lt g`$ the following stronger inequalities hold.

```math
g-d+t\big(\lceil\log_2(m+1)\rceil-1\big) \le a(d) \le g-d+t\lceil\log_2 M_0\rceil .
```

Indeed even the fixed batch could be read one question at a time. In each bucket maintain all options in every untouched group. When a wire in one of the first $`q-1`$ different groups there is read, answer as at zero and commit that group to zero. Later questions within a committed group are forced. This takes at least $`q-1`$ questions per bucket. Leaving two untouched groups in any bucket would already violate identification.

At this point in that bucket, the remaining group offers at least $`m+1`$ choices including zero. On each further question in this bucket retain the larger compatible half, so at least $`\lceil\log_2(m+1)\rceil`$ additional questions are necessary. Every varying wire on $A$ belongs to just one group. The compatible choices remain a product across buckets throughout this strategy, even with arbitrary interleaving. The resulting total lower bound loses at most $d$ when the batch is given for free.

For the upper bound read $d$ group activities in advance and then all remaining activities. Descend within each identified active group. The two estimates differ by at most $t$ and coincide for equal groups of power-of-two size.

## Once the batch can cover every group

For $`d\ge g`$ put $`k=2^{\lfloor\log_2(d/g)\rfloor}`$. Then

```math
\max\left\{0,\ t\log_2\frac{N}{d+t}\right\}
\le a(d)\le t\left\lceil\log_2\left\lceil\frac{N}{gk}\right\rceil\right\rceil .
```

A fixed batch yields at most $`(1+d/t)^t`$ patterns by the laminar label argument. This includes the possibility of an empty bucket. Each bucket has at least $`1+\lfloor N/t\rfloor\ge N/t`$ options, so some pattern leaves at least $`(N/(d+t))^t`$ words. A binary tree of additional depth $a$ has at most $`2^a`$ leaves for that pattern. Even an arbitrary $a$-bit supplement must obey this bound, with an additional factor of $L$ in capacity if a list of at most $L$ is allowed.

Conversely, in every group take the subtree activities after the first $`\log_2 k`$ splits, keeping any earlier leaves. This uses at most $`gk\le d`$ fixed queries. Each subtree has size at most $`\lceil M_0/k\rceil=\lceil N/(gk)\rceil`$. At most one per bucket can be active. Descend within each active subtree. Since $`d/2\lt gk\le d`$ and $`d+t\le2d`$, these bounds prove the claimed error here as well.

Thus for $`g\le d=o(N)`$ the additional cost is asymptotic to $`t\log_2(N/d)`$. When $`d=N`$ it is zero. This quantifies what adaptive inspection buys beyond the fixed-output obstruction. The construction does not identify the analogous tradeoff for arbitrary MCSP deciders.

[batches.py](batches.py) checks the rounding inequalities on 443,358 choices of parameters up to $`N=100`$, subtree sizes for up to 192 leaves, and the pattern and fiber inequalities on 9,472 fixed subsets of subtree labels in three small buckets. These checks concern the counts. The adversary for interleaved questions is a hand proof. Replay with

```sh
python3 -B programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth-adaptive/batches.py
```
