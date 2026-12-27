# Forcing every letter and every address by the degree bound

Fix a finite nondeterministic one-sided blank-tape machine $P$ and an integer $`a\ge1`$. Write $`h=2a`$. At graph size $`n\ge1`$ put $`k=\lceil\log_2(n+1)\rceil`$. Both the maximum degree allowed and the number of starts required for each sign are $k$.

We construct one ordinary two-variable sentence $`\theta_{P,a}`$, fixed before any horizon. Its properties are as follows.

* Any qualifying graph has $`k=m+3`$ with $`m\ge2`$ and $P$ accepting by step $`m^a-1`$.
* There is an effective $`m_0`$ such that for $`m\ge m_0`$, acceptance by step $`m^a-1`$ gives a qualifying graph at **every** size with $`k=m+3`$, namely $`2^{m+2}\le n\lt2^{m+3}`$.

[The grid and size proof](grid.md) completes this argument. The [compiler](compiler.py) uses the [two-name tree syntax](../logic-path-radix/syntax.py) at `cfad8bd783934af14f5aa207414ef4dde196b6a7`. Only equality, adjacency $E$ of one simple undirected graph and the actual first singleton $F$ are visible. Label assignments are immaterial.

## Permitted operations

Each set is a unary formula. Use Boolean combinations, the neighbor operation $`N(S)`$, adjacency to every member $`\mathrm{Every}(S)`$, nonemptiness, inclusion and singleton tests. For example

```math
 N(S)(x)=\exists y\,(E(x,y)\land S(y)),\qquad
 \mathrm{Every}(S)(x)=\forall y\,(\neg S(y)\lor E(x,y)).
```

Check a singleton by nonemptiness and $`\forall x\forall y\,((S(x)\land S(y))\to x=y)`$. Unary subformulas at either name can locally rebind the other. Paths through a fixed list of unary roles are iterated neighbor operations intersected with those roles. All iterations in the sentence have lengths determined by $`P,a`$. In particular the formula never iterates over $m$.

## Five arms and the only possible voters

A live vertex is one with a neighbor. We use an ordered list of $s$ unary roles described below. Put $`p=s+h+3`$ and $`b=p+6`$. There is one center and five otherwise disjoint arms from it, of successive lengths $`p+2`$ through $`p+6`$. Number the arms zero through four and the steps from one at the center's neighbors. The intended checks require the following conditions.

1. The center sees just the first steps. Every arm point sees only its predecessor, its successor if present, and the external attachments explicitly permitted below. In particular the last two arms are free of attachments. Every remaining live vertex is at distance two through $`p+1`$ from the center. Isolates are outside the layout.
2. At step $p$ of arm zero put the **gate** $g$. It and step $p$ of arm one can see live vertices off the arms. Require exactly one such common neighbor $u$. Require every external neighbor of $g$ at depth $`p+1`$. Its set of external neighbors other than $u$ is the selector set $I$, required to contain at least two points.
3. Step $j$ of arm two can have attachments for $`1\le j\le s`$. Role $j$ consists of the live points at depth $`p+1`$ reached by a path from that step increasing depth by one at every step and using only nonframe points after the start. Require these role sets to be disjoint from each other and from $`I\cup\{u\}`$. Together they and $`I\cup\{u\}`$ cover all nonframe points at depth $`p+1`$. No tests on the multiplicities of paths are needed.

Here are the actual instructions for finding and checking these positions. From $F$ form balls by adjoining neighbors up to radius $`2b-1`$ and layers by consecutive differences. Require that the ball covers all live points and that its last nonempty layer is a singleton. From that point require the layer at distance $b$ to be a singleton and take it as center. Form layers again from the center. For each arm length require one point at that depth with no neighbor in the next layer. Follow its unique inward neighbors back to the center, demanding singletons and disjointness of all positions apart from the common center. Check every restriction above. All of these instructions use the unary operations.

**Agreement of readings.** Any successful reading exhibits the stated layout on the whole live part. From any live start off arm four, its tip is uniquely farthest. Indeed it can only be reached via the center, and every point off that arm has smaller depth. The tip sees just the center at distance $b$. From positive depth $i$ on arm four the unique farthest point is the tip of arm three. Its distance $`i+b-1`$ exceeds $`b-i`$. At distance $b$ from that tip there are several first steps, so this reading fails. No isolated start can give a successful reading of a nonempty layout. Once the center is found all ends at depths above $`p+1`$ identify the stated arms uniquely. Their inward paths are unambiguous. At an attachment step on arm two an inward external edge could otherwise interfere. The checked incoming singleton at every step already excludes this. Consequently every successful reading gives the same gate, selectors and role sets. On the constructed layout all gate neighbors read successfully.

## Equality at the gate

Only a successful reading can vote true. Exactly three fixed points are eligible unconditionally after the reading. They are the predecessor and successor of $g$ and $u$. A selector is eligible only upon passing all checks below and in [the grid test](grid.md). No other point is eligible. This is one sentence, obtained by closing the unary conjunction of the reading, membership in $F$, and the eligibility test by an existential quantifier.

Let $`m=|I|`$ and let $c$ count successful selectors. If the graph qualifies, some reading succeeds, so

```math
 k\le \#\{\text{true starts}\}\le c+3\le m+3=\deg(g)\le k .
```

Thus $`m=k-3`$ and every selector passes. In particular a test made separately at $F$ for each selector is now known for **all** letters of the same alphabet on the same graph. This is how universal checks over letters are obtained without naming a third variable.

## Roles and single-valued digits

Use the following roles in the external coding of item 3.

* One column role $R$ and two auxiliary roles for the empty word.
* Four connection roles, outgoing and incoming for each of the two grid directions.
* Signal roles $`Z_1,\ldots,Z_h`$.
* Word roles $`W_0,\ldots,W_{h-1}`$. There is one further role for each tile of the finite alphabet. Their disjoint union forms $`W_h`$.

A word of length $j$ is a point in $`W_j`$. Require $`W_0`$ a singleton adjacent to a point of each auxiliary role. Require each word in $`W_j`$ with $`j\ge1`$ to have a neighbor in $`W_{j-1}`$ called a parent. No assumption of parent uniqueness is made.

For any unary subset $S$ of $I$, define the words at level $`j\ge1`$ reading their **last** digit from $S$ as those reached from $S$ through the signal roles $`Z_1,\ldots,Z_h`$ in order, then one edge into $`W_j`$. For $`1\le j\le v\le h`$ propagate this set to $`W_v`$ by successive neighbor operations intersected with $`W_{j+1},\ldots,W_v`$. Call the result $`D_{j,v}(S)`$. These formulas distribute a letter to many words without high direct degree. Arbitrary edges giving more paths are harmless only if they obey the following tests.

1. Test $`W_j\subseteq D_{j,j}(I)`$ for $`j\ge1`$.
2. At the selector under test, for every $`j,v`$ require $`D_{j,v}(F)\cap D_{j,v}(I\setminus F)=\varnothing`$.
3. For every $`j\ge1`$ require $`W_{j-1}\subseteq N(D_{j,j}(F))`$.

By nonempty last digits and parent existence, every coordinate at every relevant level reads at least one letter. Path images commute with unions. If two different letters were possible for one coordinate, test 2 at the first would fail. Thus each coordinate is single-valued. On every parent-child edge the child reads all coordinates of the parent, since the paths through that parent are among its defining paths. This argument covers shared descendants and ambiguous signal trees.

## Equality at every parent

Each parent has at least three distinct neighbors outside the child role.

* For the empty word use its two auxiliary neighbors and its incoming coding path neighbor at depth $p$.
* For any other parent use an earlier word, an endpoint of $`Z_h`$, and its incoming coding path neighbor at depth $p$. The first two have disjoint roles at depth $`p+1`$.

The degree cap $`m+3`$ therefore permits at most $m$ children. Test 3 requires one for every letter and test 2 prevents a child from serving twice. Every parent has exactly one child per letter. Beginning at the unique empty word, induction gives exactly one point for each word at every depth. Indeed any word of positive length must descend from a parent with its prescribed prefix. By induction this fixes the parent and the last letter fixes its unique child. Distinct prefixes cannot merge.

This is the role of the degree cap twice over. At the gate it forces the checks at every selector. At the parents it enforces uniqueness throughout a table of $`m^h`$ entries. [Gate.lean](Gate.lean) verifies both saturation steps given the letter readings, degree and coverage inequalities. The derivation of those hypotheses from the graph is by hand.
