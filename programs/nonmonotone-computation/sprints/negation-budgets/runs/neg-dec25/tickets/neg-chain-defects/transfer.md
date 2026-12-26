# Receiver decision on recovering the block

**Use the transfer under its block premise.** The [SYNTH operation](https://github.com/amcnamara/research-complexity/blob/f1cff3cce5888ec6b73b1de1d82343913a0e4a7f/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-isolation/block.md) correctly identifies what needs to be recovered to charge only the excess. With missing neighbors the common-neighbor threshold must tolerate holes and the old PM condition loses information. The [replacement relation](extension.md) and [recovery proof](defects.md) give the generalization. The [mask list](https://github.com/amcnamara/research-complexity/blob/f1cff3cce5888ec6b73b1de1d82343913a0e4a7f/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-isolation/masks.md) can be used on the residual instance under its stated hypotheses. The proofs here use nonuniform lists and make no new uniformity claim.

The [previous receiver decision](https://github.com/amcnamara/research-complexity/blob/98eca969e634ea26832a22186cab655cd016fa30/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-matching/result.md#why-the-two-experiments-differ) called for testing the probe outputs without demanding that they recover the input rank. The comparison below first arose on the complete case at [the earlier SYNTH revision](https://github.com/amcnamara/research-complexity/blob/346ad9d43cdb16f82cda45e0aef2897f7ce3c930/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-isolation/block.md). It now covers defective blocks.

## Implementing PM with fixed restricted thresholds and static sites

Use the stricter [matching interface](https://github.com/amcnamara/research-complexity/blob/98eca969e634ea26832a22186cab655cd016fa30/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-matching/queries.md). A positive decoder can read fixed restricted-nullity thresholds and site answers. Raw edge bits can enter a site via the specified filters, but its retained edges are hidden from the decoder.

Let $J$ be the union of all present four-cycles. A fixed restriction to the four positions of such a cycle has positive nullity exactly when all four are present. Use $`O(n^4)`$ such queries and gates to get every edge of $J$ as an OR of its participating cycles. Each query itself costs only a four-input AND realized by three binary gates.

On the [new promise](defects.md) every present internal edge $xy$ belongs to $J$. Choose another internal neighbor $`x'`$ of $y$. The rows $`x,x'`$ have at least $`q-2b\ge2`$ common internal neighbors, giving a second column and a cycle. Thus $`C\subseteq J\subseteq G`$. The mark test on $J$ still recovers all internal labels.

Use the static unmasked [row probes](https://github.com/amcnamara/research-complexity/blob/98eca969e634ea26832a22186cab655cd016fa30/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-matching/interface.md#the-one-edge-test) to get $P$. Recall that probe $e$ deletes all other edges at its row and tests exactly-one support. It can pass only if $e$ is present, and it passes if some perfect matching contains $e$. Feed the decoded graph $`Y=P\cup J`$ to the new PM circuit. It contains every perfect matching, is a subgraph, and satisfies

```math
Y[L,R]=C,\qquad 0\le d(Y)-d(C)\le d(G)-d(C)\le D .
```

The contraction and changed relation now operate on **decoded wires inside the paid positive decoder**. There is no new raw site interface. No feedback is used and the probes add $`O(n^6)`$ gates. This gives correctness on the promised inputs. In the complete case the total function of SYNTH can also be recovered by OR with the overflow test on the original nullity. Below overflow, a graph without the required complete block cannot acquire one in $Y$. For defective blocks the claim about $Y$ needs no specified behavior outside the promise.

## Keeping the original EVEN sites

For this second transfer assume also $`p/q,q/p\le3`$ and $`p,q\ge4b`$, as holds for large $n$ at the requested square sizes and logarithmic parameters, or at the central sizes below. The ordinary EVEN circuit in [the main proof](defects.md) does not need these extra assumptions.

With only the recovered labels and both their signs, use a fixed list of trees on the complete $p$ by $q$ template. For each, keep all noninternal edges and only the template tree positions internally. A missing tree edge stays absent. Each filtered graph has nullity at most $D$. Indeed, even putting in the full prescribed tree leaves the same contraction and adds no internal nullity. Taking a subgraph can only decrease nullity. The [ordinary cap site](https://github.com/amcnamara/research-complexity/blob/9cfcb06b00ddaf331d80cb61cdf6ba888d435c12/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-bottom/review.md) with odd vertex checks therefore decides EVEN on each filtered graph. A yes answer persists on adding back edges, since merging even components preserves even order. For the converse it suffices for one tree to be present, preserving every component. OR the gated site answers.

A fixed template position is implemented by the increasing orders of the two marked sets. For example, to say a marked row is the $i$-th, require at least $`i-1`$ earlier marks and at least $`p-i`$ later ones. The filter for a noninternal edge uses the opposite signs of the endpoint marks. Thus all filter controls are positive functions of the fixed four-cycle replies.

To construct a short list, fix a left root. Independently for each other row choose a uniform column and retain its edge to that row and to the root. Repeated root edges are included just once. For every column not chosen, retain its edge to a fresh independent uniform row. The template is connected with exactly $`p+q-1`$ edges. Under the defect bounds the probability that all its edges are present is at least

```math
(1-2b/q)^{p-1}(1-b/p)^q
\ \ge\ \exp(-4b(p-1)/q-2bq/p)
\ \ge\ \exp(-18b).
```

For the middle inequality use $`\log(1-u)\ge-2u`$ for $`0\le u\le1/2`$. The first factor uses common neighbors of each row and the root. The second is conditional on the first choices. Take $`\lceil(pq+1)\exp(18b)\rceil`$ independent trees and union bound over at most $`2^{pq}`$ internal graphs. Some list works for every placement after ordering its labels. This yields size $`2^{O(b+D)}(n+1)^{O(1)}`$ in the original static EVEN interface on this promise. For $`b=0`$ any one template tree suffices.

## Premise check on the old pairs and a changed test

Use $`r=\lfloor(n+1)/4\rfloor`$, $`p=r+1`$, $`q=n-2r+1`$, $`a=(p-1)(q-1)=\lfloor n^2/8\rfloor`$ as in the [central alignment](https://github.com/amcnamara/research-complexity/blob/f1cff3cce5888ec6b73b1de1d82343913a0e4a7f/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-isolation/block.md#matching-the-receivers-starting-rank). Any complete block of these sizes lies in a **single** component of nullity at least $a$.

* In the [Hall pair](https://github.com/amcnamara/research-complexity/blob/98eca969e634ea26832a22186cab655cd016fa30/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-matching/hall.md#balanced-blocks) write $B$ for the number of switch blocks here. Each core component has nullity $`(m-1)^2`$ and the disjoint pad has $`a-2B(m-1)^2`$, all below $a$. Replacing that pad by the prescribed complete block would cost at least $`2B(m-1)^2`$ excess before any other attachments. This cannot fit logarithmic excess with the old choice $`m=8(k+4)`$ when the mask length $k$ is of logarithmic order.
* In the [fixed-query pair](https://github.com/amcnamara/research-complexity/blob/98eca969e634ea26832a22186cab655cd016fa30/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-matching/queries.md#a-paired-test-even-with-site-feedback) the two nontrivial component nullities are $`a-1`$ and either one or $`h=O(n)`$. Again no such complete block occurs for large $n$.

For a sharper test **plant** the complete block with a private leaf for every vertex. This uses $`p+q=n-r+2`$ pairs. On a disjoint core of side $`s=\lfloor(r-2)/2\rfloor`$ use the same random Hamiltonian cycle through a fixed edge $e$ and provide every vertex its own leaf. In the second graph replace $e$ with $`h=\min(D,\lfloor\sqrt n\rfloor)`$ random distinct unused inner chords as in the fixed-query pair. Take $`1\le D\lt r`$ and large $n$. There is space since $`2s+p+q\le n`$ and $`(s-2)^2\ge h`$. Match off any remaining vertices.

Both graphs satisfy the complete-block promise and have the same unique matching, with nullities $`a+1`$ and $`a+h`$. Every site with an ordered filter on the pair has an ordered answer, since all forced edges suffice and omitting one isolates a leaf. The entire [fixed-query count](https://github.com/amcnamara/research-complexity/blob/98eca969e634ea26832a22186cab655cd016fa30/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-matching/queries.md#counting-the-fixed-restrictions) therefore applies with inner grid side $`s-1`$. The expected number of fixed restrictions needed to recover $`C_e`$ or a subgraph of exactly the original nullity at pointwise error $`\epsilon<1/2`$ is at least

```math
(1-2\epsilon)
\left(\frac{\mathrm e(s-2)^2}{2(s-1)h}\right)^h .
```

At fixed error this is $`n^{\Omega(h)}`$. On the lower graph the probes retain just the forced matching, because probing any other present edge isolates the leaf at its row. The long cycle has no four-cycle, so $`P\cup J`$ has nullity exactly $a$. It drops the extra unit and still meets the promise. This separates **exact recovery** from what the decoder actually needs, on inputs satisfying the new premise.
