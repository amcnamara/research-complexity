# Supplying all switches on the original logical graph

No program bit is added to the input. We give **one assignment of ordinary flags per system**, chosen before evaluating any sites. It implements the required logical product and supplies every bit of [the network](network.md). We also allow arbitrary choices on a discarded set, subject in this construction to a stated condition on a few flags. A [separate test](result.md) discusses arbitrary accepting fills.

## Free flags in a realization

Use [the independent regional paths](https://github.com/amcnamara/research-complexity/blob/0f2129d3f7ecaaa081d29e5725ab6c32fb3fee09/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-repeated/switches.md#independent-disjunctions-on-local-groups) on the retained copies. At each point reserve four labels, including the ends of the designated site arc. Use the outward and return arcs, one loopless root per path and just the two chosen site arcs to complete a root cycle. Keep the two reserved site labels of every nonendpoint out of the routes, with loops and no other incoming edge at the source of the site arc. Thus even a high nonendpoint cannot help. Give all remaining unused labels a loop. Keep all split interiors and padding high and allow no other external edges touching the four labels. On the other labels, **additional** edges may be enabled arbitrarily. They cannot contribute to any root cycle and their own loops already suffice.

Here is the count for the [specified sequence](https://github.com/amcnamara/research-complexity/blob/0f2129d3f7ecaaa081d29e5725ab6c32fb3fee09/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-area/test.md#a-3-connected-test-inside-every-designated-seed). Write $`B_*`$ for the number of unsplit labels per point, $c$ for the number of colors. The [shuffle construction](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/Explicit.lean#L52-L87) and [split](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/DegreeThree.lean#L40-L60) give

```math
C=(2c-1)B_*,
\qquad c\ge16,
\qquad B_*\gt 2^{300}.
```

For the last estimate, $`D_*=8^{17}`$ and $`B_*=2(L_* D_* J_{P*}+1)`$ where [both lengths](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/BlowUp.lean#L41-L52) are at least $`4D_*^3`$. There are $`cB_*n`$ external slots in one logical copy. At most $`8cn`$ touch any of the four reserved labels, and at most $`B_*n`$ more are needed for loops. The remaining number is at least $`b/4`$ eventually as $`b/(Cn)\to1`$. Each external slot belongs to a color matching before splitting and can be used in some matching of the original split graph. The counts require no ignored bits.

With no copies discarded this already suffices for the $`2^{140}tn`$ settings of (7) and (8). A separate issue is **where** settings can be supplied when all flags in an arbitrary half are fixed high. The following fixed input circuit solves that problem.

## A linear network for sending whole packets

Here is an elementary superconcentrator construction for the required size and depth. Use powers of two $d$ as widths. At width $d$, any equal-size subsets of the input and output nodes admit vertex-disjoint directed paths between them, with unspecified correspondence.

* For $`d\le4`$ use all direct edges. Otherwise include 256 permutations as direct edges between the two sides. They can ensure every two subsets of size $`d/4`$ on opposite sides have a connecting edge. For fixed sets the miss probability is at most $`(3/4)^{256d/4}`$, and there are at most $`4^d`$ choices.
* On each side also connect the $d$ nodes to the corresponding $`d/2`$ terminals of one recursive network. Orient edges in the direction of data flow. Use a graph of degree 128 on the large side expanding every set of size at most $`d/4`$ to at least its size. The proof in [the selection lemma](network.md#selecting-a-sparse-set-of-wires) gives this also with small-side degree at most 256 if we use 128 independent random permutations onto **two copies** of the small side and then identify the twins. For a fixed set of $j$ inputs the chance of landing in a prescribed $j$ outputs per permutation is at most $`(2j/d)^j`$, as required.
* Greedily match the selected sets by direct edges until fewer than $`d/4`$ remain per side. Inject the leftovers into the two recursive terminal sets and apply induction. The recursive paths use no direct endpoints.

This gives $`O(d)`$ edges, depth at most $`2\log_2 d+1`$ and outdegree at most 512. Nodes of different recursion levels need not lie in consecutive layers.

Send a binary packet along any prescribed disjoint paths using positive gates. Prepend a header of 512 bits per possible hop, all high except for the chosen outgoing port bit at the corresponding hop. Unused inputs are all ones. At each node take the coordinatewise AND of arrivals. To send to a given port, drop the first header group and OR the port bit into every remaining coordinate. **Append** a block of ones in place of the dropped group at the end of the remaining header, keeping the payload at its original positions. Thus an unused edge carries all ones, and even when arrivals have traversed different numbers of edges each nonempty packet uses its own next instruction. These are combinational gates on an acyclic graph, with no clocks. At most one prescribed path visits each node, so an induction proves exact delivery. Bit cost is linear in the number of edges times the packet length.

## Arbitrary retained half

Take $`k=2^{18}`$ and split the $t$ copies into $`D=\lfloor t/(4k)\rfloor`$ full blocks of $`4k`$ plus a remainder. The remainder still contributes sites. Fix one mask flag in the spare area of each copy and allow the following fills.

* Keep any $R$ of size at least $`\lfloor\delta h/(2b)\rfloor`$.
* Every discarded copy must accept. Initially assume its mask flag is high. More generally it suffices that in each full block **fewer than** $k$ discarded copies have low mask. All other flags of discarded copies, including their sites, are unrestricted given acceptance.

In each block supply a candidate packet from each $k$-subset of copies, using the concatenation of the same designated payload areas in increasing copy order. OR the disjunction of their mask flags into every bit of this candidate. Take the coordinatewise AND of all candidates. To avoid contributions from mixed subsets when some discarded masks are low, use a **separate additional flag** per subset in each of its members, also included in that disjunction. There are constantly many such flags per copy. For each selected block choose exactly one $k$-subset of retained sources. Lower its masks and additional flags, and set all other retained additional flags high. In unselected blocks all retained additional flags stay high. Every other subset is neutral, since it either includes a retained member with high additional flag or consists entirely of discarded members, one of which has high mask. This prescription works for all the stated fills simultaneously.

At least $`D/4`$ blocks have at least $k$ retained copies eventually. Otherwise the retained count is at most $`(D/4)4k+(3D/4)k+4k`$, too small. Pad the $D$ block outputs with ones to the next power of two $d$. Use the packet network with $`\lfloor D/4\rfloor`$ designated outputs. Send the full program to these outputs split into equal payloads with padding. Prescribe the packets at the chosen sources after finding the paths, using their actual destinations. This depends on $R$ and the path system, and is independent of all sites and discarded fills.

Each packet needs at most

```math
512(2\log_2 d+1)+\left\lceil 2^{140}tn/\lfloor D/4\rfloor\right\rceil
\ \lt\ kb/8
\qquad (9)
```

bits eventually, since $`\log_2 d\le b+1`$, $`t/\lfloor D/4\rfloor\le 32k`$ eventually and $`b\ge Cn`$. Thus each source can use $`\lfloor b/6\rfloor`$ reserved bits plus its constantly many flags within $`b/4`$. The subset enumeration uses a large fixed constant. All gates here cost $`O(tb)=O_\delta(h)`$, including the packet headers. The logical path pins remain valid. With all discarded flags high we have now supplied (8) on every prescribed system after **any** retained half.

This method genuinely needs some restriction on the discarded words. If all members of one unused subset can lower their mask and additional flags, they can supply a spurious packet. We distinguish this from the requirement that all discarded copies accept.
