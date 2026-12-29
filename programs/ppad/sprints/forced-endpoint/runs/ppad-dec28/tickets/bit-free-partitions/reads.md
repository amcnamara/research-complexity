# Which variables are actually read twice?

The [wire bound](proof.md#a-bound-per-physical-wire) uses a gate scope on one side. A gate might mention many more variables than a selected proof of its value does. Here is a separate test counting distinct sites that appear on **both sides in the selected trace**. It applies to the same pinned pair of alternating paths.

## Statement

Use a binary AND/OR DAG with constant and literal leaves computing $I$ after the [literal restriction](proof.md#a-bound-per-physical-wire). Assume $`2^{o(n)}`$ physical nodes. Sample uniformly from the independent sets, solely to quantify the conclusion. There is an absolute $`\varepsilon\gt0`$ such that except with probability $`2^{-\Omega(n)}`$, **every** accepting trace satisfies at least one condition.

1. It explicitly reads at least $`\varepsilon n`$ distinct occupied sites, by positive literals.
2. At some gate occurrence, at least $`\varepsilon n`$ distinct sites have a negative literal both below the occurrence and elsewhere in the trace.

Moreover if setting all positive literals to true still rejects the input consisting of the two ends of each edge, condition 2 alone holds with the same type of guarantee. This includes circuits with only negative literals. It also includes weakly decomposable NNF, where any variable shared across children of an AND occurs with just one polarity in that AND subcircuit. Indeed every syntactic trace that avoids false constants is then consistent. If such a trace after erasing positives accepted an edge, it contained neither negative endpoint. Setting all its positive literals and both ends of the edge to one, all other bits to zero, would have satisfied the original trace on a forbidden set.

Each use of a reused node in a trace is an occurrence. Repeating a site on opposite sides need not require two physical input gates. The claim prices the number of shared **positions**, with no charge per unfolded path. This is a necessary condition for small representations. The [ordinary formula](face.md#the-cheap-rule) already has the budget to meet it.

## Fix the locations read as ones

First use any replacement of the leaves leaving only constants and negative literals, preserving the chosen accepting trace and still rejecting each two-site edge input. Leave the topology unchanged and retain a literal only if it is an original negative literal on the same site. When the extra hypothesis holds, turn all positive literals into true. In general, fix the set $H$ of sites read positively in the chosen trace.

* Pin $H$ to one. Turn every remaining positive literal into false.
* The original trace still accepts the same input. Acceptance on any $y$ after the changes implies original acceptance on $`y\cup H`$, identifying words with supports. This follows by restoring the deleted positive literals in a monotone circuit of literal values. In particular every edge input is still rejected.

For this fixed replacement and each physical gate $g$, let $`C(g)`$ consist of the pair **records** on whose two-site inputs the changed gate is false. Count repeated records. At AND this operation takes a union, at OR an intersection. The root rejects all $`l=2(n-1)`$ pairs. A true constant rejects none, a negative literal at most four. False constants cannot occur in the chosen accepting trace.

Follow the selected OR child and the larger rejection set at AND until first reaching

```math
l/3\ \le\ |C(g)|\ \le\ 2l/3 .
```

At OR the size cannot decrease. At AND the larger child has at least half the parent count. A stop still exists by finiteness and the leaf bound.

For each edge in $`C(g)`$, the inside of this chosen trace reads a negative literal at one of its ends. Otherwise its selected literals and constants still hold on that edge input. For an edge outside $`C(g)`$ the same assertion holds for the **outside** of the occurrence. Indeed the gate itself accepts that edge input and can replace the chosen subtree there. If the outside still held, the root would accept. These two tests permit completely different traces for other occurrences of the same node.

## Boundary sites

Let $Z$ be the sites incident both to edges of $`C(g)`$ and to edges of its complement. Each class touches at least $`2(l/3)/4=(n-1)/3`$ sites by the degree bound with multiplicity, hence at least $`n/3`$ by integrality. Put sites incident solely to the first class on one side and those solely to the second on the other. Distribute $Z$ to make both sides have size at least $`n/3`$. This is possible because each exclusive group has size at most $`2n/3`$ and there are enough sites in total. Every crossing edge meets $Z$. The [matching property](proof.md#two-paths-are-enough) gives $`|Z|\ge n/128`$.

For each site $z$ in $Z$, fix one neighbouring site $`u_z`$ from the first edge class and one $`v_z`$ from the second. The two are different since duplicate pairs have the same rejection status. If both are occupied, the inside and the outside must each explicitly read the negative literal at $z$. All choices up to this point can be fixed by $g$ and the replacement, independently of the occurrence or trace.

Keep the larger parity class of $Z$. All the chosen neighbours now belong to the other side of the bipartite graph. Greedily retain disjoint neighbour pairs. Each chosen pair eliminates at most eight candidate centres including itself, by the maximum degree. There are $`t\ge n/2048`$ retained pairs.

## Simultaneous price

Under the uniform distribution on independent sets, conditional on any positive-probability hit or miss history of preceding pairs, the next pair is occupied together with probability at least $`p=2^{-10}`$. Force both sites to one and clear their neighbours. This changes at most ten positions and cannot change any earlier pair's status since those pairs are disjoint and all in one parity class. The map has at most $`2^{10}`$ preimages per image.

For the number $M$ of hits, condition one step at a time to obtain

```math
\mathbb E\,2^{-M}\le(1-p/2)^t,\qquad
\Pr[M\le pt/2]\le 2^{pt/2}(1-p/2)^t
\le\exp(-(1-\ln 2)pt/2).
```

This is exponentially small for each physical gate and fixed replacement. It holds before imposing any trace or gate condition on the sampled set. Take a union bound over gates with balanced rejection counts. Under the extra hypothesis one replacement suffices. In the general case also union over all choices of $H$ of size at most $`\lfloor\varepsilon n\rfloor`$. Their count is at most $`(e/\varepsilon)^{\varepsilon n}`$ for small fixed positive $`\varepsilon`$. Choose it small enough that its exponent in natural logs is below $`(1-\ln 2)p/8192`$ times $n$, and $`\varepsilon\lt p/4096`$. This leaves an exponentially small exceptional set after the $`2^{o(n)}`$ gates. Each hit certifies one distinct repeated negative position. This proves both assertions.

## Why retain the alternative?

For general circuits the all-positive erasure test need not hold. For example $`(x_i\lor I)\land(\neg x_i\lor I)`$ computes $I$ with a shared subcircuit. Erasing positives admits every two-site edge avoiding $i$. Each OR branch can participate in an accepting trace. This example invalidates that erasure argument without its hypothesis. It does not decide whether the disjunction in the general theorem can be strengthened to condition 2 alone. The unconditional [wire estimate](proof.md#a-bound-per-physical-wire) always uses a fixed syntactic side and counts selected reads outside.

## Consequence for semantic disjointness

Even checking disjointness only for the **essential variables of the two Boolean functions** at each AND costs $`2^{\Omega(n)}`$ nodes. This weaker condition can allow the same variable to occur syntactically under both children. The following reduction is the order-reversed version of [Jukna, Definition 3, Theorem 3 and Lemmas 6 and 7](https://arxiv.org/pdf/2207.08701v3#page=19). We include the details to make the effect of reuse explicit.

Constant restriction preserves disjoint essential sets. Binarization preserves this property since a conjunction depends only on variables essential in some factor. Work on the pinned independent-set slice. For any gate function $f$ put

```math
f^\downarrow(x)=\bigvee_{y\ge x} f(y).
```

This closure uses only essential sites of $f$ and commutes with OR. It commutes with AND of functions on disjoint essential sites, by combining the two witnesses above $x$ on their respective sets and retaining $x$ elsewhere. Replacing each positive literal by true thus computes this closure simultaneously at every gate, with no new nodes or dependencies. The independent-set test equals its own closure, so the new negative-only circuit still computes it.

In the new circuit, each true gate has an accepting trace reading only its essential sites, each at most once. For induction, set all sites inessential to **this gate** to one, leaving the gate true. Choose a true child at OR or both children at AND and use their inductive traces on that modified input. The two traces at AND have disjoint read sets. A negative literal cannot have read any site we set to one. The resulting trace therefore works on the original input with the asserted properties. The trace can depend on the occurrence without any change to the physical circuit.

At the root this contradicts condition 2 for small circuits, applied to the negative-only circuit itself. Quantitatively the union bound with one replacement and $L$ binary nodes gives

```math
1\le L\exp\!\left(-\frac{(1-\ln 2)pn}{4096}\right),
```

because a repeat-free accepting trace exists for every independent set. This proves the exponential cost. The [copy argument](proof.md#exactly-what-overlap-buys) and the single overlapping AND upper bound work for this convention too. The result concerns ordinary Boolean functions of the printed positions, with essential dependence on the full cube of those positions. Arbitrary internal negation would again defeat a constraint placed only on AND gates.
