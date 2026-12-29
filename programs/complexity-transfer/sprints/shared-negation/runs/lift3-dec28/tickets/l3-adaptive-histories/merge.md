# A linear price for changes under a bound on crossing producers

Keep the [ordered split family](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds), its fixed labeling, split trees, requests, matching and first-core singleton charge. The $v$ vertices of the connected four-regular host give $P=16v$ ports. Keep the full upward closure $U$ from coherent assignments and full downward closure $V$ from common table columns. On the [reviewed pair](https://github.com/amcnamara/research-complexity/blob/ad6a8c4cac02ad1c803f3486f1c0b7098a2b740f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-projections/review.md) put $`Z=\{(F_-,F_+)=(0,1)\}`$. Require zero error on both $`U\cap Z`$ and $`V\cap Z`$. This is necessary for a full decision.

One nonuniform circuit is used throughout. Pay for all physical binary AND and OR gates and unary NOTs once, including flags, input complements, observations, checks and shared producers. Inputs, constants, wires, fan-out and depth are free. Let $`s\le P^a`$ count gates for fixed $`a\ge1`$. There is no error probability or random advice needed by the circuit.

## Common experiment

Write $`\ell=\log_2 P`$. Take an increasing list $`w_0,\ldots,w_g`$ of central weights from $4v$ through $12v$. Make the [same permitted substitutions](https://github.com/amcnamara/research-complexity/blob/ad6a8c4cac02ad1c803f3486f1c0b7098a2b740f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-varying-reads/chains.md#signals-and-proof-cost) as in the earlier change theorem. Outer flags must have the same setting on both required signs at all listed weights. Regional answers can be used at their actual values. The specified additional conjuncts can be left out of the main continuation since they pass on the tests. Any other internal use still counts. Cut the remaining $q$ physical NOTs to their output word $t$ in topological order. For the main continuation $C$ and the NOT inputs $`A_i`$ this leaves positive computations on the ports and recorded bits. We use $`q\le\lceil\ell\rceil`$, sufficient when testing either proposed saving.

Use the [common placement and masks](https://github.com/amcnamara/research-complexity/blob/ad6a8c4cac02ad1c803f3486f1c0b7098a2b740f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-varying-reads/chains.md#the-common-test-family), with the following range of copy counts. Fix an integer $`1\le D\le\lfloor P^{1/16}\rfloor`$, put $M=4(D+1)$ and $`n=4\lfloor v^{1/4}/4\rfloor`$. Use $M$ disjoint copies, each with $T$ perfect matchings on $n$ ordinary positions, with $`T\ge2`$ at most polylogarithmic. The matching list can be prescribed in advance of the proofs. In each copy one independent bit per matching edge occurrence feeds the two ordinary endpoints and the common parity. A base $x$ ranges over all the information bits in all copies. At a base the information and parity leaves each enable one of the two possible tuples. A history $A$ adds the other tuple at some leaves. Call these the **extra ports**. The positive $X(x,A)$ uses the base plus those ports and exterior padding. With $j$ doubles, add $`w_j-w_0-j`$ exterior ports in a common fixed order beyond the initial padding to $`w_0`$. This is nondecreasing in $j$. The same rule applies with other singleton choices in mixed masks.

The larger product fits. The [routing proof](https://github.com/amcnamara/research-complexity/blob/ad6a8c4cac02ad1c803f3486f1c0b7098a2b740f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-two-uses/placement.md#why-the-whole-graph-fits) with $`J=\lceil v^{1/8}\rceil`$ has $`O(MTnJ)=O(v^{7/16}T)`$ segments. The nonincident meeting bound is $`O(v^{-1/8}T^2\log^2 v)=o(1)`$. The product of the segment count and $`\log^2 v/v`$ still vanishes polynomially for the prescribed group avoidance estimate. Interior rows cost $o(v)$, leaving the required exterior capacity. Fix routes and padding after the listed checks and before any proof choices.

Recall [why these tests are in the actual disagreement](https://github.com/amcnamara/research-complexity/blob/ad6a8c4cac02ad1c803f3486f1c0b7098a2b740f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-total-reads/residual.md#what-the-regional-tests-see). On every nonempty mixed leaf menu one can realize any small regional view by a coherent choice after correcting the last output wires at unobserved relays, preserving weight. Free regional tests pass. The private edge forced to one rules out all unit answers at its path and leaf, and zero tuples give the other unit answers on the tests. Even the repaired positives stay in $Z$. For a selected set of parity equations with odd pinned sum and every doubled information coefficient cancelled, unit slopes on selected parity wires propagate back through the splitters. Zero slopes elsewhere include the entire past in other copies. Connectedness supplies the [offsets with the fixed singleton charge](https://github.com/amcnamara/research-complexity/blob/ad6a8c4cac02ad1c803f3486f1c0b7098a2b740f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-total-reads/residual.md#the-negative-test), giving a genuine negative in $Z$.

## A certificate that can be combined

At $X(x,A)$ use the actual word $t$. Keep two sets of indices, $`J_1`$ with $`t_i=1`$ and $`J_0`$ with $`t_i=0`$. For each $`i\in J_1`$ require that every earlier zero NOT output directly feeding $`A_i`$ through the remaining positive computation belongs to $`J_0`$. Here feeding includes a direct wire. Take high proofs of

```math
 C=1,\qquad A_i=1\quad(i\in J_0),
```

in the positive circuit cut to $t$. Allow a recorded bit as a high leaf only for indices in $`J_1`$. A high proof takes one successful child at OR and both at AND. It may share producers or use several proofs of the same wire. These conditions are sufficient with all the high bits and all the upstream zeros as in [the earlier joint proof](https://github.com/amcnamara/research-complexity/blob/ad6a8c4cac02ad1c803f3486f1c0b7098a2b740f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-varying-reads/chains.md#signals-and-proof-cost). They also allow pruning to just the bits required recursively. Start from a proof of $C$. Include the high bits used, add their zero predecessors and their high input proofs, and repeat through smaller indices.

For counting, join the roots by a fixed binary AND with a slot per NOT, using one at unused slots. This adds at most $q$ virtual names. No physical gate is granted to an implementation. A certificate may unfold to a tree. Color its nodes red or blue. A crossing wire is named by its **child producer** whenever parent and child have different colors. Record two sets of names, indexed by the color of the child. One name costs only once per direction, even at arbitrarily many holes. Record the color of the root. Raw input names, constants and virtual names are allowed.

For a copy untouched by $A$ require the following.

1. Blue nodes use no raw extra port of $A$. Red nodes have no such restriction.
2. In some matching there are at least $`m=\lfloor n^{3/4}/64\rfloor`$ edges with one endpoint read only at red nodes and the other only at blue nodes. Missing occurrences satisfy either requirement. Here an occurrence refers to a raw leaf at that ordinary parity row. The orientation can be different at each edge and for each proof.
3. A list of at most $`P^\lambda`$ possible records of root color and crossing sets suffices, for some $`\lambda\ge0`$ at most polylogarithmic in $P$. A common list is needed only within one step, chosen copy, fixed exterior base, word, index sets and history size. The list may cover arbitrary histories at that size. It need not specify the colors of internal nodes.

For example, if the total cardinality of the two crossing sets is at most $B$, the number of lists of wire names with directions, including the root color, is at most $`2(1+2(s+P+2+q))^B`$. Thus $`\lambda=O_a(B+1)`$ suffices. If all names lie in a common alphabet of $B$ wires, the bound $`2^{2B+1}`$ permits $`\lambda=(2B+1)/\ell`$. These are physical counts independent of the number of uses and the number of accepting proofs. No bound on total unfolded reads is needed in this theorem.

## Change bound

Use fixed $`b\ge0`$. Define

```math
 k=\left\lceil20(\lambda+b+20)\right\rceil .
```

Call a base covered if at each step $`0\le j\lt D`$ and each history of size at most $6kj$ meeting at most $j$ copies, within the list of weights, it has a certificate satisfying the three requirements on **some** untouched copy. All choices may depend on the base and history. Assume that at least a $`P^{-b}`$ fraction of bases is covered.

**If $`6kD\le g`$, some positive enlargement chain has at least $D$ strict changes of the actual word.** More precisely, outside a fraction at most $`P^{-b-2}`$ of the entire base product each covered base starts such a chain. In particular for a bound $H$ on the number of changes, take $D=H+1$ in range. Under this coverage,

```math
 g+1\le 6k(H+1)=O_b((1+\lambda)(H+1)).
 \qquad (1)
```

In applying the theorem, $H$ can come from the number of recorded bits or any uniform bound on changes on the specified positive chains. Along a chain the first differing bit must drop, since its positive input can only rise while earlier bits stay fixed. Hence $`H=2^q-1`$ always works. The proof uses changes of actual gates on a chain and no score or distribution of transcript words.

## Why one past suffices

Fix a step $`j\lt D`$. A covered base fails to progress if for some eligible history $A$ at that step **every** enlargement by at most $6k$ leaves within any one untouched copy keeps the actual word. Include the unchanged mask among these choices. Choose one such history, certificate, copy, matching and set of $m$ split edges per failing base.

Group by the chosen copy. On a fiber with all base information outside it fixed, the history can still depend on any bits of that copy. For each $k$-subset $F$ of its retained edges, record the following data.

* Record $`|A|`$, $t$, $`J_0,J_1`$, the root color and the two sets of crossing names, and the matching index.
* Record the center $z$ obtained by flipping the information bits of $F$ in the chosen copy. Leave out the locations of the old doubles. There is no need to encode the retained edges, orientations or the tree.

Take two pairs $(x,F)$ and $(y,E)$ with the same record. Their histories are $A$ and $B$. Use **red from the first and blue from the second, with history $A$ alone**. At $`l=|F\setminus E|`$ the bases differ on $2l$ information bits, $4l$ ordinary bits and no common bit. Define $W$ from $X(x,A)$ by doubling all $6l$ differing leaves. By failure to progress at the first donor, $W$ has the same actual word $t$. There is no need for $W$ to contain the second donor.

Construct $Y$ with $A$ outside this copy. On each edge of $`F\setminus E`$, pin the endpoint with only blue occurrences in the first proof to the second value. On each edge of $`E\setminus F`$, pin the endpoint with only red occurrences in the second proof to the first value. These are ordinary values at the center. On remaining fresh leaves take the union of the two menus. There are $4l$ new doubles. Exterior padding contains the padding of **both** donors by equal history sizes. The first donor's red leaves are available. The second donor's blue leaves are also available because they do not ask for any extra port of $B$, and the two base strings outside this copy agree. We have $`Y\subseteq W`$.

### Substituting the physical producers

Temporarily clamp the recorded outputs to $t$. Every retained node is high on $Y$, by induction over the physical positive DAG with the virtual gates appended. At a retained parent, each child required by its proof is either retained there, or is a crossing name supplied by some retained node of the other donor in the matching direction. In either case its physical producer is earlier. Raw leaves and permitted constants have the stated values. The root color agrees, so the full conjunction is proved. Arbitrarily many requests can use one earlier wire. Even opposite crossing directions are safe because a crossing from an occurrence to its child always goes to a strictly earlier producer. No inference from the equality of two unproved demands is made.

For actual bits on $Y$, prove the assertions indexed by $`J_0,J_1`$ in their topological order. At a zero index the spliced high proof of its input uses only already verified high leaves among recorded bits. At a one index its input is low on $W$. The actual earlier bits it uses are at most their values on $W$, since every zero predecessor is verified and every one is already an upper bound. Positivity and inclusion keep that input low on $Y$. Thus all the recorded bits needed for the main high proof are present. The actual main answer and all permitted checks pass.

If $l$ is odd this is impossible. Add the common equation and the $2l$ selected ordinary equations. Every changed information bit cancels because it occurs at just one selected endpoint as well as in the common equation. All remaining information coefficients are pinned. Relative to $x$, exactly $l$ selected ordinary values flipped. This is the odd negative certificate inside $Z$. Hence every two flip sets in a record have even one-sided difference.

### Count and iterate

The center and a flip set recover the entire base in the fiber. The [prior diagonal rank bound](https://github.com/amcnamara/research-complexity/blob/ad6a8c4cac02ad1c803f3486f1c0b7098a2b740f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-varying-reads/chains.md#density-and-iteration) gives at most $`(1+n/2)^{\lfloor k/2\rfloor}`$ pairs per record. For completeness the product of $`|F\setminus E|-2i`$ over $`1\le i\le\lfloor k/2\rfloor`$ gives a diagonal matrix with nonzero diagonal. Each factor is a dot product in $1+n/2$ coordinates, so the product has the asserted rank bound. The empty product works for $k=1$.

Let $p$ be the fraction of the full fiber failing and assigned to the chosen copy. Count all pairs and cancel the number of centers. Then

```math
 p\binom mk\le (g+1)2^{3q}P^\lambda T
 (1+n/2)^{\lfloor k/2\rfloor}.
```

Here $`g+1\le P`$, $`2^{3q}\le8P^3`$ and $`T\le P`$ eventually. For any fixed polylogarithmic scale of $`\lambda`$, the ratio of the binomial coefficient to the last factor is at least $`(m/(k\sqrt n))^k\ge P^{k/20}`$ eventually since $`n=\Theta(P^{1/4})`$. Thus $`p\le P^{-b-5}`$. Average over the exterior base and sum over $M$ copies and $D$ steps. The excluded fraction is less than $`P^{-b-2}`$ for all large orders.

Start at any remaining covered base with empty history. At each step there is an enlargement changing the word, adding at most $6k$ leaves on one untouched copy. It meets the next step's conditions. This proves (1). The sole use of a common base fraction is to survive the exceptional sets at all stages. We did not fix a particular adaptive history in order to retain that fraction.
