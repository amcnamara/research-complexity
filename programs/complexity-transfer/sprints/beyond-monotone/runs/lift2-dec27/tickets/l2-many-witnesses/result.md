# Two common witnesses still fail

**LOSS · gadget · candidate handback.** On the [same locally sparse four-regular sequence](https://github.com/amcnamara/research-complexity/blob/051917bbc37d93f6ab199eea2298e612e431ae2a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-general/hosts.md#one-family-with-three-simultaneous-properties), two input-dependent common columns for OR or common rows for AND cannot support the requested size of every expanding block. Every fixed menu size fails. The successful entry may depend on the whole joint input and the requested index. It must serve **all** opposite private inputs of that block. There is no charge for arbitrary local computation in this test.

Set $`g=\log_2 v`$ and $`r=2^k\asymp v/g^2`$. The target minimum block order is $`\Omega(g^2)`$. All conclusions use two addresses, independent inputs, a fixed degree bound on the source graphs, and one bounded list per host vertex shared across all entries. A host defect must list an actual source defect of the requested block. Vertex and edge reuse across entries are arbitrary. For the order bounds use a common positive edge expansion lower bound on the blocks.

| Question | Necessary on the sparse sequence | Sufficient on every four-regular host with fixed positive expansion |
|---|---|---|
| Menu size $b$ for the requested expanding block orders | $`\Omega(g/\log_2 g)`$ | $O(g)$ |
| Menu size for log monotone size $`\Omega(g^2)`$ in **every** block | $`\Omega(g)`$, even without expansion of the blocks | $O(g)$ under the checked fixed-family premises and minor theorem |

More precisely [the order proof](menu.md#bound) gives $`\min_i n_i=O(\min\{g^2,bg\log_2 g\})`$. At $b=2$ this is $`O(\log_2 v\,\log_2\log_2 v)`$. The [fixed groups](layers.md) attain minimum order $`\Omega(\min\{g^2,bg\})`$ with at most **one** global name per vertex. They leave a factor of $`\log_2 g`$ open in the threshold for order alone. Both order estimates use [Chuzhoy and Nimavat, v2, Theorem 1.1](https://arxiv.org/pdf/1901.09349v2#page=3). No conjectural circuit lower bound enters them.

All $P=16v$ host ports and the prescribed odd charge remain fixed across budgets. The [central chosen family](https://github.com/amcnamara/research-complexity/blob/a5152c21b5bcc4cd3d59f9aecc257d41ff818359/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/review.md) and its existing bound are unchanged. Only for the last sufficient condition in the table do we use that family at smaller sizes **as sources**, under its spectral, fixed-alphabet lifting and degree assumptions. The displayed necessary conditions concern other hosts testing the universal quantifier.

## What survives input-dependent grouping

For a fixed partition the largest group gives an ordinary one-witness comparison on a full product. Even a parity-dependent partition can prevent changing one coordinate with every other coordinate held fixed. [Ordered tests](ordered.md) instead find a set of $s$ blocks, of order $r/b$ when $`b\le r`$, served jointly on a dense set. It has one base at which the product of the numbers of one-coordinate options, **allowing earlier coordinates to change**, is at least the size of this dense set. The total missing log density is at most $`s\log_2(\mathrm e b)`$. The previous [splitting proof](https://github.com/amcnamara/research-complexity/blob/33e9dac33a3c8a444db4a7df096662c8421acf18/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-shared-binary/split.md) already erases each earlier block's function space before the next test. This is why the extra changes cost no new dimensions.

One must still prevent that base from making all tests easy. In [the anchored binary test](anchor.md) the joint player controls the addresses of an internal comparison in **either** orientation. Both players use ordinary binary factors on physical edges. Only their products must conserve away from the selected terminals. The separate player can move the logical charge after the common inputs have been fixed. Freezing the base cells then confines idle defects to a lightly listed location. Removing a small set of agreements leaves a large component, and the rank proof counts the distinct surviving address rows directly. The larger alphabet here is internal to the tree lower bound inside each source. The supplied maps need only handle binary blocks.

The [full-hardness proof](hardness.md) uses a different restriction and requires no minor or DAG lifting theorem. For $`1\le r\le v`$, $m=v/r$ and full zero-NOT separator sizes $`C_0(G_i)`$ it gives

```math
\min_i\log_2(1+C_0(G_i))=
 O\left(\log_2(2m)+\log_2(2b)+m\sqrt{b/\log_2(2r)}\right).
```

A one-sided cover either gives a cheap full communication tree or leaves a domain where every sufficiently dense restriction stays hard. Applying the menu extraction to these remainders works for common columns as well as common rows. In particular a linear zero-NOT theorem for the desired sources would force at least order $`\log_2 v`$ slots at the test scale.

## What a circuit comparison would have to pay

Use exact separation on both [order closures](../../../../CONTROL.md#the-promise-matters), arbitrary gap behavior, physical binary AND and OR and unary NOT gates counted once, including producers and input complements. Inputs, constants, wires, depth and fan-out are free.

* A genuine monotone projection to **one host word** has a common private witness, whatever the number of available certificates of that word. Merely choosing among such certificates does not enlarge the earlier comparison.
* With a supplied menu and a public request, the joint player can choose the entry privately. With a private request, some supplied menus at $b=2$ need exactly $k$ bits for that player to learn a successful entry and $k+1$ bits to make the entry public. One one-way message answering every request can need $r$ bits. [The lookup example and the node count](price.md) give the general prices and the limits of these statements.
* The positive construction gives a separate projection per group. Combining $b$ substituted copies of a separator of size $s$ with $h$ NOTs costs at most $bs+b-1$ physical gates with $bh$ NOTs. Using one largest group instead supports the previous extraction when $`2^h\le\lceil r/b\rceil`$. Neither accounting supplies the required $k$-NOT extraction from an arbitrary adaptive menu.

**Decision.** Increasing the number of common witnesses by a constant does not repair the proposed transfer. The desired lower bound for arbitrary circuits on every host remains open. There is no host circuit upper bound here. For review, test (2) with unrestricted earlier-coordinate errors and the choice of $z$ after the active fibers in (4). A distinct next question is whether full binary deterministic vertex search has linear depth on every bounded-degree expander. That would close the order-only gap via (9), without requiring linear size exponents for overlapping DAGs.

[Verification and prior work](checks.md) separate the hand deductions, formal coverage, finite controls and external inputs.
