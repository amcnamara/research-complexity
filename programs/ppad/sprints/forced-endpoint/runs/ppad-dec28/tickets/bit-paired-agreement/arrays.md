# Actual prints with many pairs

## From a rectangular matching to locality two

Use $n=2^d$ and names $v=(c,a,p,i)$ with three single bits and a $d$-bit index. In a first control put

```math
S(v)=(1,a,1,i),\qquad P(v)=(a,a,0,ai).
```

The product masks each bit by $a$. These are full tables of locality at most two. The equality $P(S(v))=v$ says $c=a$, $p=0$ and $i=ai$. Hence the only edges are

```math
s\to T_*=(1,0,1,0^d),\qquad
A_i=(1,1,0,i)\to T_i=(1,1,1,i).
```

All answers are red. Changing both colour outputs to zero gives all blue and changing only the predecessor colour output to zero gives mixed. The role labels in the display then use the corresponding updated colours. These are specializations of the independent edge construction in [the parent limits](../bit-growing-choice/limits.md#many-independent-choices-on-a-short-print).

To include arbitrary data $x$, append one coordinate $z_j$ per bit. Set $P_{z_j}=0$ and $S_{z_j}=x_j z_j$ with the indicated unary argument retained. Every mutual tail has these coordinates zero by $P$ and then so does every head by $S$. Formulae, source and answers are unchanged up to zero padding. The payload can be read from the printed unary tables. This costs the whole increase to $`N_2(d+3+|x|)`$ and the gates to produce or evaluate any helper on it. In particular the family can carry an ordinary circuit description or the input to a fixed verifier.

A matching of rows $i$ to columns $`j\in\{*,0,\ldots,n-1\}`$ is now a matching of the sources $A_i$ to sinks $T_j$. Uncovered rows and columns are exactly the prescribed survivors. Conversely, given **any** input on $d$ bits and a matching of its other sources and sinks specified by a pair test, take rows and columns indexed by the old vertices and one additional column $`*`$. Match the zero row to $`*`$. Use the supplied relation on rows from $A$ and columns from $T$. For every old mutual edge $x\to y$ use row $y$ and column $x$. Match an isolate to itself.

The latter two rules biject the nonsource vertices, with isolates included and all genuine sources excluded, to the nonsink vertices. In fact each incident row here has its unique incoming edge, and each incident column its unique outgoing edge. The rows and columns still uncovered are precisely the unmatched members of $A$ and $T$. Loops use the edge rule. All checks need only the original proposals, role tests and the pair predicate. If two partner maps are available the same construction works in both directions. Carrying the original print as the payload above suffices. The correspondence concerns **prescribed survivors**. The simple printed array itself always has a trivial answer $`T_*`$.

## Exponential supply without a list

For fixed $d$ use a cyclic shift of the $n$ indices in the pairing, matching $T_i$ to $A_{i+1\bmod n}$. Addition and subtraction by one need linear-size gates. One may also leave any $k$ specified by a comparison with an initial segment unpaired on both ends of these matches. Then $2k+1$ answers remain including $`T_*`$. A complete shift closes the detached paths into one cycle. The identity closes each into a two-cycle. Moving the partner of $T_j$ to $`T_*`$ leaves $T_j$ instead. The print has width $d+3$, and listing all matched pairs would require at least $2^d$ entries. The [direct splice](wires.md#explicit-partners) handles all these cases, including the mixed-colour variant.

For a version retaining an arbitrary small-count core take a width-$d$ print and place it in the zero-tag sector of a circuit graph. Use zero auxiliary fields there. On the other tag put $2^d$ disjoint lanes indexed by $i$, each with a $d$-bit counter. Include the edges incrementing the counter from zero through $2^d-1$, with no wrap. Use self on all free ports and loop unused encodings. A label circuit uses the old colour in the core and any supplied bit on the lanes. Thus the original core can have either common colour or be mixed. When preservation of a common colour is desired, restrict to cores of that lane colour. Alternatively use any label circuit known to agree there. The assignment of a common lane colour does not require discovering the answer on arbitrary cores.

Compile the whole graph to locality two using [the projection and its encoding](../bit-agreement/two.md#colour-costs-and-publication-scope) and append the original core print and lane parameters as the inert payload above. Use a fixed padded template per $d$. Count all bits. For a single lane-colour parameter this gives width $O(d\log(d+1))$ at fixed core locality and physical answer count $t_{\rm core}+2^{d+1}$. On this family a circuit reads the payload, projects each presented endpoint to the underlying fields and for a lane end forms the canonical opposite endpoint in the shifted lane using the inverse shift at a source. Recomputing the compiler traces for one such field takes polynomial size. No core endpoint is proposed for matching. The direct splice retains just the core, even though tracing a lane takes exponentially many steps. For a logarithmic bound on $t_{\rm core}$ the transformed separator calls can use that numerical cap. This example illustrates the resource test. The known payload also lets a redesign work on the core directly.

## Why both caps occur

Use the first array with the identity pairing. All matched copies in [the local construction](wires.md#exact-number-of-answers) can use the transposition with zero. At $`T_*`$ use $b$-bit names and route every name $y$ starting with zero to the name obtained by setting that bit to one. Reject all other steps. Here $`C_{T_*}`$ is empty. The incoming names are zero and the entire upper half. The outgoing names form the lower half. There are $2^b-1$ answers, all projecting to $`T_*`$. The reverse of every retained step is just as cheap. Thus $r_X=1$ and $L_X=2^b-1$. The coordinate comparison on **these** prints needs coverage of that count. A different helper can use identity on nonzero names and need only one. The example imposes no lower bound on the optimal separator.

For an overfull test, join two sinks to one source. At the source direct zero to the first accepted code and use identity on nonzero rejected names. Leave the other accepted code without an input in the pre-reversal orientation. This realizes $d_v=2,D_v=1$ in (1). The direction reverses at the unique surviving name there. At the two sinks use the usual transpositions. The old graph $`0\to4,\,5\to6`$ on three bits is one such test.
