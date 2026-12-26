# A Hall obstruction with few NOT gates

**Candidate for reuse.** This is an obstruction to retaining the full Hall comparison anywhere in a proposed small source. It uses the [reviewed one-shape Hall proof](https://github.com/amcnamara/research-complexity/blob/1f7b76a7351b3f6d2237da83da9786727c558f1d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-hall/review.md) as its only hardness input. The new quantitative steps are to confine the deficient rows to a panel, keep the entire column alphabet available, and iterate a comparison on successively smaller inputs. No assumption on positive costs of clipped weight intervals is necessary.

Use nonuniform Boolean DAGs of binary AND and OR and charged unary NOTs, with arbitrary depth, fan-out and sharing. Inputs, constants and wires are free. Count all gates. Logs in exponents are to base two. Suppose that $n$ tends to infinity, $`k\to\infty`$ and $`k\le n^{1/16}`$. Put

```math
s=\lceil n^{4/5}\rceil,\quad T=\lfloor n^{33/256}\rfloor,\quad
\gamma=1/100000,\quad h_0=\lfloor k/2\rfloor.
```

The ceiling and floor on $s,T$ are harmless since $`sT=O(n^{1189/1280})=o(n)`$. On the complete board of side $n$ write

```math
H(U,V)=\mathbf 1-\mathbf 1_{U\times([n]\setminus V)},
\quad |U|=k,\quad |V|=k-1.
```

For all sufficiently large parameters, an **increasing** total bit accepting every permutation and rejecting every such $H$ cannot have a circuit of at most $`n^{\gamma k}`$ gates with $q$ NOTs if

```math
Q=2^q-1\le T/4.                                                     \qquad (1)
```

The same holds for an input-independent finite law of circuits under those caps per draw, required to compute that bit with success at least $`2/3`$ on each input. Individual draws may be nonmonotone. In fact the positive tests can be limited to a particular succession of **partly filled** boards specified below. For the distributional statement it matters that these additional positive tests must be passed.

## One panel

Let $`n/2\le m\le n`$, $`k/3\le h\le h_0`$. In particular $`h\le m^{1/16}`$. Use a board of side $m$, a specified set $S$ of $s$ rows, and a positive circuit $A$ reading only edges on these rows. Probability $`P_+`$ is on a uniform injection of $S$ into the $m$ columns, one edge per row. Probability $`P_-`$ is on the restriction to $S$ of a complete board with $`U\times([m]\setminus V)`$ absent, with independent uniform $U,V$ of sizes $`h,h-1`$ in $S$ and all columns respectively. Let $G$ count nodes including inputs and constants after merging equal sources. For $`G\le n^{2\gamma k}`$,

```math
P_+[A=1]\lt P_-[A=1]+1/12.                                         \qquad (2)
```

Moreover if $A$ accepts **every** injection, then

```math
P_-[A=0]\le n^{-k/5000}.                                           \qquad (3)
```

### Keeping the full size for closure

Extend $A$ by ignoring all other rows. Use the original [closed families](https://github.com/amcnamara/research-complexity/blob/9cfcb06b00ddaf331d80cb61cdf6ba888d435c12/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-hall/separator.md#2-close-one-family-per-gate) on permutations of **side $m$** with partial matchings of size at most $h$. Here is the convention for a zero label. At $`x_{ij}`$ start with partial matchings pairing row $i$ away from column $j$. Zero gets all records and one gets none. AND takes union and OR intersection of child families. At every node add a record and all legal supersets whenever more than $`1-m^{-10h}`$ of its uniform completions contain a member. Repeat to stability.

By the reviewed proof each closed label has at most $`m^{3a/2}`$ inclusion-minimal extensions of any fixed record by $a$ new pairs. This is precisely where it matters that the width comparison is with $m$, not the number of selected rows. At the output, for a uniform full permutation, the probability of containing a label member is at most

```math
P_+[A=0]+Gm^{-7h}.                                                   \qquad (4)
```

Indeed membership forces zero by induction outside the sets newly represented by closure, of mass at most $`m^{3h}m^{-10h}`$ per gate. If $A$ accepts all injections its output label is empty, since one record would contribute at least $`m^{-h}\gt Gm^{-7h}`$.

### Drawing deficient rows from a smaller set

Use the [adaptive paths](https://github.com/amcnamara/research-complexity/blob/1f7b76a7351b3f6d2237da83da9786727c558f1d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-hall/review.md#adaptive-paths-by-fixing-positions-first) on $`U,V`$, stopping unsuccessfully when the cumulative size of proposals reaches $`l=\lceil h/32\rceil`$. At an unresolved record, propose a minimal extension on these shores and ask for the partners of all its endpoints, skipping already matched endpoints. Branch over all unused partners on the opposite shore. A resolved record is either in the label or has no extension there. All successful trees have depth $`D\le2(l-1)\lt h/16`$.

For clarity the change in the failure sum can be made by counting paths before sampling. Each proposal of size $a$ is also globally minimal because its every subset lies on the same shores. Its endpoints are fresh since all previously named vertices have been paired. The containment probability of any fixed list of distinct rows and columns is at most the product of $`h/s`$ per row and $`h/m`$ per column. Give them these weights. Ignore the requirement that the tree actually select the proposal. The sum of weights of partner choices per queried endpoint is at most $`2h+1`$ by allowing a skip, at most $h$ old choices, and fresh choices of total weight at most $h$ on either shore. Thus one attempt contributes at most

```math
m^{3a/2}(h/s)^a(h/m)^a(2h+1)^{2a}
\le (9h^4\sqrt m/s)^a .
```

Include the possibly unanswered last proposal. For a given cumulative size $j$ there are at most $`2^j`$ compositions. There is no conditioning on a particular adaptive path. Thus the probability of any failed tree over all nodes is at most

```math
G\sum_{j\ge l}(18h^4\sqrt m/s)^j
\le 2G n^{-l/25}\le n^{-k/5000}.                                   \qquad (5)
```

Indeed $`18h^4\sqrt m/s\le18 n^{-1/20}\le n^{-1/25}`$ eventually, $`l\ge k/96`$, and $`1/2400-2\gamma\gt1/5000`$. Only one shore lost a factor $`m/s`$ per proposed pair.

### The comparison

On successful shores, a zero at a gate on the negative board forces every leaf of its tree to be a member. At an absent edge the row is in $U$ and the column outside $V$, so a putative nonmember leaf can pair that row elsewhere if needed. A zero AND requires one zero child and a zero OR both. From a putative nonmember leaf run the required child trees on the same partial matching, retaining repeated answers and adding unused partners. At most $`3D\lt h-1`$ pairs are needed. The common extension belongs to every required child, contradicting the leaf. This is the [reviewed steering argument](https://github.com/amcnamara/research-complexity/blob/1f7b76a7351b3f6d2237da83da9786727c558f1d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-hall/review.md#passing-acceptance-through-shared-gates). An empty output label now gives (3).

For (2) take a uniform matching from $`h-1`$ of the rows of $U$ onto $V$, leaving one random row unmatched. As in the [common completion estimate](https://github.com/amcnamara/research-complexity/blob/350ce60dbef541bbb1dc06f3e02ff2c0664c69f5/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-subgraphs/review.md#the-same-completion-across-many-wires), a tree with all membership leaves reaches a member inside this matching except with probability at most $`D/(h-2D)\lt1/14`$. Add a dummy column and follow the random bijection. Only a row question encountering the dummy can fail, with at least $`h-2D`$ available partners each time.

Extend this matching uniformly to a full permutation, including on failed shores. Even with $U$ confined to $S$, the resulting permutation is uniform. Conditional on $U$ and the omitted row, the image set is uniform over **all** columns with a uniform bijection. The free part is then uniform too. The output representation probability is at least $`P_-[A=0]-1/14-n^{-k/5000}`$. Comparison with (4) proves (2) since $`1/14+n^{-k/5000}+Gm^{-7h}\lt1/12`$ eventually.

## Successive assignments

A circuit of size $u$ with at most $q$ NOTs has a transcript integer $`R\in[0,Q]`$. Use the inputs to its NOTs in topological order, first bit most significant, with leading zero padding. For any fixed comparison word $b$, the cuts

```math
[R\ge b],\qquad [2R+y\ge 2b+1]
```

are positive circuits of size $`O(u+q+1)`$ for output $y$. Freeze NOT outputs to complements of the comparison bits. Starting with one for the first cut or the frozen output for the second, sweep backward through the comparison, AND with the frozen NOT input when the comparison bit is one and OR when it is zero. At the first difference the frozen input is correct and determines the result. Agreement throughout uses the chosen starting bit. Padding uses constant zeros. In particular $R$ is nondecreasing. This is the transcript comparison of [Fathi, Lemma 7](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8). The proof only uses positive cuts of one common integer rank and this order property.

Fix $`k-h_0`$ rows as anchors with distinct fixed partners, one edge each. In the remaining rows fix $T$ disjoint panels of $s$ rows. Begin with complete incidence from every remaining row into every unassigned column. At stage $i$ retain the pairs already assigned and assign panel $i$ to a uniform injection into the still free columns. Keep all later rows complete on the remaining free columns. Each step produces a subboard of the preceding one containing a permutation. These are the partly filled positive tests. The number $m$ of free columns just before a stage is at least $`n/2`$.

At a fixed history and a fixed circuit draw, take $`b=R`$ at the current board **before** that step. Keep that board fixed except for the new panel, where the input is variable. The odd cut above gives the positive panel circuit $A$. Its node count is at most $`n^{2\gamma k}`$ eventually under the stated gate bound, since we need only $`O(n^2+u+q+1)`$ nodes. On a panel injection leave the later rows complete on the old free columns for the test of $A$. The actual next board additionally removes newly used columns from later rows. If the rank does not decrease at this step and the actual next answer is one, $A$ accepts the injection by positivity.

On a panel negative the test board is contained in the original $H$ with the deficient set enlarged by the anchors and the allowed columns enlarged by their partners. No other previously assigned row is in the deficient set. The rank cannot exceed $b$. Thus if $A$ accepts, the draw's answer on the test board is one. A total increasing target rejecting the original $H$ is zero on this test board.

Average (2) over histories and the independent draw. The histories are generated by the injections alone. At each step the actual next answer has probability at least $`2/3`$ of being one and the test negative has probability at most $`1/3`$ of answer one. The probability of a strict rank decrease is greater than

```math
2/3-1/3-1/12=1/4 .
```

Counting strict decreases in expectation gives $`Q\gt T/4`$, contradicting (1). For exact answers the same argument gives $`Q\gt11T/12`$.

All positive and negative test boards are fixed by histories and fresh input choices without inspecting the draw. Only the proof's choice of comparison word depends on the draw. There is no restriction on the circuit's redesign. For an exact increasing output the two original layers alone imply the required answers on the intermediate boards. For a randomized circuit the intermediate answers follow from the pointwise guarantee for the **total** increasing target. They would not follow from correctness on only the two layers with unrestricted behavior elsewhere.
