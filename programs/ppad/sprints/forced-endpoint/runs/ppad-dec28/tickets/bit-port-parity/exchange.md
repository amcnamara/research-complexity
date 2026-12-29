# Odd parity does not isolate an accepting name with few probes

Consider deterministic tests indexed by any finite set of names. Each test rejects or accepts with a bit. Names, advice depending only on size and computation between probes are free. Charge **all** input-dependent observations for one name, including preprocessing, construction, verification and decoding. Allow adaptive probes. The public data are dimensions, the supplied address and the parity. Require at least one acceptance on every promised input, unanimity with the signed decision, and at most $`\lambda`$ acceptances. No error or randomness is allowed. A proposed tagged circuit can use its words as names, evaluating activity and tag after the setup. No name needs to encode a port.

For $n\ge3$ use the [two-row grids](layout.md) with $S=144n$ and fixed odd parity. If each test uses at most $q$ vertex label probes then

```math
\lambda=1\implies 6q\ge n+2,\qquad \lambda=2\implies 12q\ge n+5 .
```

The same holds with every full triangle's [southwest colour fixed](result.md#literal-colours-and-scale). This is order $S$, matched in order by scanning the supplied box perimeter and accepting a single fixed name with the resulting vote. At most three names cost only two probes per name on the odd branch, by guessing one port. With the exact count given even a unique name costs at most six probes. The gap is between **verification** costs inclusive of setup, without charging for finding a name.

## Exchange among several controls

The [earlier exchange](https://github.com/amcnamara/research-complexity/blob/a72bd885742e10158e39bded149d72661afc0115/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-to-one/exchange.md#proof) compares two controls after one deletion in a directed graph. Here all controls and deletions are promised, with the slots coupled to the missing rows. We use several simultaneous deletions, a separate inverse table and a red extension that changes just one entry. The counting argument will also apply to printed encodings.

Take the two tables from [the layout](layout.md#two-tables-and-three-cases), now allowing $h$ deleted positive images, $1\le h\le n-1$. The grids use $h=2$. In the general argument use the table decision alone. A probe gets an entire entry $F(i)$ or $P(j)$. Use the following three assumptions.

* Every blue permutation control has at least one accepting blue name.
* No red control has an accepting blue name.
* Every blue deletion has at most $`\lambda`$ accepting blue names.

If each control test uses at most $r$ distinct entries, then $r\ge1$ and

```math
(h+1-\lambda)(n-1)\ \le\ h(h+1)(r-1). \qquad (1)
```

In particular the bound needs neither totality off promise nor a restriction on what the tests do on malformed tables.

**Marking the missing row.** Write a permutation as a map $f$ from columns to rows, so $F(f(j))=j$ and $P(j)=f(j)$ for $j\ne0$. Every accepting blue test on this control must read $F(f(0))$. Otherwise changing this one entry to the exit value $n$ gives a red control with the same complete adaptive transcript. Choose one such accepting name per control just for counting. Its probes touch at most $r-1$ ordinary columns, charging a column $j$ when $F(f(j))$ or $P(j)$ was read.

**Deletion.** Arrange the $m=n-1$ ordinary columns in a cycle. For each start $i$ let $J_i$ consist of the next $h$ columns including $i$. Every ordinary column appears in exactly $h$ such blocks, including when the whole cycle is used. For each $f,i$ consider $h+1$ controls indexed by $j$ in $`\{0\}\cup J_i`$. Their maps from columns to rows are

```math
g_j=f\circ(0\ j)
```

with the identity for $j=0$. Deleting the images in $J_i$ on any of these controls gives **the same table pair**. All rows $f(j)$ for these indices map to zero and exactly the ordinary columns of $J_i$ lose their preimages. The missing row on control $`g_j`$ was $f(j)$.

**Replay.** Call a chosen test surviving when it touched no ordinary column in $J_i$ on its own control. Every changed entry was then unread. The entire test, including any construction and decoding, replays on the deletion, by induction over its adaptive queries. Among the $h+1$ distinguished rows it reads precisely $F(f(j))$ on the forward side. For $`j'\ne j`$ the row $`f(j')`$ had a positive image in $J_i$ before deletion. A single name cannot survive from two different controls of this group. On the same deleted input it would have to make both different deterministic runs. Thus each fixed $f,i$ has at most $`\lambda`$ survivors.

**Counting.** For fixed start and fixed offset of the swap (or no swap), $`f\mapsto g_j`$ permutes all $n!$ controls. Count all $`n!\,m(h+1)`$ trials by the control on which the test began. For each control and offset the chosen test is fixed across starts. Each of the at most $r-1$ touched columns eliminates at most $h$ starts. The number lost is at most $`n!(h+1)h(r-1)`$. The number surviving is at most $`n!\,m\lambda`$ by replay. Adding and cancelling proves (1). No independence of the test and the permutation is assumed.

A label probe uses at most two entries, so put $r=2q$ and $h=2$ to get both displayed bounds. There really are three available tags in the hard case. The mechanism producing the third uses two extra positive and two extra negative lower faces in one box. The exterior unit and all lower row observations are already part of the experiment.

## The two requirements in the access model

For these comparisons give access to whole graph proposal pairs or whole activity and tag pairs. Allow arbitrary oracle proposals with the same mutual-edge and known-source rules. No locality or short printed syntax is presumed.

**A graph alone need not admit three tagged names cheaply.** Use the tables with $h=3$ and $n\ge4$, independent of the grid. Put blue vertices $s=0$, $`A_i`$ for all rows and $`B_j`$ for ordinary columns in one half of a binary vertex set. Put red vertices $`C_i`$ in the other half. Choose the smallest power of two with at least $2n$ slots per half. Use mutual edges

```math
s\to A_0,\qquad B_j\to A_j,\qquad
A_i\to B_{F(i)}\ \ (0\lt F(i)\lt n),\qquad A_i\to C_i\ \ (F(i)=n).
```

Unused vertices loop. Missing proposals are self. The source has a fixed nontrivial outgoing edge and no incoming edge. A proposal pair uses at most one table probe, $F(i)$ for $`A_i,C_i`$ or $P(j)$ for $`B_j`$. On a blue control the other endpoint is the one missing row. On a red control only the exit is an answer. On a blue deletion there are four missing rows and three missing columns, all blue. Thus all cases satisfy the common bit promise. By (1) a three-name representation costs $12r\ge n+11$ for one test including setup. This is a separate graph experiment. It never puts four ports in a box of the geometric family.

**A tagged table alone need not supply the graph cheaply.** Let there be $M$ potential words. Even inputs with just one active word of arbitrary tag must map to source-valid graphs with the correct bit on every answer. Count $u$ table reads for setup including output width, $v$ per output proposal pair and $w$ for decoding any one answer. Then

```math
u+4v+w\ \ge\ M .
```

Otherwise simulate on the all-inactive table, with bounded procedures extended arbitrarily on invalid inputs. Any failure to deliver a valid width or the required source would persist on an untouched singleton, since source validity takes at most two proposal pairs. On a valid graph there exists another endpoint by finiteness. Fix any such endpoint without charging to discover it. Its endpoint test and decoded bit depend on setup, at most four proposal pairs and the decoder. Freeze these transcripts on the blank table and set an unobserved word active with the opposite tag. The same answer survives with the wrong decoded bit. A premature failure to return one of these replies also persists on an untouched singleton. This contradiction does not impose agreement on the blank graph.

Thus the two requirements have independent force under bounded access. These two comparisons also explain the choice of the joint decision. Neither comparison separates ordinary polynomial-time reductions on printed descriptions.

## A single Boolean oracle

There is one oracle relative to which even two names fail for a unary total language with both descriptions, allowing ordinary polynomial-size **oracle circuits** for the graph and grid. No constant-locality simulation of an oracle gate is assumed.

For every $k\ge2$ reserve disjoint blocks for the bits of one valid table pair on $`n=2^k`$ rows at $h=2$. Use an injective fixed-length format within each block, for instance $1^k0$ followed by one table selector, $k$ index bits and $k$ output-position bits. Fix unused bits to zero. Include $1^k$ in the language exactly for a red control. Reject all other strings outside these lengths and the unary form. The graph just given at $h=2$ works. The grid of [the layout](layout.md) has polynomial-size oracle labeling circuitry in $k$, with fixed supplied data. A tagged word is a row with $F(i)=0$ or $n$, tagged by the exit test. Red has one, blue has one or three. For other inputs use fixed no instances. In particular membership even has a unique accepting witness on the yes side.

Enumerate clocked nondeterministic polynomial-time oracle machines for the **complement**, with binary choices and canonical padding of unused choices. At the stage of a machine choose a fresh $k$ so the block is beyond every previously fixed query length and $`n+5`$ exceeds six times its clock on $1^k$. Fix every other still unset block reachable within the clock to a default blue control, and fix unrelated bits to zero. For each possible choice string its run becomes a deterministic test on this one block, with at most the clock in whole-entry probes. A correct complement machine of ambiguity at most two would give at least one acceptance on every blue permutation, none on red and at most two on the deletions. Equation (1) forbids this. Fix a valid failing block and freeze through every reachable query length and this block. Extend unused blocks by defaults. Later stages preserve the failure on all branches.

Consequently in this oracle world the complement has no verifier of ambiguity at most two, even though both sides have the stated one-or-three descriptions and the same bit has an oracle graph. A polynomial-time transformation to a unique or two-name tagged description could be followed by guessing a blue active word, contradicting the construction. This consequence concerns relativized verification. The [printed experiment](printed.md) instead counts ordinary input bits.

## Formal scope

[Exchange.lean](Exchange.lean) proves the finite count, also with equally sized encoding sets. Its $I$ indexes ordinary columns and starts, $F$ controls, $E$ encodings and $R$ row identities. The shifts are cyclic translations by each offset. For each start and swap index the change of control is a permutation. Give each control and encoding a touched set of size at most $u=r-1$. At a deletion index the slots are the ranks of the at most $`\lambda`$ accepting blue names on an encoding. The replay hypothesis asks that on every untouched block some slot of some deletion encoding identifies the unique distinguished row queried and recovers the control encoding given the swap index. For whole entries $E$ is a singleton. For individual bits see [the encoding argument](printed.md#transport-of-an-accepting-run).

The proof bounds lost starts by a union of inverse images and covers every remaining trial by decoding one occupied slot. It proves $`(h+1)m\le\lambda m+(h+1)hu`$. Instantiation of the shifts, permutations, tests and replay, geometric inputs and the oracle diagonalization are by hand. There is no reliance on a verified implementation of the complete reduction.
