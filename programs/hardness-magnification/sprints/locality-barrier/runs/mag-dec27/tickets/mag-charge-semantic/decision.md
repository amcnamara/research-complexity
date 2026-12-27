# Why the joint charge does not transfer to every exact decision circuit

[The gate argument](cost.md) is invariant under all changes in the implementation of the **specified functions** on one set of physical wires. If an exact decider contains those wires it pays their ancestor count. Two converse implications fail.

* In [the masked-word example](parity.md#a-large-fiber-and-a-shared-parity-chain), each block message is sufficient in each fixed exterior. The vector has a common value on both accepted and rejected tables. The individual sufficiency conditions do not even force a final decision function of the vector alone.
* An exact decider can lack every such collection of wires of a prescribed sublinear width. This needs a different obstruction from the one for physical stops.

## Two redesigns

In the [paired cancellation of exterior paths](../mag-oracle-selector/ports.md#does-every-exact-dag-expose-such-messages) at `d977e7202cd80dcd9e6368906aab699fa7a29d84`, each protected pair $`x,y`$ produces

```math
(x\land y)\lor(x\land\neg y)=x,\qquad
(x\land y)\lor(\neg x\land y)=y .
```

The seven gates per pair can obstruct physical stops. But the old signals still exist with identical values, including exact substitutes for any listed raw inputs. Their semantic hypotheses all survive. Conversely, a shared total parity chain can enter every listed cone, as in the masked example. In both cases the [capped face proof](cost.md#enforcing-the-cap-and-adding-losses) works on the union of ancestors.

For a redesign that actually avoids the semantic messages, specialize the [fixed-wire obstruction of SYNTH](../mag-synth/recovery.md#a-decision-redesign-defeating-every-fixed-observation) at `9561db577c33ede7dcb5e2eb922c16ba67c7a0c2`. Fix any width budget $`d=o(N)`$ and the prescribed prefix partition. Use disjoint groups of $`t=\lfloor n^2/32\rfloor`$ coordinates, **each inside a qualifying block**. Take

```math
r=\left\lceil\frac{\sqrt{N(d+t)}}{t}\right\rceil,\qquad M=rt.
```

Then $`M=o(N)`$, $`d/r=o(t)`$ and $`r\ge2`$ eventually. There are enough groups since packing the qualifying blocks leaves at most $`u+Lt=o(N)`$ rows unused. Any table supported on one group belongs to $Y$. Form the sparse suffix pattern as in [the inner count](parity.md#witness-budget-and-orbit-margin), then conjoin equality to the chosen prefix at additional cost $`O(n)`$.

Start with **any** exact decision DAG. Add a guard $G$ testing whether there is any nonzero outside the groups or at least two nonempty groups. Replace the $M$ grouped inputs to the old computation by those inputs ANDed with $G$. If $G$ is false, the true input and its all-zero substitute are both accepted. If true, all inputs are unchanged. Test nonemptiness by OR trees. At internal nodes of a binary tree of groups AND the two child activity bits, OR the activities for use above, and take the OR of the collision bits and the outside test. The added gate count is

```math
(M-r)+(N-M-1)+(r-1)+(r-2)+(r-1)+M
=N+M+2r-5=N+o(N).
```

The terms count group ORs, outside ORs, collision ANDs, nonroot activity ORs, the final OR tree and individual masks. Each gate is paid once, and the cost is valid in the paid De Morgan basis.

Fix **any** set of at most $d$ observed wires of the resulting decider, including any inputs. On a single nonempty group the old computation sees zero everywhere. The guard's activity bits above the groups depend only on the active group index. The only remaining variable observations are individual inputs or ORs inside that group. Some group has at most $`\lfloor d/r\rfloor`$ such wires. Put a one at an anchor there and on a representative coordinate in each of those ORs, counting a raw wire as a singleton. Set the exterior to zero. All observed wires are constant while at least

```math
t-1-\lfloor d/r\rfloor
```

bits of the group remain free. In particular flip two of the free bits together. The two resulting tables have the same block parities and all uncovered rows agree. Their block patterns have weight at most $t$ and differ inside a qualifying block, contradicting [same-parity separation](parity.md#swapping-copies-while-holding-the-exterior-parity) if the wires supported the proposed messages. Thus this one decider defeats every choice within budget.

For one family avoiding **all** sublinear budgets at once, pack $`r=(L-u/B)\lfloor B/t\rfloor`$ groups. Then $`M=N-o(N)`$ with at least one outside row, $`r=o(N)`$, and the same argument works at additive cost $`2N+o(N)`$. These constructions concern fixed observations inside a possibly redundant decision DAG. They leave open a structural theorem for a minimum circuit or a normalization that adds sufficiently few gates.

## Scale and ordinary gates

[Thistlethwaite v3, Theorem 1.1, Corollary 1.3 and Definitions 2.1–2.2(a)](https://zenodo.org/records/25138478/files/unrestricted_gap_mcsp_beyond_2N_v3.pdf#page=2) gives the strongest unrestricted comparison identified here. For every rational $`0\lt\lambda\lt 2+(\log_2 7-2)/14`$ the size is at least $`\lambda N`$ for all sufficiently large $n$, in particular $`72N/35`$. Taking its range parameter to be two places $`s=n^2`$ between $`\lceil n^{5/3}\rceil`$ and $`2^{n-\lfloor n/2\rfloor}`$ eventually. The full binary outer gates can simulate the paid outer basis one gate at a time, with signs and constants also absorbable. The inner convention matches exactly. See [the endpoint comparison](../mag-synth/endpoint.md) at `9641bf467cd3f80874340ab28035acefa0aa901c`. This is a reported preprint bound, independent of our message premise.

The ordinary-gate step is the wire count just before [inequality (7)](cost.md#one-batch-on-a-specified-set-of-eligible-inputs). Replacing a binary gate by a unit-price query on $B$ bits can add $B$ incoming wires. Indeed an arbitrary local projection word or failure word from [the masked example](parity.md#a-large-fiber-and-a-shared-parity-chain), with the mask omitted, meets (1) and uses only $`O(L(H+1))=O(N/n^2)`$ such one-bit queries. In a single oracle language, identifying the output bit and the block adds $`O(n+\log(H+1))`$ fixed header pins per answer and at most two shared charged constants. The query arity is $`O(B)`$ with no nesting. This comparison is only for the observed vector. The bits can be specified by their finite catalog, with no cost claim for implementing those queries using ordinary gates.

Even a universal coefficient three would leave the [decision premise](../../../../../../STATE.md#sufficient-endpoint) open. It requires, at one fixed threshold exponent, for every positive integer $c$ some $n$ with decision size exceeding $`2^n c(n+1)^c`$. The present bound charges one set of observations once. Reusing a gate in several layers supplies no additional lower bound.
