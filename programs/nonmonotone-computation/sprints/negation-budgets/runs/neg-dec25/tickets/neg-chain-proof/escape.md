# What an unrestricted producer can do

Keep the [same graph, inputs, paid guard, cofactors and proof syntax](cut.md). This time allow repetitions across a cut and a freely chosen sound language. There is a linear-size producer of **exactly** $D$ on every input with table width one and zero missed columns. The language depends only on the support, and every individual product in the producer has at most **one** raw label common to its two children, even syntactically.

## Keeping the producer function unchanged

Put $`d_v=z_v\lor o_v`$. Begin with $`Q_0=D=\bigwedge_v d_v`$. Process the edges once in any order. On edge $uv$ use three binary gates,

```math
Q_j=(Q_{j-1}\land z_u)\lor(Q_{j-1}\land z_v).
```

Both products read the same physical wire. Call the final gate $`Q_e`$ the good branch. Every proof of it uses every vertex and a zero-port per edge. On that support, either there is a collision or there is an independent orientation. Either way $`f=1`$. This branch accepts every pivotal positive. By itself it already agrees with $D$ wherever $`G=0`$.

To recover $D$ **also above** the guard, for each edge $uv$ add an alternative

```math
P_{uv}=o_u\land o_v\land\bigwedge_{i\notin\{u,v\}} d_i.
```

Every proof of this alternative is an orientation containing an edge, so its support gives $`f=0`$. The disjunction of the alternatives computes $`D\land G`$. The full producer $`Q=Q_e\lor\bigvee_{uv\in E}P_{uv}`$ therefore equals $D$. Use the proof language

```math
p\in K\quad\Longleftrightarrow\quad f(s(p))=1
```

where $`s(p)`$ is its port support. This is the largest sound language for an increasing answer, since the support itself enables the proof. Here it selects exactly the good branch. Thus the enabled test is $`J=Q_e`$ and $`A\lor J=f`$ on the full cube. There is no arbitrary relabeling of two proofs with identical supports.

Each gate matrix has at most one nonempty row up to equality, and likewise for columns. Indeed a complete proof passes precisely when the outer choice is good. At a gate within either branch, a context has already made that choice, including for any leaf or wire shared between branches. At the final output and any OR above a mixture of alternatives there is just one nonempty column up to equality. This yields a legal all-row selection with $`w=1,t=0`$.

## Costs and scope

Partition the edges greedily into $`l\le 2\Delta-1`$ matchings. Each edge conflicts with at most $`2(\Delta-1)`$ others. For each matching, order the vertices so each matched pair is consecutive. Compute all prefix and suffix products of the $`d_i`$ along this order with at most $`2(n-1)`$ AND gates per matching. Each $`P_{uv}`$ takes at most three AND gates by joining the two one-ports with the prefix before and suffix after the pair. Empty products are free. The whole producer costs at most

```math
b\le (2n-1)+3e+2l(n-1)+3e+e .
```

The last $e$ gates combine the $`e+1`$ options. The original source still pays $`4n+2e`$ gates including the NOT. The [transferred price](cut.md#linear-source-lengths-and-costs) is at most $`\min(B,a+1)+2b`$, linear at fixed degree. All products outside the good branch updates can be taken disjoint in vertex scopes. Each update product overlaps on at most the single literal it tests. The updates accumulate repetitions along paths, which is exactly what the [proof-cut bound](cut.md#any-sound-language-with-a-limited-number-of-repeated-labels) charges.

More generally suppose each product has at most $j$ raw labels common to its children. At an occurrence with $d$ AND ancestors in an accepting proof, each common label with the context occurs at some such ancestor on both sides. Hence $`k\le jd`$. In particular a depth bound $d$ with $`jd=o(n)`$ restores the exponential obstruction on the chosen graph family. The local bound $`j=1`$ alone fails.

## Changing the language versus changing the proof system

With $`Q=D`$ as functions, even requiring the set of **supports** of accepted proofs to be downward closed among available proof supports restores (1) of [the lower bound](cut.md#one-rectangle-can-omit-many-vertices). Indeed every orientation enables a proof with exactly that support because $Q$ requires all vertices. Any support containing both one-ports of an edge has an orientation subset still containing them. This smaller support cannot be accepted by soundness. Thus downward closure excludes every guard violation, including on collision words. This applies to the default support rule. In contrast the good branch above can use a collision to keep an edge with both one-ports present.

Finally, with completely free syntax and language there is a general explanation. For any one-NOT source with increasing answer $f$ and upper cofactor $D$, suppose a positive DAG $P$ computes $f$. Use $`Q=D\lor P`$ and accept only proofs taking the second tag. Since $`f\le D`$, this keeps the producer function. The language covers all positive pivots and is sound. The width is one by the same context argument and the producer costs at most the separate gate counts of $D$ and $P$ plus one. Conversely a polynomial charged table certificate gives a polynomial positive answer by the [transfer with repairs](https://github.com/amcnamara/research-complexity/blob/d0df0b59d09178c47b79b656cfde1475f31d56b6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/price.md). Thus with polynomial source size and such freedom the two polynomial existence questions coincide. This last argument can encode the entire answer and use proof tags. The graph construction above also meets the local overlap and support requirements.
