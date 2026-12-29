# A suffix of dual decisions pays for the missing guards

**MERGE · reuse · candidate.** This is the constructive response to the [sharp width test](strips.md). We change the matrices. A batch is a fixed list of span right sides for a **common** matrix, followed by an OR of their decisions. With one matrix per grid index per trial the required independent masks have **zero** nullity. The [last section](#same-promises-as-the-middle-interval) puts these calls at exactly $g$ in the class of [equation (1)](https://github.com/amcnamara/research-complexity/blob/1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-044629-masks.md#the-sufficient-statement). For actual gate savings we can directly implement the independent batches before hiding them.

The use of random prefix rows for independent decisions comes from [STRESS](https://github.com/amcnamara/research-complexity/blob/28bdab4901feecae817480c60c4cc9a28142e412/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-rare-paths/conversion.md#calls). The [independent review](https://github.com/amcnamara/research-complexity/blob/1a5cb73dab297c70a708b749ed4b40b70fa2e772/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-independent/review.md) concerns that earlier construction. The changed pair of marked decisions, asymmetric requirements, simultaneous projection, and total cost here need their own check.

## Positive requirements sufficient on the two sides

Take a binary matrix on $`n=\Theta(P)`$ positions with target in its full span. Handle a target outside it by constant zero and a zero target by constant one. Use a row basis of the augmented matrix of rank $R$. Let $f$ denote span membership at mask $S$ of weight $y$ in $[a,a+g)$ with $`16\le g\le\ell=\log_2 P`$. Use the ordinary matrix and the marked dual, with inputs $S$ and $`\bar S`$ respectively. Their target answers are $f,1-f$. As [computed from the marked column](strips.md#sharp-threshold-for-ordinary-and-dual-decisions), their nullities are

```math
      d=y-r,\qquad u=R-r-1+f,\qquad r=\mathrm{rank}(A_S).
```

Fix integers $`4\le b,c\le g/4`$ and put

```math
 \lambda=\left\lfloor\frac{g-b}{2}\right\rfloor,\qquad
 W=g-1-\lambda=\left\lceil\frac{g+b-2}{2}\right\rceil .
```

Thus $`b\le W\lt g`$ and $`\lambda+b-1\le W\le\lambda+b`$. At a deadline $h$ the positive output for **its own** side must satisfy only

```math
 \begin{array}{ll}
  0 & \text{if the mark is absent from the span and nullity is at most }h,\\[0pt]
  1 & \text{if the mark is in the span and nullity lies in }[h-W,h-W+b].
 \end{array}                                                         \qquad (1)
```

A negative deadline is constant zero. Define $`F_i`$ by (1) on the ordinary side with $`h=i+\lambda`$ and $`G_j`$ on the complementary side with $h=j+R-a$. Indices run over nonnegative multiples of $b$ through the first one at or above $a+g+W$, inclusive. For the middle interval problem alone we can cap the grid at the first multiple at or above $7g+W$ since $`d\le7g`$ and $`u+a-R=d-y+a-1+f\le d`$. Write $`G_j^\partial`$ for the syntactic dual of the positive circuit for $`G_j`$. Compute

```math
        \bigvee_i\left(F_i(S)\ \land\ \bigwedge_{j\ge i}G_j^\partial(S)\right),\qquad G_j^\partial(S)=1-G_j(\bar S) .                                \qquad (2)
```

There are no input inversions in (2). Swap gates AND and OR and swap constants throughout the separate complementary computation. Its input wires are $S$. A shared suffix chain takes one AND per additional index. Arithmetic on $d,u,r$ is solely in the proof.

* For a positive take $i$ the first multiple at least $d$. Then $`d\in[i+\lambda-W,i+\lambda-W+b]`$ and $`u+a\le d+R\le j+R`$ for every $`j\ge i`$. This term accepts.
* On a negative, $`d\le i+\lambda`$ forces $`F_i=0`$. Otherwise $`u+a=d+R-y+a-1\ge d+R-g\ge i+R-W`$. Take $j$ the largest multiple at most $u+a+W-R$. It is available, $`j\ge i`$, and $`u\in[j+R-a-W,j+R-a-W+b]`$. Thus $`G_j=1`$ on the complementary mask and this term fails.

The sum $g-1$ in $`\lambda+W`$ uses the extra one in the marked rank on negatives. An output for larger nullities may be arbitrary. In particular a single dual index need not work where the suffix does.

## Supply one deadline

Write $x$ for the nullity on this side. Use a matrix of independent fair binary rows on the $n$ coordinates, with a common sequence of rows for all prefixes if desired. Append

```math
 h_1=h+c
```

rows to the ordinary equations on this side, choosing only deadlines $`h\ge0`$. Take the original target and require zero on the first $`h_0=\max(0,h-W-c)`$ appended rows, with **every** possible binary suffix on the others. At most $`2^{W+2c}`$ right sides occur. The matrix, input and success event are shared. On $`x\le h`$ the common augmented enabled system is independent except with probability at most $`2^{-c}`$. Indeed each nonzero vector of the original enabled kernel survives with probability $`2^{-h_1}`$. A negative stays negative for every right side. When a positive is required, the first $`h_0`$ rows map that kernel onto all $`h_0`$ bits except with probability at most $`2^{-c}`$, using a union over nonzero linear forms and $`x\ge h-W`$. This is automatic at $`h_0=0`$. Adjust any witness to zero out these rows. The remaining values provide one of the prescribed suffixes. Taking the OR over the whole batch supplies (1) if the independent decisions are correct. No test for the good events is made at the input.

One can trade suffix length for residual nullity. For $`0\le z\le W+2c`$ use instead $`h_1=\max(0,h-W-c+z)`$ and the same $`h_0`$. At most $`2^z`$ targets result. It suffices to answer correctly on negative calls of nullity at most $W+2c-z$, and on positive calls of nullity at most $`\max(0,b+2c-z)`$. More precisely, require both signs through the smaller bound and negative soundness through the larger. For any threshold $`t\ge0`$ the event of residual nullity above $t$ requires at least $`2^{t+1}-1`$ surviving nonzero vectors. Its probability is at most

```math
                   \frac{(2^x-1)2^{-h_1}}{2^{t+1}-1}
                   \le 2^{x-h_1-t} .
```

At $`x\le h`$ use $t=W+2c-z$, and for required positives at $`x\le h-W+b`$ use $`t=\max(0,b+2c-z)`$. Each applicable error bound is at most $`2^{-c}`$. For the latter case just the one successful target needs to be accepted. For negative soundness the whole batch has the same nullity. At $z=0$ one right side suffices for these wider promises. At $z=W+2c$ independence alone suffices.

## Repetitions with every gate charged

Take $`b=c=\max(4,\lfloor g/8\rfloor)`$ in the actual constructions. Then $`W+2c\le g+1`$, with the extra bit needed only at $g=16,17$. In particular the right sides fit among $O(P)$ names even at $`g=\lfloor\ell\rfloor`$. We use (2) in two ways.

1. Use the independent end of the tradeoff with one fresh [prefix trial](labels.md) conditional on each chosen matrix. On a fixed independent mask it gives all answers at once except with probability $`P^{-4}`$. This is the implemented choice, further shared by residues as priced below.
2. Alternatively use deterministic promised decisions, possibly after the embedding below. Price **all** these decisions and the OR at one index in one draw jointly. An individual cost $`s_0`$ without sharing justifies at most $`O(2^z(s_0+1))`$ as an upper bound on the needed batch price.

In either version the probability of error on a required answer in one draw is at most $`(5/2)2^{-c}`$, including the embedding allowance in the second version. Use the next odd $`N\ge64n/c`$ independent draws per index. Shared prefixes within a draw are allowed. For each fixed required bit the majority error is at most

```math
       2^N\big((5/2)2^{-c}\big)^{N/2}\le 2^{-Nc/16}\le2^{-4n}.
```

Here $`(5/2)\le2^{3/2}`$ and $`c\ge4`$. Union over at most $`2^n`$ masks and polynomially many indices gives fixed choices correct everywhere needed. First take the OR of right sides per draw, then the majority at **each index**, then (2). Every remaining operation is deterministic. Sharing the outer amplification follows the same principle as [WINDOW's composition](https://github.com/amcnamara/research-complexity/blob/adc74c64a55af2b82e0eced3c945867b1d66b938/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joined-weights/packing.md#one-amplification-after-composition).

For $I$ indices per side and joint price $`s_1`$ per draw per index including all RHS gates, the price is $`O(IN(s_1+1)+IN^2)`$ using binary prefix tables for each majority. A computation shared among more indices may be counted just once if implemented. The bound charges separate calls. As $g$ grows we have $N=O(D)$ for $`D=1+\lfloor P/g\rfloor`$, $I=O(1)$ on the central interval, $I=O(D)$ for unrestricted nullity.

## Price after sharing residues

Apply [WINDOW's count sharing](https://github.com/amcnamara/research-complexity/blob/adc74c64a55af2b82e0eced3c945867b1d66b938/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joined-weights/packing.md#one-table-per-live-residue) to the changed label circuit. In [the table notation](labels.md#prefix-states-and-true-fibers) use $B$ for the anchor and $`L_{i,w}`$ for its live guard. There is at most one live count of each residue modulo $g$ at any prefix because live counts lie between $`B-|S\setminus[i]|`$ and $`|S\cap[i]|`$. Use one table collection per residue. On edges into residue $s$ use the following gates on **all** incoming bits from the skip and include paths respectively.

```math
 \bigvee_{w\equiv s}(L_{i,w}\land L_{i-1,w}),\qquad
 S_i\land\bigvee_{w\equiv s,\ w\ge1}(L_{i,w}\land L_{i-1,w-1}) .
```

An out-of-range guard is zero. These tests select the exact old residue $s$ or $s-1$ with the intended count even across wraparound. A dead destination receives nothing. On an enabled branch only the new equation test reads the integer count beyond these guards. For each constant entry of that equation and either bit value, OR the live guards in the residue having that value at row $w$, using $`w\ge1`$. Thus both signs of a selected coefficient are available where the test is used. Compute products and sums on the two signs by constant size AND/OR truth tables. The projections in (2) of the label construction, translation by the guessed word, temporary maps, old and new labels and votes use the same wiring for every count. At the final state only $w=B$ can be live. The induction matches the separate-count circuit on all masks in the interval, regardless of success of the random choices.

There are $`O(g^2 n)`$ collections, $O(n)$ names per collection and cost $`n\,2^{g+O(\sqrt\ell)}`$ per name. At each prefix and anchor, selecting both signs of $O(n)$ entries across all $O(n)$ candidate rows together costs $`O(n^2)`$ since each count goes to one residue. The final checks for $O(n)$ targets cost at most $`n^3\,2^{g+O(\sqrt\ell)}`$ including all anchors. This gives

```math
 s_1\le P^3\,2^{g+O(\sqrt\ell)} .                                      \qquad (3)
```

This is a **single** trial. Substituting it with $I=O(1)$ above gives an actual deterministic cost for the whole central supplier

```math
      s=O(D(s_1+1)+D^2)
        \le P^4\,2^{g+O(\sqrt\ell)}/g+O(D^2) .                          \qquad (4)
```

For (4) take $n=2M=32P$, $a=M$, complementary lower weight $M-g+1$ and any matrix from the stated central class. It has $`u\le9g`$ and $`d\le7g`$. In particular (4) holds without needing the minimum supports or all-subset rank bound. At every growing $`g\le\ell`$ this gives $`s\le P^{5+o(1)}=o(P^6g^2)`$ and hence $`O(M^6)`$. All outputs are positive circuits on the original mask with no supplied threshold or validity advice. The bound is for the single designated mark of (1). The internal list calculation already includes each right side of a batch.

## Same promises as the middle interval

Here is the reduction to a **single nullity value inside the specified class**, if using abstract promises instead of the implementation before embedding. The raw padded port instance has $n=2P$. For this application take $P'=P$. For a reduction of the central problem itself, $n=32P$, take $P'=16P$. The latter is a fixed-factor change of order for the subcalls only. Both have $n=2P'$, and lower weights $a'=P'$ or $P'-g+1$. Write $M'=16P'$, $m'=M'+2g$, $K=M'-a'-g$.

After appending the trial rows, apply one random linear projection to $m'-K=a'+3g$ rows, common to the ordinary columns and **all** right sides. On a fixed mask the span of the enabled columns and the whole list has dimension at most $a'+g-1+z+1$, since the list lies in an affine translate of a space of dimension at most $z$. Its projection is injective except with probability at most $`2^{-2c}`$ by the nonzero-vector bound, using $`z\le W+2c`$, $`W\lt g`$, $`4c\le g`$. This preserves all the answers and the enabled rank simultaneously.

Adjoin $g$ forced bottom zeros and $K$ forced units and use [the common construction](strips.md#one-matrix-both-signs), with $F=2M'-K-g-n$ disabled positions. There is one fixed ordinary matrix for the list. Give each projected mark separate fair top coordinates. We have $`K\ge2M'/3`$, $`m'-K\le P'+3g`$, $`m'-K-F=n+3g-M'\le-M'/2`$. The three estimates apply to each augmented matrix, including the mark in each condition. A union over $`2^z`$ marks is still exponentially small in $M'$. Give the whole draw a fixed constant on any global failure, determined before there is an input. The probability of global failure is at most $`2^{-2c}`$ eventually. These two extra errors fit the $`(5/2)2^{-c}`$ allowance since $`c\ge4`$.

At enabled size $y'$ the new weight is $M'+y'-a'$. The nullity is exactly $g$ plus the residual nullity on the good event. Consequently it suffices to have a positive supplier for both signs at **exactly** $g$ with the full weight width when $z=W+2c$. In the variable tradeoff add $g$ to each residual bound. All the resulting promises are within the original $[g,7g]$. With $z=0$ and $b,c$ small fixed fractions of $g$, the required negative excess is just over half the width, and the positive excess can be made an arbitrarily small fixed fraction. The unimplemented cost here would be the entire promised batch, including all its right sides. The physical size bound (4) instead uses the common independent trial directly. The changed matrix coordinates in either method evade the original-strip obstruction.

## Verification

[Deadlines.lean](Deadlines.lean) verifies grid rounding, the two cases of (2), the row and excess inequalities and projection room. In Lean 4.19 all use `propext` and `Quot.sound`, with `Classical.choice` also in `slopes`, `veto`, `grid` and `rows`. [deadlines.py](deadlines.py) tries adverse values on every unconstrained bit in 83,664 dimension cases. The suffix always succeeds, and retaining only the same index fails in 35,804 cases. It checks 816,951 parameter cases and 14,025 residue transitions including 209 wraparounds. These are arithmetic and wiring controls. The simultaneous probability and physical counts are hand arguments.
