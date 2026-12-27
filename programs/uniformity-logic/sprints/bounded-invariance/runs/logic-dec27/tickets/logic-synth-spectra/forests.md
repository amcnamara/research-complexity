# What the finite forest reduction preserves

**Question.** For a fixed sentence, does the reduction work separately on every finite carrier size? Mere equivalence of finite satisfiability would allow changes of size.

**Answer.** The one-forest proof gives the required transfer once the finitely many small sizes are handled. The two-forest sketch uses the same kind of moves, but its final colouring argument needs a qualification for opposite edges. Below is an explicit version sufficient even for **one or two independent branching forests**. It gives effective reduction to ordinary $`C^2`$ on the same positive sizes. The [shorter successor proof](paths.md) stands independently of the branching extension.

## Reading the source

The locators refer to Charatonik, Guskov, Pratt-Hartmann and Witkowski, [Two-variable First-Order Logic with Counting in Forests, LPAR 2018](https://easychair.org/publications/paper/f6fB/download). Its Theorem 1 decides satisfiability. To extract a spectrum one must look inside the finite case.

1. [Lemma 1, p. 216](https://easychair.org/publications/paper/f6fB/download#page=3) gives equivalence on **each** domain of cardinality greater than the computed ceiling $C$. Test sizes through $C$ directly on the source sentence. The bound depends on the description alone.
2. Stop [§2.3, p. 222](https://easychair.org/publications/paper/f6fB/download#page=9) just before calling the ordinary finite satisfiability procedure. Take the finite disjunction over all legal choices of the bounded labelled forest called a shrubbery. Apply a spectrum theorem to the resulting ordinary formulas. The decision bit of the last call would discard the size information.
3. [Lemmas 5–7, §§2.1–2.4](https://easychair.org/publications/paper/f6fB/download#page=6) use extra unary predicates and auxiliary chains in an expansion of the given structure. Contracting a long strand shortens the **guessed description**. Figure 2 still has its internal vertices in the expanded model. In implementing this enumeration one can always retain the roots of the selected ancestor closure explicitly and mark more than $X$ representatives of every repeated type when using the strict differentiation convention in §2.2. Enlarging the computable bound on guesses for this purpose costs no model vertices. For instance, start with at most $B$ marked vertices, include the at most $B$ roots and $B$ branching vertices, then include the immediate children of the marked vertices, roots and branching vertices in the ancestor closure. There are at most $4B$ such children since the total excess of outdegree over one at branching vertices is at most the number of leaves, at most $B$.
4. [Lemmas 8–10, pp. 223–225](https://easychair.org/publications/paper/f6fB/download#page=10) take a reduct and change the diagrams on selected pairs. Lemma 9 explicitly fixes the domain. Its proof preserves each vertex's outgoing counted information, so iteration preserves the formula, including the unary counts. It can change ordinary predicates. Lemma 10 itself only states an existence equivalence.
5. [Lemma 11, §2.6, pp. 225–226](https://easychair.org/publications/paper/f6fB/download#page=12) sketches two forests. Its switches again use the current domain. A shared cycle needs a matching edge on trees **simultaneously** for the relations it carries. Also, read literally, the last conflict graph on p. 226 can have a loop. Take $`T_1(u,v)`$ and $`T_2(v,u)`$ alone on two distinct elements. Both relations are genuine successors. The two-step walk from $u$ to itself precludes the stated proper colouring if it imposes disequality on every such walk. The switch needing that precaution uses an edge private to one relation. Excluding the reverse edge in the conflict test suffices there. This issue concerns the wording of the sketch and does not refute the finite decision theorem.

The following independent reconstruction gives the necessary size equivalence without relying on the sketch's unspecified encoding or its complexity bounds. It retains the two repairs from Lemma 9. The extra details are how to express simultaneous tree witnesses, how to guard the colouring, and why the witnesses survive iteration.

## Ordinary sentence for the branching case

Work on a nonempty finite carrier with one or two distinguished parent-to-child predicates $`T_i`$ and arbitrary additional unary and binary symbols. In a genuine forest each vertex has at most one parent and no directed cycle. In the ordinary sentence enforce at most one parent, no loops and no opposite pair for each $`T_i`$. There is no bound on children or number of roots. Call a vertex **rooted** for a relation when iterating the parent map reaches a vertex with no parent. Each unrooted vertex reaches a unique cycle by iteration.

Use the quantified bits and $`W_q`$ witnesses from [step 1](paths.md) for the input, with thresholds $`k_q`$. Here change the definition of messages to

```math
M(x,y)=(x\ne y)\land
\left(\bigvee_i T_i(y,x)\lor\bigvee_q W_q(x,y)\right),
\qquad D=2+\sum_q k_q,\qquad X=3D+2.
```

Every vertex sends at most $D$ messages. Silence still means no message in either direction and excludes all distinguished edges. Use the following decorations before recording full types.

* **Pairs with messages both ways.** Use the colouring condition of [step 2](paths.md) with $R(x,y)=M(x,y)\land M(y,x)$. There are at most $`D^2`$ outgoing conflicts per vertex, so $`2D^2+1`$ colours suffice. Two disjoint pairs of equal type with messages both ways then have silent cross pairs.
* **Mixed parent relations.** For each ordered pair of different indices $i,j$, forbid $u,a$ of the same second colour whenever

```math
T_i(u,v)\land\neg T_j(v,u)\land T_j(v,a).
```

Here $`a\ne u`$ follows from the guard. For each $a$ there is at most one choice of $v$ and then at most one of $u$ per ordered choice of indices. Direct the conflict from $a$ to $u$. Outdegree is at most two, so a second colouring with five colours exists by the same deletion argument. For two-name syntax, record for each second colour $c$ the unary bit

```math
H_{ijc}(x)\ \leftrightarrow
\exists y\,(T_i(y,x)\land\neg T_j(x,y)\land c(y)).
```

Then impose $`H_{ijc}(x)\land T_j(x,y)\to\neg c(y)`$ universally. The defining bit is determined by outgoing message types at $x$. The last implication is a universal diagram test.

Form full base types including these decorations and diagonal facts, before any new marks below. Require two conditions.

1. For every one-vertex type occurring $m$ times, at least $`\min(m,X)`$ vertices of that type are rooted for **all** distinguished relations at once.
2. For every realized ordered pair type carrying a distinguished edge, some **one pair** of that type has both endpoints rooted in every relation carried by the type.

Here is an explicit implementation in ordinary $`C^2`$. To certify one chosen vertex as rooted for $T$, guess a fresh unary set $L$ containing it, predecessor-closed under $T$, with at most one marked child at each vertex and no marked child at the chosen vertex. A genuine ancestor path works. Conversely the chain of parents from that vertex stays in $L$. A repeat would either put the terminal vertex on a cycle or force two different marked children at the place the chain leaves a cycle. Thus the chain terminates at an actual root. In contrast, a single cut crossing on a branch could occur below a cycle.

For each one-vertex type and $`1\le k\le X`$, conditionally on at least $k$ realizations, require $k$ pairwise disjoint unary singleton marks of this type and individual certificates for each mark and each relation. For a realized pair type use two endpoint singletons, their full type on the ordered pair and individual certificates for the carried relations. Each test is a two-name formula. Use distinct new predicates per request, with no disjointness across requests. The predicates are outside the base types. This is a finite construction. A genuine finite forest model expands on its own vertices, proving the forward direction.

## Returning from an ordinary model

Discard the certificate predicates. Keep the two existence conditions as invariants. Also preserve every unary and diagonal fact, the realized pair types and, at each vertex, the multiset of full ordered types of its outgoing messages. These preserve both colour conditions, all witness requirements and all parent bounds.

Choose a directed cycle in $`T_i`$. Take an edge $`u\to v`$ private to this relation if possible. Otherwise its entire undirected cycle occurs in the other relation. Each cycle vertex must receive exactly one of its two incident cycle edges there, since there are as many edges as vertices and at most one parent each. Thus the cycle is shared coherently, in either orientation. Let $`\tau`$ be the type of $`(u,v)`$. In all cases $M(v,u)$ holds.

**Two-way messages.** If $M(u,v)$ holds, use condition 2 to pick a pair $`(a,b)`$ of type $`\tau`$ rooted for all carried relations. Use the four-pair switch in [step 4](paths.md). Its cross pairs are silent. In each affected forest break the cycle, insert its opened chain in place of the selected tree edge, and keep every attached subtree in place. For opposite orientation exchange the roles of the two ends in that relation. No rooted vertex ceases to be rooted. The two new occurrences of the moved type are rooted on all its carried relations. Any relation absent from the type stays fixed.

**One-way message.** If $M(u,v)$ fails, any shared cycle has the same orientation, since a reverse edge would be a message from $u$. Both $u$ and $v$ are unrooted for at least one relation. By condition 1, each of their one-vertex types has at least $X$ jointly rooted representatives. We can choose jointly rooted $a,b$ of the types of $u,v$ respectively, with $`a\ne b`$, $`\neg M(v,a)`$ and $`(a,b)`$ silent. Indeed, excluding recipients from $v$ removes at most $D$ candidates for $a$. Take $`r=2D+2`$ remaining candidates on each side. Even if the sets overlap, at most $`r+2rD\lt r^2`$ ordered choices are diagonal or linked by a message.

There is no distinguished edge on $`(a,v)`$. A direction into $v$ from $a$ would contradict $`\neg M(v,a)`$. A direction from $v$ to $a$ in a carried relation would make $a$ unrooted. In the private case $`T_j(v,a)`$ for the other relation is ruled out by the guarded colour condition, since $a,u$ agree in colour. Still, $M(a,v)$ may hold through an ordinary witness.

Let $`\gamma,\delta`$ be the old types of $`(a,v),(a,b)`$, respectively. Reassign the types and their converses as follows.

| Pair | Old | New |
|---|---|---|
| $`(u,v)`$ | $`\tau`$ | $`\delta`$ |
| $`(a,v)`$ | $`\gamma`$ | $`\tau`$ |
| $`(a,b)`$ | $`\delta`$ | $`\gamma`$ |

Vertex $v$ now sends to $a$ what it sent to $u$. Any message from $a$ to $v$ goes instead to $b$ with the same type. Vertices $u,b$ send nothing on the affected pairs before or after. All endpoint types agree as required. In each carried forest the cycle edge is replaced by an edge from a rooted parent $a$ to $v$, making the whole cycle rooted. No other forest changes.

In both cases condition 1 persists by monotonicity of rootedness. For condition 2 only the removed distinguished type and its inverse could lose their previous witnesses, and replacements are simultaneously rooted where needed. Repeating decreases the number of cycles strictly. The final structure satisfies the original sentence by the witness induction in [step 1](paths.md). All changes were on the same domain.

Consequently the ordinary spectrum theorem applies also to this reconstructed finite forest reduction. This is a deduction about cardinalities. No running-time analysis of the published nondeterministic procedure, preservation of a prescribed ordinary graph, or claim about a third independent forest is required.

## Adverse tests

[Rooted.lean](Rooted.lean) proves both directions of the terminal certificate. Soundness assumes a finite list covering the carrier. Completeness assumes a unique parent when one exists. [branch.py](branch.py) checks the certificate against independent reachability for every permitted parent table up to five vertices, and checks the mixed-parent conflicts on all pairs through four vertices. It exercises the three-pair switch on twelve branching examples with simultaneous type representatives, including changes that move a one-way witness.

A local test for the guard uses a first-relation cycle $`0\to1\to2\to0`$ and a second-relation path $`1\to3\to4\to5`$. Set $`(u,v,a,b)=(0,1,3,5)`$. With messages just to parents, $v$ sends nothing to $a$ and $`(a,b)`$ is silent. If the other colour check is omitted and endpoint types are allowed to agree, the proposed transfer from $`(a,v)`$ to $`(a,b)`$ moves $`1\to3`$ to $`5\to3`$, producing a second-relation cycle. The guarded colouring forces distinct colours at $3$ and $0$. This tests the local move in isolation. The six vertices alone are not offered as a model of the entire system of multiplicity requirements.
