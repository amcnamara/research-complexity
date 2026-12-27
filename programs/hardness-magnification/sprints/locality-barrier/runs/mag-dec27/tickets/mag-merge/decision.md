# What the decision tree actually has to return

MERGE · [merge obligation](../../../../../../OBLIGATIONS.md) · Source reconstruction and hand calculations at $`k=2`$. Put $`s=n^2`$, $`N=2^n`$. Identify the $N$ input bits with the labels of the $n$-bit points. Let $Y$ be the set of labelings computed by a circuit with at most $s$ gates. The output is the single bit $`1_Y`$ on **every** table. Neither a promise nor a witness is given. The calculations below concern $`n\ge 1`$, with asymptotics for large $n$.

## Source and gate conventions

* [McKay, Murray and Williams, STOC 2019](https://people.csail.mit.edu/rrw/MCSP-MKTP-stoc19.pdf#page=3), Theorem 1.4, third bullet, takes **search** with $`s(n)\ge n`$ and a fixed inner oracle $`A\in\mathrm{PH}`$. It excludes simultaneous size $`N\cdot\mathrm{poly}(s)`$ and depth $`\mathrm{poly}(s)`$ to obtain $`\mathrm{NP}\not\subseteq\mathrm{P/poly}`$. [Lemma 3.1](https://people.csail.mit.edu/rrw/MCSP-MKTP-stoc19.pdf#page=6) merges descriptions on intervals. Its decision output conjoins success flags, and search additionally masks the final description. [Section 5](https://people.csail.mit.edu/rrw/MCSP-MKTP-stoc19.pdf#page=9) substitutes polynomial circuits using $`\ell=s^3`$ in the P/poly case. Published source, no re-audit.
* [CSLib Frontier, 27 December 2026 pin](https://github.com/cslib-community/cslib-frontier/blob/838830de9de5f4905f98a734b134628a9445ce6a/CslibFrontier/Computability/MCSP/Magnification.lean#L719-L738) gives a size-only, oracle-free decision specialization. See also the [slice definition](https://github.com/cslib-community/cslib-frontier/blob/838830de9de5f4905f98a734b134628a9445ce6a/CslibFrontier/Computability/MCSP/Basic.lean#L202-L237). At this pin `P_ne_NP_of_yesSet_pow_hard` starts at line 733. The [pinned dependency](https://github.com/cslib-community/cslib-frontier/blob/838830de9de5f4905f98a734b134628a9445ce6a/lake-manifest.json) charges [one per program gate](https://github.com/leanprover/cslib/blob/b4c4db6e49352b4aafc625fd2a1e793002aca4dd/Cslib/Computability/Circuit/Basic.lean#L45-L67) in the [Boolean signature](https://github.com/leanprover/cslib/blob/b4c4db6e49352b4aafc625fd2a1e793002aca4dd/Cslib/Computability/Circuit/Boolean/Basic.lean#L27-L55). This means binary AND and OR, unary NOT including input inversions, and nullary constants. Inputs, output designations, fan-out and permutations are free. Use this basis both inside $Y$ and for the outer decider. Public Lean source inspected, no local rebuild of CSLib.
* At this fixed $k$, the needed hypothesis is
```math
\forall c\in\mathbb N_{>0}\quad\exists n\qquad C(1_Y)>2^n c(n+1)^c.
```
A successful search circuit with an explicit validity bit supplies decision by projection. A lower bound for search alone gives no reverse simulation. A fixed log power or a joint size and depth exclusion does not establish this hypothesis.

**Prediction check.** Before synthesis I expected the root certificate to be dispensable and the child states to take $`O(s\log n)`$ bits. The first is immediate in the propagated-failure convention below. The second requires recoding. The literal Lean state is larger.

## Two subcube trees

Split the point coordinates in order $`1,2,\ldots,n`$ in tree one and $`n,n-1,\ldots,1`$ in tree two. At a subcube $P$ the state consists of a flag and the least valid certificate in the prescribed total order for **one** circuit of size at most $s$ agreeing with every label in $P$. Failure returns all zeros. Leaf states are vectors of unary functions of one input bit. At an internal node propagate either failure. Otherwise choose the least valid parent certificate agreeing on each child with that child's represented function. The two child domains partition $P$, so the feasible parent set is exactly the set that fits $P$. A feasible parent would also witness both children. This proves the invariant in both directions on yes and no tables.

The [Lean merge](https://github.com/cslib-community/cslib-frontier/blob/838830de9de5f4905f98a734b134628a9445ce6a/CslibFrontier/Computability/MCSP/Magnification.lean#L165-L256) uses the least fixed-length string, without minimizing gate count. Its output-bit queries all address **the same** least certificate. Independently choosing some feasible witness for each queried bit would not justify the parent invariant. See [`mergeVec_eq_subcubeState`](https://github.com/cslib-community/cslib-frontier/blob/838830de9de5f4905f98a734b134628a9445ce6a/CslibFrontier/Computability/MCSP/Magnification.lean#L452-L501) and [root projection](https://github.com/cslib-community/cslib-frontier/blob/838830de9de5f4905f98a734b134628a9445ce6a/CslibFrontier/Computability/MCSP/Magnification.lean#L582-L597). Coordinate relabeling preserves the gate count. Either use the second order directly on the original coordinates or permute inputs before using prefix merges. The latter may change the selected certificate.

When $`n\ge2`$, no proper nonsingleton prefix subcube of one tree is a node of the other. In particular their root splits cross. Both decide the same bit. Thus the construction requires coherent states **in its own tree**. Exactness alone gives no specified decomposition or simultaneous list of both trees' certificates.

## What happens when a child fails

I adopt the SYNTH comparison. For the same merge decomposition write $`b_v`$ for the success of the local test in [MMW section 3](https://people.csail.mit.edu/rrw/MCSP-MKTP-stoc19.pdf#page=6). Keep the same choices of descriptions whenever both versions reach a live node. A test above a failed child may see a dummy description. Its individual result then need not be meaningful. MMW conjoins all flags. The propagated version sets
```math
p_v=b_v\wedge\bigwedge_{u\text{ child of }v}p_u
    =\bigwedge_{u\text{ in the subtree at }v} b_u .
```
The second equality follows by partitioning the subtree. When any child failed, an implementation may skip the local test since the result is already zero. Thus the two root flags agree, even if the skipped local tests would have accepted. The argument compares aggregation rules on one fixed tree before comparing different trees. Aggregating $h$ raw flags separately by binary AND costs at most $`h-1`$ gates for $`h\ge1`$. In the propagated version the test includes child validity in each Boolean query.

Dropping the root witness removes **only outputs** in the decision construction. On live inputs the root still needs to test existence of a common feasible extension of the child labels. It reads the same child states as search and can omit the test for being least when only existence matters. This says nothing about requiring the same syntactic states after redesign. In particular a node with a failed descendant and a locally successful test defeats the shortcut of keeping just the last raw flag. Conversely, a pair of individually live children can still have an infeasible union, so retaining only child success bits would require a separate justification.

## Once per physical gate

Write $W$ for state width. The [unary certificate](https://github.com/cslib-community/cslib-frontier/blob/838830de9de5f4905f98a734b134628a9445ce6a/CslibFrontier/Computability/Circuit/Boolean/Encoding/Certificate.lean#L165-L197) gives
```math
W=1+s+(n+s)+s(3+2(n+s))=\Theta(n^4).
```
At all leaves together, one NOT per input and two shared constants suffice, since a unary Boolean map is a literal or a constant. Query all $W$ bits at proper internal nodes and just bit zero at the root. The number of Boolean oracle gates and the maximum number on a path are bounded by
```math
q=(N-2)W+1,\qquad a=n.
```
Each query has $`2W`$ child pins. For one common oracle language count the hardwired header too. The [source length bound](https://github.com/cslib-community/cslib-frontier/blob/838830de9de5f4905f98a734b134628a9445ce6a/CslibFrontier/Computability/MCSP/Magnification.lean#L617-L638) gives $`r\le48(n+s+1)^2`$ total pins per query, at most $`qr`$ query wires. This includes repeated uses of one signal. The ordinary size with oracle gates each charged one is at most $`N+2+q`$. With each slice of the common oracle implemented by at most $M$ ordinary gates, one may build the DAG with at most $`N+2+qM`$ ordinary gates by reusing the constants and the children. This refines the loose [full-state recursion](https://github.com/cslib-community/cslib-frontier/blob/838830de9de5f4905f98a734b134628a9445ce6a/CslibFrontier/Computability/MCSP/Magnification.lean#L542-L581) for this purpose. Shared subcomputations can reduce the upper count further. Charge the union of ancestors, never the sum of overlapping cones as a lower bound.

Under $`\mathrm{NP}\subseteq\mathrm{P/poly}`$ the [merge language has polynomial circuits](https://github.com/cslib-community/cslib-frontier/blob/838830de9de5f4905f98a734b134628a9445ce6a/CslibFrontier/Computability/MCSP/Magnification.lean#L287-L349) by nonuniform quantifier elimination. Here $`M=\mathrm{poly}(n)`$ suffices, yielding the [conditional upper bound](https://github.com/cslib-community/cslib-frontier/blob/838830de9de5f4905f98a734b134628a9445ce6a/CslibFrontier/Computability/MCSP/Magnification.lean#L656-L676). No unconditional cheap ordinary implementation is assumed.

## Smaller oracle interface

For an unconditional oracle comparison one can send a live child labeling's index among projections of $Y$, reserving a failure symbol. Concatenated child labels determine the parent label uniquely, and projection membership determines feasibility. This takes at most
```math
w=\lceil\log_2(|Y|+1)\rceil\le s\log_2 s+O(s)
```
bits. To see the upper bound, remove unused gates. For $`t\ge1`$ remaining gates choose one consumer pin toward the output for each nonroot gate. These pins form a rooted plane tree, with at most $`4^t`$ shapes, two choices of pin per tree edge and at most five gate labels per node. At most $`2t-(t-1)=t+1`$ further pins need indices in the $`n+t`$ inputs and tree vertices. Overcounting invalid graphs is harmless. Add the $n$ projections and sum to $s$. This is the tree encoding of [Li, Proposition 1](https://rstation.ai/problems/computer_science/papers/2), adapted to charged constants. A simpler binary gate list also gives $`O(s\log n)`$ but need not achieve the leading constant. The projection index may be expensive to compute.

Take $`d=2^{\lfloor\log_2 s\rfloor}`$ and let $B$ be the largest power of two at most $`dw`$. Merge $B$ raw bits per first-layer block and group the resulting states $d$ at a time, using a smaller final group if needed. For large $n$ we have $`B\lt N`$. With $`m=N/B`$ blocks, there are at most $`2m`$ nodes including the bottom blocks. Use one Boolean oracle per state bit with just the flag test at the root. For either order,
```math
q\le2mw=O(N/s),\qquad
r\le dw+O(n+\log w)=O(s^2\log s),\qquad
a\le1+\lceil\log_d m\rceil=O(n/\log s).
```
A self-delimiting header for the length parameter, order, level, node and bit index lets one language implement all these arbitrary maps. Use at most two ordinary constants, $q$ oracle gates and $`qr=O(Ns\log s)`$ query wires. This fits the scale of [Chen et al., arXiv v1, Definition 62 and Proposition 63, last bullet](https://arxiv.org/pdf/1911.08297#page=51) by direct counting. The oracle is external to the fixed predicate $`1_Y`$. The recoding makes no P/poly claim for indexing. Pricing that operation for one implementation would still leave arbitrary redesign open.
