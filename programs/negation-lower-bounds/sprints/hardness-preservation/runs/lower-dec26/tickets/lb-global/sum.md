# One comparison for the majority tree

**Result for K3.** A small circuit supplies a single positive comparison that serves a whole list of restricted seed and graph tests. Each uses an interval in the same ordered transcript. Their widths add. Conversely, whenever the local widths fit, **even independently designed** comparisons give a circuit with the required NOT budget. Its size is nearly linear in the total price of the seed cuts plus the price of **one** comparison circuit for the graph, up to logarithmic factors. This rules out a further superpolynomial cost from reconciling the different subtrees at the same total width.

## Model and statement

Use the exact [shared model](../../../../../../../negation-bounds.md) and [Kardeş v1, equation (6)](https://arxiv.org/pdf/2612.00464v1#page=7) at any sufficiently large $n$. Write $`L=\log_2 n`$, $`w=\lfloor\sqrt{n/8}\rfloor`$, $`Q=\binom w2`$, $m$ the least prime at least $`L^2(\log_2 L)^3`$ and $`j=\lfloor\log_2(Q/m)\rfloor`$. The disjoint ballots are $`t=2(2^j-1)`$ copies of the fixed Harnik–Raz seed $`h_m`$ and one graph ballot $`H_w`$ on $Q$ bits with threshold $`\lceil w/2\rceil`$. The two recursive branches have depth $j-1$. There are $n-tm-Q$ ignored bits. All ballots preserve the zero and one endpoints. For the seed, the identity polynomial is allowed eventually. Keep every choice of parameters at this length. Small undefined lengths play no role.

Fix $q$ and let $`M=2^q-1`$. For a ballot $f$, a width $`u\le M`$ at cost $S$ means there exists **one** rank $`r(x)\in[0,u]`$ on its full cube and one positive circuit of size at most $S$ testing

```math
2r(x)+f(x)\ge 2a+1-e,\qquad 0\le a\le M,\quad e\in\{0,1\}.
\qquad (1)
```

Here we permit both signs of the $q$ address bits, on complementary pairs. Both signs of $e$ may be provided. Data bits are single and positive. Only address encodings have a promise. Fixing the even tests shows that $r$ is nondecreasing. Width counts the maximum rank, so zero is allowed. All sizes charge the actual AND, OR and NOT gates with free constants and fan-out.

**Necessity.** If K3 has size $s$ with at most $q$ NOTs, there are widths $u,v$ for $`h_m,H_w`$ respectively at cost $`s+O(q+1)`$ satisfying

```math
tu+v\le M .
\qquad (2)
```

**Sufficiency.** Suppose the respective prices in (1) are $S,A$ and (2) holds. Put $K=tu$ and $`b=\lceil\log_2(v+1)\rceil`$. There is an exact total K3 circuit with $q$ NOTs, reading the sum of local ranks as the NOT inputs, of total size at most

```math
t(2u+1)S+(q+1)(b+1)A+O\big((q+1)^2(t+K+q+1)\big).
\qquad (3)
```

Consequently on **any common length set** at $`q=O(\log n)`$, polynomial size for K3 is equivalent to (2) for the two types of ballots at one polynomial price in $n$. An arbitrary fixed polynomial per cut with a common degree would give the same qualitative test by enumerating the polynomially many addresses. The joint price matters in (3) because one large ballot might have nearly $`2^q`$ cuts. A gate list implementing all cuts as separate outputs is not needed.

## Extracting the intervals

Use the [whole-cube comparison](address.md), of size at most $s+3q+1$, before choosing restrictions. Each padded leading zero reduces its sweep gate to one AND, so the same bound holds with fewer NOTs. Set ignored bits to zero. Keep the original rank $R$ on that cube. The following argument applies to any disjoint tree of majorities with nonconstant increasing leaves. At a node we have a restriction retaining all its data and fixing all outside bits, giving exactly that node's answer $f$. We have a closed interval $[l,h]$ such that

```math
R\lt l\ \Longrightarrow\ f=0,\qquad R\gt h\ \Longrightarrow\ f=1.
\qquad (4)
```

Start with $[0,M]$. Use the rank $`r=\min(h,\max(l,R))`$ at the current node. For each prospective pivot child $P$ place the other two children in a fixed order $X,Y$, with all of $X$ high and all of $Y$ low. Here the answer equals $P$. Write $p$ for the minimum $r$ on pivot yes inputs and $z$ for the maximum $r$ on pivot no inputs on this face.

* If some pivot has $`p\le z`$, give it that face and $[p,z]$. Give $X$ the face with $Y$ low and pivot at an attaining yes word, and $[l,p]$. Give $Y$ the face with $X$ high and pivot at an attaining no word, and $[z,h]$. Each face gives its indicated child. On the first sibling face $`r\le p`$ by monotonicity. On the second $`r\ge z`$. The pivot satisfies (4) for the clipped rank by the definitions of its extrema. Thus all three inherit (4) for the **raw** rank, since values clipped at the parent already obey (4). The interval lengths sum to $h-l$.
* If every prospective pivot has $`p\gt z`$, give each child its own pivot face and singleton $[p,p]$ using its own $p$. Every yes has $`r\ge p`$ and every no has $`r\lt p`$, so (4) holds again. All three lengths are zero. This case handles easy redesigns and does not require a positive lower bound for any ballot.

Recurse. The leaf intervals have disjoint interiors and total length at most $M$. They can share endpoints. For a leaf with interval $[l,h]$ use rank $`\min(h,\max(l,R))-l`$ on its face. Test a requested score threshold $d=2a+1-e$ by constant one at zero, constant zero above $2(h-l)+1$, and otherwise the raw test at $2l+d$. This is valid by (4), also at both boundaries. Add the constant $l$ to the rank address in both signs, with a carry check and range test. Each full adder has constant positive cost when both input signs are present, by OR of its constant number of satisfying assignments for each desired output and its opposite. Use one copy of the original comparison and $O(q+1)$ extra gates. Choose the shortest interval among the $t$ identical seeds for $u$ and the graph interval length for $v$. This proves (2).

**One selectable restriction.** In fact the list of all leaf tests can use one copy of the raw comparator. Supply a one-hot leaf request and the data blocks. OR flags up the tree to know the chosen subtree. At the first divergence from the selected path each discarded child has one fixed word, determined by the chosen sibling as above. For each coordinate OR its selected data bit gated by its leaf flag with the sibling flags on its ancestor path whose discarded word sets that coordinate high. At most one such source is active. Select $l,h$ by the same leaf flags. This costs $O(n(j+1)+(t+1)(q+1))$ gates beyond the comparator including the address shift. The restriction varies between calls. Every physical coordinate gets a single consistent value per call. The upper bound below uses **no** assumption that these different contexts can be imposed simultaneously.

## Combining the ballots

Take the local circuits as supplied. For each seed $i$ store the $u$ even tests $`[r_i\ge k]`$ for $`1\le k\le u`$ and the $u+1$ odd tests $`[2r_i+h_i\ge 2k+1]`$ for $`0\le k\le u`$. They cost at most the first term in (3), even buying every copy. The $K$ even bits sum to $`Y=\sum_i r_i`$. Sort them in decreasing order, retaining the inputs to all comparators. Use a [Batcher network](https://doi.org/10.1145/1468075.1468121) of $`O(K\log^2(K+2))`$ binary gates. For completeness, pad to a power of two, sort the halves in opposite directions, then merge. During a bitonic merge the ones form a circular interval. Sending maxima of opposite pairs to the first half separates the halves and leaves such an interval in each. For at most half ones this follows by projecting that interval onto the first half, and for more ones apply the argument to zeros. The merge therefore needs logarithmically many linear rounds. Omit sorting altogether at $K=0$.

Write $x$ for the graph **rank**, $F$ for the full majority-tree answer. To compare at a proposed total rank $T$ with parity bit $e$ we need

```math
[x+Y\gt T]\lor\big([x+Y=T]\land(e\lor F)\big).
\qquad (5)
```

Use both signs of $T$. We build a positive circuit for this operation by combining two comparisons at each rank bit. With a correct prefix of $x$ in both signs, let $m'$ append a one and fill the remaining positions with zeros, using $b$ positions in total. Query

```math
a=[x\ge m'],\qquad d=[m'+Y\gt T].
\qquad (6)
```

Use one graph comparison for $a$. If both bits are one, the sum exceeds $T$. If both are zero, the sum is below $T$. Otherwise $a,d$ give precisely the next bit and its complement. Wire them into the next step **without testing whether they agree**. Fold back by taking majority of each pair and the later answer. At the first agreement, the answer is forced regardless of all later wires, including any invalid address pairs. This is a positive DAG using four gates per fold. No NOT is spent inside (6).

If all pairs differ we know $x$ in both signs. Put $D=T-x$. The final signal is

```math
[Y\gt D]\lor\big([Y\ge D]\land(e\lor G)\big).
\qquad (7)
```

Only at equality must $G=F$. Then one odd comparison at $x$ returns the graph answer. Each sorted seed bit at position $k$ has complement $`[D\lt k]`$. Reverse the sorting network. From $`l=a\land b'`$, $`h=a\lor b'`$ and both complements of $l,h$, recover $`\neg a=\neg h\lor(b'\land\neg l)`$ and symmetrically for $b'$. This is the familiar [inversion step](https://github.com/amcnamara/research-complexity/blob/12d06029a8b742afed3039fd75b90b930d2a3ca0/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-advantage/routing.md#the-single-routed-target). For each seed OR over $`k=0,\ldots,u`$ the odd test at $k$ AND the recovered complement of $`[r_i\ge k+1]`$, taking that complement as one at $k=u$. Exactly $`k=r_i`$ can contribute. Compute the original positive tree on the recovered answers to obtain $G$.

**Price.** At each step compute the signed difference $T-m'$ or $T-x$ with $q+2$ bits in both signs using $O(q+1)$ positive gates. Form the negative sign and equality indicators for values zero through $K$ by sharing binary prefixes. The number of prefix gates is $`O(q+1+\sum_{i\ge0}\lfloor K/2^i\rfloor)=O(q+1+K)`$. A negative difference makes either tail comparison true. Otherwise OR the indicators gated by the corresponding sorted bit for the strict or weak test, with constants outside the range. Prefix ORs also give the complementary sorted bits required at equality. Off the address promise every gate is still defined.

Apply the [signed readout](address.md#a-comparison-with-no-address-promise) to (5). The $q$ even comparisons recover $x+Y$ bit by bit, followed by one odd comparison. Each uses at most $b+1$ graph comparisons. The seed tests and forward sort are shared throughout. The reverse sort and tree are needed only once, since for even queries $e=1$. Positive arithmetic and routing cost $O((q+1)(b+1)(K+q+1))$ gates in total, and the two sorts together cost $`O(K(q+1)^2)`$ because $`K\le M`$. The readout of all seeds and the answer costs $O(K+t+1)$. These bounds give (3), counting the $q$ NOTs. The case $v=0$ has no steps (6) and one possible final graph query. All formulas include $q=0$.

## What the graph comparison saves

Buying separate graph cuts would use up to $(2v+1)A$ gates for their list. For one total comparison the $b$ even calls in (6) already have optimal order in the following restricted model. Hide $`x\in[0,v]`$ behind scalar queries $`[x\ge k]`$. Supply $`Y\in[0,v]`$ in unary threshold bits. Allow arbitrary positive gates and adaptive calls using earlier replies. Ask only whether $`x+Y\ge v`$.

For each integer $`1\le i\le v`$ distinguish the two inputs with $Y=v-i$ and head values $i,i-1$. Their first differing reply must test threshold $i$. At call number $j$ fix the earlier replies. As $Y$ increases, the address wires form a chain. With complementary pairs, that chain contains at most one valid address. This reasoning still allows invalid calls if the construction works for every positive extension. Choose the extension returning zero when a pair is missing both bits, one when all pairs are occupied with a collision, and the correct result otherwise. This is positive on unary data and address bits. Thus at most $`2^{j-1}`$ thresholds can first distinguish a pair at this call. Summing forces at least $`\lceil\log_2(v+1)\rceil`$ calls, attained by (6) with the last scalar comparison against the tail. With just $b$ single address wires encoding the complemented threshold the chain can use at most $b+1$ addresses, giving $`v\le(b+1)(2^{\#\mathrm{calls}}-1)`$. This is an interface bound. A circuit with raw graph access need not pay it.

## Attribution and verification

[Fathi v1, Lemmas 7–8, Theorem 9 and Proposition 11](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8) already gives the cut method, additive width lower bound and a polynomial upper construction by summing ranks. Iterating those arguments gives the qualitative polynomial equivalence. Here the nested intervals retain access to the original gate list, and the opposed tests (6) and reverse sort give the quantitative bound (3). Compare the [two-NOT correction](https://github.com/amcnamara/research-complexity/blob/d96f4ed54dbc6db10fd09581d10872f16844850f/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual/cuts.md) using a related majority rule for a universal continuation. No such continuation is required here. These are candidate deductions. Priority and independent review are open.

From this directory run `python3 -B intervals.py` and `python3 -B join.py`. [Interval checks](intervals.py) use 4,120 small trees with 148,088 shifted comparisons, including 707 positive gaps, 3,393 tied pivots and 68 all-easy nodes. [Gate checks](join.py) use [the same DAG format](sweep.py), supplying exact local cuts as data for the test. They check all 390,800 addressed comparisons and 21,424 signed rows on the selected small parameter grid, including zero widths, unused ranks and two tree depths. The seven-ballot example has 479 gates and two graph calls for one addressed test, 1,775 gates and eight calls including three NOTs for the signed DAG. That code retains the final readout even in even queries. Its graph interface uses a toy list of exact cuts and charges each query circuit. No large K3 circuit is assumed or instantiated.

From the root use

```sh
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/Sum.lean)
```

[Sum.lean](Sum.lean) checks inheritance and threshold translation under (4), the step (6), the equality rule (7), comparator reversal and seed selection. The six declarations use at most `propext`, `Classical.choice` and `Quot.sound` on Lean 4.19.0. The tree construction, global DAG and circuit prices are hand proofs.
