# A limit on simulating dependencies by predicting NOT inputs

Use the [fixed experiment](conversion.md#fixed-experiment), with $U$ positive, $V$ negative, $`\ell=\lceil\log_2 P\rceil`$, $`m=2^k-1`$. All gates below are charged once. A **test** is the raw monotone producer of a parallel NOT. Here is a conversion which is allowed to make errors in the predicted bits even on legal words. Only its *answer* must be right. The limitation is on how it uses the old circuit.

**At eight.** For every sufficiently large order and $`\ell-5\le k\le\ell-4`$ there are separators of size at most $`P^8`$ using $k$ NOTs for which this conversion needs

```math
\Omega(P^9/\log_2 P)
```

binary gates **in the test producers alone** at the parallel budget $m$. This includes arbitrary redesign and joint computation of those producers. The same holds from $`\ell-11`$ with the [specified label convention](conversion.md#specialization-to-escape-with-no-cost-increase). There are also parallel separators ignoring the supplied implementation at the very same budgets of size $`O(P^7)`$. This example separates two ways of doing the conversion. It leaves the unrestricted separator question open.

**General statement.** Let $`a\gt1`$ be fixed, $`1\le k\le\ell`$. Suppose a baseline separator has size at most $`P^a/2`$ and at most $k$ NOTs. Then one of size at most $`P^a`$ with $k$ NOTs forces

```math
\Omega_a\left(P^a\min\left\{2^k,\frac{P}{\log_2 P}\right\}\right)
\qquad (4)
```

binary gates for this conversion whenever the number of tests is at most $`\min(m,P/8)`$. For nested tests, or if one asks to order the relevant pairs by the count of positive tests, (4) holds all the way to $m$. In particular the unordered version includes the whole regime $`2^k=o(P)`$ of growing savings. Its lower bound at the checked critical scale $`2^k=\Theta(P/\log_2 P)`$ matches the expansion in [the upper bound](conversion.md#a-gate-by-gate-upper-bound) in order of magnitude **if** there is such a baseline. This is a worst-case statement over supplied separators and conditional on slack there. No such critical-scale construction is assumed to be known.

## A sufficient one-sided prediction, and a necessary test for this procedure

Let $`R(x)`$ be the integer whose bits are the actual inputs to the original NOTs, in topological order, most significant first. It is increasing in the weak sense by the first differing bit. Let $`t(x)`$ be the vector of new tests. Call a prediction $`u(t)`$ admissible when it is nondecreasing under componentwise increase of the tests, takes values in $`[0,m]`$ and

```math
u(t(x))\le R(x)\quad(x\in U),\qquad
u(t(y))\ge R(y)\quad(y\in V). \qquad (5)
```

Freeze the old NOT outputs to the bitwise complement of the prediction. Run the old binary DAG just once, getting frozen producers $`p_i`$ and answer $F$. Set $`D_{k+1}=F`$ and in reverse order use

```math
D_i=(p_i\land z_i)\lor((p_i\lor z_i)\land D_{i+1}),\qquad z_i=1-u_i .
```

These four binary gates pass through the suffix at a match. At the first mismatch $`p_i`$ is still the actual input, and the result is that bit regardless of all later signals. Therefore $`D_1`$ accepts when $`R\gt u`$, rejects when $`R\lt u`$, and returns the original answer when equal. This is correct on both closures **if and only if** (5) holds, for a monotone prediction. There is no condition outside the promise. Equivalently include these gates in the source itself with the true NOT wires. They are identities there. Now the limit concerns just substituting predicted complements into that guarded binary computation and returning its scalar output. A converter can avoid the restriction by changing the continuation. In particular the claim allows arbitrary simplification of the test network but does not force an optimizer to keep identities.

An admissible prediction exists, temporarily ignoring its own cost, exactly when

```math
x\in U,\ y\in V,\ R(x)\lt R(y)
\quad\Longrightarrow\quad t(y)\not\le t(x). \qquad (6)
```

Necessity follows from (5). Conversely take the maximum of zero and all $`R(y)`$ for negatives whose test vector is dominated by the given vector. This is monotone, high enough on negatives, and (6) gives the required upper bound on positives. This maximum need not have a cheap circuit. The lower bound allows even this computation for free. Equivalently one can ask directly that some new test supply the original directed distinction on each of the indicated positive-negative pairs. No other pair is constrained. Keeping all the original input ranks by [nested cuts](https://github.com/amcnamara/research-complexity/blob/c8baaf23259b856a29b93f099421feed0055a27c/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-joint-cost/rank.md#open-an-arbitrary-circuit) meets (6), as do the tables of [the direct converter](conversion.md#a-gate-by-gate-upper-bound) since the first different bit is a common frozen test.

For an actual **upper** bound, charge the prediction too. If $q\le m$ nested raw cuts cost $L_0$ binary gates jointly, and the count order satisfies (6) with $t$ replaced by its count, the maximum above is a fixed nondecreasing table of $q+1$ integers. Build the [interval flags](conversion.md#specialization-to-escape-with-no-cost-increase) in at most $2q$ gates with $q$ parallel NOTs. For each predicted bit, OR the flags of entries where that bit is zero. A bit in position $j$ from the left has at most $`2^{j-1}`$ zero runs in a nondecreasing list. To obtain **linear** total price, first OR flags of equal entries, padding unseen entries to zero. OR these $`2^k`$ outputs up a complete binary tree at cost $m$. Each zero bit is the union of the left children at one depth, at most another $m$ gates in total. Merging equal flags costs at most $q$. Including the fold, the entire construction takes at most

```math
(s-k)+L_0+3q+2m+4k
```

gates for an old circuit of total size $s$ and $k$ NOTs. An unordered count can first be sorted by the bitonic network in [the converse](conversion.md#converse-at-the-exact-not-count), charging $`O(q\log^2(q+1))`$ binary gates. No second NOT layer is needed. Thus a cheap scalar order satisfying only the one-sided condition suffices for the target additive conversion. With literal cap $`P^a`$ the added cost must fit the slack.

## Two copies inside the promise

We construct a cube of negatives $`n(x)`$ with a positive copy $`p(x)`$ obtained by adding the same one port at every word. This part needs only connectedness, four-regularity, simplicity and the prescribed single charge.

Orient an Euler tour of the host. Each vertex has two outgoing edges and directed paths to the charged vertex $o$. Select one outgoing edge decreasing distance to $o$ at every other vertex. They form a spanning tree. Off this tree every vertex has one remaining outgoing edge except $o$, which has two. Deleting one of those two gives a pseudoforest since every component has at most as many edges as vertices.

Take Bob's column $C$ with identity tables on the tree and zero elsewhere. At each vertex its eight allowed tuples satisfy a single nontrivial parity equation on incident tree addresses. Put $b$ equal to the all-zero tuple port at $o$, absent from $C$. Set $`W=C\cup\{b\}`$. Select four affinely independent allowed tuples at each vertex to form $A$, as follows.

* At $o$ take the unit tuples for each incident tree edge. At any other vertex take zero and each pair consisting of the parent edge and one child edge. These sets have size the tree degree, and are affinely independent by the separate child coordinates or distinct unit vectors.
* Extend each set to an affine basis of the local three-dimensional hyperplane. All selected ports are in $C$. The $`4v=P/4`$ remaining ports of $C$ form the free coordinates. Set $`n(x)=A\cup x`$, $`p(x)=n(x)\cup\{b\}`$.

Every lower copy is covered by $C$. Every upper copy contains the zero row. Moreover dropping the constraint at **any one vertex** $w$ permits a global edge assignment meeting $A$ at all the others. Set exactly the path from $o$ to $w$ to one. This works also for the empty path. Thus these negative inputs have nonempty blocks and every proper subsystem of vertex constraints has a consistent assignment.

Use the guards $`G=[X\not\subseteq W]`$ and $`T=[A\subseteq X]`$ on the raw word $X$. If $T=1$, any covering column must contain each whole local hyperplane by affineness. Any extra tuple outside $C$ forces the corresponding block to be full. The path assignment just given then supplies a whole row in that column, impossible by odd charge. In particular no negative has $G=T=1$.

There is a linear-size positive circuit $J$ for existence of a coherent row in $`X\cap W`$. Such a row has to use $b$, since $C$ contains no row. All incident addresses at $o$, including off-tree ones, must then vanish. All tree addresses must be zero by leaf elimination on the remaining even equations. Conversely with those zeros imposed the only constraint is availability of each chosen tuple. Delete the root incidences and tree edges. The remaining graph is a pseudoforest. In each unicyclic component cut a cycle edge and try its two common bits. On the resulting tree pass to each parent two feasibility bits indexed by the bit on the parent edge. For each value OR over at most sixteen compatible local tuples the AND of the corresponding input and the selected child bits. Use the analogous root test, OR the trials and AND over components, including isolated vertices and the required $b$. This costs $O(v)$ at bounded degree, with constants charged only through their gates. It implies positivity on all words and equals the required answer whenever $G=0$.

## Building the supplied circuit

Take $`d=\lceil(a+1)\log_2 P\rceil`$, $`S=\lfloor P^a/4\rfloor`$. There is a monotone $d$-bit function $H$ with minimum binary monotone size in $`(S,S+d]`$. Indeed arbitrary subsets of middle-layer monomials give at least $`2^{\binom d{\lfloor d/2\rfloor}}`$ different functions, by restriction to that layer. This exceeds $`(2(d+S+2)^2)^{S+1}`$, a description bound for circuits of at most $S$ gates by padding and choosing an output. The central coefficient is at least $`2^d/(d+1)`$. Start with false and add terms of a hard disjunction one by one. The first crossing costs at most $d$ above the preceding minimum. Choose an optimum circuit at that crossing. In particular $H(0)=0,H(1)=1$. This nonuniform existence proof makes no effective hardness claim.

Use
```math
r=\min\{2^{k-1},\lfloor (P/4+1)/(d+1)\rfloor\}.
```

In the paired cube reserve $r$ blocks of $d$ bits and $r-1$ single markers. Take cumulative ANDs of the markers as cuts. Pad with zeros and use the balanced selector of [the converse](conversion.md#converse-at-the-exact-not-count) to select one of $r$ flags with $k-1$ NOTs. At level $i$ the producer is exactly bit $i$ of the selected zero-based index, since the unique active right child means that the midpoint cut passed. Select the corresponding block coordinate by coordinate with ANDs and ORs. Evaluate $H$ **once** on that tuple, feeding the last NOT. This uses at most $`S+d+O(rd+2^k)`$ gates. Its input transcript has value $`2j+H(x_j)`$ at index $j$. No condition on the markers outside the indicated chain is needed.

Pad the baseline with unused NOTs on constants to $k$. Feed its and the block circuit's positive computations with the same physical earlier NOT outputs. At stage $i$ put

```math
(G\land f_i)\lor(T\land g_i)
```

into the shared NOT, with $`f_i,g_i`$ their respective producers. Write $F$ for the baseline answer with these wires. Output

```math
J\lor(G\land(T\lor F)).
```

For $G=0$ this gives $J$, and for $G=T=1$ it accepts safely. On $G=1,T=0$ every stage matches the baseline by induction and $J$ never accepts a negative. On the two copies $G=0,T=1$ every physical producer has the block transcript on both signs. The optional identity fold with actual wires changes no answer. Total size is at most $`P^a/2+S+O_a(P)`$, hence within the literal cap for all large orders. In particular the lower bound concerns circuits with all legal answers verified. The expensive transcript on these copies is avoidable by redesign.

## Why arbitrary positive sharing cannot pay this bill

Take $r$ ordered intervals on the negative copy. At interval $j$ all preceding data blocks and the first $j$ markers are one, later blocks and remaining markers are zero, and block $j$ is arbitrary. Unused bits stay zero. Each top is below the next bottom. Repeat on the upper copy. Write $`n_j(x),p_j(x)`$ for the words within one such pair.

For any $H(x)=0,H(y)=1$ the positive $`p_j(x)`$ has strictly lower rank than the negative $`n_j(y)`$. By (6) and monotonicity,

```math
t(n_j(y))\not\le t(p_j(x)),\quad
t(n_j(x))\le t(p_j(x)),\quad
t(n_j(y))\not\le t(n_j(x)).
```

This includes **incomparable** data words. A positive Boolean wire can change on at most one lower interval, since otherwise it must fall between them. Count $`b_j`$ distinct binary gates in the physical test DAG moving on interval $j$ and $`h_j`$ test slots moving there. Then $`\sum_j b_j\le B`$ for total binary producer cost $B$, and $`\sum_j h_j\le q`$. All other positive wires are constant on the interval and may be replaced by constants there. This works even when the active gates belong to many cones.

For nested tests or strict ordering by count, the lowest count at a one of $H$ exceeds the highest at a zero. A single cut recovers $H$ in the nested case. For count order sort the $q$ tests once globally before restriction, adding $`O(P\log^2 P)`$ gates which again move on at most one interval each. Thus $`B+O(P\log^2 P)\ge r S`$, proving (4).

For arbitrary tests satisfying (6) restrict to the $`h_j`$ moving slots. OR, over distinct patterns attained at ones of $H$, the conjunction of the tests set in each pattern. The last non-domination above makes this an exact circuit for $H$, costing at most $`(h_j+1)2^{h_j}`$ additional gates. Consequently

```math
b_j+(h_j+1)2^{h_j}\gt S.
```

If $`r=2^{k-1}`$ the average of $`h_j`$ is below two. Otherwise $`q\le P/8`$ makes that average at most $`((a+1)/2+o(1))\log_2 P`$. Both are strictly below $`a\log_2 P`$ by a fixed fractional margin for $a\gt1$. Pick $`(a+1)/2\lt c\lt a`$. A fixed positive fraction of intervals have $`h_j\le c\log_2 P`$ by averaging. Their additional decoding cost is $`O(P^c\log P)=o(S)`$. Summing their disjoint charges proves (4). For $`k\le\ell-4`$ one has $`m\lt P/8`$, giving the assertion at eight.

This also quantifies a way out. With only $`O(P^a)`$ producer gates and $`r\to\infty`$, all but $o(r)$ intervals have $`b_j\le S/2`$. The same inequality forces $`q\ge (a-o(1))r\log_2 P`$. At the critical scale this is linear in $P$. The implication uses (6), not a restriction to weighted or unshared tests.

## Saving a single branching decision instead

There is also a different obstruction, with no assumption (5) or (6). Retain just which labelled child of the output AND is zero on the lower copies, where there will be exactly one. An arbitrary new circuit may compute these two outputs by any means, with either fixed naming convention. This is extra information beyond the separation problem.

Use $`L=2^{k-1}`$, so $`m=2L-1`$, now with $`k\le\ell-4`$. Put

```math
r'=\min\{L,\lfloor (P/4-m)/(d-1)\rfloor\}.
```

Use all $L$ leaves, with the first $`r'`$ full blocks and the others one-bit blocks. A one-bit block feeds its bit to all coordinates of $H$, giving that bit as the answer. There are $`m+r'(d-1)`$ coordinates including markers. OR the enabled one-bit values together once, then into each selected coordinate, so that even repeated inputs cost $`O(r'd+L+d)`$. The size comparison is unchanged. Write $Y$ for the previous scalar answer, $p$ for the actual final producer and $z$ for its complement. Return

```math
(Y\lor z)\land(Y\lor p).
```

On the lower copies $Y=0$. Advance through each block from zero to one and raise the next marker before entering the next block. On each block the left output falls and on each marker the right one falls. Each of these $m$ ordered intervals therefore requires a change at some parallel test. Otherwise all raw bits and complemented tests are weakly increasing, so both outputs are too. By monotonicity a test moves on at most one interval. With budget $m$ this leaves **exactly one** moving test per interval.

Within a full block at any word with $H=1$, the left output has fallen from the bottom. With $H=0$ it still has to fall on the way to the top. Either case forces the unique moving test to equal $H$ at that word. Restricting to the moving binary gates again costs at least $S$ per full block. As $`m\lt P/8`$, $`r'=\Omega_a(\min\{2^k,P/\log P\})`$, giving (4) for arbitrary computation of the saved decision, even allowing direct access to the raw inputs after the NOT layer.

## Separate control for a single whole-cube answer

In this control only, preserve the old scalar output **everywhere**. Use the [free interval of the serial experiment](https://github.com/amcnamara/research-complexity/blob/a008163babec2de9964666206a30ca70b4a580f5/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-serial/extension.md#an-interval-where-both-answers-are-free) with $`D=15(v-5)`$ free coordinates. In brief, at one vertex replace the zero tuple in the zero row by the three other corners varying two incidences. Freeze this vertex and its neighbors and allow additions elsewhere. A column covering the corners also covers the original row by affinity. A row is impossible since the neighbors enforce the missing zero tuple. For this interval $`[A',W']`$, let $`G'=[X\not\subseteq W']`$, $`T'=[A'\subseteq X]`$. Positives have $G'=1$, negatives $T'=0$.

Use the same mixing of producers with these guards. Keep $L$ leaves, taking $`r'=\min\{L,\lfloor(D-2m+1)/(d-1)\rfloor\}`$ full blocks. Give each leaf a start bit and an end bit except the first start is constant one and the last end constant zero. With flags $`e_i`$, set

```math
Z=\bigvee_i(e_i\land\mathrm{start}_i\land (z\lor\mathrm{end}_i)),\qquad
Y'=(G'\land T')\lor(G'\land F)\lor(T'\land Z).
```

Here $z$ is again the last physical NOT output. Both guards true forces acceptance and both false rejection. In the two exclusive modes induction recovers respectively the baseline and the block computation. Starting in the first leaf, a block gives a fall. Set its end bit to raise the output, raise the marker to fall at the next leaf, then set the next start bit to raise again. Repeat, ending on a block fall. This uses $`2m-1+r'(d-1)`$ bits, makes $m$ falls, and the same unique-test proof applies. For $`k\le\ell-3`$ one has $`m\lt P/4`$, so (4) holds for any parallel circuit with at most $m$ NOTs agreeing everywhere. None of these imposed falls is necessary for a separator given only its legal answers.

## Verification

Run `python3 -B ordered.py` here. [The finite test](ordered.py) on the five-vertex complete graph orients edges by steps one and two, uses the step-one tree to zero and enumerates the eight residual rows under $W$. It compares 1,280 possible local tables, five omission witnesses, all 1,024 original rows and six other inputs. With three NOTs, four blocks and $`H=(x_1\land x_2)\lor x_3`$, it checks all 65,536 paired inputs on the fifteen selected free bits. It checks both labelled outputs, every old wire in the direct conversion, 63 directed pairs and moving gate counts $`73,5,124,11,113,5,58`$ on seven consecutive intervals. The majority fold passed 25,050 comparisons including arbitrary later frozen bits. The flag decoder passed 5,412 nondecreasing level tables. These checks use a small baseline DNF and explicit residual enumeration. They do not establish the asymptotics.

[Ordered.lean](Ordered.lean) checks `compatible` for the monotone cut witnesses in (6), `decode` for the two-copy restriction, `one`, `unique`, `recover` and `separate` for interval charges, `lexStep` for one comparison, and `combine` for the forward decoder. Only subsets of `propext`, `Classical.choice` and `Quot.sound` were reported for the printed declarations. With Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` from the repository root run

```sh
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
t="$PWD/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-dependence"
(cd lean && "$HOME/.elan/bin/lean" -j 2 --trust=0 -DwarningAsError=true --root="$t" "$t/Ordered.lean")
```

The graph and circuit constructions, counting and asymptotic bounds remain hand proofs. Independent review is open.
