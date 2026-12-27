# How variation outside a clause forces extra nodes

**MERGE · application of the [physical charge](chain.md).** Knowing the multiset of addresses on every pair of variables can leave the minimum binary rectangle DAG size undetermined, even for a fixed two-literal contradiction. The example below keeps the number of Alice rows and the minimum size of a flat answer cover fixed as well.

## A sufficient condition for the charge

Use any nonempty finite Alice domain $A$ of address vectors, all Bob tables, and output any violated input clause. Keep exactly the graph rules of [the chain](chain.md). Write $`V_C`$ for the variables of clause $C$. Assume at least two clauses, with a private assignment $`z^C`$ for each, violating just that clause. A pattern $`e=(C,\alpha)`$ consists of the clause and an attained address tuple on its variables. Let $L$ count these patterns.

Designate a pattern $e$ whenever the following test passes. For every pattern $`f=(D,\beta)`$ of a different clause, there must be a coordinate $j$ and a row $a$ with

```math
j\in V_C\setminus V_D,\qquad
a\in A,\qquad a|_{V_D}=\beta,\qquad a_j\ne \alpha_j.
```

Let $N$ be the number designated. Every graph with $J$ internal vertices and $T$ sinks satisfies

```math
L\le T,\qquad N+3L\le2J+T+2,\qquad J+T\ge2L-1+\lceil N/2\rceil .
```

**Proof.** For $f$ take all rows with the prescribed pattern and set their selected bits to $`z^D`$, one row at a time. Flip the unselected entries on $`V_D`$ relative to this word. Each resulting test pair forces a sink with label $D$ whose rows agree on $`\beta`$. The unrestricted flat cover needs exactly $L$ rectangles, since one can also fix each pattern and the corresponding falsifying bits.

To apply the [sibling prohibition and charge](chain.md#charging-the-incoming-edges) to a designated $e$, a different pattern of the same clause already misses both projections by a flipped bit. For another clause, use $a,j$ from the test. The row misses the address requirement of $e$. The unselected bit at $`\alpha_j`$ is free, so make it disagree with the falsifying bit for $C$. The column now also misses every sink fixing $e$. The proof of (1) applies with the designated patterns in place of the interior edges. The general implication is checked by [Scopes.bound](Scopes.lean). The same proof permits choosing any nonempty subcollection of attained patterns and counting only those.

On the full product with $`m\ge2`$, all patterns of $C$ pass whenever no other clause scope contains $`V_C`$. In particular if the clause scopes form an antichain with no repetitions, the size is at least $`\lceil 5L/2\rceil-1`$. Conversely if $`V_C\subseteq V_D`$, extend a row witnessing $e$ to the pattern of $D$ on that same row. All its test rows already meet the row requirement of the maximal solution rectangle for $e$. This breaks the directional test. Other ways of proving a lower bound remain possible.

## The same two-literal clauses on two sets of rows

On five bits in the order $x,a,b,c,d$ take the six implications along

```math
x\ \Rightarrow\ a\ \Rightarrow\ b\ \Rightarrow\ \neg x,\qquad
\neg x\ \Rightarrow\ c\ \Rightarrow\ d\ \Rightarrow\ x.
```

Exactly one path starts true and ends false, so the formula is contradictory. To violate only a given implication, make its path start true and switch to false just there. Give the other path false interior bits. These private words suffice even though arbitrary inputs can have multiple legal answers.

For every integer $`m\ge2`$ let $u,v,w$ range freely over the residues modulo $m$. Use the two Alice domains

```math
A_0=\{(u,v,u+v,w,u+w)\},\qquad
A_1=\{(u,v,w,u+v,u+w)\}.
```

Each contains $`m^3`$ rows. Each has **the same uniform multiset on every pair of distinct coordinates**. It suffices to check $`A_0`$. For coordinates taken from different arms, fix $u$ and solve independently for $v,w$. For two coordinates from the same triple $(u,v,u+v)$ or $(u,w,u+w)$, any two fix the third and leave one residue free. This uses no primality. The other domain swaps the third and fourth coordinates. We keep the clauses and bit positions fixed, so that swap need not preserve the relation. Both domains have $`L=6m^2`$. Direct encodings take $`5\lceil\log_2 m\rceil`$ address bits and $5m$ table bits.

* **First domain.** Alice selects $u$, then Bob branches on the selected bit at $x$. If true, Alice selects $v$ and Bob knows every address on the first arm. If false, she selects $w$ and he knows every address on the second. Bob partitions by the first fall on the chosen arm. Every such output is attained. Using binary splits gives $`2m^2`$ groups of three leaves, or $`2L-1=12m^2-1`$ nodes. This meets the universal sink bound.
* **Second domain.** Designate the two middle implications with address pairs $(v,w)$ and $(u+v,u+w)$. Fixing any other, nonmiddle clause pattern fixes $u$ and one of $v,w$, leaving an endpoint of either middle implication free. Fixing one middle pair leaves $u$ free, so both entries of the other pair vary. Thus $`N=2m^2`$ patterns can be charged. Every graph costs at least $`13m^2-1`$ nodes.
* **Full product.** All six scopes are distinct pairs, so every graph costs at least $`15m^2-1`$ nodes.

The comparison separates the first two optima by at least $`m^2`$ physical nodes. For $m=2$ there are eight rows on each side of the comparison, 24 required terminal rectangles, and costs 47 versus at least 51. The exact second optimum remains open here. Triple projections can distinguish the domains. The first arm uses only $`m^2`$ triples in the first domain and $`m^3`$ in the second.

[The finite check](fibers.py) tests private words, all ten pair multisets and the exclusions at $m=2,3,4,5$, plus full products for $m=2,3$. It replays all 8192 inputs of the first tree at $m=2$. The family-specific reasoning is by hand. See [verification and comparison](verification.md) for the scope of the general Lean theorem and the separate TRACE example.
