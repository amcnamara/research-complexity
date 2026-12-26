# Implicit sign choices for a native weight interval

**TABLE · reuse · candidate for review.** Yes, an implicit positive continuation can combine exponentially many masks. Unrestricted positive fan-out is safe outside the width bound when it does not conceal a dependence on a chosen sign, or when a separate lifting argument justifies that dependence. Merely removing the positive components from the measured graph fails.

Assume eventual ordinary size $`n^A`$ for native HALF-CLIQUE (HC), on $`n=\binom v2`$ labelled edge bits at clique threshold $`k=\lceil v/2\rceil`$. Fix a polynomial ordinary representation and a retained weight-only word that changes at a central weight $w$ and stays constant for $D$ weights. Freeze that word in the signed answer. Use exact binary positive circuits on the original inputs, free constants, wires and fan-out. The nonuniform representation and all decompositions are chosen before the input. Additional restrictions on a supplied representation remain hypotheses.

## The shared circuit

Write $N$ for the chosen labels, containing the frozen answer's negative raw labels, $`m=|N|`$ and $`p=x\setminus N`$. The OR over [the earlier masks (7)](https://github.com/amcnamara/research-complexity/blob/1d4fb8bd34925edac5514b802d5d2fcc02e56f0d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-history/merged.md) equals existence of **one** $`z\subseteq x\cap N`$ with $`|p|+|z|\ge w`$ on which the frozen answer accepts $`p\cup z`$. This is an identity for the union of all masks. Each negative sign now has a genuine common value.

Supply a tree of bags of size at most $`t+1`$ covering the dependencies among the chosen bits and any auxiliary bits. At each local assignment the required test is a positive wire on $p$. Count $B$ bags after binarizing, $L$ local tests before expansion by assignments and total cost $P$ for the DAG supplying their wires. [Construction (1)–(4)](implicit.md) gives size at most

```math
P+2n^2+2(m+1)+2^{t+1}\left(L+m+4B(m+1)^2\right).
```

A message carries a common boundary assignment and the exact number of chosen ones owned below it. Every label is paid for once at its highest bag. The final threshold uses the outside weight. Separate choices for the same bit or double payment at a join both fail. A fixed $`t\le c\log_2 n`$ and common polynomial bounds on $`P,B,L`$ give one polynomial degree.

## What the test captures

| Finding | Scope |
|---|---|
| [Endpoint bound (5)](endpoints.md) | Even a positive answer correct at a single central weight and decomposable on the chosen labels needs size $`2^{\Omega(h)}`$ when they touch $h$ vertices. A polynomial OR of prewired decompositions with the same chosen set still has $`h=O(\log n)`$. This proof is independent of the ordinary hypothesis. |
| [Sharp example (7)–(8)](sharp.md) | At any fixed width, a block of all edges on $`\Theta(\log n)`$ vertices forces $`2^{\Theta(\log^2 n)}`$ masks and compatible rectangles in the written answer. A path carrying an endpoint subset and two counts has polynomial total cost. Its outside ports read none of the chosen labels. |
| [Earlier block and product, counterexample (6)](controls.md) | Lifting permits the original unrestricted positive component for both examples in the earlier (8), including a product with exponentially many compulsory masks. Ignoring arbitrary reads instead admits a narrow weight counter and separate positive ports for all layers. A positive circuit on the central third would then contradict the classical monotone clique bound. |

The endpoint test bounds the scope of **decomposable** sharing. With all negatives among the choices it already lets padding place their endpoints among spares. In particular this version by itself offers no way around the missing positive-band premise. Measuring the whole source before freezing would be stronger still, implying small full positive HC by taking the upward closure.

## A less restrictive use of the guard

On the interval alone there is a way to dispense with the count. Put $`d=k-2`$ and

```math
a=\left\lfloor\frac{w-1-\binom d2}{d}\right\rfloor,\qquad
m_* = n-w+1-\binom a2 .
```

For large native lengths this is a positive linear threshold throughout the central third. [The sharp cutoff (9)–(13)](guard.md) shows that if $`m\lt m_*`$, no weight guard is needed on the interval. A no graph below the jump can always add an outside edge while staying false until it reaches $w$. A bound on the number of missing edges that complete a clique gives the exact cutoff. There is a failing signed answer at equality.

More usefully, it suffices to accept a fixed family of **consistent signed proofs of the answer alone**, each using fewer than $`m_*`$ distinct negatives, covering the true inputs at the jump. The forbidden edges may differ across proofs. [The proof-local transfer (14)](proofs.md) applies the prior TABLE rule to the frozen answer without the history gate. If the unfiltered family meets the cutoff, one may resolve only labels with a possible opposite pair in a common proof. Otherwise a count filter can charge occurrences or distinct negatives, with the latter requiring additional overlap information. Neither the number of requests nor the cost of identifying a common wire is free.

## Decision for the conditional budget

A growing $D$ with the stated polynomial costs at every large native length would give a growing saving. At $`n'=\binom{7v}2`$ use $`K=\lceil n/D(n')\rceil`$ padded copies and a paid interval selector with $`\lceil\log_2 K\rceil`$ NOTs. The ordinary hypothesis supplies no known such representation with a single degree. The fixed-width example uses a degree depending on $D$. There is **no change to the numerical HC or K3 bound**.

First independently check the endpoint argument on one layer and the sharp saturation count. A distinct follow-up is to test the proof-local criterion under changes of the signed answer that keep the same ordinary degree. The missing step is to supply both small shared consistency tables and sufficient first-weight coverage by low-negative proofs, with the starting layer and growing width chosen together. Evidence of either property in isolation would not suffice.

[Checks, prior work and limitations](evidence.md)
