# High rank after every choice on dense sets

Fix one [component selector](selector.md) before any tests. The entire decision fits $`O(P^6)`$ gates and $`\lceil\ell\rceil-17`$ NOTs. This note applies also to a class with **arbitrary new positive computations and arbitrary new downstream decisions**. It addresses an upper bound on the rank itself even when the producer and the split are chosen after seeing each other.

## Class and conclusion

Use $`Z=\{(F_-,F_+)=(0,1)\}`$ from the [reviewed pair](https://github.com/amcnamara/research-complexity/blob/771c5d017e048dd12dbb39c35f7d0bac9a6a9f32/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-projections/review.md). Require one circuit correct on both closures inside $Z$. The construction is correct on both full closures. Keep the graph, order, charge and physical costs in [the construction](slopes.md). Let $`P^a`$ bound size, for any fixed $a$, and $`\lceil\ell\rceil`$ bound total NOTs. The rank test concerns the actual values of those NOTs.

Here is a sufficient restriction on this class of decisions. Require that the **outputs of the NOTs alone** be functions of the scalar $S$ in (1) of [the selector](selector.md#joining-the-three-regions) on the indicated test inputs and the common-score positives below. The functions can be different for every NOT. A broader sufficient restriction is just constancy under the changes specified below. There is no bound on reading raw data, no prescribed proof structure and no requirement that the answer factor through $S$. The positive continuation can see all raw inputs. In particular one may redesign, discard any answers and observations except the decision, or retain only a subset of the signed signals. Among circuits with this property every correct decision obeys the conclusion, including minimizers of either cost within this class.

Use the [actual parity menus](https://github.com/amcnamara/research-complexity/blob/771c5d017e048dd12dbb39c35f7d0bac9a6a9f32/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-total-reads/residual.md#a-common-placement) with all central weights $`4v,\ldots,12v`$. In a copy on $n$ ordinary positions each edge occurrence of $T$ perfect matchings carries an independent information bit. Each ordinary output is the parity of its incident bits and a common output is their total parity. Keep private pins, the prescribed rows and exterior padding. For the basic dimensions take $`n=4\lfloor v^{1/4}/4\rfloor`$, any polylogarithmic $`T\ge2`$ and $M=4(D+1)$ copies with $`1\le D\le P^{1/16}`$. A base ranges over all the information bits. A history doubles any subset of leaf menus. In an untouched copy there are no such doubles.

**Claim.** Choose any fraction at least $`P^{-b_*}`$ of bases for fixed $`b_*\ge0`$. At each choose any history leaving a copy untouched, any such copy, any matching and any directed split with at least $`m=\lfloor n^{3/4}/64\rfloor`$ split edges. These choices need not be common across bases. Choose any permitted needed signed indices for each joint proof, including any valid pruning. Form the groups and matrices of [the directed test](https://github.com/amcnamara/research-complexity/blob/771c5d017e048dd12dbb39c35f7d0bac9a6a9f32/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-adaptive-histories/rank.md#a-directed-test). One may also divide the groups by a polynomial number of extra labels. Then some group requires rational fitting rank

```math
 P^{\Omega(\ell)} .
 \qquad (2)
```

In fact, except for total mass $`P^{-\Omega(\ell)}`$ measured against all bases, the selected donors belong to groups requiring this rank. The result holds already with the **clamped main computation alone**, dropping the positive obligations at the zero outputs. Retaining those obligations or lowering unused clamped bits cannot decrease this lower bound. The conclusion holds for every permitted choice of terminal histories. Nonterminal choices of the past also work here.

## Which configuration is most frequent?

Take every row to include the all-ones tuple. Allow all choices on crossing incidences at each row, keeping internal incidences one. This costs at most $`v+15J\lt4v`$ ports, where $`J\le v/1200`$ is the incidence bound. All crossing lists are full. A group with no crossings has a witness too. Choose one edge internal to a group, which exists by the same bound. Keep its bit one at both endpoints throughout. There are at least $v-J$ rows with some internal incidence. Do not add their zero tuples. At most $v$ zero ports and sixteen ports at the two protected endpoints are prohibited, leaving capacity above $12v$. Add permitted ports to realize every central weight. All tuples first required for the crossing lists persist.

These words are positive by the all-ones assignment. They belong to $Z$. At the protected endpoint every regional unit test fails, since the tested hull fixes that edge to one and the other endpoint's difference space fixes it to zero, or the edge is subject to the zero boundary. Free tests pass by coherence. Thus the genuine residual is used even for the weight comparison.

Here $`z\ge v-J\gt Z_0`$ and $`S=r_1`$ is maximal for the original full crossing lists at every weight. Hence each NOT output determined by weight on both residual signs has **one constant value throughout the central range**. This also holds for a bit determined by weight on the two full closures. The most frequent configuration of any set of such bits has $g+1=8v+1$. For no such bits there is just the empty configuration with this same frequency. In neither case can a sparse weight grid be substituted for that most frequent configuration. It is unnecessary to infer that every physical bit individually varies within a weight.

## Constancy on the directed tests

In these parity masks the omitted rows of [the selector](selector.md#the-interval-to-be-treated-separately) are exactly the leaves and the private paths including their far ends. All other rows contain zero. Every omitted row is a singleton at the base and any addition gives at most a second tuple differing only in the data coordinate. In particular the flag $d$ for two varying incidences at one row remains zero. The number $z$ is at most $`Z_0`$. Indeed the [basic routing](https://github.com/amcnamara/research-complexity/blob/771c5d017e048dd12dbb39c35f7d0bac9a6a9f32/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-adaptive-histories/merge.md#common-experiment) uses $`O(v^{7/16}T\log v)`$ rows, which is $`o(P^{12/25})`$. The claim also holds on any such layout meeting the omitted-row bound and the required exterior capacity.

The padding rule at $j$ doubles adds $`w_j-w_0-j=0`$ exterior ports beyond the initial $4v$ mask. All leaves together number $o(v)$. Thus $b=4v-z$ and $B$ is fixed for this placement, regardless of the information values, all prior doubles and all substitutions by mixed leaf menus. This also holds with arbitrary allowed initial exterior padding. No data describing the test were supplied.

Each varying incidence is on a data edge of its own copy. No component of the known-row equations can join varying incidences in different copies. Indeed an interior row only offers ones on its routed wires. At an omitted row the component graph makes no joins. A path of joins cannot leave a routed interior through an unused coordinate even if the exterior offers all tuples. It follows that on a fresh copy **any** changes of singleton bits and up to $K$ doubles leave all component excesses, and hence $S$, unchanged. There is no condition on the other copies' excesses. The rank calculation needs this equality on actual mixed negatives as well as on the positives. It never requires that the intermediate raw input of the directed matrix be promised.

For the sufficient restriction stated above one can now dispense with the score description entirely. Require just a common actual NOT word on the common-score positives across weights and invariance of the actual word on these fresh-copy alterations of the row donor for the promised signs. These are sufficient even if the bits use other inputs anywhere else.

## Opposite requests after optimizing the orientations

For clarity, on each selected donor $x$ let $`R_x,B_x`$ be the red and blue sets of ordinary positions, covering all positions. They may overlap away from the split endpoints. A split edge has a red-only and a blue-only endpoint. The symbol $`B_x`$ here denotes a color set, distinct from the visible data $B$.

Group by selected copy, exterior base bits, history size, matching, word, certified index sets and any step label as [before](https://github.com/amcnamara/research-complexity/blob/771c5d017e048dd12dbb39c35f7d0bac9a6a9f32/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-adaptive-histories/rank.md#terminal-histories). Choose the split independently for every donor. On an ordered pair $(x,y)$ use only the first history and its padding. In the fresh copy take the union on the information and common leaves, the first ordinary values on $`R_x`$ and the second on $`B_y`$, with both or neither as specified. Evaluate the positive continuation with recorded bits at the row values. Keep the [allowed substitutions](https://github.com/amcnamara/research-complexity/blob/771c5d017e048dd12dbb39c35f7d0bac9a6a9f32/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-adaptive-histories/merge.md#common-experiment) at their genuine values on the tests. Its diagonal is high. A fitting matrix must have nonzero diagonal and may be nonzero only on successes.

Use a new counting radius

```math
 k_*=\lfloor K/6\rfloor=\Theta(\ell).
```

This radius can be used even when the histories were selected for a different step radius. Every past fits with room to spare because the entire layout has only $o(v)$ leaves. At each donor retain any $m$ split edges and use all $`k_*`$-subsets $F$ for the centers obtained by flipping the corresponding information bits. In one group at one center take two donors $(x,F),(y,E)$ and $`l=|F\setminus E|`$. At a changed edge in $`F\setminus E`$ pin the row's blue-only endpoint to the column value. In $`E\setminus F`$ pin the column's red-only endpoint to the row value. Both choices respect all offers at those endpoints even when the other donor reverses the orientation or uses both colors. Use the union elsewhere. The common bit is unchanged and there are $`4l\le K`$ new doubles. This mask contains the directed input.

At odd $l$ it is a negative in $Z$. Add the common equation and the $2l$ pinned ordinary equations. Each changed information coefficient vanishes and exactly $l$ pinned outputs changed from the first donor. The [common edge tables](https://github.com/amcnamara/research-complexity/blob/771c5d017e048dd12dbb39c35f7d0bac9a6a9f32/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-total-reads/residual.md#the-negative-test) are obtained with the original charge. The small regional views still repair and the unit obstruction persists. The actual NOT outputs on this negative equal the row word by fresh-copy constancy. Consequently the clamped continuation fails even on the smaller directed input, by positivity. This argument uses the row word before **any** optional lowering of unused high bits, and needs no comparison of two unverified demands.

## Counting groups of small rank

Let $`r_*`$ be a proposed upper bound for the rank of all the groups being counted. Restrict a fitting matrix to one center. Its support has even one-sided differences, and one flip set there identifies its donor. The [weighted slice lemma](https://github.com/amcnamara/research-complexity/blob/771c5d017e048dd12dbb39c35f7d0bac9a6a9f32/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-adaptive-histories/Fitting.lean) bounds the number of pairs at that center by

```math
 r_*(1+n/2)^{\lfloor k_*/2\rfloor}.
```

Indeed the entrywise product with the factors $`|F\setminus E|-2i`$ for $`1\le i\le\lfloor k_*/2\rfloor`$ is nonsingular diagonal. The factors have rank at most $1+n/2$.

For a fixed copy, exterior bases and centers together number at most the number of all bases. All other labels, including the copy, have at most $`P^c`$ possibilities for a fixed $c$, since there are $`O(\ell)`$ NOTs. If a fraction $`\delta`$ of all bases is assigned to groups of rank at most $`r_*`$, double counting yields

```math
 \delta\binom m{k_*}\le P^c r_*(1+n/2)^{\lfloor k_*/2\rfloor},
 \qquad
 \delta\le P^{c-k_*/20}r_* .
 \qquad (3)
```

The last inequality follows from $`m/(k_*\sqrt n)\ge P^{1/20}`$ eventually. Take $`r_*=P^{k_*/40}`$. This proves (2) and the exceptional mass assertion. The same count forces high rank on some center at radius $`k_*`$. For a prescribed smaller center radius $k$ use $k$ in (3) instead. No high rank on every small center individually is claimed.

## Scope of the counterexample

This refutes a correctness-only upper bound of $`P^{O(\sqrt\ell)}`$, $`P^{O(1)}`$ or even $`P^{O(\ell/L)}`$ for these selected full groups, where $`L=\log_2\ell`$. It works on every sufficiently large order, simultaneously for the basic placements, matching lists, positions of the earlier demands and all allowed fresh splits. All selected sets of inverse polynomial density qualify. A layout and its exterior padding can be chosen after the circuit. The spike in rank is forced by the final required answers of the actual circuit.

The claim is about decisions with the signed behavior just stated. It does not force that behavior on every possible gate-budget minimizer. In particular rebuilding a different signed measurement can remove the available terminals. That escape is distinct from realizing low rank on an available dense terminal test.
