# Testing auxiliary circuits with internal negations

The depth obstruction can measure **ordinary** bounded-depth descriptions of the encoder outputs. Only the resulting positive encoder and clips are offered as the priced representation. For the lower bound we give their designer the additional freedom to supply a different descriptive circuit, with NOTs anywhere, for each promised pair. These descriptions are used to prove a restriction estimate. They are never used as gates of a positive computation.

## Balanced version of a blockwise switching argument

Compare Carmosino, Hoover, Impagliazzo, Kabanets and Kolokolova, [ICALP 2021, Definition 9 and Lemmas 10 and 15](https://drops.dagstuhl.de/storage/00lipics/lipics-vol198-icalp2021/LIPIcs.ICALP.2021.44/LIPIcs.ICALP.2021.44.pdf#page=5). Their [decision tree argument](https://drops.dagstuhl.de/storage/00lipics/lipics-vol198-icalp2021/LIPIcs.ICALP.2021.44/LIPIcs.ICALP.2021.44.pdf#page=8) leaves one variable in every block with arbitrary fixed bits sampled uniformly. We need an equal number of fixed zeros and ones **in each block**, to preserve all the majorities. Conditioning their final probability on that event would introduce a loss exponential in the block count. Here is a direct adaptation of the term-location argument, using counts for central weights and finishing a whole term at the stopping point.

Let $q$ be any Boolean function with $`\min(C_0,C_1)\le w`$, with no monotonicity assumption. Certificates may specify either bit value in any position. Under the same restriction as [equation (1)](pivots.md), on any number $m$ of odd blocks of size $M$,

```math
\Pr[D(q)\ge h]\le (32w/(M+1))^h\qquad (h\ge1),
\qquad (23)
```

where $D$ measures the restricted decision depth. If $`w=0`$ the function is constant. Otherwise pass to the complement if necessary and take a width $w$ DNF, using one certificate for value one per accepting input. The terms may have negative literals. Remove repeated literals and contradictory terms, then order terms and literal positions.

Fix a restriction. At each node take the first term not yet falsified. If none exists, or if that term is already satisfied, stop. Otherwise query every free variable in that term in order, irrespective of intermediate answers, then recurse. This tree has depth at least the minimum decision depth. If its depth reaches $h$, choose one such path deterministically and stop at the end of its first full query group reaching $h$. Write $d$ for its length, so $`h\le d\le h+w-1`$. Each query touches a new block since there is exactly one free variable per block.

Put $`a=(M+1)/2`$ and $`B=\binom Ma`$. Per block there are $`aB`$ restrictions, by choosing the high endpoint and then one of its ones. There are $`2B`$ full words of either central weight in total. Count restrictions giving a fixed $d$ by recording the following information.

1. Complete each queried block by satisfying the queried literal of its group. Complete each untouched block either way. This gives $`2^{m-d}`$ versions for each such restriction.
2. Record for each query the literal index in its term, its actual path answer, and a bit ending the group. There are at most $`(4w)^d`$ possible records.
3. For each untouched block, in block order after the queried blocks have been located, supply the position of the star among the $a$ majority positions of its completed word. There are $`a^{m-d}`$ choices.

These data recover the restriction and the chosen completion. In the completed word, the first group comes from the first satisfied term. Earlier terms were already falsified by fixed coordinates. Every free variable of the selected term was completed to satisfy it. Read the indices, mark these positions and replace their bits by the actual path answers. At the next group, earlier terms are now falsified by fixed bits and those restored answers. The same reasoning locates this next term, continuing to the end of the record. Turn every marked position back into a free variable. The indices for the remaining blocks complete the recovery. No list specifying the touched blocks is needed.

Dividing by $`2^{m-d}(aB)^m`$, the probability for this $d$ is at most

```math
\frac{(2B)^m(4w)^d a^{m-d}}{2^{m-d}(aB)^m}
=\left(\frac{8w}{a}\right)^d .
```

For $`8w/a\ge1/2`$ the claimed bound is trivial. Otherwise sum the geometric series from $h$ upward and use $`2(8w/a)^h\le(16w/a)^h`$. This proves (23). The shorter positive argument (1) retains a better constant and gives a conditional estimate at each fixed endpoint on one side.

## Recovering a positive circuit

Take the path test of [equation (13)](layers.md#what-counts-as-an-allowed-separator), allowing arbitrary Boolean local functions, replacing $32$ by $256$ in $`d_v`$ and using ordinary certificate sizes. Every other numerical condition is unchanged. Positive direct labels with their original $`M/32`$ bound may be mixed in. Negations may be folded into neighboring local truth tables at no increase in certificate complexity. Alternatively count them as ordinary nodes in the descriptive circuit.

For each required pair $`Y_j,Z_j`$ permit one of two guarantees on a descriptive output $q$. Write $`\downarrow Z_j`$ for all points beneath some member of $`Z_j`$, and $`\uparrow Y_j`$ dually.

* It is one on $`Y_j`$ and zero on $`\downarrow Z_j`$.
* It is one on $`\uparrow Y_j`$ and zero on $`Z_j`$.

Every description of the actual increasing output qualifies. The same guarantees can use the pairs (8) separately by pattern. Directly at the start of an interval, the certificate for the local function can be realized by tree paths on each requested incoming bit, just as in (14). The resulting function may be arbitrary, so apply (23). Since $`3^{d_v}\ge256b_v w_v`$, this again gives tails $`8^{-j}`$. The timing, union and expectation bounds of [the path argument](layers.md#applying-the-intervals-gate-by-gate) follow.

After restriction, in the first case replace the resulting function $R$ by its upward closure $`\bigvee_{u\le x} R(u)`$ and in the second by $`\bigwedge_{u\ge x} R(u)`$. This is done **after** restricting. Use a tree with no repeated query on a path, removing redundant queries if needed. The substitution is positive, so the first operation retains every required zero and the second retains every required one. At a node querying bit $b$, with child closures $`R_0',R_1'`$, use respectively

```math
R_0'\lor(b\land R_1'),\qquad
R_1'\land(b\lor R_0').
\qquad (24)
```

For instance the upward closure at zero has only the zero child available and at one may use either child. Both constructions cost two positive gates per internal node.

There is a certificate subtlety here. A tree of depth $d$ gives terms of size at most $d$ for its upward closure, but the zero certificates need not follow a single path of the tree. Both sides must be controlled to use (7).

Consider $`2^k`$ data bits indexed by $k$ address bits. The function reading the addressed bit has depth at most $`k+1`$. Its upward closure with the address all ones is OR of every data bit, so at that address with zero data the zero certificate needs at least $`2^k`$ positions. This obstruction concerns the inference from the given tree to the certificates of the closure. It does not lower-bound every separator.

Use either of the following two path tests.

* If each descriptive output is itself increasing on the raw cube, its restricted function is already increasing. Its two certificates are bounded by its tree depth. In this case use the full allowance $D$ in (13) with the new delays. Internal negations cause no further loss.
* For the more general outputs, finish their descriptive computations by time $`D-d_*`$ where $`d_*=\lceil\log_3(32h)\rceil`$. Assume $`D\ge d_*`$. At this time apply (24) on the current variables. Whenever a descriptive output has depth below $h$, the upward closure has certificates for value one of size at most $h$ from accepting paths by retaining only the queried ones. Dually the downward operation has certificates for value zero of size at most $h$. **Use the final interval** of $`d_*`$ rounds to apply (1) to these increasing closures. Conditional on the history to its start and the resulting grouping of that interval, (1) gives $`8^{-j}`$ tails again. Each closure retains the requirements at all later substitutions.

For mixtures, require the earlier finish only on paths to outputs needing closure. On success of the $J$ descriptive gates, every extra final interval starts with the required short side. Count its failure only with that starting condition, exactly as for (14). Together with the direct labels this costs at most $`(J+L)8^{-h}`$ in failure probability. The same truncated expectation $`(7/6)L`$ holds at the final outputs. We synthesize just the final small trees, so the price of (2) is unchanged. No descriptive gate is included in the constructed circuit.

Consequently (5), (9) and (18) hold with these enlarged options. For (18) the final positive replacements may vary with the restriction. Conditional on any successful restriction they give a safe signal on the entire outer live side and cover every assigned point on the other side, which is exactly what (16) requires. The law of the lifted endpoints is unchanged.

In [the family and circumstances of (15)](layers.md#consequence-for-all-representations-on-the-price-example), the bound

```math
(1-o(1))\frac{\log_2 l}{\log_2\log_2 l}
\qquad (25)
```

therefore applies even to polynomial-size unbounded fan-in AND/OR descriptions with arbitrary internal NOTs. Here depth counts just AND and OR. Indeed signs of inputs to these gates can be absorbed into their local functions, with smaller certificate size at most one. Chains of NOTs contract to a single sign, and a final sign can be absorbed by copying the last gate with complemented output if necessary. Raw signed projections can use one unary gate. This costs at most one extra level and a polynomial number of descriptive gates. The maximum duration per gate is $`\lceil\log_3(256h)\rceil`$. The optional reserve $`d_*=O(\log\log l)`$ is negligible relative to $`D=(1-o(1))\log_3 l`$. This still leaves the full depth available to the weight threshold and clips.

A signed separator on just the two sets with neither closure guarantee does not justify this proof. For $`Y_j=\{(1,0)\},\ Z_j=\{(0,1)\}`$, the test $`\neg x_2`$ agrees, yet its upward closure accepts the loser and the downward operation rejects the winner. The positive first coordinate suffices. The example tests only the two transformations.
