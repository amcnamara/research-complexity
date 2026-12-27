# What survives a change of model?

[Opening chain](BASELINE.md) · [Attribution](LITERATURE.md) · [Frontier](FRONTIER.md)

## From atomic messages to individual bits

**Hand deduction, separate from the opening review.** Let $h$ be a power of two, $b=1$, $t=h$. Encode the hard instance as the bits of $x$ in row order, then $u$, then $V$, then $u',i$. Indices use $\log_2 h$ bits each, by encoding the index minus one. Length is $n=h\log_2 h+h+3\log_2 h$. Require agreement on the promise alone. Use a layered deterministic program, one bit per layer in this fixed order, with the layer number free. Space is the maximum over layers of the ceiling of log reachable width. Computation and the transition table are free.

**Every individual cut costs at most one bit.** Up to the start of $V$, the recipient can use $V_i$ without any message. Inside $V$, the sender knows $x,u$ and hence $i=x_u$. If the sought entry has passed, send it. Otherwise send a dummy bit. The recipient knows $i$ from the suffix and knows which case applies. After $V$, send the result. There is a cut costing one bit since the output can vary for one fixed suffix.

**One implementation costs order $h$ bits.** Its states just after $x$ and just after $V$ implement the chain, so at least $h/2$ bits are needed by the fiber argument. Ignoring $x,u$ and retaining all of $V$ suffices with $h+O(\log h)$ bits. Thus even allowing arbitrary completions outside the domain, independent cut optima understate storage by order $n/\log n$. For the easy control, one bit suffices in the very same order.

**What defeats it.** Move $i$ ahead of $V$ and retain the selected bit as it passes. This takes $O(\log h)$ bits. Also the total function $V_i$ is a completion with a linear-size multiplexer circuit. Neither a variable-order lower bound nor an unrestricted circuit lower bound follows. If the machine must recognize the promise separately, the argument for cheap cuts no longer applies.

**Why this example merits only limited credit.** Chained Index already gives a stronger generic order gap. Write the two strings in order $x,u,v,i$ under $x_u=v_i$. Each cut up to $v$ permits the answer from the suffix alone. After $u$ the prefix can send $x_u$. For the cut just before $u$ the suffix rule still works. The deterministic linear lower bound in the [control](BASELINE.md#why-the-support-factorization-matters) survives at the two named boundaries. The distinction worth testing is the factored promise and its quantitative cover budget.

## Which circuit costs actually follow?

For a straight-line Boolean implementation supplied with a schedule, expose $x$, then $y$, then $z$. A phase may read only its new input and values retained from the previous phase. Include bypass wires, direct inputs, flags, indices, timing and control in the description if they vary with input. If the observable retained states number at most $2^p$ and $2^q$, the two state names implement a chain by replay within each phase. Coding a state by name is legitimate only because local computation is free. A lower bound therefore applies to the maximum number of bits carried across a boundary, counting a value once even when reused. It does not lower-bound total gate count beyond what the chosen encoding convention justifies.

**Concrete failure test.** A circuit evaluating $V_i$ can wire $i$ into the selection tree early, or carry $V$ forward intact. A proof limited to a supplied layout must show that every cheap equivalent implementation has an inexpensive conversion to that layout. Cost the conversion on this multiplexer before invoking any general implication.

## An independent receiver for a fresh prediction

Consider an experiment with a hidden finite state and a public family of possible questions. Compare a single report prepared before the question with a transcript of individual answers. Specify whether the experimenter sees a distribution, a sample or a deterministic observation, who sees the question and when, how random coins are shared and which error is paid. Refer to the [earlier information objectives](../../PROGRAM.md#transfer-across-computational-models).

A valid new transfer must change the resources. One example is a report with a bounded number of noisy observations of the table, measured by both observations and stored bits. A deterministic chain supplies only a boundary model. A claim about sample cost must supply an observation law and prove the missing simulation or give a counterexample. Freeze a prediction for an unexamined family before opening its comparisons. Renaming the three players as sensors or layers earns no second-model credit.

## One codebook for all first messages

**Hand deduction, independent review pending.** Use arbitrary positive $t,h,b$ in the table family. Fix a partition of supplier words into first-message cells $F$. For each row $u$ form the hypergraph on the $h$ indices with edges $`I_{F,u}=\{x_u:x\in F\}`$. Let $N_u$ be the fewest words of length $h$ over an alphabet of size $2^b$ whose restrictions on every edge contain every assignment on that edge. This is a variable strength covering array.

The exact minimum **number** of observer messages for this partition is $\max_u N_u$. Every message defines a total answer at each $u,i,j$, extending unused answers arbitrarily. At fixed $u$ these answers give one word per message. Varying the table while keeping $F,u$ fixed forces all patterns on the edge. Conversely, use minimum arrays, pad to the maximum by repetitions and give their rows common numbers. The observer chooses a row matching its table on the required edge. The reader knows $u$ from the question and decodes the numbered word. Taking the ceiling of the binary logarithm gives the bit cost.

For example, the six pairs of four indices require five binary words in one array. With four words, each column must be balanced and no two columns can coincide even up to complementation. Only three such column types exist. Five words suffice by taking columns whose ones occupy rows $`\{1,j\}`$ for $j=2,3,4,5$. [The test](control.py) checks this small graph. The point is compatibility of codebooks, with no claim about optimal supplier partitions from this graph alone.

**Control for optimization.** If $\ell$ divides $h$, indicate the consecutive block of size $\ell$ occupied by each supplier coordinate. This costs $\lceil t\log_2(h/\ell)\rceil$ bits. Send the $\ell$ table entries for the selected block, costing $b\ell$ bits. The reader uses the offset of $i$ within its block. When $h/\ell$ is a power of two, the fiber converse is tight at this first budget. Elsewhere compare whole partitions before attributing a loss to array size.

## A bound for early disclosure

**Separate deterministic control.** Allow the observer a hint $g(u,i)$ with at most $2^s$ values, before it sees the table. The supplier still sees only $x$. In the large fiber and row used in the opening converse, one hint cell contains at least $h2^{-p/t-s}$ possible indices. Holding that hint fixed still forces all patterns on those indices. Thus $q\ge bh2^{-p/t-s}$. The same argument works if the hint function is selected by the first message, provided the reader input used to generate the hint excludes $j$.

For powers of two $h$ and $0\le s\le \log_2 h$, revealing the top $s$ bits of the zero-based index attains this bound at $p=0$. The observer sends the corresponding block and the reader knows the offset. This prices a particular direction of disclosure. It does not handle arbitrary interaction with the table, changing the physical order of all inputs, or answer-dependent information from an outside source. These are distinct tests.

## Two controls before investing in an extension

**Interaction.** Fix a binary communication tree after the supplier speaks. Suppose the reader sends at most $s$ bits and the observer sends at most $q$ bits in total on every path. Pad every possible reader string to length $s$. For each such string the observer can simulate its replies and pad to $q$ bits. The decoder can follow its actual conversation in this table by using any row consistent with the reader prefix so far. Thus the ordinary observer cost is at most $2^s q$. On the table family this gives $q\ge bh2^{-p/t-s}$. Consequently arbitrary deterministic feedback cannot improve the earlier matched scale there. More promising is a family in which the first observer request selects *which* useful hint the reader should send. Check the total communication in both directions. The tree has publicly specified turns, no timing channel and fixed behavior on unused paths.

**Public coins at constant error.** Here is a hand check of the coarse scale. Choose $X$ uniform, $U$ uniform, $V$ uniform and $J$ uniform, independently, and generate a legal question. Write $R$ for independent public coins, $M$ for the first message and $I=X_U$. Independence of the supplier coordinates gives

```math
\mathbb E_{R,M,U} D_2(\mathcal L(I\mid R,M,U)\Vert \mathrm{Unif}[h])
= I(X_U;M\mid R,U)\le p/t.
```

Here $D_2$ denotes relative entropy in bits and the right-hand $I$ denotes mutual information. At each fixed $R,M,U$ replace the index by an independent uniform index. The average success changes by at most $\sqrt{(\ln 2)p/(2t)}$ by Pinsker's inequality and concavity. The observer sees no index, and conditional on these variables its message depends only on $V$. For $p\le t/100$ a success rate of at least $2/3$ stays above $3/5$. The resulting uniform random access experiment has $bh$ independent table bits. Summing conditional bit entropy bounds and using concavity of binary entropy $H_2$ yields $q\ge (1-H_2(2/5))bh$. This proves the constant-factor alternative for $t=bh$ under worst-case lengths. It does not settle the full tradeoff at larger $p$.

These are preliminary deductions using the [standard communication and entropy controls](LITERATURE.md#6-controls-for-directions-of-communication-and-noise). They are outside the independent opening statement and carry no novelty claim.
