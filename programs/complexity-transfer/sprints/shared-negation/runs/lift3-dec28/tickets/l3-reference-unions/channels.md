# A monotone acceptance test cannot always thin its own choices

**PRIOR · compare · candidate.** Consider joint tests that first retain sets of possible local tuples and can finish whenever the remaining ambiguous regions are small. Even with arbitrary monotone circuits computing those sets and combining compatible choices, a polynomial number of such accepting alternatives cannot cover one growing interior interval. The same obstruction works if the sets are defined implicitly by all proofs with a given mark. It applies to [the ambiguity tests](bands.md) after redesign of the local filters. The restriction on how the alternatives behave on **larger** inputs is essential.

There is also a separate lower bound with arbitrary NOT producers, on a specified class of residual receivers. The two results use the same [physical model](regions.md#fixed-installation) and [residual interval](paths.md#a-supplier-on-the-fixed-host). Both require just the decision bit. All new comparisons here are unreviewed.

## What a named alternative means

On the test inputs below a channel means an accepting alternative with the following properties.

1. It has an acceptance bit that persists on increasing the word within the test, and retained enabled tuple positions at each site that persist on the same comparisons. Only the portions on specified gadgets matter. These may be arbitrary functions of **all** the raw ports. There is no assumption on message sizes, computation time or who knows the layout.
2. Whenever the channel accepts, its retained positions on each gadget admit a compatible solution there. The test input forces one of two opposite solutions on a gadget if its control is fixed. In particular every local tuple of that solution must be retained. No condition is needed at a site outside the gadgets.
3. At such acceptance there are at most $d$ disjoint ambiguous gadgets. Here a gadget is ambiguous if **both** solutions are retained throughout its specified connected region. Every site in that region then has two distinct retained positions. It suffices, for example, to bound the number of disjoint connected ambiguous sets of at least $t$ sites by $d$. For the expanding version one can instead bound the number of disjoint ambiguous subgraphs of treewidth at least $`c t`$ for a fixed sufficiently small $c$.

Every required positive of the test must be accepted by at least one channel. The certificate condition is local to these tests. It is implied for instance by each channel accepting via a feasible sublist of the actual tuple permissions, in either direct model. It suffices to require persistence when the lower word is accepted. An arbitrary number of joint references can share one channel. There is no upper bound on the number of solutions represented on disjoint smaller sets.

For a monotone circuit on a raw band, the channel may be one **physical** sufficient branch bit with its own retained lists. A positive OR over such bits qualifies if each satisfies the conditions. Channel count then charges distinct gate outputs, independently of all fan-out and sharing. Duplicating a single bit with several lists cannot help at a forced word accepted by that bit. Another interpretation using proofs of the final decision below needs no sublist gates.

## Switches with forced interiors

First take $r$ disjoint paths on $t$ sites each, $`2\le t\le P^{1-\epsilon}`$ for fixed $`\epsilon\gt0`$, with $`r=\Theta(P/t)`$. Use the [sockets outside the anchor neighborhood](cuts.md#a-linear-number-of-sites-in-the-residual). Their graph has a linear simple path. At the time a depth-first search forest has finished a third of the vertices, all edges leaving the finished set lead to the stack. The balanced boundary bound and degree three force a linear stack. Take consecutive disjoint segments, using a sufficiently small fixed multiplier for $r$.

Each path carries alternately zero and one on its edges. At internal sites enable both successive opposite tuples, and at the last site enable both endpoint choices. At the first site, the control, enable one or both endpoint choices. Fix unused incidences to zero, including all chords and edges between segments, with just these designated tuples permitted at the path sites. The two orientations give **matchings**. At every path site the two possible tuples are distinct. Odd selection among two or fewer tuples selects exactly one. Agreement therefore forces the whole path once its first site is fixed.

Every other socket enables its zero tuple. Pad only there to put every word with one choice at each control at the same bottom weight $a$, leaving at least one spare permission off. Indeed the minimum for these words is $`D+N+r(t-1)`$, and the loss from $D+M$ in maximum weight is at most $`q^3rt`$. Both fit the fixed margins for a sufficiently small fraction. All these words, including every combination with some controls open, are positives in the direct cube and in $Z$. Opening one control adds exactly one raw port. Deleting a forced tuple at any path site with its control fixed is fatal, even if one adds the spare off the paths. This replacement is an actual negative of the original weight in $Z$ by the same anchor argument. It cannot be fixed by other permissions outside.

### A variant with large treewidth

Use the [elementary routing and signed wires](paths.md#encoding-the-left-side-of-1) with $`r=\Theta(P/((t+\ell)\ell^2))`$ independent gadgets. Take $t$ growing, at most $`P^{1-\epsilon}`$. For each gadget use a simple connected subcubic expander of size $`\Theta(t)`$ with at least $t$ vertices. For example use the socket graph of a smaller available order with a sufficiently large constant multiplier. This uses its abstract graph only as a guest. Split one edge and attach the controlling leaf there. Require equality of all decoded incident bits at every nonleaf vertex. At the leaf a single tuple controls each decoded value. As before, insert at least three internal sites on every wire and more than $`H\ell`$ on the leaf wire before routing. The full guest has size $`O(r(t+\ell))`$. A small fixed multiplier in $r$ suffices. All used sockets together number $`O(P/\ell)=o(P)`$.

Sign each equality of arity three by $100$ and use the same alternating interior signs as in the path reduction. Both choices propagate uniquely and differ at **every** site. Each gives one-edges forming vertex-disjoint paths of length at most two. All crossing incidences outside these wires are zero. The same padding works. Consider as the tested region the subdivided expander itself, excluding the interior of the leaf wire and the controlling leaf. It has treewidth $`\Omega(t)`$. To see this, contracting edges cannot increase treewidth since the two endpoint subtrees of bags meet. For an expander a bag balancing all vertex weights exists by assigning each vertex to one of its bags and taking a weighted centroid of the tree. Deleting that bag leaves pieces of at most half the original order. If the bag has less than a quarter of the order, group pieces until between a quarter and three quarters are attained. Their linear boundary goes to that bag, which must itself have linear size by bounded degree.

Deletion of a forced tuple on the tested region, with the spare added, again gives a negative in $Z$. Infeasibility follows from the fixed control. For each region of the reviewed pair choose a site of the long leaf wire outside observation. Switch to the opposite solution everywhere on the expander, keeping the control side fixed. Only the interface at that site needs a new tuple. Thus $`F_+=1`$ by one-site repair and $`F_-=0`$ by the original anchor. No assertion about changing the graph, charge or alphabet enters this argument.

## A growing width forces many names

Suppose $`3\le w=O(\ell)`$. Put $`b=\lfloor(w-1)/2\rfloor`$ and take the $`\binom rb`$ fully fixed words whose controls select orientation one at exactly $b$ gadgets. Orientations are defined on whole gadgets, with arbitrary consistent sign conventions. Take two such sets $A,B$ accepted through the same channel. Their bitwise OR has weight

```math
 a+|A\mathbin{\triangle}B|=a+2|B\setminus A|\le a+w-1.
```

It remains in the positive test. At each changed gadget the two lower acceptances force opposite choices throughout the tested region. By persistence the same channel still accepts at the OR and retains **both** throughout each changed gadget. This forces $`2|B\setminus A|\le d`$. In particular the argument can use the very same raw selector flags on every input.

Choose any representative $A$ accepted by a channel. Counting the remaining possible $B$ by positions exchanged gives the following bound on the number $J$ of channel names.

```math
 J\ge \frac{\displaystyle\binom rb}{\displaystyle\sum_{i=0}^{\min(b,\lfloor d/2\rfloor)}\binom bi\binom{r-b}i} .\qquad (1)
```

For $`d\le(1-\delta)2b`$ with fixed $`\delta\gt0`$, $r$ is polynomially large and $`w\to\infty`$, so $`\log_2 J=\Omega(w\ell)`$. Indeed the numerator is at least $`(r/b)^b`$ and the denominator at most $`2^b r^{\lfloor d/2\rfloor}`$. Even allowing that many exceptions, no fixed polynomial number of physical channel bits suffices. At square-root and logarithmic widths the exponents in base two are at least of orders $`\ell^{3/2}`$ and $`\ell^2`$, respectively. The conclusion holds at every sufficiently large order, hence on subsequences too. At one or two weights the displayed sphere has one element. No growing conclusion follows there.

This argument tolerates **arbitrary monotone pruning** with shared producers. For example retain only tuple permissions that pass an input-dependent bank of positive consistency tests and use the positive ambiguity guard on the resulting lists. If the final channel remains increasing and only accepts with the stated bound on ambiguous regions, then (1) applies even if those tests have all the circuit resources. The construction in [shared guards](bands.md) for a fixed mask has these properties with $d=0$ on paths of length at least its connected-set threshold in sites. An antitone test disconnecting acceptance at an OR can evade the hypothesis.

### A version about the gates of an arbitrary monotone DAG

Make the test on proofs of the **decision**, without requiring internal lists. In a proof of a fully fixed word every forced local tuple in every tested region must occur as a leaf. If missing, the replacement by a spare port proved negative above would keep the same proof true. Take any family of marks depending only on a proof and the fixed DAG, for instance up to $j$ named physical signals used in it. Define the support of a mark at an input to be the union of the tested-region leaves of **all** valid accepting proofs with that mark. Proofs can carry more than one mark.

Suppose each fully fixed word has an accepting proof with an allowed mark. If at every tested union each mark has support containing both orientations throughout at most $d$ gadgets, then (1) holds for the number of marks. Indeed proofs valid at the two lower words are still valid at their union. No feasibility of a decoded list has to be checked in this proof version. Equivalently, under the size and width assumptions, some union has a single mark with proofs collectively using both orientations at more than $d$ gadgets.

For $s$ physical gates the names of at most $j$ signals give at most $`(1+s+P+2)^j`$ ordered marks with padding. At any fixed polynomial size, this requires $`j=\Omega(w)`$ if the support condition holds. In particular the obstruction applies to bounded numbers of selected gates even in a shared DAG. Counting just the number of descriptions of reference assignments would not give this result. A circuit that compresses long ambiguous regions into a few correlated choices can have large proof support and avoid it.

## Lower test with arbitrary NOT producers

This is a separate use of the **path** installation. Test the whole remaining promise, including all the positive control combinations from fully fixed to fully open. The final decision may use any $k$ NOT gates and the same physical cost convention. Read the NOT inputs in topological order as a binary integer $p(x)$, first bit most significant. It is nondecreasing on comparable words, since at a first difference the earlier outputs agree and the next producer then increases. On comparable words with the same $p$, every internal signal persists from lower to upper when high, by fixing all NOT outputs.

Suppose the receiver on these words uses at most $J$ accepting channels **per transcript** satisfying the first three requirements on comparisons within that transcript. In particular this covers circuits exposing the lists and acceptance bits as actual signals of arbitrary shared circuits, and semantic representations with that persistence. There is no restriction on the sizes of cones, where NOTs occur, or how a new transcript changes the representation. Merely being a correct decision circuit need not give such channels.

Put $`h=1+d+\lfloor\log_2 J\rfloor`$. Start with every control open. Choose any $h$ fresh open controls. Consider the $2^h$ children that fix them in all possible orientations, leaving all other choices unchanged. If every child has the parent's transcript then every child acceptance persists at the parent. In one channel the orientations used by its accepted children are fixed except at at most $d$ of these controls. Otherwise persistence would retain both throughout too many gadgets at the parent. Thus at most $`J2^d\lt2^h`$ children are covered, impossible. Some child drops the transcript. Keep it and repeat. This proves

```math
 2^k\ge1+\lfloor r/h\rfloor,\qquad
 k\ge\ell-\log_2 t-\log_2(1+d+\log_2 J)-O(1).\qquad (2)
```

At the literal $P^8$ cap, or **any** fixed degree, this reaches the halfway lower target for this class if $`t(1+d+\log_2 J)=O(\sqrt\ell)`$. For instance take $`t=\Theta(\ell^{1/4})`$, $`d=O(\ell^{1/4})`$, $`J\le2^{O(\ell^{1/4})}`$. Bounded product gives the constant-gap lower within the class. More generally a product $`O(\ell^\beta)`$ for fixed $`\beta\lt1`$ excludes the matching upper endpoint within this class. A polynomial number of channels with arbitrary growth up to the gate bound can already cost order $L$ in (2). The positive examples have no designated hardness to force a drop on a single fresh path without the persistence and ambiguity hypotheses. The [uniform comparison and three lower premises](paths.md#stakes-at-fixed-degree) remain as before.

This transcript argument requires no width selector and is weaker than (1) for selectors that are constant on an entire raw interval. In (1) many different parents can be used for many pairs under the same flags. In (2) the possible children have to share one parent and an unknown transcript. Even on those $h$ controls alone, $2^h$ fixed orientation strings could cover all children without ambiguity within any one string. The proof version for monotone gates cannot be applied to an arbitrary frozen transcript since a same-weight negative replacement can change it.

## The competing decision at equal price

For each gadget AND the required tuples of orientation zero and separately of orientation one, including controls and routed wires. OR the two answers and AND over all gadgets, all exterior zero tuples and the $D$ pinned ones. If $n$ sockets are used in the gadgets, at most $`D+N+n`$ binary gates and no NOTs suffice by the fan-in-two count. It accepts all these examples and all their supersets and rejects the entire physical negative closure, since it supplies a coherent logical row. It even decides the whole installed restriction when some gadget permissions are missing and all exterior zero tuples remain present. Any successful direct solution must select one of the two orientations on each connected gadget.

One such circuit serves all $2^r$ choices. At open controls its proofs can collectively use every position of both orientations, including throughout subgraphs of large treewidth. It costs only linear size because equality propagation leaves one bit of actual choice per gadget. Thus (1) and (2) obstruct a method of resolving uncertainty. They give no lower for arbitrary factorization of a joint decision. The next issue is whether general permissions with genuine coupled choices can also be handled without first bounding every ambiguous component.

## Verification

[Persistence.lean](Persistence.lean) verifies the exchanged distance for equal-sized sets, both-orientation persistence under a common upper word, and the bound on exchanged positions from a cap on simultaneous ambiguities. All three reports contain only `propext`, `Classical.choice` and `Quot.sound`. Placement, forced leaves, counting, the transcript argument and cost bounds are hand proofs. Use [the pinned toolchain](regions.md#checks).

```sh
ticket=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-reference-unions
python3 -B "$ticket/channels.py"
(cd lean && ~/.elan/bin/lean --trust=0 -j 2 -DwarningAsError=true "../$ticket/Persistence.lean")
```

[channels.py](channels.py) imports the sign convention from [paths.py](paths.py). It checks both orientations and forced deletions on every path length from two through thirteen sites and the two signed profiles of a subdivided four-clique with a leaf (42 sites, 44 links). It exhausts 24,309 ordered joins on nine paths with six sites each and compares every local cap with the binomial sum. A control on the exact number of free choices tests 36,090 one-edge rank comparisons and the local capacity inequality. These checks use smaller abstract graphs and do not establish the asymptotic assertions.
