# A sufficient condition on successful proof graphs with unrestricted reads

Use the [common experiment](merge.md#common-experiment), including the requirement of a common covered fraction at all histories used there. This argument needs **no bounds on the number of read occurrences**, even at the earlier doubles. The restriction here is on the graph supporting a successful computation with the actual NOT outputs substituted.

## Graph condition and consequence

At a covered base and history take a [joint high certificate](merge.md#a-certificate-that-can-be-combined). Keep the used gates, leaves, dependency edges of the proofs, and the virtual AND. Use **one vertex per physical producer**, including each raw input. An OR may keep more than one successful edge. Repeated uses of the same wire can have different justifications. After identifying those vertices, take the union of the edges. Every dependency is still earlier in the physical order. Ignore directions for treewidth. This graph depends on the input, the selected proofs and the substitutions. A tree made by copying every occurrence does not give a decomposition of this graph.

Assume this graph has treewidth at most $w$ with $w$ at most polylogarithmic in $P$. In a tree decomposition each vertex occurs in a nonempty connected set of bags, each edge has its endpoints together in some bag, and here bags have size at most $w+1$. No decomposition of the entire deciding circuit is required. For any one untouched copy the proof below supplies a cut with $O(w+1)$ crossing names. Thus under the hypotheses for (1) in [the change bound](merge.md#change-bound), including $`D=H+1\le\lfloor P^{1/16}\rfloor`$, we obtain

```math
 g+1=O_{a,b}\left((w+1)(H+1)\right).
 \qquad (4)
```

If bags are drawn from a fixed list of at most $`P^c`$ possible bags of physical and virtual names, for fixed $c$, the stronger estimate is

```math
 g+1=O_{a,b,c}\left((1+w/\ell)(H+1)\right),
 \qquad \ell=\log_2 P.
 \qquad (5)
```

A sufficient list is obtained by restricting one supplied decomposition of a common graph containing all the proofs, with polynomially many bags. In that case use the original bag as a superset when listing possible names. A polynomial list of boundary bags alone also suffices. Width can be checked after discarding unused gates, as long as the actual obligations and shared names are preserved.

## A matching list for small subsets

Use $`m'=\lfloor n^{11/15}/64\rfloor`$ instead of $m$ in the producer theorem. Its counting proof is unchanged because for polylogarithmic $k$,

```math
 \frac{m'}{k\sqrt n}\ge P^{1/20}
```

eventually, since $`(11/15-1/2)/4=7/120\gt1/20`$. One can include both the following list and the [list for short proofs](extraction.md) in a common placement.

There exist $64$ perfect matchings such that every set $S$ of $u$ ordinary positions with $`1\le u\le n/4096`$ has at least $u/4$ edges to its complement in some matching. To see this, a failure in one random matching implies more than $3u/8$ internal edges. Put $`h=\lceil u/4\rceil`$. When $`2h\gt u`$ failure is impossible. Otherwise a union over $2h$ chosen vertices and their pairings bounds the failure probability by

```math
 2^u(2u/n)^h\le(u/n)^{u/8}.
```

Indeed the pairings number at most $`u^h`$, and each prescribed matching on them has probability at most $`(2/n)^h`$. Raise the estimate to the 64th power. With at most $`(\mathrm e n/u)^u`$ choices at size $u$ the union bound over sizes is below one.

## Finding a piece that avoids every old demand

Mark each of the $n$ ordinary positions in the untouched copy at the vertex for its enabled tuple. There is only one such tuple. If it is absent from the proof graph, adjoin an isolated marked vertex with a singleton bag. Also mark as forbidden each vertex that is an extra port of the history. There are at most $6kD$ such vertices, regardless of how often each is used. No fresh position is forbidden.

Use a rooted binary tree of bags with one separate leaf for each mark, placed at a bag containing the vertex. To achieve this, duplicate a containing bag as a new leaf for each mark, and replace high branching by a binary tree of copies of the branching bag. This preserves the decomposition and does not require new bag types. A mark is counted just at its own leaf.

Cut the bag tree into pieces. Repeatedly detach a deepest remaining subtree with at least $8m'$ fresh marks, ignoring detached parts. Every detached piece contains between $8m'$ and $16m'$ fresh marks, with the upper inequality strict. The root remainder has fewer than $8m'$. Allow an empty remainder as an extra root. Contracting pieces gives a tree with at least $n/(16m')$ nodes. At least half have degree at most three by the degree sum. All but at most $6kD$ pieces avoid the forbidden marks. Since

```math
 n/(16m')=\Omega(P^{1/15}),\qquad
 6kD=O(k P^{1/16}),
```

and $k$ is polylogarithmic, there is a non-remainder piece with degree at most three and no forbidden marks for every sufficiently large order.

For each of its boundary edges take the bag at the inside end, and let $B$ be the union of these at most three bags. Color a graph vertex blue if **all** its bags lie inside this piece and it is outside $B$. Color every other vertex red. In particular forbidden vertices are red. Every red vertex occurring inside the piece belongs to $B$, by connectedness of the bags containing it.

At least $`8m'-3(w+1)\ge4m'`$ fresh marks are blue. All blue marks are in the piece, so there are fewer than $`16m'\le n/4096`$ eventually. Apply the matching property to the set of blue positions. All occurrences of an enabled tuple have its one color, and an omitted occurrence imposes no condition. This gives at least $m'$ split edges. The argument still works if every ordinary position was omitted.

## Price of the cut

Every edge with colors different has its red endpoint in $B$ since a bag containing the blue vertex must be inside the piece. When the red endpoint supplies the wire its name is in $B$. When it consumes the wire, the crossing name is one of its at most two physical children. This statement includes the virtual binary join, whose slots are fixed once the certified zero indices are fixed. Hence the number of directed names needed is at most $`3|B|\le9(w+1)`$. Apply the producer theorem with $`\lambda=O_a(w+1)`$.

With a prescribed bag list, at most $`(1+P^c)^3`$ choices of boundary bags suffice, allowing unused slots. Each gives a known alphabet of at most $9(w+1)$ possible names, including all children of the indicated nodes. Two subsets and one root color suffice. Thus $`\lambda=O_c(1+w/\ell)`$, giving (5). These counts pay for a list of possible certificates in the counting argument. The underlying physical gate charge continues to be for the single deciding circuit.

This graph condition can allow arbitrarily long unfolded certificates. For instance, starting from any high wire, a chain of ANDs each using the preceding output twice multiplies unfolded visits by two per layer and adds a path in the undirected graph. Its elimination by simplification also illustrates why read counts cannot be inferred from the physical gate total. The width assertion is a sufficient condition on chosen proofs, with no claim that simplification of an arbitrary correct implementation will supply them.
