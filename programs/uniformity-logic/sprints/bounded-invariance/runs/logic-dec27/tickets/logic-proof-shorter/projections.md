# Realizing many singleton evaluations on one graph

Let $`W_\theta(n,k)`$ mean that on one labelled simple undirected graph of size $`n\ge1`$ at least $k$ vertices give true and at least $k$ give false when the unary predicate $F$ names that vertex. The sentence $`\theta`$ uses only equality, adjacency and $F$, with two reusable names and ordinary first-order quantification. We will vary $k$ independently of the size. At $k=0$ every positive size works. Fix $`k\ge1`$ below.

**Goal of this step.** Given a small set of tables, check in deterministic time $`2^{O_\theta(k)}`$ whether they yield witnesses at all sufficiently large sizes. The tables can always be extracted from any sufficiently large witness at this count. Finding good tables quickly is a separate question handled by [homogeneous selection](ramsey.md).

## Local checks

Select $s=2k$ distinct roots, one true and one false for each position $`1,\ldots,k`$. A view $i$ consists of a position and a sign. In its evaluation $F$ names just its root. Rewrite universals by negation and existential quantification. Let $`q\ge1`$ count the quantified occurrences, using a dummy false slot if needed. Write

```math
 \Gamma=\{0,1\}^{q+1},\qquad g=|\Gamma|,\qquad u=sq.
```

Each vertex has a word $`w\in\Gamma^s`$. Its letter at view $i$ gives membership in that singleton and a bit for each quantified occurrence. Such an occurrence has at most one free name. Its bit means truth with the free name at the vertex, or truth everywhere for a closed occurrence. Each view must have exactly one flag, and no vertex may have two.

For an existential occurrence at a source vertex, consider a proposed witness at a target. Read the matrix using the two local letters at this view, equality and the edge bit. Read a proper maximal quantified subformula at its free argument, or at the source for a closed test. For a closed outer occurrence the source is just a dummy argument. These finite tests are obtained directly from the syntax. At every point require the outer Boolean answer in each view to have its prescribed sign. Check dummy bits separately.

* The obligations at a word are its true quantified slots, indexed by view and occurrence. A pair **covers** each such obligation whose test succeeds on that pair.
* At every diagonal check that no false slot succeeds using equality true and adjacency false. Record which obligations are already covered there.
* For **distinct** points of words $w,v$, let $`L_i(w_i,v_i)\subseteq\{0,1\}`$ be the bits on which no false slot succeeds in view $i$ in either direction. Require the actual bit to belong to
```math
 L(w,v)=\bigcap_i L_i(w_i,v_i).
```
This includes distinct points of the same word. On a legal pair its coverage can differ in the two directions. Require every true slot at every source to be covered somewhere.

These checks imply the intended meaning of every bit by induction on quantified subformulas, including the replicated closed tests. In particular all closed copies then agree. Conversely every genuine choice of roots yields such a labelling. This is the [marked evaluation argument](../logic-synth-minority/small.md#a-small-model-with-all-obligations-paid-for) at `6c14778e0aa70738424b09380870198b53a5283f`, with an explicit letter for each view.

## What to retain from the graph

For ordered views $i,j$ (possibly equal) and letters $a,b$, record
```math
 m_{ij}(a,b)=\min\big(2,\ |\{x:w_i(x)=a,\ w_j(x)=b\}|\big).
```

If the answer is one, call $`(i,j,a,b)`$ a slot for that unique point. Record its letter at each view $l$, and for every two defined slots record whether their points coincide and the edge bit. Use a fixed dummy entry for undefined arguments. The exceptional set $C$ consists of the points named by slots, identifying aliases. We have

```math
 |C|\le D=s^2g^2 .
```

Every root belongs to $C$ by using its own view twice. For candidate tables check consistent identification, words, flags and simple edges on $C$, the outer and diagonal conditions and legality of every pair in $C$. In particular the aliases must form an equivalence relation on the defined slots, give the defining letters, and give well-defined edges on the quotient with a false diagonal.

Form a list $S_0$ of **all** unflagged words passing the outer and diagonal tests such that
```math
 m_{ij}(w_i,w_j)=2\qquad\text{for all }i,j .
```
Every point outside $C$ in the original has a word here. Many words on this list may never have occurred as whole words.

**Compatibility lemma.** For genuine tables, every word $w$ of $S_0$ can coexist at a distinct point with every word $v$ of $S_0$ or $C$ as far as all pair prohibitions are concerned. This includes $w=v$ in $S_0$.

Indeed, for each $i,j$ find an original point with the two letters of $v$, then a *different* one with the two letters of $w$. The latter has at least two choices. Their bit belongs to both $`L_i(w_i,v_i)`$ and $`L_j(w_j,v_j)`$. If the full intersection were empty, one view would forbid zero and another would forbid one. They could be the same view. This contradicts the two-view test. Hence $`L(w,v)`$ is nonempty. The two old vertices can depend on the views.

For arbitrary candidate tables **check** these intersections directly for all listed pairs and reject on failure. No later step assumes the tables really came from a graph. In particular the output graph need not reproduce the reported multiplicities. They were used to select safe words. The special role of two evaluations is compatibility, extending the [copy test](../logic-proof-prescribed/tail.md#a-quadratic-bound-for-potentially-unsafe-copies) at `eaa4402520b36eeb742822d662dc4bb589f2e7fb`. Two projections alone do not supply the witnesses for the positive slots.

## Choose an entire row at a time

For a set $`S\subseteq S_0`$ and $`w\in S`$, take the obligations at $w$ and remove

1. those covered by the diagonal,
2. each one coverable on a **distinct** point of some word $`v\in S`$ with some bit in $`L(w,v)`$.

Call the remaining set $`R_S(w)`$. Step 2 may use different targets and bits for different obligations, even when $v=w$. We will make enough separate copies. For the tests in this section only the incidence to $C$ is left to choose.

Say a row for $w$ is feasible relative to $S$ if it assigns one legal bit to every member of $C$ and together they cover $`R_S(w)`$. Also use a variant in which the bit to one specified member is prescribed. Intersect that member's choices with the requested singleton bit. To decide either version, start with only the empty mask and process the distinct members of $C$ once each. For each old mask and each permitted bit add to the next list the union of that mask with the subset of $`R_S(w)`$ covered by the new pair. Discard duplicates. The new list replaces the old one, even when it is empty. Induction gives exactly the possible unions after each prefix, so test for the full required mask. This includes the case of zero outstanding obligations. One still needs an admissible row. The list has at most $`2^u`$ entries. There is no enumeration over the $`2^{|C|}`$ complete bit strings.

Prune $S_0$ by repeatedly deleting words having no feasible row relative to the current set. Stop when stable and call the surviving set $S$. Require $S$ nonempty for this test of large sizes. Finally, for each obligation at a member $`c\in C`$ still uncovered by the diagonal and the prescribed edges inside $C$, require some $`w\in S`$ and some bit that

* covers that obligation **at $c$** on the pair with $w$, and
* admits a feasible row for $w$ relative to $S$ with that bit prescribed at $c$.

Check each such obligation separately, recording a possible choice. A new copy can be supplied specifically for it. This avoids requiring that one row serve every exceptional source at once.

**No real support is lost.** Suppose the tables come from a graph with a point outside $C$. Let $T$ be the set of original words outside $C$. If $`T\subseteq S'`$ during deletion, for each word of $T$ take any original representative. Every positive test was witnessed on its diagonal, at some other point outside $C$ or on its single actual row to $C$. Hence its row is feasible for $S'$. Induction gives $`T\subseteq S`$. For each remaining request at $c$, choose its actual outside witness. That witness's actual row passes even with the incidence to $c$ fixed. Thus the final tests all succeed.

## Building the witnessing graph

Define the size envelope
```math
 H_\theta(k)=(1+u)D+3u g^s .
```

Keep $C$ with its chosen edges. Supply at most $`u|C|`$ dedicated points, one for each remaining exceptional request, with its chosen word and prescribed feasible row. For every word in $S$ create three pools of $u$ points of that word. Give each a feasible row to $C$. The total so far is at most $`H_\theta(k)`$. To reach any requested $`n\ge H_\theta(k)`$ add further points of any surviving word, each with a feasible row to $C$. These extra points and the dedicated points are outside the three pools.

Every source outside $C$ now has all obligations covered by its diagonal, its row or a possible distinct witness from $S$. For each outstanding slot choose a legal target word and bit from step 2. A source outside the pools requests from pool zero of the target word. A source in pool $j$ requests from pool $`(j+1)\bmod 3`$. Use the slot index among all $u$ slots as the index in the target pool.

No requested pair is diagonal. One source uses different points for different requests, and a target cannot request back. Edges to $C$ have already been fixed independently. On all unassigned pairs outside $C$ use any common legal bit, available by the compatibility test. The resulting graph satisfies the local checks, with exactly the intended singleton flags. Relabel its points bijectively onto the carrier. Extra unmarked starts have no effect on the lower bounds. Thus success gives $`W_\theta(n,k)`$ for **every** $`n\ge H_\theta(k)`$.

In the other direction any graph of size at least $`H_\theta(k)`$ has more than $D$ points. Applying the extraction and pruning proof to a witness gives successful tables. In fact more than $D$ points already suffice for extraction. It follows that
```math
 n\ge H_\theta(k)\quad\Longrightarrow\quad
 \big(W_\theta(n,k)\iff W_\theta(H_\theta(k),k)\big).
```
The earlier small-model theorem also implies stabilization with its own envelope. Here the additional conclusion is a fast verification procedure once the tables are supplied.

## Cost with the tables given

For fixed $`\theta`$, the slot tables have polynomial size in $k$. The list contains at most $`g^s`$ words and there are at most that many strict deletion rounds. Intersections, diagonal tests and coverage at a pair are polynomial in $k$ per fixed syntax. Even using full scans for row masks and for possible partners, including the variants for exceptional sources, the work takes a fixed polynomial in $`k,g^s,2^u`$ with syntax-dependent constants. Indices, counters and one mask each need $`O_\theta(k+1)`$ bits. The lists themselves, and even polynomially many sequential scans in their total size, fit $`2^{O_\theta(k)}`$ time on a deterministic tape machine. No guessed edge or certificate is free. The algorithm only needs a decision. The graph construction establishes soundness without running a simulation on an uncharged size.

Unrestricted enumeration of all these tables would still involve up to four independently varying view indices in an entry. The [next step](ramsey.md) explains why the procedure need only search a constant number of table descriptions per sentence, with a separate fallback when this search fails.

## Checked interfaces

[Projection.lean](Projection.lean) checks existence of one legal bit for two possibly unrealized words given a doubled and an occupied projection at every pair of coordinates. It also proves the row calculation by induction on lists of available coverage masks, and preservation of each genuinely supported row through any number of deletion rounds. The row lemma uses sets of requests as predicates. A mask is encoded by at most $u$ bits in the cost calculation. The [earlier routing check](../logic-check-minority/Clone.lean) at `8b81a570d56be7e7362b5385264ca1180d8f3c9c` covers the same three-pool indexing and exclusion of reciprocal requests. [Assembly.lean](Assembly.lean) now proves simultaneous realization of the outstanding requests in one simple graph under the [local hypotheses](controls.md#turning-local-choices-into-edges). Syntax, extraction and the finite population calculation remain hand arguments.
