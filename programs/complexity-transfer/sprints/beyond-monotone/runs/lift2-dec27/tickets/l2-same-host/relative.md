# A common distribution if the relative bound fails

Here is a necessary condition for a separation under **arbitrary redesign**. No expansion, lifting, translation invariance of a test or cut decomposition is assumed. Use [the original model](overlap.md) on a connected graph with $m$ edges. Write $`M=C_0+1`$, $`N=C_1+1`$. This is a hand argument.

## Reducing to connected supports

A column is given by a slope mask $`D\subseteq E`$ and an odd demand vector $r$. At each vertex it enables tuples whose sum on incident $D$ edges is $`r_w`$. This follows by writing each two-bit table as offset plus slope times address, then using the spanning-tree calculation for the offsets. See [ESCAPE](../l2-escape/bob.md) at `81ca684437dcee60f68899beb7a4d36e749f06ec`. Every such column is contained in a column of the following type. Choose a component of $`(V,D)`$ with odd demand, keep only that component's edges and demands, and use zero demands everywhere else. Include a single isolated vertex as a possible component. Call the resulting column canonical and denote its connected support by $L$, specifying the vertex in the singleton case.

The group of all edge translations acts by permuting input ports. It is transitive on rows. On canonical columns of fixed $L$ it adds all even demand changes on $L$ by incidence, hence is transitive there as well. These permutations have zero cost.

## Uniform one-sided tests

For each nonnegative integer $s$ put

```math
\epsilon_s=\frac{(2m+2)(s+1)}{M}.
```

There exists **one** distribution $`\mu`$ on connected supports, followed by uniform odd demands on the chosen support, with both of these properties.

* Every monotone circuit of size at most $s$ accepting all rows rejects at most $`\epsilon_s`$ of the random canonical columns.
* Every monotone circuit of size at most $s$ rejecting all columns accepts at most $`\epsilon_s`$ of the uniform rows.

For $`\epsilon_s\ge1`$ this is automatic. Otherwise put $`k=\lfloor(M-1)/(s+1)\rfloor`$. It satisfies $`k\epsilon_s\ge 2m+2-\epsilon_s\gt2m+1`$. Start with all distinct canonical columns, at most $`4^m`$. If possible, discard a fraction greater than $`\epsilon_s`$ of the remaining columns using rejection by a monotone test of size at most $s$ that accepts all rows. After at most $k$ such steps the number left would be below $`4^m\exp(-k\epsilon_s)\lt1`$. Exhaustion at any such step is impossible. AND the selected tests to get a correct monotone separator with size plus one at most $`k(s+1)\lt M`$, a contradiction. Thus a nonempty residual set is reached with no such test. Take its uniform law and translate by an independent uniform global address vector. Each translated test was already eligible, so the same bound holds after averaging. This gives the asserted law on supports and conditional demands.

On the row side, if one eligible test accepted more than the stated fraction, $k$ independently translated copies would miss fewer than one of the $`2^m`$ rows in expectation. Their OR for a successful choice contradicts the same price bound. The resulting circuits use no random bits. All conclusions apply to the closures by monotonicity.

In particular, it suffices for polynomial comparison to show that for **every** law on connected supports there is a monotone test of size polynomial in $N$, accepting all rows and rejecting inverse-polynomial mass under uniform odd demands. The polynomials must be uniform for the family. Necessity follows by taking an actual separator. A test may depend on the law. For the sufficiency direction use $`m=O(P)`$ and $`P\le N`$.

## Simultaneous restrictions on a purported separation

On a sequence with $`M=N^{\omega(1)}`$ choose, for example, $`s=\lfloor\sqrt M\rfloor`$ and $`\mu`$ as above. Now $`\epsilon_s=N^{-\omega(1)}`$. All statements below with fixed polynomial costs hold simultaneously for large enough members.

* No single support has mass above $`\epsilon_s`$. For any fixed edge set $D$, OR together, at each vertex, the enabled tuples of each of the two local $D$ parities. Propagate the two possible cumulative parities using at most four ANDs and two ORs per vertex. The final even bit accepts all rows since global edge contributions cancel. It rejects every canonical column of that support, including the empty-vertex case. This costs at most $`P+6v`$ gates.
* In any correct one-NOT circuit of size polynomial in $N$ let $g$ be the producer, $`H\le J`$ the monotone continuations at zero and one. Then $`\Pr_{\rm row}[g=1]\le\epsilon_s`$ and $`\Pr_\mu[g=0]\le\epsilon_s`$. Indeed $H$ rejects all columns and $J$ accepts all rows. The respective producer events force $`H=1`$ on rows and $`J=0`$ on columns.
* More strongly, for **every** word $U$ with $`g(U)=0`$, the fraction of rows below $U$ is at most $`\epsilon_s`$. Use the sound-on-columns test $`J(Z\land U)`$. For every $U$ with $`g(U)=1`$, at most $`\epsilon_s`$ of the canonical columns dominate $U$. Use the complete-on-rows test $`H(Z\lor U)`$. The constant masks use only wires. Neither inference asks how the producer was computed.

There is also a restriction on where the mass can lie. For any two edge sets $A,B$ with $`h=|A\cap B|`$,

```math
\min\bigl\{\Pr_\mu[E(L)\subseteq A],\Pr_\mu[E(L)\subseteq B]\bigr\}
\ \le\ \epsilon_s
\quad\text{if}\quad
2^h(N+P)\le s+1 .
```

To see this, replace each input vertex table by its projection onto incident $A$ edges, repeating the result across all other addresses. Each projection bit is an OR, with at most $P$ gates for the full word because the groups within a vertex partition its ports. If $g$ is one on every row so saturated, apply $H$ to the projection. This test accepts every row and rejects all columns supported in $A$, unchanged by projection.

Otherwise save a saturated row with $`g=0`$, fixing its $A$ labels. For each assignment on $`A\cap B`$, slice the input there and OR-project onto $`B\setminus A`$. At the output of this substitution use the saved $A$ labels as a clamp and repeat over the other free labels. Feed the result to $J$. The clamp places every word below the saved row. On a raw row the actual slice contains a full host row using the saved $A$ labels and the input's $`B\setminus A`$ labels. On a column supported in $B$ every slice is below a column with slopes restricted to $`B\setminus A`$. Add the selected shared-edge contributions at both ends to adjust demands, which stay odd. Thus OR over the slices accepts all rows and rejects these columns. The adjusted charges and saved labels are used for different purposes and need not agree. The cost plus one is at most $`2^h(N+P)`$, even when the active edge sets are disconnected. The distribution bound now applies to whichever test was obtained.

Consequently any two sets carrying more than negligible containment mass on such a sequence must have $`\omega(\log N)`$ common edges. This describes potential hard distributions. It is no contradiction by itself, since measures concentrated on dense, heavily overlapping supports could satisfy that condition. The first missing step is a cheap monotone test rejecting sufficient mass for **all** remaining laws, or an independent way to rule them out.
