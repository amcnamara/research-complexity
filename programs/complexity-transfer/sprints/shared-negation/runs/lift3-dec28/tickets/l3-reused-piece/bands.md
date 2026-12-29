# Which steps consume logarithmically many ports?

**PREFIX · circuit · candidate obstruction.** Use the [same reviewed width-seven circuit](seven.md#the-physical-circuit) at `f640bc911e3305572f60f15bf102d2e7a530ec8b` on the fixed ordered split host at $`P^8`$, singleton charge and both closures. The bound below on this circuit uses no lifting assumptions. They enter the matching example and the [fast sequence](seven.md). Keep the actual integer $`p=\lfloor r/7\rfloor`$, without an auxiliary report.

Take **any** descending sequence of positive physical words $`z_0\supseteq\cdots\supseteq z_m`$ with strictly decreasing labels. The sequence can depend on the implementation. A step can change the whole exterior and choose new promises on new variables, reusing any owners, subject to staying below its current top. Let $`F=|z_0\setminus z_m|`$ count distinct ports disabled, including exterior changes. The relevant comparison at a step from $z$ to $z'$ is the cone below $z$ and the band of labels

```math
 I=[p(z'),p(z)] .
```

The following limits hold even if the two sides at different steps have no relation beyond the physical chain.

1. At most $`O(F/\ell)`$ steps have positives in $I$ that need more than $`P^8`$ monotone gates against **all** negatives in the cone, where $`\ell=\log_2 P`$. This includes any step traversing an inverted pair of labels requiring that price.
2. At most $`O(F/\ell)`$ steps with the bounded-degree property below have negatives in $I$ needing more than $`P^8`$ monotone gates against **all** positives in the cone. Every top of the fast sequence has this property.
3. More generally sum the required local costs in **rank units** as in (4) below. In particular with hardness $`2^{\Omega(T)}`$ for $`T\ge C\ell`$ and $F=O(T)$, each condition permits only $O(1)$ such steps.

Each price concerns a single binary AND/OR test with constants and positive inputs, free repetition, wires and fan-out. Cheap tests for the entire respective sides also work under an arbitrary positive wire substitution realizing them. No simultaneous test at different steps is assumed. Even a positive class that merely lies in or above the traversed interval at a given step is covered by the first bound.

## Positive side without any exterior assumption

Write $`\Delta=r(z)-r(z')`$. Every word $x$ under $z$ with label in $I$ has $`r(z)-r(x)\le\Delta+6`$. More generally consider positive words losing at most $d$ rank units from $z$. The [affine hitting argument](../l3-prefix/prefix.md#why-every-fresh-minimum-is-far-away) at `77502b1a38b160fc759a7eb50fb447cf271af927` applies to this **whole** set of positives at once, regardless of how future steps are chosen. Both crossing solution sets are nonempty. In each group the smaller hull inside the larger requires as many additional equations as its dimension loss. Hence within $`\mathcal S(z)`$, imposing all the smaller hulls retains a fraction at least $`2^{-d}`$.

Take $`(P+1)2^d`$ independent uniform points in $`\mathcal S(z)`$. The chance of missing any given positive's solution set is at most $`e^{-(P+1)}`$. The union bound over at most $`2^P`$ physical words gives one common hitting list. OR its fixed-point membership tests as in [the rank calculation](../l3-product/product.md#hitting-the-positive-solution-sets) at `86682b0a0c758623998ecc4f32f4378a58c4789a`. This costs $`O(P^2 2^d)`$, accepts every such positive and rejects every negative. In particular $`d=\lfloor5\ell\rfloor`$ fits the literal cap eventually. The same proof works for a block threshold of order at least the square of $P$ with $`d=\lfloor\ell/2\rfloor`$ if using the smaller configuration count and the quadratic rank table as in the earlier proof.

## A monotone test for negatives near the current rank

At a positive top $z$ suppose a graph on the groups, of maximum degree at most a fixed $D$, has the following property. For every set $A$ of groups, prescribe crossing strings on them. If for each component of the graph induced by $A$ the strings there are the restrictions of **some** point of $`\mathcal S(z)`$, all the strings together are the restrictions of a single such point. The points for different components may initially differ.

For example, this holds for the ordinary group adjacency graph when every hull at $z$ is a subcube. The crossing variables are then independent except for fixed bits and equality of the two incidences of an edge. Distinct components prescribe disjoint edge sets. This includes a top after any compatible pins and all the one-tuple repairs of [the fast walk](seven.md#one-round-at-the-actual-top) because each repaired group has full hull. More generally independent factors of boundedly many crossing variables give such a graph by connecting groups meeting a common factor. Its degree is bounded because the group sizes are bounded. The hypothesis is local to the present top and the graph may change later.

For $`d\ge1`$ test an input $`y\subseteq z`$ as follows using only monotone gates.

* Require every list to be nonempty. This handles zero-dimensional lists that disappear without rank loss.
* For every nonempty connected set $A$ of at most $d$ groups, enumerate the tuples of crossing strings obtained by restricting $`\mathcal S(z)`$ to $A$. For each tuple AND its local membership bits in $`A_b(y)`$ over the groups $`b\in A`$. Require at least one tuple to pass for this $A$. Conjoin the requirements over all the sets.

All enumeration uses the **fixed** top and its graph. Only membership in the input hulls and list nonemptiness read the varying input. These data cost $O(P)$ gates by bounded local enumeration. A positive supplies a common point in $`\mathcal S(y)\subseteq\mathcal S(z)`$. Conversely suppose the test passes and $`r(z)-r(y)\le d`$. Since the hulls are nonempty and nested, at most $d$ groups have strictly changed. Take $A$ now to be this whole changed set. Each of its induced components passed its own test. Use the graph property to realize all these choices in $`\mathcal S(z)`$ at once. Every other group is unchanged. The resulting point belongs to $`\mathcal S(y)`$, impossible for any negative. The case of no changes uses any point of $`\mathcal S(z)`$.

There are at most $`P\max(2,D)^{2j}`$ connected sets of size $j$, by traversing spanning trees. Each uses at most $`2^{\rho j}`$ tuples for $`\rho`$ as in [the circuit description](seven.md#the-physical-circuit), and $O(j)$ gates per tuple including combination. With $`C_*=4\max(2,D)^2 2^\rho`$ the total cost is $`O(P C_*^d)`$. In particular $`d=\lfloor5\ell/\log_2 C_*\rfloor`$ fits below $`P^8`$ eventually. This is a test for **all** positives versus rank-near negatives. The positive hitting test has the other quantifiers.

## The charge and its limit

Use the corresponding cost cutoff $`d_i`$ at each counted step, chosen so the appropriate test fits the claimed hardness threshold. A hard subset of the band forces $`\Delta_i+6\gt d_i`$. If a step qualifies both ways use only the larger valid cutoff. For any such set of steps $J$,

```math
 \sum_{i\in J}\max(0,d_i-5)
 \ \le\ \sum_{i\in J}\Delta_i
 \ \le\ r(z_0)-r(z_m)\ \le\ \rho F . \qquad (4)
```

Indeed a group can lose at most $`\rho`$ rank overall, and a group losing rank must contain at least one newly disabled port. The last inequality also holds when ports are repeated on the same wire. Thus the count in terms of edited vertices is at most $`O(16V/\ell)`$ for $V$ distinct edited vertices. For changes confined to a piece on $T$ owners this gives $`O(T/\ell)`$. When the threshold is $`2^{\varepsilon T}`$ for fixed $`\varepsilon\gt0`$, take cutoffs a sufficiently small positive constant times $T$, increasing the constant in $`T\ge C\ell`$ as needed. This proves the third assertion.

The first bound is sharp in order over placements on the fixed host. Use the [reviewed simultaneous pieces](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/independent.md#simultaneous-witnesses) at `c060812c806717c8acbca153a2de1d39121b3dfc` with $`\Theta(\ell)`$ owners each and hardness greater than $`P^{12}`$ on $`\Omega(P/\ell)`$ disjoint pieces. At each reached exterior use the fresh piece with all other unvisited pieces high, saving a positive of minimum label there. The path offset and zero exterior addresses preserve both signs. By the [guard and class argument](survival.md#one-law-for-every-future-top), some hard pair costing more than $`P^8`$ occurs within the traversed interval. Indeed otherwise combining at most $`K^2`$ tests would contradict $`P^{12}`$ hardness. Its labels force a strict descent and each new piece uses only $`O(\ell)`$ ports. The same reasoning works for any initial segment. This example makes no assertion about nested packing inside an arbitrary induced piece.

The fast construction spends seven rank units per step and retains exponential hardness **elsewhere in the cone**. For large orders both tests above are cheap on its traversed bands. Thus exponential residual hardness and an actual high negative at every step do not imply hardness of any comparison reached in the individual step. The obstruction is for proofs that impose such a hardness requirement. Nothing here charges a new independent copy for an arbitrary strict drop.
