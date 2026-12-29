# Width and the obstruction at locality one

Use the source, endpoint and cost conventions of [the product construction](product.md). **Two** is the least uniform locality for an endpoint bijection, even without any bound on width. At locality two, linear width in vertex bits plus circuit gates is optimal in the worst case. The locality bound follows from the possible sink counts. The width bound follows from vertex capacity.

## How many answers fit at locality one?

For $m$ bits let

```math
A=\{x:P(S(x))=x\},\qquad B=\{x:S(P(x))=x\}.
```

Here $A$ denotes all tails, including the root, and $B$ denotes all heads. Following [the affine observation in the partition comparison](https://github.com/amcnamara/research-complexity/blob/6579feed7ae7e5db0e347673b9cee6129c5e1043/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-partition/wires.md), both are affine subspaces over the binary field. Indeed each unary coordinate is a constant, copy or complemented copy, so both fixed point systems are affine. The restrictions of $S$ to $A$ and $P$ to $B$ are inverse bijections. Validity gives $`0\in A\setminus B`$, hence both spaces have the same size $`2^a\ge1`$. The intersection is empty or has dimension $`b\lt a`$. A point of the intersection contributes neither kind of endpoint.

The number $q$ of sinks equals the total number of sources. The number $t$ of answers excludes the distinguished source. Hence

```math
q=\lvert B\setminus A\rvert\in
\{2^a\}\cup\{2^a-2^b:0\le b\lt a\},\qquad t=2q-1.
```

Five sinks are impossible. For the nonempty intersection case, an odd difference of powers would require $b=0$ and $`2^a=6`$. The argument applies even to affine maps of arbitrary fan-in. [Unary.lean](Unary.lean) proves the unary obstruction, including removal of the source. It halves nontrivial sets closed under triple XOR by translation across a differing bit, then excludes a difference of five by reducing powers of two modulo sixteen.

**Two factors suffice.** On three bits take $S(c,u,v)=(0,u,1)$ and $P(c,u,v)=(0,u,0)$. Exactly the two edges $`000\to001`$ and $`010\to011`$ are mutual. The root is valid and all three answers are blue by first bit. Take two such factors, even with constant zero output. Any bijective product has nine answers, so it needs five sinks. No unary target exists, regardless of how the bijection, labels or signs would be implemented. This argument does not bound the locality of a map required to preserve only the promised decision.

## Exact unary widths for counts and constant colours

Here the requirement is existence of a graph with specified counts. This does not provide a uniform matching to an arbitrary list of input answer sets.

* For $`q=2^d`$, at least $d+1$ bits are needed for the $2q$ endpoints including zero. Achieve this bound by keeping $d$ free bits, setting the last bit to one in $S$ and clearing it in $P$.
* If $q$ is possible and is not a power of two, necessarily $`q=2^a-2^b`$ with $`b\le a-2`$. The exponent $b$ is determined by the exact power of two dividing $q$, and then $a$ is fixed. Translate a common point to zero. The sum of the two translated subspaces has dimension $2a-b$, so at least that many bits are needed.

To attain the second bound, use $b$ bits $z$, two fields $x,y$ of $a-b$ bits each and a fixed nonzero field $c$. Put

```math
S(z,x,y)=(z,c,x),\qquad P(z,x,y)=(z,y,0).
```

Zero has a genuine first step and $P(0)=0$. The tails satisfy $y=0$ and the heads satisfy $x=c$, giving the required intersection. Extra bits can always be set to zero by both maps.

**All blue.** The minimum in either case increases by exactly one bit. Prepend a forced zero for sufficiency. For powers use the capacity of the blue half, which must contain all $2q$ endpoints. In the second case, each of $`A\setminus B`$ and $`B\setminus A`$ occupies strictly more than half its own space. A coordinate either balances on an affine space or is constant there. Thus both spaces and their affine span must lie in the blue half, which has dimension $m-1$.

**All red apart from zero.** Only $q=1,2$ are possible. If the intersection is empty or $`b\le a-2`$, more than half of $B$ must be red. Then all of $B$ is red, and all of $A$ except zero must be red too. A single blue point in $A$ requires $`a\le1`$. In the remaining case $b=a-1$, the set $`A\setminus B`$ is the other coset of a hyperplane in $A$. It contains zero, so it is a linear space of dimension $a-1$. Its only blue point is zero, forcing $`a-1\le1`$ and $`q=2^{a-1}\le2`$. For $q=1$ the edge $`0\to1`$ has minimum width one. Three red answers require width at least three, attained for $q=2$ by $S(c,u,v)=(1,c,1)$ and $P(c,u,v)=(u,0,0)$ with answers $100,101,111$.

## Worst-case width at locality two

The [construction](product.md) first spends exactly $`W=\sum_j n_j`$ bits on a graph with labels given separately. Let $`t_j`$ be the number of answers of factor $j$. Every bijective representation, at any locality, has

```math
m\ \ge\ \left\lceil \log_2\left(1+\prod_j t_j\right)\right\rceil .
```

The extra one accounts for the distinguished source. With all output answers blue, add one bit to the bound since the source must also be blue. If all are red one needs $`2^{m-1}\ge\prod_j t_j`$. For a single last-bit matching on $n$ bits all $`2^n-1`$ nonzero words are answers, so even the initial width $W$ is sharp in general.

For growing lists of the three-bit example above, the product has $`3^k`$ answers. The total number $R$ of input vertex bits and gates, including the outer constant function, is $`\Theta(k)`$. Hence the worst-case linear upper bound $m=O(R)$ is tight. This uses no decoding restriction. With two names per printed coordinate, even when some arguments are ignored, the fixed-width record format costs $`\Theta(m\log(m+1))`$ bits. It therefore takes $`\Theta(R\log(R+1))`$ bits in the worst case. The full input length $N$ pays for the actual gate types, names and outputs, and $R=O(N)$. With self-contained factors using local names and a constant outer circuit with arity given by the list, the example uses $`\Theta(k)`$ input bits. With longer global names the bound in terms of $R$ still applies. These worst cases do not force a compiler to retain unused gates on individual inputs.

## If the outer function is supplied as a table

Let $`k\ge1`$, $`T=2^k`$, and $`R_0`$ count the vertex bits and gates before charging for $F$. A $T$-bit table gives

```math
m=O(R_0+T/k).
```

Here is the explicit cost using the classical circuit synthesis bound [attributed to Lupanov, Theorem 13 in these lecture notes](https://www.math.utoronto.ca/rossman/2429-L1.pdf#page=7). Handle $k=1$ directly. Take $`p=\lfloor\log_2(k/2)\rfloor`$ suffix variables, $`B=2^p`$ columns and $`H=2^{k-p}`$ rows. Thus $`k/4\lt B\le k/2`$. Build the individual row indicators and column indicators with shared binary prefix trees. A node branches by conjoining its indicator with one literal or its complement. Precompute the disjunction for each subset of columns, starting at zero and adding one column to an already built subset. For each row, conjoin its indicator with the disjunction named by that row of the table. Disjoin those results.

Counting two constants, $k$ negations, two conjunctions per internal tree node, $`2^B-1`$ subset gates and $2H$ final gates gives $`k+4H+2B+2^B-3`$ gates. This is $O(T/k)$ because $H=T/B$ and $`2^B\le\sqrt T`$. Reading each row to choose its wire and printing these gates takes polynomial time in the explicit table length. Fan-out is free and each use has a paid name. Apply the list construction with this circuit. It is deterministic, uses the whole explicit description, and makes no observations of any chosen answers.

**Sharpness for coordinate projection.** Fix mixed factors on $`n_j\ge2`$ bits which keep all but the last bit unchanged, setting that bit to one in $`S_j`$ and zero in $`P_j`$. Label by first bit. Every nonzero word is an answer and both labels occur. Thus $`R_0=\Theta(W)`$ with output wires, and capacity alone forces $`m=\Omega(W)`$ since $`2^{n_j}-1\ge2^{n_j/2}`$. For these same fixed factors, let $M$ bound the width for every possible $F$, and suppose a target answer projects to its tuple by a list of $W$ coordinate names. Allow this list to depend on $F$.

A graph and projection determine at most one $F$. Every label pattern occurs on some projected answer tuple by surjectivity, and every such occurrence must carry its value in the first bit. At fixed locality $K$, all graphs of widths up to $M$ together with all these projections thus have to satisfy

```math
2^T\ \le\ 2^{O_K((M+W)\log(M+1))}.
```

Indeed each coordinate has at most $K$ input names and a constant table, there are two maps, and the list has $W$ names. Summing over widths costs only another logarithmic term in the exponent. Since $W=O(M)$, either $`M\gt T`$ already or $`\log(M+1)=O(k)`$, giving $`M=\Omega_K(T/k)`$. This proves joint worst-case sharpness on the displayed family, including two-bit factors throughout. It also shows that the gate contribution alone can force linear width with projection decoding by supplying the synthesized circuits for those tables.

The counting step uses correctness **also on mixed outputs**. It would fail for a decision required only on the two promise sides. It also allows no free auxiliary decoder carrying the entire original table. Only the locality obstruction and the capacity bounds above apply here without the projection requirement.

## Evidence and remaining question

**Prediction and comparison.** The initial checkpoint at `984bd752606456a37f1dd11e3e370903ac463770` preceded the product comparison. Prior exposure included writing the earlier label encoding, reading the sprint, Lee, Rubinstein and the multiplicity and selection comparisons, and general familiarity with closure. The recorded prediction was to join at every prefix answer, reverse by the prefix sign, compute eligibility by shared scans and pay for locality once. The tests targeted spurious suffixes, detached sources and missing directions. Subsequent predictions concerned the nine-answer obstruction and the separate cost of a table with projection decoding.

[The product proof](product.md) identifies the close match with Goldberg and Katzman and the earlier closure result of Buss and Johnson. The issues addressed here are the exact mutual-edge convention, one copy per tuple, orientation at **every** word, mixed support, uniform size and locality. The [Lee construction, v1.0.0, Theorem 4.1(1b)](https://zenodo.org/records/25293698/files/Main.pdf#page=10) already gives a quadratic-width bijection at locality two. The stronger width here uses the earlier internal proof pinned in the product construction. A [separate review](https://github.com/amcnamara/research-complexity/blob/1ab26ca31db20960d262f325e7ac7810cec5323b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-check-agreement/review.md) covers the earlier trace argument with locality at most twelve. That verdict does not cover the two-input construction or this composition.

**Search limits.** Program and historical comparisons used local lexical and semantic search. An older index was marked stale. The offline academic graph reported S2AG CS through 10 November 2026, arXiv release 316 with metadata through 25 December 2026, and Crossref to arXiv through July 2026. Searches included total search reductions, Lipschitz games and Lupanov. Citation and reference checks included `10.1016/j.apal.2012.01.015`, `10.1016/j.tcs.2023.114218` and `arXiv:2207.09962`. Coverage differed between editions, including absent indexed references for the first record and absent indexed citations for the second. Web searches and primary PDFs supplemented these records. The synthesis comparison uses a modern exposition and the explicit derivation above. The original 1958 edition was not verified. Later variants and priority remain open.

**Reproduction.** [profiles.py](profiles.py) checks all $2+81+6784=6867$ source-valid pairs of unary maps at widths one through three, counting each map once by its truth table. It compares the unlabelled, blue and red sink counts with the width formulas. It tests 49 explicit minimum-width examples through ten bits. The table test uses bitsets to check the gates on every input of every table at arities two and three, then on two constants and fourteen seeded tables at each arity four through twelve. The [product tests](check.py) separately exercise missing directions and disconnected components. No endpoint enumeration is part of the construction.

[Unary.lean](Unary.lean) uses Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` with Lean 4.19.0. The three printed results `power`, `no_five` and `no_nine` report `propext`, `Classical.choice` and `Quot.sound`. The exact minimum widths, table synthesis, counting lower bound, circuit implementation and use of the earlier encoding are paper proofs. Neither this ticket nor its finite tests constitute independent review.

```sh
D=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-parallel-labels
# Set PACKAGES to the .lake/packages directory with those prebuilt dependencies.
(cd lean && LEAN_PATH="$(printf '%s:' "$PACKAGES"/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$D/Unary.lean")
python3 -B "$D/profiles.py"
node graph/github_math.cjs "$D/width.md"
```

**Decision for the promise question.** Independent factors force a bit exactly when the outer function is constant on the product of their supports. A repeated mixed input under XOR already separates this requirement from a rule imposing consistent choices. No separator time bound follows. A distinct next comparison would charge a decoder with $d$ auxiliary bits beyond the graph and ask when the table cost can move out of the vertex width. For fixed mixed matching factors and a fixed decoding rule, the same count requires $`M\log(M+1)+d=\Omega_K(T)`$ in the worst case. A uniform construction for arbitrary factors under such a decoder budget remains to be tested.
