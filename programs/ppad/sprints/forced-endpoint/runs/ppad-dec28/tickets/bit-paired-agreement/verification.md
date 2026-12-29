# Testing a prescribed matching

[Printed arrays](arrays.md) · [Matching condition](bank.md) · [Count](wires.md#exact-number-of-answers)

## What cheap verification means on the actual print

For any family of polynomial-size predicates $V(x,i)$ with exactly one accepting $d$-bit word $`i_*`$ on the promised $x$, use [the red array](arrays.md#from-a-rectangular-matching-to-locality-two) carrying $x$. Match source $A_i$ to $T_i$ when $V(x,i)$ fails and to $`T_*`$ when it holds. Every source has a partner. There is a polynomial-size pair test, a polynomial circuit naming the partner from the source, and even a polynomial test of whether a sink is matched. The only uncovered answer is $`T_{i_*}`$.

Thus either of the following for this construction gives a circuit emitting the unique word, with polynomial overhead.

* Produce the prescribed reverse partner at $`T_*`$.
* Output a prescribed survivor, with arbitrary computation on the full print.

Conversely the word gives both circuits. For a general prescribed partial matching, if polynomial-size selection is available for **every** polynomial-size promise predicate with a unique accepted word, apply it to the mate test at a vertex, promised to be matched. Use the pair predicate to reject any proposal on an unmatched vertex. This produces both mate maps simultaneously as circuits evaluated on a local vertex. A common polynomial size bound for the predicate family is assumed, and witness width is polynomially bounded in input length. One can pad lengths and include the width in the input. The converse implication from general mate production follows from the array, taking $d$ at most polynomial in $`|x|`$.

This is a comparison of circuit existence with full access, including to the payload. It provides no unconditional size separation. A different matching may leave $`T_*`$, and a circuit for an arbitrary old answer can always output it.

## A failed route allowing mistakes and a menu

Here the question is whether a general compiler can use a prescribed matching **through pair queries alone**. Give it the whole public red array with $g$ blocks of $n$ indices each, $g,n$ powers of two, $n\ge2$. Its width is $3+\log_2(gn)$. In block $j$ choose $`w_j\in\{1,\ldots,n-1\}`$. Prescribe the matching exchanging indices $0,w_j$ between the two sides and pairing every other index identically. All matched flags are public, all matched pairs respect the roles, and $`T_*`$ is the sole unmatched answer. One pair query is answered with at most one test of a proposed value of one $w_j$. Indeed a pair with exactly one index zero tests the other, a nonzero diagonal tests non-equality, and all remaining cases are constant. When $g$ is polynomial in $\log_2 n$, even independent indices give a polynomial-size predicate description. The description is hidden in this query experiment.

Allow a menu of $a$ deterministic constructions. Each may use the full array, arbitrary advice independent of the hidden indices and shared preprocessing including access to other blocks. The following restrictions specify the route under test.

1. There is one region per old endpoint. A sink region gets one edge from outside representing its old input, at a designated root. A source region has the reversed convention. Roots may be included as proxies even for direct splices. There can be arbitrary internal directed paths, returns, loops and isolates. Each port has capacity one. Any other inter-region edge must cross between prescribed partners. Multiple crossings between the same partners, in either direction, are allowed. A region is live if at least one answer survives there. In the support comparison the region projects to its old vertex.
2. For a designated sink region one can cut its crossing links and replace its old input by an edge from a fresh source. Charge $p$ pair probes for setup, $q$ per whole proposal in this cut graph and $e$ for reading a crossing partner at an exposed endpoint. Include all preprocessing, constructing the cut, checking the original incidences and computing any tags. Bounds hold for each menu member and each designated region. Put $D=p+4q+e$. This allows arbitrary graph sizes and arbitrary computation between probes. Use total procedures with defaults on malformed data. The target shape is fixed by setup. For raw local proposal circuits, testing a mutual neighbour in each direction and retaining just internal edges costs a constant number of proposal evaluations per cut proposal or decoding. All such calls count.
3. Success for one region requires legal wiring there and no survivor there. A globally valid construction must obey the rules even in regions where answers remain. On an invalid construction one may simply declare failure.

The [direct splice and local rejected-name construction](wires.md) are covered when they use just the prescribed pairs or a subset. A direct proposal can also be tested simply by reading the proposed mate of the designated sink.

**Bound.** Some vector of indices forces at least

```math
g\left(1-\frac{a(D+1)}{n-1}\right) \qquad (3)
```

distinct designated sink regions to fail for **every** menu member simultaneously. Every globally legal member has at least that many live projections and at least that many physical survivors. In particular if one globally legal member must always have at most $R\lt g$ live projections, then

```math
a(D+1)\ge(n-1)(1-R/g).
```

**Proof.** Designate the sink of index zero in each block. Fix the other indices, one menu member and one block $j$. When its designated region succeeds, the cut has a valid source. Every nonsource endpoint of the cut touches a deleted crossing. Indeed the input port was preserved, internal incidences are unchanged, and there were no endpoints in the region. At such a vertex a missing direction exposes the former outside neighbour. Reading its region tag gives $w_j$. This argument also allows an internal vertex to lose both ports and disappear. Finiteness guarantees some endpoint because of the new source.

Run this test on the artificial replies in which every guess for $w_j$ misses. If the cut fails its source checks, keep that failure transcript using at most three proposals after setup. Otherwise fix **one** nonsource endpoint existentially and keep the tests for its two incidences and reported neighbour. Four proposals suffice for the endpoint. No query cost for finding this name is needed in the counting proof. Syntax failure in setup already supplies a transcript. A missing neighbour can be reported as a special failure value. In all cases the retained transcript mentions at most $D$ guesses for this block. This uses the [totality argument for one marked row](../bit-sole-terminal/marks.md#the-one-row-test).

For any other hidden value the same transcript replays by induction, even with adaptive probes to other blocks. A failure certificate precludes success. An endpoint certificate permits success for at most the one reported index. Thus at most $D+1$ values permit success. A menu covers at most $a(D+1)$. Average over a uniform independent choice of the indices, and sum over blocks the indicators that **no** member succeeds there. Some vector attains at least this expectation, proving (3). The distribution is used solely for counting.

For example take $n=2^d$ and $g$ the least power of two at least $d^2$. The matching has a description of $O(gd)$ data bits and a polynomial-size test. Polynomial menus and polynomial local probe budgets in the array width, even allowing a polynomial increase in width, fail to leave only a logarithmic number of live projections. The failure holds with only one originally unmatched vertex and no uncertainty about its identity.

## What the obstruction leaves open

The test blocks a specific way of realizing a cheaply verifiable matching by locally accessible regions, even with shared preprocessing, free internal computation and surplus survivors. It does not apply if the helper reads the hidden indices or the code implementing the predicate. Inserting them as [inert payload](arrays.md#from-a-rectangular-matching-to-locality-two) makes the maps easy with full print access. Nor does (3) apply if the compiler can redesign the requested pairs. The identity matching on the public array works with no information about the prescribed transpositions. A construction using unlabelled common regions, a different cancellation principle, or just an arbitrary old endpoint could also evade the test. Consequently (3) cannot be charged to unrestricted Boolean separators.
