# Projecting onto one labelled simple graph

Let $`\varphi`$ be any ordinary two-variable sentence over equality, $h$ unary predicates, two strict orders and their two immediate directed successors. Write $`A_\varphi(m)`$ for the number of second orders and unary interpretations on $`[m]`$ making $`\varphi`$ true with the first order natural. The successors are determined by their orders. The orders can coincide.

Normalize using negation, conjunction and existential quantification. Let $q$ count quantified occurrences, including closed ones. With $`r=h+q`$ put

```math
 s_r=2+\sum_{d=3}^{7+r}d.
```

There is one effective ordinary two-variable sentence $`\theta`$ with equality, simple edge predicate $E$ and the single unary start test $F$. For the count $`S_\theta(n)`$ of labelled simple graphs on $`[n]`$ with some two contrary starts, the exact identity at every $`n\ge1`$ is

```math
 U(n)-S_\theta(n)=
 \begin{cases}
 n!\,A_\varphi(m) & n=s_r+3m,\quad m\ge1,\\[0pt]
 0 & \text{otherwise}.
 \end{cases}
```

Here $U$ counts graphs with exactly one isolate and a nonempty set of nonisolated vertices, as in [the switch](layout.md#the-switch). The size offset depends only on $`\varphi`$. Even at $`m=1`$ every required bit has a place.

## The sentence

On graphs outside the switch class, or with the isolate first, return false. Otherwise return the negation of the conjunction of the following checks. Use the [layout tests](layout.md) for $r$ bits. In every graph satisfying these tests at all eligible starts the same three sorts $`A,B,C`$ and the same bit positions are read at every such start. No arbitrary selection of a marker is required.

1. Apply the [incidence checks](incidence.md) to $`A,B`$ and $`A,C`$. At all eligible starts require the nonempty row and column conditions, and at starts in the indicated classes use the specified comparison or twin test. Over all starts this forces two orders on $A$ by increasing inclusion of the corresponding neighborhoods. All three sets then have one common size $m$.
2. Read the first $h$ bits of each row as the input unary predicates. The remaining bits represent one per quantified subformula occurrence. Specifically, bit $j$ from $1$ through $r$ at row $x$ is adjacency to $`w_{5+j}`$, a unary test.
3. At a start $a$ in $A$ check the equations below and the outer Boolean value of $`\varphi`$. At other starts this last set of checks is vacuous. The layout and incidence tests remain in force.

The conjunction is a formula even on malformed graphs. For soundness one can suppose the graph passes everywhere, derive its layout, derive both orders and only then use the semantics of the equations. Failure in an earlier part cannot be excused by a different later interpretation. Any failure contributes a single graph because a false start is guaranteed.

## The two names in an equation

For $`\alpha=\exists v\,\psi`$ let $u$ be the other source name. Store the truth of $`\alpha`$ for $`u=a`$ at row $a$, repeating the value for closed occurrences. Check the equivalence

```math
 \mathrm{bit}_\alpha(a)\quad\longleftrightarrow\quad
 \exists x\,(A(x)\land\widehat{\psi}(x)).
```

Here $a$ is notation for the singleton $F$. Reading a unary predicate $P$ at it means $`\exists x\,(F(x)\land P(x))`$. On the right the candidate $x$ represents $v$ and the singleton represents $u$. Expand $`\widehat{\psi}`$ as follows.

* Preserve Boolean operations. Read each maximal inner quantified occurrence by its bit, at the candidate if its free name is $v$ and at the start otherwise. Use the same convention for input unary atoms.
* Equality of the two names tests $`F(x)`$. Equality with itself is true. Strict comparison or immediate succession with the same name twice is false.
* Use the later and earlier tests of [the incidence lemma](incidence.md#relative-successor-with-just-two-names) for $`u\lt_i v`$ and $`v\lt_i u`$ respectively. Use its next and previous tests for the two successor directions. Use $B$ as the column side for order one and $C$ for order two. Every test is false for a strict or successor comparison of coincident values, including assignments of different names.

Every item is unary or closed after expansion. Where a unary formula binds the other name this is local to the formula. In particular the test on the column in the next-row formula can shadow the outer row name, since it compares **all** later rows to that column and needs only $F$ to know what later means. These substitutions make no use of order atoms of the varying traversal.

Require the outer Boolean value with its quantified occurrences read at the start. Induction on subformula nesting across **all** row starts forces exactly the correct bit at every argument. When checking an outer existential, every inner bit is already correct even at a different row. This argument includes rebinding a name, closed occurrences, absent variables, multiple witnesses, and occurrences in branches that never affect the sentence value. Conversely the actual bits pass all equations. No witness choices are recorded. This is the induction in the [prior column proof](https://github.com/amcnamara/research-complexity/blob/b6b8b3e10e682a0015316a7bc9e0d23ee7a76fd6/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-support/projection.md#testing-a-quantified-occurrence-with-two-names). Its [abstract Lean check](https://github.com/amcnamara/research-complexity/blob/b6b8b3e10e682a0015316a7bc9e0d23ee7a76fd6/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-support/Columns.lean) specializes to equality as the total relation on row values, since only one copy of the candidate is needed in the present equations. The new atomic interpretation is separate.

## Labels and damage

Take a graph in the switch class passing everywhere. Recover its isolate, center and individually indexed path positions. List $A$ in first order. For each incidence block list the column vertices by the first rank at which they occur, in the corresponding order of rows. These lists recover the second order on the first list, all input bits and every physical label in a fixed sequence of slots.

Conversely fix a source model on $`[m]`$ with first order natural. Assign the $n$ labels to those slots in any of $`n!`$ ways. Place the prescribed arms and attachments, fill the two incidence blocks by the threshold rule, and set the bits from the input and its uniquely evaluated subformulas. Nothing else is free. The inverse just described proves injectivity and surjectivity. Automorphisms must fix the recovered layout and first-order list, then each column by its unique cut. This also rules out exchanges between equal orders on the two sides, since the sort markers are different. Thus the exact factor is $`n!`$. A twin of a column cannot introduce an extra choice, since the two column starts see equal neighborhoods. A twin of a row violates strict comparison. This proves the identity including all size gaps.

## Composition control

Run `python3 -B programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-simple/transfer.py`. The [test](transfer.py) uses the previous ends example $`\exists u\,\neg\exists v\,(J_1(u,v)\lor J_2(v,u))`$ with $`J_i`$ the immediate successors. It requires that the last point in the first order be first in the second. Here $`r=2`$ and $`s_r=44`$.

With prescribed physical labels for each set and all outside positions, independently choosing the two row orders and two column lists gives $`(m!)^3(m-1)!`$ good edge assignments. The script enumerates **all** $`2^{2m^2+2m}`$ assignments of the free blocks at $`m=1,2`$ and tests every start from the graph alone. Exactly 1 of 16 and 8 of 4,096 survive, with the same members as generated directly. At three rows it tests only direct generation and finds 432 distinct encodings. Duplicating any of the six data vertices on a valid two-row example preserves the layout but makes the original and duplicate starts detect a defect. The fixed-set counts omit the choices of the physical sets themselves. Restoring the factor $`n!/(m!)^3`$ gives $`n!(m-1)!`$ as required.
