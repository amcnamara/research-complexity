# One XOR changes the optimum under a deadline

REDESIGN · A matched control for [the probe law](probes.md). Take precisely the same legal triples, bits and budgets, but supply the observer with the table in another fixed, publicly known encoding. The distinction here is between probing a raw bit and having free access to a precomputed function of several bits.

## A dichotomy for all affine presentations

Write $v$ for the physical table and $`V=Av+\beta`$ for the logical table, in binary arithmetic. Let $A$ be any invertible $`h\times h`$ matrix and $`\beta`$ any constant vector. Compute the output in [the original contract](order.md) on $V$. Each individual probe accesses one physical bit of $v$. As before, $r$ caps the reader bits following complete inspection of those physical bits. Let $`\lambda=\mathbf 1^{\mathsf T}A`$, the vector of column parities. Under the integer hypotheses of (3) the optimum over every permitted implementation is

```math
q_*(A,\beta)=
\begin{cases}
1+h2^{-d-(s+r)/2} & \lambda=\mathbf 1^{\mathsf T},\\[0pt]
1+h2^{-d-s} & \text{otherwise}.
\end{cases}
```

**Full access.** The observer can apply the bijection or its inverse without any traffic. Thus all the full-access protocol costs, including every split in (1), are identical. In particular (1) at $`e=0`$ is a lower bound for either case.

**An even column.** The logical parity $`\lambda v+\mathbf 1^{\mathsf T}\beta`$ does not depend on that physical bit. Leave it unread, compute parity from the other bits, send the request and receive the reader's entire reply. Then finish inspection and send the selected block of logical bits. This attains the full-access bound even with $`r=0`$.

**All columns odd.** Logical parity equals physical parity up to a constant. Every private history with a physical bit still unseen is balanced in logical parity, as required in the subcube arguments of [the proof](probes.md). In detail, the table side of each cut rectangle before complete inspection maps bijectively to a set of logical tables with equal counts of both parities. The subtraction used at the retrospective cut preserves those equal counts. Equations (4)–(6) use only these counts, cardinalities and the logical answers. In the equality test use the inverse image of the logical singleton table. This proves the same lower bound. The original construction attains it by computing the logical table after inspection. The uniform-input [average law](average.md) also survives by the same balance and bijection.

## What a cost statistic misses

Compare the identity presentation to $`V_1=v_1\oplus v_0`$, $`V_i=v_i`$ elsewhere. The change is an involution. In the second presentation column zero is even. Every physical bit still matters, since diagonal reader questions recover the entire logical table. At $`n=d+s`$, $`r=0`$ the optimum changes from $`1+2^{s/2}`$ to $2$.

One **common** observer-input relabeling identifies both separate matrices and the whole task, including the domain, uniform input law and optimal full-access costs. This strengthens the matching condition in [the independent renaming control](../../../../../../BARRIER.md) at `e3855738b24139821134c4b77542ee2ee8f9bb3c`. Any lower bound for the deadline model invariant even under this one relabeling is capped by two bits on the identity instance. The distinguishing observation is whether every physical bit affects the selector. For an explicit affine presentation one pass over the matrix entries suffices to test the column parities.

The comparison changes the input interface. On identity inputs, constructing the new physical table on demand already needs the bit that the cheap protocol postpones. If an upstream encoder can choose the presentation freely, a single XOR suffices for this redesign. A permutation of positions alone always preserves the first case. This analysis does not classify arbitrary nonlinear encodings. Linear input changes are standard in diagram optimization, for example [Meinel, Somenzi and Theobald, May 2000](https://doi.org/10.1109/43.845077). Here the objective is the directional communication budget under a last-probe deadline.

[Finite replay](encoding.py) checks the selector identity on all 322,560 affine bijections at four entries, of which 21,504 have full support. It also tests the single-XOR protocol for every table and address pair at four and eight entries.
