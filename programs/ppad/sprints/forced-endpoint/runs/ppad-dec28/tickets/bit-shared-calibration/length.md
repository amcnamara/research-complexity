# A failure anywhere at one length

[Local checking](local.md) fixes the offending requests in advance. A calibration procedure could search for a different, easier failure. This note allows **every** printed predicate, arbitrary additional correct requests, arbitrary shared circuits and unrestricted choice of the offending query. The two programs are fixed before the input length is given.

## Exact characterization

A coordinate menu consists of two fixed deterministic polynomial-time tests $`T_0,T_1`$. At each length at least one coordinate returns permitted bits on every typed input of that length. It can depend on length. Assume a polynomial-time recognizable domain, the ordinary polynomial-time witness relation and a fixed polynomial bound on witness lengths. Treat shorter witnesses by canonical padding and reject invalid encodings. Insist on exact success, without randomness. Define

```math
\begin{aligned}
B_i=\{1^M:\ &\exists u\in\{0,1\}^M\ [\,u=(I,C)\text{ of the given type}\\[0pt]
&\land\ \forall w\ \neg(R(I,w)\land C(w)=T_i(u))\,]\}.
\end{aligned}
```

Thus $`B_i`$ records that coordinate $i$ is wrong somewhere. The two sets are disjoint tally $`\Sigma_2^{\mathrm P}`$ languages, meaning existential then universal polynomially many bits with a polynomial-time matrix on a unary input. Indeed the menu promise is exactly disjointness. If neither event holds then both orientations work. A polynomial-time choice of one correct coordinate from $`1^M`$ is exactly a polynomial-time separator for $`(B_0,B_1)`$ returning one on the first and zero on the second. Padding that encodes a length must be paid for in full.

**Converse.** Up to common increasing polynomial padding, **every** disjoint pair of such languages occurs already on the easy [low-bit graphs](local.md#a-fixed-pair-of-tests-and-an-ordinary-varying-predicate) with all predicates admitted. Moreover we can read a successful existential string from *any* offending query. There is one polynomial-time separator for the underlying agreement pair on this subdomain irrespective of the languages. Hence a theorem that every such menu admits uniform orientation would be a theorem about all disjoint tally pairs at this level, even where answering the individual queries is easy.

## Realizing both sides without accidental extra failures

Let the pair be $`L_0,L_1`$, with

```math
1^m\in L_i\quad\Longleftrightarrow\quad \exists y\in\{0,1\}^{p(m)}\ \forall z\in\{0,1\}^{k(m)}\ A_i(1^m,y,z)=1 .
```

Take $`m\ge1`$ (handle length zero separately), use common positive polynomial widths by ignoring extra bits and fix polynomial clocks for the two matrices. For each $m,i,y$ print the graph $`G_{k(m)}`$ and a predicate with one optional output negation, indexed by $`s\in\{0,1\}`$,

```math
C_{i,y,s}(a,z)=s\oplus\bigl([(a,z)=0]\ \lor\ (a\land\neg A_i(1^m,y,z))\bigr).
```

The vertex $e$ has value $s$. At the source the bit is $`1-s`$. Among the valid vertices the latter bit occurs exactly for some $`(1,z)`$ falsifying $`A_i`$.

Use a literal tag for $`(1^m,i,y,s)`$ in a fixed template, for example as constant gates read through zero-masked ANDs. Apart from enabling exact parsing, the tag need not contribute anything to the output. The matrix is the actual unrolling of the fixed clock with $m,i,y$ set, including the paid connections and index fields. The tag cannot assert a property of an arbitrary predicate. Require equality to the entire regenerated description. Use a canonical layout with explicit input lists, gate addresses and output bits. These strings are distinct even for semantically identical matrices.

Choose one increasing integer polynomial $q(m)$ at least $m$ bounding the bit cost of every such payload, both polarities, obvious constants and the harmless auxiliary of [the local example](local.md#a-fixed-pair-of-tests-and-an-ordinary-varying-predicate). Print each payload with unary payload length, delimiter and zeros to reach **exactly** $`h(m)=2q(m)+1`$. Recognition can scan $`1\le m\le M`$ until it finds $h(m)=M$, parse the candidate tag with the required bounds, regenerate once and compare all bits. It never loops over choices of $y$. In particular a different zero suffix at an unrelated length fails recognition. The bounds on $m$, on the two widths and on regeneration hold before evaluating the tag as data. Standard uniform unrolling costs polynomially many bit operations in $m$, and the whole recognition takes polynomial time in $M$. These are fixed programs across all lengths.

* On a recognized printing, test $i$ returns $`1-s`$, the other returns $s$.
* At every other typed request on these graphs both evaluate the supplied predicate on $e$. This includes arbitrary joint or inlined computations, padded variants not recognized above, constants printed plainly and all attempts to forge the tag. On the optional auxiliary use its known witness. Ill-typed strings create no obligation.

Thus the anchors have profiles $00,11$ and both opposite profiles occur. On a recognized printing with a falsifying $z$ both answers are attained and neither test fails. On a recognized printing without one the bit is forced to $s$ and only the tagged coordinate fails. On every other printing both are correct. Consequently

```math
B_i=\{1^{h(m)}:1^m\in L_i\}.
```

This proves the converse including disjointness and the recovery of $y$. Conversely a successful $y$ prints a failure in either polarity. No choice of a valid witness was needed to generate the matrix. If a tuple circuit evaluates other descriptions, its status depends only on the circuit actually supplied and on its own valid tuples. The graph family may be enlarged by other recognizable types with an available uniform separator used in common on them.

## Why joint attacks on a length have the same quantifier

To challenge coordinate $i$ at $M$, keep a good coordinate at *every other length*. The alternative tables in the starting problem can vary independently by length. By the product criterion a sound separating circuit on a proposed transcript for this alternative requires some failed request. Every such request must be at $M$ and have the tag just described. An explicit transcript therefore contains a successful row. Merely locating it inside a list need not be easy. Conversely, a failed row suffices by itself. Mixing, reusing wires and choosing queries after earlier replies cannot create a different failure. A disagreement with the good test on a mixed query is insufficient.

This is an argument about **existence** of a transcript or validity under this particular alternative. A proof claiming only that *somewhere* at $M$ there is a failure need not submit any request. A rule that outputs good labels using the target input need never commit to one coordinate at $M$.

## Full-domain consequences and advice

The upper bound uses all typed queries, including the dummy cases, unchanged on the full canonical pair. If a full uniform separator $S$ exists, use it in common outside the recognized tags. The tagged predicate and its opposite still have exactly the specified sets of failures, since the fallback permits an attained answer even on mixed inputs. Plain constants still give the anchors. This is a conditional patch. The subdomain construction itself needs no $S$.

Suppose only that the class of full coordinate menus is nonempty. Then the following are equivalent.

1. For every such fixed menu there exists one deterministic polynomial-time program choosing a correct coordinate at every length.
2. Every disjoint pair of tally $`\Sigma_2^{\mathrm P}`$ languages is separable in $`\mathrm P`$.

For the forward direction, first apply item 1 to a starting menu and evaluate its selected test on each input to obtain $S$. Now patch the construction for any given disjoint pair and apply item 1 again. Compute $`1^{h(m)}`$ from $`1^m`$ before invoking that particular chooser. This costs polynomial time and separates the given pair. The reverse direction is the upper bound. Exponents can depend on the fixed programs. No uniform compiler from their descriptions was assumed.

For two arbitrary tests with a common correct Boolean table per length, a raw coordinate need not work. On the [common padded lengths of the anchor and complement construction](https://github.com/amcnamara/research-complexity/blob/717bff1404b2d3980f33efe1937b91c0ca1f3e57/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-pair-advice/calibration.md#what-constants-and-complements-determine), run its two possible one-advice-bit decoders on each original input. These are a coordinate menu at the **original** lengths. To see this, label the constant profiles first. On a promised input use the profiles of the predicate and its complement. If either is labelled, that settles the answer. Otherwise both remaining profiles occur with opposite labels and the advice gives the label of the first in fixed order. If such a case ever occurs at that length the common table fixes this bit. Otherwise either decoder works on the promise. Make the programs total by a fixed convention on inconsistencies. Thus nonemptiness for two such tests suffices, and item 2 would give an ordinary uniform separator in that setting. Conversely this argument does not identify deciding the pair with calibrating every supplied menu.

One bit of nonuniform advice per length always suffices for a coordinate menu. A possibly unrelated correct bit at each length supplies no clock for choosing it. On our explicit subdomain the single procedure $`C\mapsto C(e)`$ works for all predicates on the low-bit graphs even if no uniform choice for a particular supplied menu is known.

## Unpadding the exact condition

Write the positive integer $m$ in binary as $1x$. Then $`2^{|x|}\le m\lt 2^{|x|+1}`$. In either direction a polynomial in $m$ and a bound of $`2^{O(|x|+1)}`$ translate into each other, including writing the input and the quantified strings. Item 2 is therefore equivalent to separability in $`\mathrm E=\bigcup_c\mathrm{DTIME}(2^{cn})`$ for every disjoint pair with an existential block, a universal block and a matrix, each bounded by single-exponential length or time $`2^{O(n)}`$ on binary inputs of length $n$. The blocks have fixed padded widths, allowed to vary with $n$.

In particular take any $`L\in\mathrm{NE}=\bigcup_c\mathrm{NTIME}(2^{cn})`$ and its complement. An accepting path gives the existential block on the first side, absence of any such path gives the universal block on the other. Dummy blocks give the common form. A separator must decide $L$. Thus universal orientation would imply $`\mathrm E=\mathrm{NE}`$. If these classes differ, there is a fixed menu on the easy graphs with **one** bad coordinate on every padded length and no polynomial-time length chooser. The same conditional obstruction applies to universal orientation given nonemptiness on the full pair. The converse from this class equality alone is left open here. No class inequality or hardness of the original forced bit is inferred.
