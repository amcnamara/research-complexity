# What a fixed number of fair bits can buy

**SHARE · reuse · candidate.** One NOT per draw can simulate an exact two-NOT source at pointwise success $`2/3`$ using a uniform choice of **three** circuits, each of linear size. No finite worst-case bound on fair bits can do this for every function, even with unlimited gate size. For **increasing** outputs feasibility is automatic. The [size comparison](price.md) shows that the difference still costs nearly a square in supplied size with few bits. It allows an arbitrary redesign of each circuit.

## Exact count of the falls

We work with total bits and nonuniform DAGs with binary AND and OR, unary NOT, input negations charged, free wires and constants, unrestricted fan-out and depth. A positive circuit has no NOTs. A trial is an input-independent choice of a circuit. Its NOT and gate caps hold on every draw. With a cap of $h$ independent fair bits, pad all early stops to obtain a list of $`H=2^h`$ equally likely circuits with possible repetitions. The chooser is external. The size of a single circuit with coin inputs is a separate resource.

Allow any positive integer $H$ for now. At most $e$ of the $H$ answers may err on any one input, with $`0\le 2e\lt H`$. For a cap of $q$ NOTs per draw define

```math
b=2^q-1,\qquad w=H-2e,\qquad D=\left\lfloor Hb/w\right\rfloor. \qquad (1)
```

Call $`2v+f`$ a score of width $a$ when $`0\le v\le a`$ is integer and each threshold of the score is computed positively. A fall of a bit along a chain means a change from one to zero.

**Forward direction.** A list with at most $u$ gates per trial gives such a score of width $D$, with positive size per cut at most

```math
O\left(H(b+1)\left(u+1+\log^2(2H(b+1))\right)\right). \qquad (2)
```

**Converse.** A score of width $`a\le D`$ and cost $P$ per cut gives a list of exactly $H$ trials with the promised error and at most $q$ NOTs per draw. The cost of **each** is $`O((b+1)(P+1)+(b+1)^2)`$, independent of $H$.

**Feasibility.** With no size limit the exact criterion is at most $D$ falls on every increasing chain. Thus the largest success feasible with prescribed $H$ and $q$ is obtained by choosing the least integer $e$ meeting (1) for the required number of falls, when success greater than half is possible.

These are direct finite counts. For a fixed $q$ and $H$ they give linear overhead in each direction. For large $H$ the charge in (2) matters.

### From the list to a score

In draw $i$ read the inputs to the NOTs in topological order as the binary number $`v_i`$ with the first input most significant. Pad shorter words on the left by zeros. Write $`y_i`$ for the output. Each threshold of $`2v_i+y_i`$ has a positive circuit of size $`O(u+1)`$. Freeze the NOT outputs to complements of the proposed rank bits. Up to the first disagreement all earlier values are correct, and the first disagreement decides the comparison. Starting from the frozen output for an odd cut or one for an even cut, sweep the rank bits backwards, using AND at a proposed one, OR at a proposed zero. Reuse the same frozen DAG throughout a comparison. This is [Fathi, Lemma 7](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8).

Let $`U=\sum_i v_i`$ and $`Y=\sum_i y_i`$. The even cuts of each draw count $`v_i`$ and the odd cuts count $`v_i+y_i`$. Thus thresholds of both $U$ and $`U+Y`$ are positive, by sorting the respective lists. Binary comparators use AND and OR, so a [Batcher network](https://doi.org/10.1145/1468075.1468121) gives (2). Both lists may share gates.

Take $`v=\lfloor U/w\rfloor`$. This is at most $D$. Its even score cut at $`2j`$ tests $`U\ge jw`$. Its odd score cut at $`2j+1`$ is

```math
[U\ge (j+1)w]\lor\left([U\ge jw]\land[U+Y\ge (j+1)w+e]\right). \qquad (3)
```

Only the cell $`jw\le U\lt(j+1)w`$ is in question. Here $`Y\le e`$ on a no input and $`Y\ge e+w`$ on a yes input. This proves (3). It is the [finite-list score argument](../neg-share-coins/proof.md) at `8a3f769a31d621bcd1869125fb84b309f1337f4e` applied to **every leaf**, with no sampling loss.

### From a score to exactly the requested denominator

Use rows indexed by residues modulo $H$ and columns indexed by score values. The target label in a column is its parity. For $`0\le j\le a`$ the rows labelled one are the following consecutive integer intervals read modulo $H$.

| Column | Rows labelled one |
|---|---|
| $`2j`$ | $`[jw,jw+e)`$ |
| $`2j+1`$ | $`[jw,jw+e+w)`$ |

Every column has exactly $e$ errors. From an even to the next odd column we add rows. From odd to the next even we remove precisely the interval $`[jw,(j+1)w)`$. All intervals in one column have length at most $H$, so wrapping creates no duplicate within the column. Over the entire table these deletions traverse the integers $`[0,aw)`$ once. Each row therefore falls at most $`\lceil aw/H\rceil\le b`$ times. This uses **no extra random default bit**.

For a fixed row let $z$ count its falls to date and $y$ be its current label. The sequence $`2z+y`$ is nondecreasing. Each threshold is constant or a single threshold of the supplied score. Bisect the $`2^q`$ possible values of $z$ using its even cuts. At each depth OR all comparisons gated by their current interval flags into one signal. Complement once to route the two sets of children. Exactly one flag is active at every depth. Read the odd cut at the selected leaf. The number of cuts and the flag gates fit the claimed size. For $`q=0`$ directly read the sole odd cut.

A score of width $D$ permits at most $D$ falls on any chain, since each fall forces a strict rank increase. Conversely if there are at most $D$ falls, take the maximum number of falls on a chain ending at each input. Appending a larger input shows this rank gives a nondecreasing score. Each threshold has a positive DNF at unrestricted size. This also follows from the chain principle of Markov. The integer obstruction can be seen directly by counting at least $w$ successful falling rows at each fall, as in [Morizumi, Theorem 2](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1799-13.pdf#page=2). The table supplies the converse for external lists at the exact denominator.

## Where the linear conversion changes

At pointwise success $`2/3`$ take $`e=\lfloor H/3\rfloor`$. The ratio $`H/w`$ is three exactly when $`3\mid H`$. It is strictly less than three for every power of two. For $`H=2^h`$ it is one at $`h=0,1`$, two at $`h=2,3`$, and at least $`8/3`$ thereafter. Indeed for even $h$ we have $`3w=H+2`$, and for odd $h$ we have $`3w=H+4`$.

An **exact** source with $`q+1`$ NOTs has a score of width $`2b+1`$ by the frozen comparison. The table below is for **all** single-output sources, with fixed $q$. Each positive entry gives size $`O_q(s+1)`$ from supplied size $s$. A negative entry means a universal conversion can fail at every size.

| Target $q$ | Arbitrary finite law | Fewest fair bits giving universal conversion |
|---|---|---|
| Zero | Fails | None |
| One | Three equal choices suffice | No finite cap |
| At least two | Three equal choices suffice | Four |

For $`q\ge2`$, $`b\ge3`$ gives $`\lfloor 8b/3\rfloor\ge 2b+1`$, whereas $`2b\lt2b+1`$. For $`q=1`$, $D$ is at most two for fair bits and exactly three for $`H=3`$. For $`q=0`$ positive draws preserve order even in expectation. Whenever $`D\lt2b+1`$, odd weight on $`2(2b+1)+1`$ bits forces that many falls on a maximal chain and has the requisite exact source by the score equal to the weight. For one target NOT this is seven-bit parity. It is possible to sample thirds by rejection with an unbounded tape, drawing two bits at a time and retrying on the fourth outcome. The expected cost is $`8/3`$ bits.

For **increasing** functions the parity counterexample cannot apply. Every such function has a positive circuit if size is free. The [three-block bound](price.md) makes the denominator visible in the gate cost despite this fact.
