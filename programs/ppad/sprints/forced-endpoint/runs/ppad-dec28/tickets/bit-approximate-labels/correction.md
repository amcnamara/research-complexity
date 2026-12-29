# Recovering an exact product from different erroneous labels

The desired object here is an exact tensor. It may sum many signed terms. There is no procedure here for locating the first bad bit of an answer, following a path or producing a corrected endpoint.

## Input to the calculation

Fix one Boolean table $H$ on $p$ bits and a batch size $t$. For arbitrary records $`(u_i,z_i)`$ with $`u_i`$ a $p$-bit word and $`z_i`$ a bit, the target entry is

```math
             \prod_{i=1}^t [z_i=H(u_i)] .
```

The records need not be distinct. Suppose we have a bit tensor network on the inputs $`u_i`$ with $t$ additional output indices $`y_i`$. Write its entries $A(u,y)$, over any fixed field. Require, on **every** input,

```math
 \sum_y A(u,y)=1,\qquad A(u,y)\ne 0\ \Longrightarrow\ \#\{i:y_i\ne H(u_i)\}\le r . \qquad (1)
```

It suffices that the individual contributions before summing satisfy the support condition. The mass can have either sign. We need neither a probability distribution nor a common set of reliable positions.

For endpoints, evaluate both mutuality tests on a guessed word $v$. Use weight

```math
    [v\ne0]\,\big([S(P(v))=v]-[P(S(v))=v]\big).
```

Include only the selected readable positions as outputs. Here $S,P$ denote the **target** proposals. The total indegree equals the total outdegree since every mutual edge contributes once to each, even a loop. The zero source contributes $-1$ before exclusion. Thus (1) has mass one with any number of extra sources and sinks. Internal vertices and isolates have zero weight. In characteristic two all nonzero endpoint weights are one. If labels are exact, (1) itself is the desired tensor, with $y$ renamed $z$. This deals with multiplicity separately.

## The selected differences

For fixed $u,y$ write $`h_i=H(u_i)`$ and $`s_i=(-1)^{[z_i=y_i]}`$. On one record,

```math
                  [z_i=h_i]=[z_i=y_i]+s_i[h_i=1-y_i].
```

If $`y_i=h_i`$ the second term vanishes. Otherwise the first term either vanishes or is cancelled. Multiply over all records. Whenever $`A(u,y)\ne 0`$ every term selecting more than $r$ second summands is zero, even if $z$ itself is incorrect. Therefore

```math
 \prod_i [z_i=h_i]=\sum_y A(u,y)\sum_{J:\,|J|\le r}\left(\prod_{i\notin J}[z_i=y_i]\right)\left(\prod_{i\in J}s_i\right)\prod_{i\in J}[H(u_i)=1-y_i]. \qquad (2)
```

The inner sum equals the desired entry **separately for each supported $y$**. The mass identity applies afterwards. The selector bits of $J$ are summed variables. They are never asked to identify the errors. In particular a true answer with the same coordinate wrong at every lift still has a surviving term. On false answers the negative terms matter.

## Cost of one replacement

Use networks of arity at most three on binary wires, counting tensors and wires including the exterior ones. Boolean two-input gates become three-bit predicates, with equality trees for all repeated uses and one summation per internal bit. Such a circuit has one consistent setting of its work bits on every input. Signs are local weights in the same field. No division by a multiplicity is allowed.

Fix $`r\le b\lt t`$. Suppose a deterministic circuit for the following operation has size $W$. Given $t$ records, one selector bit each and at most $r$ selections, put the selected records once each in $b$ slots in any order and fill unused slots by a specified dummy record. Use just the selected payloads $`(u_i,1-y_i)`$ from (2). A dummy is $`(0^p,H(0^p))`$. It passes even if the actual table is constant zero. The positions of dummies do not matter.

A copy of $A$ of volume $V$, that circuit, and $`O(t(p+\log(t+1)))`$ other volume replace the $t$ exact tests by $b$ exact tests. This includes all incident bits, the selector sum, the size check $`|J|\le r`$ by an ordinary binary counter, the products in (2) outside the new tests, padding and splitting the record inputs for reuse. One can require the count check by a single pin. Even a circuit output on an oversize selection is fully specified, and the pin rejects it. Only the smaller exact product remains to be implemented. There is one circuit on all terms. In particular the $`2^t`$ possible selector lists do not allocate separate copies.

## Only one available width is needed

For $N$ arbitrary input records, while at least $t$ remain, replace the first $t$ by $b$ and keep the others untouched. An untouched wire need only run to its actual next use. The groupings depend on counts alone. A replacement is valid under every later contraction by (2), including on inputs formed from earlier selected records. Every factor in the term sum uses its own internal indices. A dummy at one step can itself be corrupted in the next approximate batch.

The number of replacements is at most $N/(t-b)$ because each removes $t-b$ slots. Evaluate the final fewer than $t$ records exactly by direct table trees. This costs $`O(t2^p)`$ including copy trees for the address bits. Thus, if $`W=O(t(p+\log(t+1)))`$, the volume for **every** $N$ is

```math
     O\left(\frac{N}{t-b}\big(V+t(p+\log(t+1))\big)+t2^p\right). \qquad (3)
```

The additive term depends on the one chosen width and the table domain. There is no use of an approximate network at any smaller width, and no claim of linear cost for one small batch using this estimate. If $b=7t/8$ there are at most $8N$ record positions processed across full replacements. If $r=0$ no correction is needed at all.

[Correction.lean](Correction.lean) verifies the bit identity, the truncated subset expansion and the mass-one summation for arbitrary integer weights with a shared target value. The proofs use integer sums, so the identities also hold after reduction into any field. It also verifies the telescoping count and the factor eight. The network conversion is by hand.

Run `python3 -B replay.py`. The controls check 37,448 triples of true, requested and read words, 4,096 signed sums with extra endpoints, and 16,384 nested entries on six records with repeated addresses. They include persistent and changing errors, cycles, a loop and isolates. Ignoring the sign gives two instead of zero for the integer test with true bit zero and requested and read bits one. A truncation below the actual Hamming error can lose even a true entry. These are controls on the identity, using direct lists for the selected slots.
