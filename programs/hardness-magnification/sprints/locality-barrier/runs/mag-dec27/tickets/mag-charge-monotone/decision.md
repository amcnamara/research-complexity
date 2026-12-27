# A decision circuit need not expose the lists

The [cost bound](proof.md) requires fixed signals with a specified semantic property. [The paired example](signs.md#one-increasing-bit) shows that their sufficiency need not make the joint vector a decider. The reverse direction also fails. Starting with **any** exact paid De Morgan decision circuit of size $S_0$, there is an exact redesign of size at most $`S_0+2N+o(N)`$ on which even adding $R$ ordinary gates before selecting $d$ signals requires

```math
R+d\ge(1-o(1))N
\qquad (13)
```

to satisfy the one-increasing-bit premise, allowing $`u=o(N)`$ uncovered rows. The block partition is fixed before the redesign. The exceptions and sublists can be chosen afterwards. The added gates may have any Boolean functions of at most two inputs. This statement permits taking signals from anywhere in the old DAG and adding gates on them. It does not address replacing that DAG entirely.

We adapt [SYNTH's fixed-wire guard](../mag-synth/recovery.md#a-decision-redesign-defeating-every-fixed-observation) at `9561db577c33ede7dcb5e2eb922c16ba67c7a0c2` and [the balanced redesign](../mag-charge-weight/limits.md#an-exact-redesign-forcing-almost-all-raw-observations) at `a41a6cc458a42897779bd5652ada834bae574ec4`. The issue here is that separation is known on the marked cylinder, so a cheap accepted reference **inside that cylinder** is needed. There is no assumption of irredundancy. See also the [distinct pinning result for fixed recovery](../mag-synth-prune/comparison.md) at `156170f1a1c490238caf596abde29d35afd7f30e`.

## A cheap accepted reference in the cylinder

Recall $`U=\bigcup_{c\ne0}\{a+c a^2\}`$ with $`a\in\mathbb F_q^k`$ and $`q=2^r`$. Take the binary hyperplane $`J=\{w+w^2:w\in\mathbb F_q\}`$, of codimension one by the kernel calculation. Let $`\lambda`$ be a binary linear form with this kernel. Multiplying $`v+cv^2`$ by $c$ gives $`cv+(cv)^2`$. Consequently

```math
a\in U\quad\Longleftrightarrow\quad
\exists c\ne 0,\quad \lambda(ca_i)=0\quad(1\le i\le k).
```

As $c$ varies, the forms $`v\mapsto\lambda(cv)`$ are all distinct. For $`c\ne d`$ multiplication by $`c-d`$ is onto. Thus we have all binary linear forms. Membership in $U$ is precisely failure of the coordinate vectors $`a_1,\ldots,a_k`$ to span the binary $r$-space.

This is a rank test on $k$ rows and $r$ columns. Use a fixed schedule of binary elimination. At column $j$, select the first row at or below position $j$ with a one in the column, record failure if absent, exchange with row $j$ and add it to clear that column below it. After a failure the remaining work is immaterial. Test candidates and update the matrix with binary multiplexers and XORs. Even scanning the entire matrix per candidate per column costs $`O((kr)^2)=o(n^2)`$ paid gates. Here $`k\ge r`$.

Take as reference $b$ the indicator of a mark in the first group, ignoring the second. Set double marks to ones. This is in the cylinder and is zero on all recoverable blocks. Both $b$ and all modifications on up to $t$ rows in a single recoverable block are in $Y$. Add the [sparse suffix indicator](proof.md#cost-of-a-starting-table), equality to that block's prefix and a toggle of the reference. The combined budget is $`5t+O(n+(kr)^2)\le n^2`$.

## Hiding the rows from fixed observations

Use all prefixes satisfying the geometric retention conditions of (3), independent of any later list exceptions. In each, make $`\lfloor(B-1)/t\rfloor`$ disjoint groups of $t$ rows each. Write $r_0$ for the number of groups and $`M=r_0t`$ for the grouped row count. Then $`M=(1-o(1))N`$ and $`r_0=o(N)`$.

* A group is active if any row there is one. Use a binary OR tree within each group. These trees cost $`M-r_0`$ gates.
* On ungrouped positions detect any deviation from $b$. OR the zero-side inputs and the negation of the AND of one-side inputs. Both sides are nonempty and the cost is $`N-M`$ gates.
* Let $G$ be true on an ungrouped deviation or at least two active groups. On a tree of group flags propagate OR except at the root, and compute the AND of the two child activities at every internal node. Two active groups witness such an AND at their lowest common ancestor. OR the ANDs and the deviation flag. This adds $`(r_0-2)+(r_0-1)+(r_0-1)`$ gates.
* Feed the original decider $`G\land X_i`$ on every grouped row $i$, leaving the other rows as they are. This costs $M$ gates. At $`G=1`$ the old decider sees the actual table. At zero it sees $b$ and the actual table differs only inside at most one group. Both accept.

The added size is $`N+M+2r_0-4`$. At this stage compare the reference with a single group changed to all ones against the same table missing one of those ones, at $i$. **Only raw wire $i$ changes.** Every internal OR inside that group still has a one below it, all activity flags stay fixed, $`G=0`$ and the old decider sees the identical reference. The two local patterns are sparse and the exterior is in the cylinder. At any covered such block (5) therefore requires the observations to distinguish this pair.

Thus every grouped row in a covered block has to occur among old wires used to produce the observations, totaling at least $`M-u`$ distinct wires. With $R$ further gates and $d$ outputs, expose their old inputs by working backwards. Each newly exposed gate replaces one requested wire with at most two, so at most $`R+d`$ old wires suffice. This proves (13).

For a prescribed $`d_0=o(N)`$ one can even force $`R+d\gt d_0`$ with overhead $`N+o(N)`$. Use only $`\lceil(B/t)\sqrt{d_0/N+t/B}\rceil`$ groups in each geometric block. Then $`M=o(N)`$, $`d_0=o(M)`$, and removing $`o(N)`$ rows in whole blocks loses only $`o(M)`$ grouped rows by uniform placement.

## Direct decision comparison

[Thistlethwaite v3, Theorem 1.1 and Corollary 1.3](https://zenodo.org/records/25138478/files/unrestricted_gap_mcsp_beyond_2N_v3.pdf#page=2), using Definitions 2.1 and 2.2(a), states the unrestricted binary lower bound $`\lambda N`$ for every fixed rational $`\lambda\lt 2+(\log_2 7-2)/14`$, including $`72/35`$, for sufficiently large $n$. Its theorem parameter two gives $`\lceil n^{5/3}\rceil\le n^2\le 2^{\lceil n/2\rceil}`$. The inner measure here counts constants and negations exactly as in 2.2(a). Pushing outer signs to binary gates and the final predicate counts just the AND and OR gates in a paid De Morgan implementation. [SYNTH's separate negation count](../mag-synth/split.md) at `cd8a26494e2f0c0b040cb7f696c710a3acbfb021` adds $`n-O(\log n)`$ gates for this slice. These are source comparisons, without an independent audit of the preprint. Neither (2) nor (13) improves that unrestricted coefficient. No bound against every fixed power of $n$ times $N$ follows.
