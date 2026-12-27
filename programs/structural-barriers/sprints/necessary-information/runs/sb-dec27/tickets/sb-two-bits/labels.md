# A control with exactly two first bits

**Alternate promise tested.** The supplier has three labels. The observer names one slot and guesses the label. A match enables a known answer depending on the observer and reader. A mismatch forces zero. All mismatches remain legal wherever the two predicates permit them. Asking for a single label differs from [checking all except one](https://github.com/amcnamara/research-complexity/blob/1c82382ee9d5fcaa24cb3bfdec61486b562eeaf9/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/erased_symbol.md).

I obtain two tasks on the same domain with optimal separate lengths two and one. Their optimal larger chain lengths have orders $`\sqrt w`$ and one. I also give a direct sublinear upper bound for this kind of test. The [general argument](proof.md) allows any four-message protocol.

## The label test

Let the three entries range independently over $[L]$, where $L$ is even and at least sixteen. Test equality of the entry in the named slot with the proposed value.

Publicly select two of the three slots uniformly. Independently choose a uniform balanced binary coloring at each selected slot. Send the two colors in slot order. In a selected slot accept agreement. In the omitted slot accept with probability $`1/(2(L-1))`$. The true acceptance and false acceptance are

```math
\frac23+\frac1{6(L-1)},\qquad
\frac23\cdot\frac{L-2}{2(L-1)}+\frac1{6(L-1)}
=\frac13-\frac1{6(L-1)}.
```

The strict slack permits dyadic rounding of the entire finite public distribution within total variation $`1/(12(L-1))`$. The two transmitted bits include all control.

For the converse take the supplier word $A$ uniform, the slot $J$ uniform and independent, and compare a true proposal with an independent uniform proposal. The latter matches with probability $1/L$. Pointwise correctness requires an acceptance gap at least $`1/3-2/(3L)\ge7/24`$. For an arbitrary one-bit protocol fix the tape and write the sent bit as a sign $F(A)$. Conditional on $`J=j`$, the total variation between the two joint laws of the sign and proposal equals

```math
\frac12\mathbb E\left|\mathbb E[F\mid A_j]-\mathbb EF\right|.
```

The three centered conditional means are orthogonal by independence. Their sum of squared norms is at most the variance of $F$, hence at most one, by orthogonal projection. Thus the average gap is at most $`1/(2\sqrt3)\lt7/24`$, also after mixing tapes. This excludes **every** one-bit encoder and decoder.

## Same domain, different chain costs

For each integer $`h\ge2`$ use $L=16$. The supplier sees $`x=(A,r)`$ with $`r\in[h]^h`$. The observer sees $`y=(J,v,u,V)`$ with a proposed label $v$, a row $`u\in[h]`$ and a table of $h$ bits. The reader sees $`z=(u',i)`$. The two predicates are $`r_{u'}=i`$ and $`u=u'`$. Compare

```math
[A_J=v]V_i,\qquad [A_J=v]V_1.
```

One rectangle per row and value gives $`w\le h^2`$. For each row and value below $h$, take the supplier word obtained from the all-$h$ word by changing only that row to that value, with a fixed $A$. Pair it with its corresponding reader question. Every rectangle contains at most one of these pairs because crossing different pairs violates the supplier predicate. Summing the fractional cover constraints gives $`w\ge h(h-1)`$.

The test above gives two first bits. Taking $V$ all ones with fixed legal row, word and reader embeds the label test at both tasks. The exact second code sends the answer using $x,y$, and varying the table on a match forces one bit. In the second task the observer can forward the estimated answer directly after the two-bit message. In the first task it can report either the whole table or all zeros according to the test. Conversely fix a match and retain the free table, row and supplier word. This is the [pointwise table lower bound](https://github.com/amcnamara/research-complexity/blob/4ade74e680b9fb6760143b6928a00f6c45040547/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-chain/tradeoff.md#converse-with-the-actual-conditional-index) with $b=1$. Every chain satisfies $`q\ge h2^{-3p/h}/(128\ln 2)`$. Either $`p\ge h`$ or $q$ is at least a fixed fraction of $h$.

## Why enlarging the label alphabet does not suffice

Take the [general contract](proof.md#contract-and-reduction) with an exact second bit. Allow three arbitrary functions $`A_j(x)`$ of the supplier. The observer names one slot and value. Suppose on every legal match the answer is a public function $`F(y,z)`$ and on every legal mismatch zero. We can give both chain messages length $`O(\sqrt w\log(2w))`$ regardless of the label alphabet size. Here is a direct argument explaining the role of the conflict graph.

Use the same $`n=\lceil8w\rceil`$ sampled tiles and the same active sets as in the main proof. For each slot and label define a graph on the tiles. Join two distinct tiles unless some supplier with that label in the slot belongs to **both** left sides. A supplier's true tiles are an independent set in its own graph. Within a matching class, any active tile with a nonempty left side in the class has a well-defined sign at the observer. Use the converted label corresponding to $`F(y,z)`$ at one fixed active question of that tile. For a class member belonging to its left side all such questions have the sign of that supplier's exact bit. In particular any two such active tiles with opposite signs must be joined.

For each of the three slots the supplier starts with all tiles. While a true tile has more than $`\sqrt n`$ remaining neighbors in its graph, name the tile and delete its neighbors. At most $`\sqrt n`$ names are needed. No true tile is deleted. Send the three padded lists and a public three-bit fingerprint per slot. On detecting a mismatch send the zero answer. On a pass the observer uses the proposed class in the named slot and hence can reconstruct the deletions on a match. Remove all vertices of residual degree above $`\sqrt n`$ simultaneously. No true tile is lost. Ignore vertices inactive or empty in the class. If both signs survive then both groups have size at most $`\sqrt n`$. Filter overlaps as in the main proof, here using $`F(y,z)`$ directly at the common questions. Send a default sign and the exceptional indices with control. The report includes enough information to switch the sign using only the reader question, even though the reader may have no description of the class.

The cover failure and the probability of a false fingerprint pass sum to at most $`e^{-4}+1/8`$. The fingerprints are separate from the two-bit test since the chain has its own first budget. This argument uses the availability of just three lists of names. It explains a limitation of the alternate promise without assuming any special form of the competing chains.
