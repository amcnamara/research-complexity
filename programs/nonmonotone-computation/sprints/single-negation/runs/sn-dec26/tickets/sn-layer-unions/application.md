# What the union lower bound says about a missed prime

Use the [sprint model](../../../../SPRINT.md#opening-independent-review). The exact union evaluator is sufficient for a repair. [The lower bound](lower.md) rules out a universal polynomial price for it, even as a local computation on actual child tables from a small increasing source. A small positive redesign of the output can avoid computing that bit everywhere.

## Two substitutions on the same input

The high cofactor of the single-NOT source replaces the NOT by one. An unfolded proof takes a tagged input of an OR and both ordered inputs of an AND. It ends at raw inputs and ones. Zero has no proof. A root proof passes if the positive guard $G$ is zero on its raw support. A proof is enabled if its support lies in the input. At each physical node the matrix records acceptance of proofs in all single-hole root contexts with all other occurrences independently filled. A prime is a nonempty row or column that is no union of strictly smaller members of its type, identifying duplicates.

At the missed column query of an AND, let the two children use columns. Write $`I(p),J(q)`$ for the lists of prime positions containing the respective proofs, identified with sets. Assume these patterns range over the two full $k$-layers, with $m$ positions per side, and that the pair classifier gives membership in the missed query from these patterns. Proofs can repeat a pattern. Fixing either proof in the query gives an actual context at the opposite child. Its column is a union of contained prime columns by finite descent. This is precisely the required slice property. In particular, when the patterns are the whole layer, one can use the classifier on any layer pair without imposing a further realizability test.

At a fixed raw input let $U,V$ be the enabled families. The two column tables give the words

```math
X=\bigcup_{p\in U} I(p),\qquad Y=\bigcup_{q\in V} J(q).
```

An enabled accepting pair forces $`F(X,Y)=1`$. Conversely suppose $`F(X,Y)=1`$, witnessed by layer sets $`a\subseteq X`$, $`b\subseteq Y`$ with $`K(a,b)=1`$.

1. At fixed $b$, a left position in $a$ witnesses the slice OR. It occurs in $X$, so choose $`p'\in U`$ containing that position. We have $`K(I(p'),b)=1`$.
2. At **this substituted pattern** $`I(p')`$ pick a right position in $b$ witnessing the right slice OR. It occurs in $Y$, giving $`q'\in V`$ with $`K(I(p'),J(q'))=1`$.

Neither family must contain a proof giving the original witness pattern. The two positions need not give a whole prime product. Empty families give zero since $`k\ge2`$. The reasoning uses no independence of the two enabled families. It applies when one child occurs in the other, the children coincide, or a gate is read many times. Both substituted proofs are enabled on the same word. The fixed exterior is part of the membership test and need not itself be enabled. This is the [two-step slice argument](https://github.com/amcnamara/research-complexity/blob/ef095a7fd949fa08b3545f4cdc909b8045f247a8/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pairs/repair.md#a-local-test-with-an-ordinary-circuit), also checked abstractly in [ProbeRepair.splice](https://github.com/amcnamara/research-complexity/blob/ef095a7fd949fa08b3545f4cdc909b8045f247a8/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pairs/ProbeRepair.lean).

For completeness, if a positive implementation of $F$ costs $t$, the whole increasing output has positive size at most

```math
B+1+B(w^2+w^3)+t . \qquad (11)
```

Here $B$ charges every binary gate including the guard, and at most one NOT is allowed. Use the [mixed tables](https://github.com/amcnamara/research-complexity/blob/ef095a7fd949fa08b3545f4cdc909b8045f247a8/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/transfer.md#building-the-tables-once) once per physical node at consistent width $w$. Rows require row children and store marks of prime rows with union equal to the union of enabled rows. Columns store existence of enabled proofs in prime columns. Leaves use their own values. Any actual context is answered by an OR of at most $w$ table bits. At an OR restrict to each tag, or lift tagged row representatives to their parent decompositions. At a row AND lift pairs of marked representatives and decompose their rows. Equality of row unions allows substitution in each actual context, first fixing the opposite proof, then fixing the chosen representative. At a column AND with a row child, conjoin each row mark with the opposite answer after fixing its representative. With two column children share the pairwise products for the passing prime queries and disjoin the indicated ones. These rules cost at most $`2w^2`$ at OR and $`w^2+w^3`$ at AND. Use $F$ once for the missed prime.

The root acceptance bit implies the output by monotonicity on the proof support. At a low guard all enabled proofs pass. OR the acceptance bit with the low cofactor at cost at most $`B+1`$. This gives (11). The result [in (1)](lower.md) concerns $t$ and cannot reverse this upper bound on output size.

## The hard query occurs at a forced miss

Use the observation relation (3) in [the construction](lower.md#two-full-layers-of-observations), **before padding**, and the same $m,k$. There is a small circuit with one NOT, consistent width $`w=m`$ and exactly one forced miss at this width. Its missed bit as a function of the raw data is precisely the hard $F$. Its total output admits a different small positive circuit.

Use two sets $X,Y$ of $m$ independent raw bits, a main tag $`s_0`$ and one fresh probe tag $`t_u`$ for each raw data bit $u$. The input count is $`4m+1`$. Let $L,R$ be the positive thresholds at $k$ on $X,Y$. Implement them by the prefix recurrence with a new raw bit conjoined to the preceding threshold of order one less, OR the preceding threshold of the same order. Use base one for order zero and zero for unattainable orders. Every proof of an output threshold chooses exactly $k$ different positions, and every such choice occurs. Write $`L_u`$ for the threshold on the side of $u$ and $`Z_u`$ for that side's data. Use the same physical children at the join and every probe.

```math
W=L\land R,\qquad
D_0=(s_0\land W)\lor\bigvee_u(t_u\land L_u).
```

From the ordinary classifier form positive circuits $`C_0,C_1`$ agreeing with rejection and acceptance on exact layer pairs. Compute both polarities per binary gate by De Morgan, with a NOT exchanging polarities. Replace each negative raw literal by the threshold at $k$ on the other positions of its own side. This is the correct complement at weight $k$. The cost is $`O(s+m^3)`$ even computing every omitted threshold separately. Nothing requires the classifier to be correct on heavier inputs. Put

```math
G=(s_0\land C_0)\lor\bigvee_u(t_u\land [|Z_u\setminus\{u\}|\ge k]).
```

A main proof passes exactly on $K$, while a probe passes precisely when the chosen set includes its indicated position. Write $T$ for the number of active tags. Use the positive circuit

```math
\begin{aligned}
A={}&([T\ge2]\land D_0)
 \lor (s_0\land W\land [|X|+|Y|\ge2k+1])\\[0pt]
 &{}\lor\bigvee_u(t_u\land L_u\land [|Z_u|\ge k+1]).
\end{aligned}
```

Make **private copies** of the binary gates of $`D_0,W,L,R`$ in this formula. The only shared inputs between these copies and the original producer are raw bits and constants. The source is

```math
f=(D_0\land\neg G)\lor(G\land A). \qquad (12)
```

It uses $`O(s+m^3)`$ binary gates including all thresholds, copies and guard work, plus one unary NOT. Since $`A\le D_0`$, the bit equals $`D_0`$ when multiple tags are active, and equals zero with no tag. With just the main tag, if both inputs reach threshold it equals $K$ on exact pairs and one on larger pairs. With just a probe, it equals zero below the corresponding threshold, the indicated bit at threshold and one above it. Hence the following positive circuit of size $`O(s+m^3)`$ is exact on the entire cube, proving monotonicity as well.

```math
A\lor (s_0\land W\land C_1)
  \lor\bigvee_u (t_u\land L_u\land x_u). \qquad (13)
```

Here $`x_u`$ denotes the raw bit at position $u$ on its own side. In particular the main query affects the output on the exact layers. The low cofactor can accept on large rejecting unions. Computing (13) never requires the exact union bit there.

## Width, forcing and realizability

In the high cofactor keep the one replacing the NOT. Every proof through $`G\land A`$ fails since it contains a proof of $G$ and $G$ is increasing. Its private binary gates have empty acceptance matrices and can all use rows. At $L$ and $R$ the probe contexts give all membership columns. Each main context fixes an opposite proof and therefore gives a union of membership columns by (3). The membership columns are incomparable as $`0\lt k\lt m`$, so they are exactly the primes. Thus the patterns are the full layers, and the $`\binom{m}{k}`$ different patterns give incomparable rows by their probe entries. Both children are forced to columns at width $m$.

The only nonempty column at $W$ is the main query, which is prime. No child prime product fits it. Given any two indicated observations on opposite sides, their points are distinct. A polynomial of degree less than $k$ can pass through both since $`k\ge2`$. Extend on its graph to a set of $k$ observations per side. This pair is rejected and belongs to the indicated product. Accepted pairs exist, so the grid fails.

Use rows at raw leaves and columns at the live prefix gates. The nonempty columns there are generated by the restrictions of the position probes. Indeed a fixed continuation of a partial prefix proof adds fixed positions outside its varying prefix choices. In a main context the restricted OR is full if the continuation already supplies a required position, and otherwise is the OR of the remaining required positions. An indicated position inside the varying choices can be tested by its own probe using the same continuation. At a take gate the newly included position is fixed, with its own full probe column. At other live positive-order prefix gates the full column is the union of the position probes because every proof selects something. Thus at most $m$ prime columns are needed. Base constants use rows. All prefix ANDs have a raw row child. Use columns above the join and at tagged branches. Internal gates of the OR tree collecting the branches, the tagged products and the product with the substituted one each have a single path to the root and only fixed siblings on that path. These ANDs all have a row child. The root has the empty context. This proves that exactly one miss is necessary and sufficient at the stated width.

Finally the enabled prime bits on the left are $`x_i\land[|X|\ge k]`$, and similarly on the right. Above threshold every word arises independently on its own side, and below threshold the empty family gives zero. The missed query on raw inputs is therefore precisely $`F(X,Y)`$. If a positive local evaluator of polynomial size in $`B+w+1`$ existed for these actual inputs, precomputing the child bits positively and fixing the tags would give a polynomial positive circuit for $F$, contradicting (1). Even allowing one NOT in the local evaluator fails on the second family by (2). This lower bound allows unrestricted redesign **of the query**. Formula (13) shows why it does not imply the same bound for the total output or its identified-input variants.

## The simpler test where only the projected lists fail

For comparison take $`m=2k`$ and $`K(p,q)=[p\ne q]`$. The [projected-hit rule](https://github.com/amcnamara/research-complexity/blob/ef095a7fd949fa08b3545f4cdc909b8045f247a8/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-two-labels/projection.md#what-may-be-projected) at left position $i$ uses the right family of all $k$-sets $q$ omitting $i$. For each $p$ containing $i$, the right positions whose membership columns lie within its accepting slice are exactly $`[m]\setminus p`$. A projected subset of $q$ must meet every one of these complements. Every strict subset has size at most $`k-1`$ and can be extended to a $k$-set containing $i$. Therefore only the full $q$ works. This proves the same assertion after exchanging the sides.

At any minimal true word $`(p,q)`$ each covering left position belongs to $`p\setminus q`$. Among its projected sets, the positive deficits relative to $q$ run through $`1,\ldots,k-1`$, since there are $`k-1`$ available positions outside $q$ and different from $i$. The reverse orientation has the same range. Even if one mixes orientations and prunes the lists, a retained entry can cover a minimal word only when the opposite set is exactly the one in that entry. There are $`M(M-1)`$ ordered positive pairs with $`M=\binom{2k}{k}`$, and an entry covers at most $M$ of them. At least $`M-1`$ entries are necessary.

Yet a positive answer costs only $`O(m^2)`$ gates for

```math
[|X|\ge k]\land[|Y|\ge k]\land[|X\cup Y|\ge k+1].
```

Indeed the only rejecting pairs above both thresholds have the same unique choice on each side. The [full selected-column gap](https://github.com/amcnamara/research-complexity/blob/ef095a7fd949fa08b3545f4cdc909b8045f247a8/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pairs/repair.md#a-local-test-with-an-ordinary-circuit) is zero. In contrast the graph construction has a rejecting union of size $`2n`$ against pair weight $`2k`$, an unbounded gap. For the central padding both weights increase by twice the number of fillers, so their difference is unchanged. Its independent-query lower bound already covers every choice of projected lists in either orientation, including any factorization using shared positive gates.

## Finite checks

[layers.py](layers.py) uses actual prime matrices and the [earlier compiler](https://github.com/amcnamara/research-complexity/blob/ef095a7fd949fa08b3545f4cdc909b8045f247a8/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/compiler.py) on two points per side over a field of five elements at $`k=2`$. It computes 45 prime rows and ten prime columns on each child, with minimum feasible width ten and one forced miss. The private always-rejected branch is omitted from this matrix calculation. On the full 1,048,576 data words it compares the exact union answer with the graph rule and checks the single main tag behavior of (12)–(13) using explicit classifiers for this tiny case. It separately checks 10,240 probe words on one side. With multiple tags $`A=D_0`$ directly.

For that case and three points per side over a field of seven elements it checks all single-pair slices and 2,400 pairs of arbitrary enabled families per instance, including subfamilies of graph rectangles. These split prime fields use $`2n\lt Q`$ and test the structural statements only. The inequality control checks forced hits and deficit ranges up to $`k=6`$, and all input words through $`k=4`$.
