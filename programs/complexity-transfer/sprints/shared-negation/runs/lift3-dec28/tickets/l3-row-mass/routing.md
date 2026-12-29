# An adverse separator even under a hypothesized saving

**PREFIX · circuit · candidate.** The [linear score](scores.md) at `80833a836e3333d0efad059bbed1a3e5bbb18721` uses one particular full separator. A circuit can defeat that mechanism on the same fixed product. More generally one implementation simultaneously covers exponentially many choices of trial owners, including the variable core pins. The law may be chosen after the new circuit. Assume the [fixed full promise and physical costs](components.md) at `b96387c58fb4a23ae266482456b5b1e1f47d7cc0`.

## Two monotone counts

Use the same groups, filtered lists $`Y_g`$, active bundles, catalogue and large marks $`m_g`$. Fix a set $E$ of bundles before the input, and a reference value $`d_e`$ per bundle in the whole graph. On bundles outside $E$ insist on that value at a marked group. On bundles in $E$ insist on it only when active. This last exception permits arbitrary frozen symbols, without exposing their signs. Set

```math
 a_g=1+\sum_{e\in E,\ e\ni g}[\text{active}(e)],\qquad
 a(x)=\sum_g m_g a_g .
```

At group $g$ take the maximum of zero and the following integers over entries $`z\in Y_g`$ agreeing with $`d_e`$ at every incident bundle outside $E$,

```math
 1+\sum_{e\in E,\ e\ni g}[\text{active}(e)] [z_e=d_e].
```

Call this maximum $`q_g`$ and put $`q(x)=\sum_g m_g q_g`$. Both counts are positive unary computations of size $`O(P^3)`$ including all filtering and reachability. Local maxima have bounded range over a bounded number of options, gated by entry presence. The totals use ordinary unary addition. Always $`q(x)\le a(x)\le5v`$.

At **equality**, every marked group has a witnessing entry realizing all required reference values. Choose one per marked group. Between two such groups an active bundle then agrees, and an inactive bundle has matching singleton projections. Between marked and unmarked groups only the latter case is possible. After checking nonempty lists, every small component can be filled from the catalogue tests. Thus on equality the conjunction of nonemptiness and those local tests decides full hull feasibility. It is sound and complete on the two closures there. Off equality make no assumption about this conjunction.

## Physical routing

Start with **any** full separator $C$ of size $s$ with $k$ NOTs. Fix one integer $r$ before evaluation. Set

```math
 b_1=[a(x)\gt r],\qquad b_2=(\neg b_1)\land[q(x)\ge r].
```

These are the first two NOT inputs. The branch $`b_2=1`$ has $a=q=r$, and uses just the local decision. All other inputs retain $C$. The local circuit uses the count $`R=\lfloor |y|/w\rfloor`$ of [the joint construction](components.md#physical-implementation-of-1), requiring $`k_0=\lceil\log_2(1+\lfloor N/w\rfloor)\rceil`$ NOTs, with $N=O(P)$ including the filtered entries. It can return the reviewed pair as well on that branch.

Use $`h=\max(k,k_0)`$ suffix positions. Feed NOT $i$ the OR of the old producer gated by $`\neg b_2`$ and the local producer gated by $`b_2`$, with absent producers set to zero on the **right**. Connect the shared outputs to both circuits in their topological orders. Gate the two final answers by the same choice and OR. By induction the selected circuit receives exactly its original supplies. This pays

```math
 k'=h+2,\qquad s'\le s+O(P^{7/2}+k).                          \qquad (7)
```

Each old binary gate is kept once even if shared. The branch condition handles all inputs, so the result still decides the full closures. Only the decision is required on the old branch. If the premise instead supplies a residual circuit, the [reviewed conversion](../l3-review-residual/review.md) to $C$ first costs its stated $O(L)$ size factor plus $`O(P^{7/2})`$ and at most three extra NOTs under its hypotheses.

This is unconditional with the known polynomial full constructions having the indicated slack, including [the linear-score circuit](scores.md) itself. If a full family had $`2^k=o(P)`$ then $`2^{k'}=o(P)`$ as well. An upper bound $`k\le\ell-\log_2 f+O(1)`$ for any $`1\le f\le\ell`$ is preserved up to constants, including a subsequence. The **literal** $`P^8`$ claim requires room for the additive cost in (7), for instance $`s\le P^8-P^4`$ eventually. With only $`s\le P^8`$ the price is $`P^8+O(P^{7/2})`$, hence fits every fixed exponent strictly above eight eventually for $`k\le\lceil\ell\rceil`$. This does not establish that such a saving exists.

## Exact obstruction to the prefix test

On every input routed locally the actual word begins $01$ and then carries the $`k_0`$-bit representation of $R$ and $`h-k_0`$ trailing zeros. Thus for **any** distinct selected words on that branch, the number reaching a prefix of depth $i$ is at most $`1+2^{k'-i}/2^{h-k_0}`$. In particular all nonnegative prefix scores of maximum depth $j$ and positive uniform word mean satisfy

```math
 \frac{\alpha(m+1)}{W}\le 2^j+4\cdot 2^{k_0}=O(2^j+P/\ell).     \qquad (8)
```

This allows arbitrary weights, law, selected ties, negative witnesses, revisits and ordering chosen after the circuit. Even the weaker unbounded factor fails for $`2^j=O(P/\ell)`$. This is stronger than spacing on the [small-component paths](components.md#why-concentration-can-fail), since even the large components may be edited. Membership in the chosen branch is essential. The proof counts positive words only. The negative maxima may be routed anywhere.

## How much freedom is left in the placement?

Use all [trial permissions](residual.md#components-on-this-placement) and the [core probes and pins](scores.md#independent-structural-changes-on-the-fixed-core). Put every bundle into $E$ except the free cycle and connecting edges in the giant used for pinning. Use zero references on the core and matching edges. On each guest link use the unit vector of any one fixed symbol. The following holds on **every positive** of the resulting product.

* All trial groups are small, with frozen projections out of the pieces. All remaining owners have unrestricted tuples subject to the fixed boundary symbols. For each of their mutual logical links every unit symbol vector is possible, by taking that symbol on a coherent row and filling everything else compatibly. This argument uses any feasible coefficient solution in the trials, which need not be a single row. Thus all such links are active. At marked owners all the active reference values occur simultaneously by using the reference symbols on those links. Frozen boundary symbols are arbitrary. All other guest requests are forced. The untouched owners' active graph is exactly the induced skeleton on those owners.
* The forced core tree and stem have only fixed projections. Probe and padding cycles are small. The one remaining giant stays connected and marked with or without any subset of pins. All its free edges admit zero simultaneously, including those pinned to zero. On its other edges frozen coordinates need not match a reference. Unused singleton orientations can vary as long as the projection and residual conditions of the placement hold. In particular consistent flips on incidences fixed at both ends in $E$ are allowed. These do not change any active status.

It follows that $q=a$ and $a$ has a **single value on the whole positive product**, since all the changing active incidences either belong to unmarked groups or are excluded from $E$. Choose this value of $r$ for the particular product of (3). This gives one actual full separator defeating the same score test on that very product, even with the law adapted to the new separator. It rules out deducing the two-evaluation win rate from the mere presence of the independent hard factors, probes and rank-changing pins.

There is much more freedom than one map. Choose $2M$ available disjoint pieces initially, reducing $`c_0`$ in the placement if necessary. Pick **any** $M$ to pin off and use for trials. Leave all other owners jointly unrestricted apart from those boundary symbols. The anchor, stem, trials' common size, core cycles, available pins and references do not depend on this choice. Among these layouts some fixed $r$ works on at least

```math
 \binom{2M}{M}/(5v+1)=2^{\Omega(P/\ell)}
```

different owner unions. All symbol pins, the indicated unused orientations, all orders, all positive masks within the trial cubes and any placement of the available pins still work for each retained layout. Individual trial masks may be chosen in response to the path. The large law can retain its linear hardness reserve, and the conclusion is unchanged even when there is **no** loss of mass. Here the three lower premises verify the hard pieces and law, while (7) and (8) use only the host geometry and the source circuit.

This is a single scalar restriction. A proposed proof may pick an owner union whose count differs from $r$, move the reserve itself, use an exterior incompatible with the references, or change to a different score method. In particular the argument does not justify testing $a=q$ on its entire range with just two NOTs. A comparison with a **fixed** integer is what makes the routing inexpensive.
