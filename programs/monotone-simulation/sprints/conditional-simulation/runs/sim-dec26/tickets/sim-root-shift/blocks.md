# Fix most coordinates of several words in one hard pair

**Structural transfer.** Let $`L=\log_2 n`$. Suppose the exact [K3 family](https://arxiv.org/pdf/2612.00464v1#page=7) has ordinary circuit size at most $`n^A`$ for all sufficiently large lengths. A promise consists of two sets of rows requiring answers one and zero. They have ordinary membership circuits of size $`n^{O(1)}`$. A row has polynomial length and includes a fixed number $v$ of words of $m$ bits, $`m=n^{O(1)}`$. Other fields are unrestricted. On each word the positive rows have weight $t$ and the negative rows weight $t+g$ with $`0\le g\le r=O(L)`$. These weights may differ across the $v$ words. A positive separator sees the row through binary AND and OR alone. Ordinary circuits can also use unary NOT, including on inputs. Count gates of a nonuniform DAG, with constants, wires and fan-out free.

Partition the $m$ coordinates into $`B=O(L)`$ blocks. Suppose the following restricted promises all admit positive separators of size $`n^C`$ for a **fixed** $C$.

* For each word, fix a baseline count vector across the blocks, and a nonnegative increment vector of total $g$. On the two sides require the baseline and the baseline plus the increment respectively.
* For each word, in every block with zero increment for it, fix that entire block of that word **identically on both sides**. All other promises on the rows remain in effect.

Then the original promise admits a positive separator of size $`n^{O(1)}`$. The exponent depends only on the stated bounds. This applies if the restrictions are imposed in addition to any earlier splits of the two sets by polynomially many labels of polynomial ordinary cost. One may in particular assign a partition to each positive row from a polynomial list, solving it against the entire negative domain.

Thus genuine hardness at a sufficiently large degree persists in **one** restricted promise with at most $vr$ blocks still differing in any of the words. The number of possible common patterns can far exceed any polynomial. The proof pays for selecting a circuit by those patterns. The statement is about exact separation. A change of laws in using its contrapositive needs its own argument.

## Short labels of count vectors

For one word write $`h(x)`$ for the vector of block counts in this proof only. Let $`\mathcal D`$ consist of all nonnegative integer vectors on $B$ blocks of total $g$. Its size is $`N=\binom{B+g-1}{g}\le 2^{B+g}`$. Fix coefficients for an additive map

```math
 H(a)=\sum_{j=1}^B c_j a_j \pmod M,\qquad
 M=1+(g+1)N^2
 \qquad (1)
```

injective on $`\mathcal D`$. Indeed for distinct vectors, condition on all coefficients except one where they differ. The remaining nonzero difference has magnitude at most $g$, so at most $g$ residues solve the equality. Independent uniform coefficients therefore give a collision with probability at most $g/M$ per pair. At $g=0$ there is only one vector.

Split each side by $`H(h(x))`$ in every word. There are at most $`\prod M^2`$ pairs of labels. Given separators for all pairs, AND over the negative labels at each positive label, then OR over the positive labels. This is the two-position case of [SYNTH (4)](https://github.com/amcnamara/research-complexity/blob/a2d36e03150bfd6efa9d270c546850f27412fe2f/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-laws/windows.md#gluing-at-a-shared-position). The splits need no positive recognition. A product of the two list sizes pays for the copies. Fix a label pair $`\alpha,\beta`$ for the word in question.

For actual input $x$ call a subset $`z\subseteq x`$ feasible when $`|z|=t`$ and $`H(h(z))=\alpha`$. Test existence positively. Every positive row passes and its unique feasible subset is the word itself. Reject a row if feasibility fails in any word by ANDing all tests into the final answer. On a passing negative row,

```math
 h(x)-h(z)\in\mathcal D,\qquad
 H(h(x)-h(z))=\beta-\alpha .
 \qquad (2)
```

Thus the removed counts equal one vector $d$ fixed by the labels, for **every** feasible subset. If no such vector exists, the feasibility test alone suffices. Otherwise use this $d$ as the increment vector. For either kind of passing row all feasible subsets have **one common profile on that row**. The profiles of different rows with the same label can differ.

## Positive inputs for a signed description

Compute whether a feasible subset has count $a$ in block $j$, for every $j,a$. Exactly one flag per block fires on a passing row. The OR of the other flags gives the negative of each flag there. At every block with $`d_j=0`$, every feasible subset keeps every present bit in the block. For an individual coordinate there, existence of a feasible subset omitting it is its exact negative bit. We now have both signs of the baseline profile and all the requested stable bits, in every word. Call this combined string the context. No raw negative bit of any varying block has been given to the circuit.

For each existence test process the coordinates in order. Start with one occupied state at zero. Track selected size, residue and, if requested, count in one block. Copy a state forward or take the next coordinate, ANDing with its input and adding the fixed contributions to the state indices. OR incoming alternatives. To omit a coordinate allow only copying there. These tables have $`O(m^3 M)`$ gates per run including all layers, and $`O(m+B+1)`$ runs per word suffice. Count the ORs for the negative flags as well. All outputs outside the passing domain are harmless. Equations (1) and (2) never assign a free wire to a subtraction on the data.

## Choosing among more than polynomially many contexts

Here we use **all lengths** of ordinary K3. Recall [ROOT's restriction and compatibility graph](https://github.com/amcnamara/research-complexity/blob/8fb51528d0eb5aab1b30aa6685c7c63bd931db78/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-restrictions/restrictions.md#a-separate-restriction-for-every-small-tree). For an ordinary size-$S$ Boolean predicate of parameters and quantified bits, existence over the latter has ordinary size polynomial in $S$ and the input length. For completeness, encode each gate by a part of its consistent local assignments, include input parts, and require the designated output one. Edges across parts enforce agreement on shared wires. Use a singleton anchor whose edges to the two options for each parameter enable just its given value. Both signs are allowed in this ordinary calculation. Free quantified inputs can choose either bit. Add trivial parts as needed. A clique meeting all parts is equivalent to a consistent accepting assignment. For $P$ parts on $U$ vertices, add $`(U-2P)_+`$ universal vertices or $`(2P-U)_+`$ isolated vertices. At $`v'=2\max(P,U-P)`$ vertices the half threshold gives exactly this test. The restriction at length $`8(v')^2`$ supplies it at ordinary cost $`(8(v')^2)^A`$, plus ordinary input wiring and signs. Bounded lengths can be hardwired. Complementation gives a universal quantifier too. A fixed number of successive quantified blocks therefore costs one polynomial even on descriptions of polynomial size.

For each context require a description of a positive circuit with at most $`\lceil n^C\rceil`$ gates correct on **every** row of either class with that context. Check class membership, labels, feasibility and context by ordinary circuits. Check the gate order and the answer by ordinary evaluation. The predicate that a given prefix has an admissible completion uses one existential block for the rest of the description and one universal block for the row. This is a size argument about circuit descriptions. It assumes no uniform procedure for constructing the nonuniform ordinary family.

Take a fixed-length encoding, of length $`D=n^{O(1)}`$ including the output selector. Use $D$ copies of the prefix predicate choosing zero whenever it keeps an extension. An initial extension exists on each encountered context by the restricted hypothesis. Induction selects a whole correct description. Its inputs consist solely of the context in both signs and constants. Dual rails therefore evaluate this ordinary circuit positively and give both signs of the description, with at most twice the binary gates. This is where charge for selection replaces an enumeration of the contexts.

Finally evaluate that description on the row by a **positive** circuit. One-hot indices and type flags can be formed from description rails alone. Select each operand by OR of the earlier values ANDed with their respective indices. Compute both gate types and select by flags. Include constants, raw inputs and a final output choice. For row length $u$ and $T$ gates, even $`O((u+T+1)^3)`$ gates suffice. No sign of a raw input occurs in the choice of gate data. This selector, feasibility tests and the product of label counts give the asserted price.

A specification of a common pattern may have empty sides. The constant separator on the other side handles it. The proof also works with extra polynomially many **bits in both signs** already supplied on passing rows. Arbitrary hidden row annotations would need a separate argument.

## Checks

[Blocks.lean](Blocks.lean) verifies uniqueness of removed counts under additivity and injectivity, membership stability, the omission rail and extension of a descriptor prefix. [blocks.py](blocks.py) checks 60 positive tables with composite moduli, 125,234 passing pairs, 22,798 rejected pairs and 1,628,643 omission checks. In 51,996 passing pairs the inferred baselines differ between rows. The final test makes 10,608 evaluations across pairs of separable partial truth tables on two bits. The additive label existence, all-length ordinary transfer and asymptotic gate count are hand proofs. The replay uses finite truth tables only.
