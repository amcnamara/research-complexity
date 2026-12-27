# Erasure failures, sharp loss and oracle cost

Use [the image model and notation](image.md#exact-model). All examples use one bit of exterior dependence at a fixed block, though computing it may require many gates. The examples restricting the image bound have a fixed observed vector of width $`o(N)`$. Any finite maps can be realized as signals on a paid ordinary DAG without a size upper bound. If a separate exact decision is wanted, compute it alongside and conjoin tautologies on the observed outputs. The vector need only be sufficient per block at each fixed exterior. In the rare example it even suffices for joint decision.

## Opposite neighbors

Fix a typical prefix $p$ and a guessed suffix pattern $g$, chosen independently of the local input. It could be constant zero. Use fresh, distinct suffixes for the trials below. Within a two-address trial use the same suffix on both addresses. For each direction $i$ do the following.

1. Query at prefix $`p\oplus e_i`$ until the answer differs from $g$ at that suffix.
2. Query pairs at prefixes $`0^h`$ and $`e_i`$ until their answers differ.

Advance to the next direction after both successes. Return one on completion, zero if the next trial would exceed $q$ reads. All queries are exterior. Even reserving $q$ suffixes per stage takes $`O(hq)\lt B`$ positions. Each trial succeeds with conditional probability one half under the law in [the image proof](image.md#the-common-law). There is room for at least $`\lfloor q/2\rfloor`$ trials unless already finished. Failure probability is bounded by
```math
\Pr\{\mathrm{Bin}(\lfloor q/2\rfloor,1/2)\lt 2h\}=\exp(-\Omega(q))
```
as $`q/h\to\infty`$ at the assigned budget.

Every successful trace conflicts with the guessed shadow along every axis. More strongly, the second test alone prevents **any** table preserving that trace from ignoring even one prefix coordinate. This holds for every possible local row. Thus choosing a triple to erase after observing the path can fail on almost the whole distribution.

Nevertheless **both** values force separation (2) of [the swap proof](swaps.md#assumptions-and-conclusion). To see this directly for success, prescribe success at the first trial of every stage. The first test pins a neighbor to the complement of the guess. The second pins the center to zero and the unit to one. These $`3h`$ pins fit the budget eventually. Take $`k=\lceil3\log n\rceil`$ disjoint swaps across the colors of $p$. Their orbit of $p$ has weight $`|p|`$ throughout. No pin has that weight, and pins at a common suffix with opposite labels have different weights. The orbit-key witness [(4)](swaps.md#3-simultaneous-swaps-and-a-charged-witness) and substitutions apply. For failure put zero everywhere off the target orbit. No second stage can succeed and this remains true under substitutions. The obstruction is to the erasure certificate, with no forced error of a decision circuit.

### A limit of preserving the whole path

For comparison increase the budget to $`(h+1)r`$ with $`r=\lceil3\log n\rceil`$. At each of $`0^h,e_1,\ldots,e_h`$ query a code of $r$ bits on the same $r$ suffixes. Return one if the codes are pairwise different. Under uniform labels this happens with probability at least $`1-\binom{h+1}{2}2^{-r}`$. It prevents erasure and rules out every nonidentity permutation of prefix coordinates preserving the labels pointwise. A moved unit would have to agree with a different unit.

The one bit is invariant under permuting the unit codes. To realize the bit one, prescribe any distinct codes on those prefixes and zero elsewhere off the target orbit. The prefix tests for all units cost $`O(h)`$ gates using shared conjunctions of negative literals before and after each position. Compute the $r$ suffix tests once. A disjunction of products implements the codes for $`O(hr+rm+h)`$ gates. The target orbit and local pattern fit with room to spare. After transporting a copy to $p$, the codes are still distinct, which suffices for independent replacements. All zero off the orbit gives the other bit. Thus even this stronger obstruction is limited to a proof step. It gives no threshold for failure of the image estimate.

## Sharpness even for fixed probes

Use all $L$ blocks. Designate one position in each. Divide the blocks into consecutive groups of $`q+1`$, shortening the last as needed. At each block output two fields.

* Index the pattern on all its **other** positions among projections of $Y$, with a failure code if absent.
* XOR its designated bit with the parity of the designated bits in the rest of its group. This parity is the selector and needs at most $q$ fixed exterior probes.

At fixed exterior a failure precludes acceptance. Otherwise equality gives the entire local row. Each index needs at most $`w=\lceil\log(|Y|+1)\rceil=O(s\log s)`$ bits, giving width $`O(Lw)=o(N)`$.

Take a face with $t$ free positions per block including every designated bit. At every fixing the first fields contribute at most $`|I|-L`$ bits and there is just one parity per group. Thus
```math
\mathcal D(I,v)\ge L-\lceil L/(q+1)\rceil . \qquad (11)
```
Equality holds for the zero fixing. Each local choice on the other positions occurs in a projection, by ignoring the prefix and testing at most $t$ suffixes as in the [cheap edit calculation](image.md#the-common-law). The group parities vary independently of all these indices. With only the designated bits free the same loss holds at every fixing. This attains the leading loss in (5) even with no adaptive search. Taking a parity across the group need not permit joint decision from the messages alone.

## Rare unrestricted continuations

Here $`\delta=o(1)`$ bounds each selector's probability of continuing after $q$ probes on its **uniform exterior**. We adapt [CHARGE's unrestricted feasibility selector](https://github.com/amcnamara/research-complexity/blob/a41a6cc458a42897779bd5652ada834bae574ec4/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-charge-weight/limits.md#one-unrestricted-exterior-bit-can-defeat-every-large-capped-face) by staggering the exceptional branches. This makes the exceptional sets cover many blocks at **each** assignment.

Prescribe $t$ free positions per block. Mark $`r=\lceil3\log n\rceil\le\min(t,q)`$ of them in a control block. They give a uniform key $`j\in\{0,\ldots,H-1\}`$, $`H=2^r`$, under independent fair input. The control always sends its local projection index or failure. Number the remaining blocks $`i=0,\ldots,L-2`$. Each reads the key from its exterior, then continues only if
```math
(j-i)\bmod H \lt b,\qquad b=\lfloor\delta H\rfloor .
```
Each continuation has probability $`b/H\le\delta`$. On it inspect the entire exterior and set the selector to one exactly when **no** filling of the local row could give a member of $Y$. Otherwise, including on all short paths, set it to zero. A one sends a reserved silence symbol. A zero sends the projection index of the full row or failure. Silence or failure implies rejection. Otherwise every row is available. The width is $`O(L(w+1))`$.

For each key at least $`K=\lfloor(L-1)/H\rfloor b`$ blocks continue. At any fixing, the number of exceptional face words where even one continuing block has an extendible exterior is at most $`L|Y|2^t`$. Indeed there are at most $`|Y|`$ such exteriors per block and at most $`2^t`$ fillings on the face. For nonexceptional words at fixed key the continuing blocks are all silent. The other outputs depend only on their own rows. The control has already used $r$ free bits. Summing over keys gives
```math
|\mathrm{im}(C)_{I,v}|
 \le H\,2^{|I|-r-Kt}+L|Y|2^t
 = 2^{|I|-Kt}+L|Y|2^t . \qquad (12)
```
Here $`|I|=Lt`$ and $`K\le\delta L=o(L)`$. The logarithm of the second term is only $`O(n^2\log n)`$. Since $`K\ge\delta(L-1)-L/H-H`$ and $`t/H=o(1)`$, the loss is at least $`\delta tL-o(L)`$ for **every** fixing. Together (11), (12) and [the upper bound (6)](image.md#exact-model) determine the worst loss up to $`o(L)`$ at the assigned $q$. In particular a tail of $`2/t`$ can force about $`2L`$ lost bits. This refutes the proposed $`L+o(L)`$ image guarantee at that tail. The [ordinary gate calculation](image.md#price-and-limits) still works there.

## The short zero path control

The [supervisor's hour-one argument](https://github.com/amcnamara/research-complexity/blob/571304a20d956efd9a9d40fc5fb107cd000f041c/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-042444-hour-01.md#outside-selectors-with-short-certificates) already applies to every everywhere-short adaptive tree. Retain the zero paths. Set all their queried positions to zero, also their copies at the same suffix in the corresponding target block, and bypass uncovered and atypical blocks. The total removed is at most $`2qL+u+L B\exp(-\Omega(n))=o(N)`$.

For the sparse ball of radius $`\lfloor n\log n/2\rfloor`$ each row restricted in this way can be repeated on all prefixes within budget. Test its nonzero suffixes by shared chunk equalities. On the repeated table the zero certificate for that row holds, including after replacing any equal-weight copies by another such row. Both rows vanish on every certificate suffix. The [prefix argument](https://github.com/amcnamara/research-complexity/blob/a9cd91032731962ef6b95e59ead42905e0f9f3d1/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-035444-prefix.md) therefore forces them to be distinguished. All typical prefixes have more than $`\log|Y|`$ equal-weight copies. Append the bypassed raw inputs, including all zeroed positions, to the outputs computed on the zeroed table. The resulting $`o(N)`$ outputs are injective on the original sparse ball. [Zhang v1, Theorem 1.1, pp. 2–3](https://zenodo.org/records/25438060/files/paper_cc_journal_zenodo.pdf#page=2) gives $`(3-o(1))N`$ ordinary gates once across the shared union, allowing a common constant for the zeroing.

That proof makes no guarantee for faces prescribed before the deletion. Also, the tail hypothesis need not give short zero paths. For example read $`\lceil3\log n\rceil`$ designated exterior bits. If any designated bit is one, return zero. On all zeros, return the parity of **all** remaining exterior bits. The continuation probability is at most $`n^{-3}`$, yet a certificate at zero must fix every remaining bit. The image result includes this case.

## Oracle costs

Use the [MERGE projection tree](https://github.com/amcnamara/research-complexity/blob/631e983a5990a58374c8b0e1a296ba6adedbbbf3/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge/decision.md#smaller-oracle-interface) and [ORACLE's pin conventions](https://github.com/amcnamara/research-complexity/blob/38e8058fb8a3192ad135abe8cbf75f8b2d384189/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-oracle-balanced/oracle.md#realizing-the-supported-interface). A single arbitrary external Boolean language gives one answer per unit query gate. A query exposes its answer only. Count arity, total pins and nesting as separate resources. Keep the same exact charged $Y$.

For each subset of positions needed in the tree, a $w$-bit label indexes its pattern among projections of $Y$ or indicates failure. The bottom level takes $B$ raw bits per node. Group up to $`a=2^{\lfloor\log s\rfloor}`$ nodes per parent. For a disjoint union of at most $a$ sets, failure propagates. Otherwise the labels determine the concatenated pattern, so a query for each output digit computes its index or failure on the union. At the root test membership. There are $`O(L)`$ nodes. For (11) add projection outputs omitting the designated positions, and one parity query per group, routed to its members. The exact decision can use the unmodified tree.

For (12) add **one downward pass**. At the root the empty exterior has a fixed label. Given the exterior label of a parent and the inside labels of the siblings of a child, compute the exterior label of this child. These disjoint sets cover its complement and number at most $a$. A failure in one again forces failure. Thus $w$ queries per edge suffice for **all** exteriors. At each leaf the exterior failure flag together with the control bits implements the stipulated selector. Compute the message digits directly by queries on these data and the leaf label, with no control reads needed for the control itself. Only the specified messages form $C$. The larger internal set of labels need not satisfy the image upper example (12).

Headers of $`O(n+\log w)`$ pins specify dimensions, mode, location and digit for a single language. Use two paid ordinary constants with fan-out. With $`aw=O(B)`$, both constructions satisfy
```math
\begin{aligned}
\text{query gates}&=O(Lw)=O(N/s),&
\text{maximum arity}&=O(B)=O(s^2\log s),\\[0pt]
\text{nesting}&\le 2\lceil\log_a L\rceil+O(1)=O(n/\log s),&
\text{total query pins}&=O(Ns\log s).
\end{aligned} \qquad (13)
```
The baseline unmasked leaf indices alone already give an interface satisfying (5) with constant selectors. The combinatorial image proof applies to it unchanged. The [ordinary cut proof](https://github.com/amcnamara/research-complexity/blob/6a77fd1c472b5dbd5d38664a2181e9cd90818d19/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-charge-semantic/cost.md#a-general-capped-face-inequality) counts at most two incoming pins per physical gate and cannot charge such queries at unit price. These oracle upper bounds assert nothing about the ordinary complexity of the projection maps or how arbitrary exterior selectors are implemented.

## Finite controls

[faces.py](faces.py) checks 81 small adaptive maps, 788 fibers and 5,184 replay comparisons. It checks (11) on 21 partitions and 123,792 words. For (12) a relation permitting at most one nonzero block gives 128 combinations of triggers and fixings with 131,072 face words and 64 exact counts without exceptions. For the downward pass, 1,008 evaluations check 7,488 exterior leaf labels. There are also 33,024 code assignments with 6,744 distinct-code cases and three finite checks of the binomial tail. These are finite controls for the arguments, with no MCSP solver or ordinary circuit-size upper bound.

```sh
python3 -B programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-erasure/faces.py
```
