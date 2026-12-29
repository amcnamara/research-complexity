# Polynomial mass with sublinear common parity rank

**PROOF · mass · candidate.** On the switched count chain, polynomial real mass is possible with $`O(n/\log\log n)`$ shared affine directions. One test per term with an original source suffices. There is a charged proof with the same readings on those terms. It needs additional directions on error terms. All bounds below count signed units before collection.

## Model and dimensions

Use [the earlier rules](../bit-extensions/projection.md#rules-and-input) and the [fixed generator](https://github.com/amcnamara/research-complexity/tree/ab31d097a0f201e4a3538f630ba4c8fdc12df86e/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary-sparse-cost) at `ab31d097a0f201e4a3538f630ba4c8fdc12df86e`. An original term fixes a complete forbidden pattern of one clause and may fix any other literals of either polarity. Its helper literals evaluate to affine bits of the original lifted input $x$ over $`\mathbb F_2`$. The common rank $r$ is the dimension of the joint span of the linear parts of **all** such readings, as in [the earlier lower bound (6)](../bit-extensions/affine.md). Substitution requires the sum to be one on every $x$ with helpers evaluated. Charged proofs additionally allow a wrong gate row, fixing all its inputs and incorrect output, with any literal refinements. They require one on every joint assignment, including arbitrary errors in the fixed acyclic definitions. We also report the rank counting readings on both kinds of terms. Mass is the sum of absolute real coefficients. No promise, approximation, randomness or adaptive choice of tests enters these identities.

Take $`m=\lceil\log_2(8n)\rceil`$, $`M=2^m`$, $`R=512(2m-1)`$. We only need the first link of `cost.py:gates`. Its starting word has $`2n+1`$ ones and zeros elsewhere. Each of $R$ rows has $`M/2`$ switches with two incoming and two fresh outgoing wires each. A switch requires equality of the two counts. Final comparisons require two consecutive copies of each of $2n$ activity bits, padded with zeros. A raw wire or activity is the XOR of two private original input bits. Every lifted preimage of a forbidden local pattern gives a clause. All the later links can have arbitrary assignments.

Use one step per switch and one per consecutive comparison pair, for $`S=(R+1)M/2`$ steps. The discrepancy $`e_v`$ of step $v$ is the XOR of its four ports for a switch, or of its two final wires for a comparison pair, whose equal targets cancel. Whenever $`e_v=1`$, the switch counts differ or at least one comparison fails. The XOR of all discrepancies is one, since each nonconstant wire appears twice. No converse is needed.

## Group consecutive levels of switches

In abstract binary labels the switch directions in each copy of `slice.py:ports` are

```math
0,1,\ldots,m-1,m-2,\ldots,0 .
```

In direction $t$ a switch joins the two labels differing only at bit $t$ on both sides. Indeed start with labels $`(x_{m-1},\ldots,x_0)`$. After $t$ outward splits the physical index has bits $`(x_0,\ldots,x_{t-1},x_{m-1},\ldots,x_t)`$. The first split sends consecutive positions to corresponding positions in two halves. Recursing in each half gives the asserted order. The middle row pairs the last bit in place, and the remaining rows undo the splits. Thus outside a whole copy the labels are the physical indices again.

Take $`1\le d\le\lfloor\log_2 m\rfloor`$ and $`b=2^d`$. In each copy divide the first $m$ rows and separately the last $`m-1`$ rows into slabs of at most $d$ consecutive rows, filling each except possibly the last. The active directions lie in an interval of $d$ bit positions, padding a short slab with inactive directions. Fixing all other bits partitions the slab into independent batches of $b$ wires. Give the final comparisons a separate slab using the lowest $d$ bits so every pair stays together. The numbers of slabs and batches are

```math
L=512\left(\left\lceil m/d\right\rceil+
 \left\lceil(m-1)/d\right\rceil\right)+1,
\qquad G=LM/b . \qquad (1)
```

In a slab visit batches in increasing order of the fixed high bits, then of the fixed low bits. Finish each batch in row order before starting the next. Write $`\Delta_j`$ for the XOR of the discrepancies of batch $j$. All internal wires cancel, leaving its input and output wires, with no output in the comparison slab. Put

```math
H_0=1,\qquad H_j=1\oplus\bigoplus_{i=1}^j\Delta_i,\qquad H_G=0 .
```

Expose just the intermediate $H$ bits. For step $v$ in batch $j$, let $Z$ equal $`H_{j-1}`$ XOR the discrepancies of the preceding steps **in this batch**. Supply the real difference

```math
Z-(Z\oplus e_v). \qquad (2)
```

These differences sum to one by cancellation. Within a batch, the partial XOR needs only its $b$ input wires and at most $b$ current wires. Start with the inputs as current wires. Each switch replaces its two incoming wires by its outgoing pair, cancelling the old pair. For comparisons only the processed final wires are needed. This accounting holds on arbitrary inputs.

To express (2), enumerate the lifted bits of those wires, the local ports including any common comparison target, and the single old helper if nonconstant. On each assignment with $`e_v=1`$ use one signed unit with sign given by (2), selecting one violated clause on the fixed pattern. This covers both polarities and retains one original source even if several are possible. Width is at most $`4b+9`$. The list has mass at most $`S2^{4b+9}`$.

**Joint rank.** Form a multigraph on batches, with one edge per raw wire between adjacent slabs. A wire contributes both its private lifted coordinates to exactly the two incident batch discrepancies. This graph is connected. Before grouping, every input position can reach every final position by the first complete sweep of directions and subsequent straight choices. Every switch lies on a through path and the comparisons attach at the end. Identifying all steps of each batch preserves connectivity. Thus the only zero combinations of the linear parts of $`\Delta_j`$ are the empty and full subsets. Triangular prefix summation gives rank exactly $`G-1`$ for the designated readings. Each intermediate reading occurs on original terms, since the next batch contains a step with nonconstant discrepancy.

With $`d=\lfloor\log_2 m\rfloor`$, this gives $`r=\Theta(n/\log\log n)=o(n)`$. Even mass $`O(n^{1+\varepsilon})`$ for any fixed $`\varepsilon\gt0`$ is possible by reducing $d$ by a sufficiently large constant depending on $`\varepsilon`$ for large $n$. The rank order is unchanged. These are asymptotic bounds in the chain parameter. The whole original indexed description has length $`\Theta(n^2\log^2 n)`$.

**Redundancy test.** Take one lifted coordinate $z$ outside this link. Offer $z$ and all $`H_j\oplus z`$ instead. Expanding each old helper literal into two cubes costs a factor at most two and one more literal. All $G$ readings now contain the same site. Also offer consecutive differences of the masked readings. These extra summaries cost no further rank. The joint rank is $G$ even though one site alone touches $G$ rows. Neither counting distinct summaries nor assuming small influence per coordinate is a rank argument.

## Charged realization

Under substitution one may compute each batch parity by a balanced XOR tree on at most $4b$ bits and compute all prefixes by pair recursion. This takes $`O(LM)`$ binary gates of depth $`O(\log n)`$. We give a separate implementation for charging with the same orders. It reuses the [earlier prefix moves](../bit-extensions/parity.md#prefix-gates-and-cost) only on words **between slabs**. No decoder for any internal wire of a batch is required.

For each of the $`L-1`$ nonconstant boundary words in abstract index order make $M$ decode gates and prefixes $`P(i)`$ of its first $i$ decoded wires $`a_0,\ldots,a_{i-1}`$. Take $`P(0)=0`$. Starting prefixes are constants. For length one use the bit itself. Otherwise pair consecutive bits by XOR, recurse for prefixes $Q$ of the paired word, and set

```math
P(2i)=Q(i),\qquad P(2i+1)=Q(i)\oplus a_{2i}.
```

This adds at most $`2(M-1)`$ gates after decoding, with depth increment at most $2m$. Toggling the three names $`P(i),a_i,P(i+1)`$ in any XOR expression can be done by toggling one defining equation at a time. At even positions use the odd prefix gate. At odd positions expand that prefix, combine the two adjacent wires, then recurse for the parent position. At the base the toggle is empty. At most four local names are needed along the move outside its fixed context. The total number of toggles over a word is less than $3M$, by summing the $`3M/2`$ child operations and recurring on half the length.

For a slab with input prefixes $X$ and output prefixes $Y$, let $A$ be the set of positions in completed batches of that slab. Store its current boundary bit from the following expression, omitting $Y$ in the last slab.

```math
X(M)\oplus\bigoplus_{[\ell,h)\subseteq A}
  \big(X(\ell)\oplus X(h)\oplus Y(\ell)\oplus Y(h)\big). \qquad (3)
```

Use the disjoint maximal intervals of $A$ in this sum. There are at most $`b+1`$. Completed high parts give an initial interval, and for the current high part the completed low bits form a prefix for each of $b$ middle values. Cancel duplicate names, including constants, and use balanced binary XOR gates on the remaining at most $`4b+5`$ names. At slab entrance use $`X(M)`$ itself. At exit (3) reduces literally to $`Y(M)`$ or zero. Reuse that same name for the next entrance. On consistent settings this implements the required $H$ bits by cancellation of completed positions.

On independent assignments to all gates, (2) still sums within a batch to $`H_{j-1}-(H_{j-1}\oplus\Delta_j)`$ with the assigned old name. Add error terms for the difference from $`H_{j-1}\oplus\Delta_j`$ to the assigned $`H_j`$.

1. Fold at most $2b$ lifted pairs in $`\Delta_j`$ into the corresponding decode names. Expand the old stored bit into (3).
2. For each touched position perform its prefix move. This removes its decode bit and toggles the two adjacent prefixes. For constant inputs this already holds by cancellation. The toggles update (3) exactly, since interval endpoints are the surviving adjacent prefixes. Pack the new expression into the next name.
3. Each individual toggle changes an expression by XOR with one gate output and its two inputs, even if some names cancel. Fix those gate bits and the remaining context. The real difference is zero on correct rows. On incorrect rows take one signed unit per setting with that wrong row as its sole source. These differences telescope without assuming correctness anywhere else.

During folding at most $`4b+1`$ names are live before a gate. Unpacking uses at most $`4b+5`$ slots plus the decoded wires. Processing positions can add at most $4b$ prefix endpoints besides these slots, $2b$ decoded wires and the four local names. Packing reverses an expansion. Width $`12b+16`$ suffices throughout. With binary XOR tables this gives

* at most $`3(L-1)M+(4b+4)G`$ gates, twice that many incoming incidences and at most four wrong rows per gate, at depth at most $`1+2m+\lceil\log_2(4b+5)\rceil`$,
* at most $`8(L-1)M+2(4b+4)G`$ gate toggles, since each nonconstant word is traversed twice, and
* total mass $`O(S\,2^{12b+16})`$ including (2), at most $`O(b)`$ occurrences per unit and $`O(b\log n)`$ indexed bits per unit, plus $`O(LM\log n)`$ bits of definitions. A residual times a literal refinement can also express each signed wrong row by fixing the gate inputs and choosing the appropriate sign.

This pays for every use without a physical fan-out bound. All helper readings on original terms together still have rank $`G-1`$. Counting **also** the names in the error list gives exactly $`(L-1)M`$ directions before collection. All helpers are sums of boundary decodes, and every such decode has its own wrong-row move and private lifted pair. Charging and restricting the rank of all charged readings are separate changes to the model.
