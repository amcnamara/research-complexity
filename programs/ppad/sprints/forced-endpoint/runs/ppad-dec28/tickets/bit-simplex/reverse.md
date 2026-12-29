# From the common half of a triangle to locality four

GEOMETRY · 29 December 2026 UTC · Candidate proof for [alternative](../../../../../../OBLIGATIONS.md) · No independent review or priority claim

## Result

For the [fixed grid and boundary](geometry.md), the promise that **all** fully labelled triangles lie in the same half gives a decision problem polynomially equivalent to the [forced endpoint bit](../../../../../../CONTROL.md) at $K=4$. Use the smallest horizontal coordinate to choose a half. The vertical midline consists of grid edges. Both reductions preserve individual answers bijectively, including their bit and sign, even on mixed instances with valid sources. The bit of a full triangle says nothing in general about its orientation.

The input is a binary description of a fan-in two Boolean circuit on two unsigned $`(m+7)`$-bit coordinates, including a list of inputs, with $`m\ge1`$ also given in unary. Take the two output bits as labels $0,1,2$, decoding the unused value as zero. Impose the prescribed boundary by the format. Charge every gate and wire, with fixed-width names. A circuit of $g$ gates gives a graph on strings of length $`O(g+m)`$, with $`O((g+m)\log(g+m+1))`$ bits of tables and wiring. A change of basis to NAND is included in these bounds. The map is deterministic, exact and uniform.

## The graph before reducing locality

Use a vertex for each small triangle and one exterior source. A side joining labels $1,2$ gives a directed adjacency. Enter a triangle when its counterclockwise boundary reads $1,2$ along that edge, leave when it reads $2,1$. Adjacent triangles use opposite traversals. Exactly one exterior edge qualifies, entering its incident triangle through the base. A triangle has at most one entry and one exit. If a label repeats there are zero such sides or two of opposite type. Otherwise there is one. A positive full triangle is a sink, a negative one a source. This proves the all-output correspondence directly and implies a signed excess of one.

Use the all-zero string for the exterior. Encode a triangle by its canonical lower coordinates and half-square selector, inserting a marker one **after** the most significant horizontal bit. This costs $`n=2(m+6)+2`$ bits. Unused strings have no neighbours. A lower triangle at $`(x,y)`$ has possible upper neighbours at $`(x,y-1),(x,y),(x-1,y)`$. An upper triangle has lower neighbours at $`(x,y+1),(x,y),(x+1,y)`$. Respect the lower and upper domains $`x+y\le L-1`$ and $`x+y\le L-2`$, respectively. At the sole exterior door use the exterior vertex. The exterior successor is the lower triangle at $`(a+7,0)`$.

A circuit $H$ computes two flags $I,O$ for whether a vertex has an incoming or outgoing neighbour and two strings $p,s$ for the respective neighbours. The absent value can default to the vertex itself. Use three evaluations of the same labelling circuit on the triangle's vertices, the domain checks, the boundary test and a constant number of increments, decrements and selections. All fit in $`O(g+m)`$ gates. The flagged maps are partial inverses on **every** edge. This property, including the flags, is the only graph hypothesis used in the encoding below.

This gives ordinary PPAD membership of the underlying triangle search problem directly. Use the two general circuits with missing proposals set to self. Unused or isolated words are fixed by both, internal vertices have two reciprocal moves, and the exterior is a valid source. Every noninitial failure of either inverse check is a full triangle. The further encoding below addresses the stronger locality requirement for the exact endpoint model.

## Encoding an edge by valid states

Write $`T(x)`$ for the trace of $H$ on $x$, consisting of $n$ input bits followed by NAND gates in topological order. Let its length be $q$ and put $`z=2q`$. Constants can be generated with a fixed number of NAND gates. All flags and neighbour bits are designated trace positions. Set $`T_k(x)`$ to its first $k$ entries padded with zeros to length $q$.

A base state for $x$ has $`t=0,\ A=T(x),\ B=0^q`$. For each edge $`x\to y`$ insert one state for every integer $`1\le t\le z`$, in order between the bases for $x,y$. Its two arrays are

```math
A=T_{\min(q,z-t)}(x),\qquad B=T_{\min(q,t)}(y).
```

The counter $`C_k=[k\le t]`$ for $`1\le k\le z`$ is unary. Put $`C_{z+1}=0`$. Take $`h_j=z+1-j`$ for $`1\le j\le q`$. Activity at position $j$ in $A,B$ is $`\neg C_{h_j},C_j`$, respectively. A partial array always has zeros beyond its prefix. Write $`I_A,O_A,p_A,s_A`$ and similarly for $B$ for the designated bits read literally, even on a partial array.

On the intended graph, a missing forward or backward move proposes the same base. Let $u,w$ be the counter values after a backward or forward proposal. Thus

* $`u=t-1`$ for $`t\gt0`$. At a base it is $z$ if $`I_A=1`$, zero otherwise.
* $`w=t+1`$ for $`0\lt t\lt z`$, zero at $z$, and $`O_A`$ at a base.

Store the redundant bits $`R=[t=0]I_A`$, $`D_j=[u\lt h_j]`$ and $`E_j=[w\ge j]`$. These are the wrap indicator for a backward move, the previous activity of $A$ and the next activity of $B$. They let each output use at most four **named input coordinates**, even at a base. They will also be checked. So far the word has $`6q+1`$ bits.

## A conjunction of tests of width at most three

Impose the following predicates on the data word. All indices here are fixed when printing the tests.

1. Check that $C$ is nonincreasing. Require $`C_1\land\neg C_{q+1}\Rightarrow O_A`$ and $`C_q\Rightarrow I_B`$.
2. For each array bit $b$ with activity $\alpha$, require $`b\Rightarrow\alpha`$. At a NAND gate with parents $l,r$, additionally require

```math
(\neg b\lor\neg l\lor\neg r),\qquad
(\neg\alpha\lor l\lor b),\qquad
(\neg\alpha\lor r\lor b).
```

3. Match each input of $B$ to the corresponding successor bit of $A$ and each input of $A$ to the corresponding predecessor bit of $B$ when both positions are active. For any such pair $x,y$ of bits with activities $`\alpha,\beta`$, use just

```math
(\alpha\land y)\Rightarrow x,\qquad
(\beta\land x)\Rightarrow y.
```

Testing the two activities and the equality all at once would require four coordinates before adding a guard. Zero padding makes the split exact. For instance when $`\beta=0`$, $y$ vanishes and both implications hold.

4. Check

```math
\begin{aligned}
R&=\neg C_1\land I_A, & D_j&=\neg(C_{h_j+1}\lor R),\\[0pt]
E_1&=(C_1\lor O_A)\land\neg C_z, &
E_j&=C_{j-1}\land\neg C_z\quad(j\ge2).
\end{aligned}
```

For $`E_1`$ split this into $`E_1\Rightarrow(C_1\lor O_A)`$, $`E_1\Rightarrow\neg C_z`$, $`C_1\land\neg C_z\Rightarrow E_1`$ and $`O_A\land\neg C_z\Rightarrow E_1`$.

**Exactness of the tests.** At zero they force one base per input. For $`1\le t\le q`$, the complete $A$ has a genuine successor. The live inputs of $B$ must be copied from it, so induction forces the entire required prefix. For $`q\le t\le z`$ use the complete $B$ and its genuine predecessor in the same way. The two descriptions agree at $q$. The reverse copy checks on partially computed arrays hold on these states because $`p(y)=x`$ and $`s(x)=y`$ on each actual edge, and every active gate in a prefix already has its final value. All other tests follow from the definitions. The complete array identifies its vertex and hence the unique incident edge of the required type at every positive phase. Each inserted state belongs to exactly one edge, and no freedom remains in the padding or masks.

## The two local proposals

Use superscripts $+$ and $-$ for forward and backward output coordinates. Let $`\mathrm{sel}(b,x,y)`$ choose $x$ for $`b=1`$ and $y$ otherwise. Fix $j$ and abbreviate $`h=h_j`$. For an input position $`j\le n`$ put

```math
U_j=\mathrm{sel}(C_h,(p_B)_j,A_j),\qquad
V_j=\mathrm{sel}(C_j,B_j,(s_A)_j).
```

For a gate position $j$, use its NAND on the current parents in $A$ for $`U_j`$ and in $B$ for $`V_j`$. The data outputs are

```math
\begin{aligned}
A_j^+ &= \mathrm{sel}(C_z,B_j,A_j\land\neg C_{h-1}),&
B_j^+ &= E_j\land V_j,\\[0pt]
A_j^- &= D_j\land U_j,&
B_j^- &= \mathrm{sel}(R,A_j,C_{j+1}\land B_j).
\end{aligned}
```

The forward move at $z$ transfers the full $B$ to $A$ and clears $B$. Else it keeps or shortens $A$ and computes the new active prefix of $B$. An already active input survives, and the one newly active input, if any, comes from the complete opposite array. All needed gate parents are already present since a prefix grows by at most one. Recomputing a gate that stays active gives the same value and saves a read of its old output. Backward is symmetric, with a base copying $A$ into $B$ when $R$ is set. At a missing move these rules preserve the base data.

The following are Boolean expressions on the **old** word. Use $`W=C_{z-1}\land\neg C_z`$ and $`J=C_1\land\neg C_2\land I_A`$ as abbreviations whose inputs are charged in full.

```math
\begin{aligned}
C_1^+ &= E_1,& C_k^+ &= C_{k-1}\land\neg C_z\quad(2\le k\le z),\\[0pt]
C_k^- &= C_{k+1}\lor R\quad(1\le k\le z),&
R^- &= J,\\[0pt]
R^+ &= C_z\lor(R\land\neg O_A),&
D_j^+ &= \neg C_h\land(\neg R\lor O_A),\\[0pt]
E_1^+ &= (E_1\lor(C_z\land O_B))\land\neg W,&
E_j^+ &= E_{j-1}\land\neg W\quad(j\ge2),\\[0pt]
D_1^- &= \neg J,&
D_j^- &= \neg C_{h+2}\land(C_2\lor\neg I_A)\quad(j\ge2),\\[0pt]
E_1^- &= C_1\lor(\neg I_A\land O_A),&
E_j^- &= C_j\quad(j\ge2).
\end{aligned}
```

To see these identities, the shifted counter represents $w$ or $u$. A forward reset reaches a base with an incoming edge and outgoing flag $`O_B`$. A backward move from phase one reaches a base with an outgoing edge and incoming flag $`I_A`$. A held base has unchanged flags. These facts give $`R^\pm`$. For $`D_j^+`$ and $`E_j^-`$ the inverse move returns to the original phase except at a held base, exactly the exceptions covered by $R$ and the flags. For $`E_j^+`$, a second forward move increments unless at the final phase ($W$) or a base, whose outgoing flag determines $`E_1^+`$. For $`D_j^-`$, the second backward move decrements when $`u\gt0`$ and otherwise uses the new wrap flag $J$. Specifically $`D_j^-=\neg(C_{h+1}^-\lor J)`$ with the out-of-range counter bit fixed to zero. For $`h\lt z`$ combine $`R\lor J=[t\lt2]I_A`$ to get the displayed expression. At $`h=z`$ use $`\neg J`$.

All formulas use at most four coordinates. In particular $`E_1^+`$ sees $`E_1,C_z,O_B,C_{z-1}`$, counting the repeated bit once. No unbounded validity flag is an input. These formulas define total proposals on every bit string.

## Excluding all inconsistent states

For each test $`f`$ above, add **two** guard bits $`l_f,r_f`$. Leave all data proposals independent of guards. On a word with data $x$ let

```math
(l_f^+,r_f^+)=(\neg f(x)\land\neg l_f,\ r_f),\qquad
(l_f^-,r_f^-)=(l_f,\ \neg f(x)\land\neg r_f).
```

Each guard output reads at most three data bits and one guard. On a mutual edge with data $`x\to y`$ the backward copy forces the same left bit at both ends, and the forward copy forces the same right bit. Thus the left bit equals its own complement if $`f(x)`$ fails, and must vanish if the test passes. The right bit does the same for $`f(y)`$. Conversely any mutual data edge between valid states lifts with all guards zero. Hence every inconsistent state is isolated, including those passing all data tests with even one nonzero guard.

The surviving mutual graph consists of the subdivided edges and a loop at each base missing both neighbours. A missing proposal at a one-sided base is unreciprocated. Every internal stage has both directions. This proves a bijection between genuine endpoints and one-sided bases, preserving sign. The exterior base has a self predecessor proposal, a distinct successor, and a reciprocal next step. Conjugate both maps by XOR with this known base word, computed by evaluating $H$ at zero, to make it the all-zero source. Each output truth table absorbs constant input and output complements. Put the first input bit of $A$ first in the word. The source's value there is zero, so the triangle bit survives this translation unchanged.

## Resources and scope

There are $`O(q)`$ tests and two extra bits per test. The graph word length $d$ is $`O(q)=O(g+m)`$. Print the two maps by listing at most four coordinate names and at most sixteen truth entries per output, in $`O(d\log(d+1))`$ bits. With gate and input names given explicitly all steps are polynomial in the original printed length, including computation of the source mask. Fan-out is unrestricted. There is no bound here on the number of outputs that can read a given input. Reading the entire triangle from an encoded endpoint costs $`O(d)`$ bit operations given the mask, or polynomial time including reconstruction of the mask. The decision bit itself is literally the first coordinate. These are structural maps of descriptions and witnesses.

For clarity, denote the geometric promise by $G$ and the graph promise at locality $K$ by $`F_K`$. The two proofs give uniform exact many-one comparisons

```math
F_K\ \le_{\mathrm m}^{\mathrm P}\ G\ \le_{\mathrm m}^{\mathrm P}\ F_4
\qquad\text{for every fixed } K\ge1.
```

For the second comparison the time using a separator of cost $T$ is at most a polynomial printing cost plus $`\max_{d'\le c(g+m)\log(g+m+1)}T(d')`$ for an absolute constant $c$. The [first comparison](geometry.md) has the analogous bound with $`c_K m\log(m+1)`$. At $`K\ge4`$ one can also include the four-input tables by padding. No recognition of the common-bit promise is used. All syntactic checks take polynomial time and malformed strings may be answered arbitrarily. For a general circuit graph under the same mutuality and source conventions the first comparison works as well. Thus the literal first-bit promise can be normalized to locality four without assuming an all-output property from a search completeness theorem.

The equivalence transfers a lower bound **if obtained**. It supplies neither a lower bound for $G$ nor an implication from hardness of selecting a triangle to hardness of the common bit. The new target has the same loss of information. The next test is whether a geometric lower-bound method applies to every completion of the left/right decision under free access to the labelling circuit, including the opposite-sign pair created by the [midpoint example](geometry.md#subdivision-and-a-wrong-bit-control). Path pairing and signed excess alone fail to enforce this test.

## Prior work and verification

* The oriented side graph is the usual Sperner membership argument. Compare [Chen and Deng](https://eccc.weizmann.ac.il/report/2006/037/download/), Section 2.2, and the [two-dimensional formalization](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Complexity/Classes/TFNP/Subclasses/Sperner.html) for a square convention. The single exterior door here permits a direct source without auxiliary boundary choices.
* [Rubinstein, arXiv:1606.04550, Definition 5.1 and Theorem 5.2](https://arxiv.org/pdf/1606.04550#page=22) ([FOCS 2016](https://doi.org/10.1109/FOCS.2016.35)) already uses local updates of circuit traces with a separate vertex predicate. This proof does not require only constantly many changed coordinates per transition.
* [Liao, Sotiraki and Zampetakis, arXiv:2612.13413v1](https://arxiv.org/pdf/2612.13413v1#page=11), 8 December 2026 submission, Theorem 3.11 and Lemmas 3.12–3.13, already give fixed-locality Exact-EOL search hardness using validity tests with a complement on failure. Their proof describes $`K=c^2+c+1`$ for local bound $c$. Their [Theorem 4.8, equation (15)](https://arxiv.org/pdf/2612.13413v1#page=26) has the two prefix traces, unary progress and transfer of the completed trace for a constant-depth EOPL construction. These are close antecedents. Here the two-sided guards and stored masks implement explicit locality four with exact signed and bit-preserving base states. The statements inspected do not give this precise comparison. The preprint is an external comparison only. No external hardness theorem enters the derivation.
* See the [snapshot limits](geometry.md#evidence-and-comparison). Offline reference and citation searches for both Rubinstein identifiers resolved the preprint but missed the conference DOI. The newer preprint resolved in arXiv metadata with no usable citation neighbourhood. A [December registry entry](https://open-research-index.vercel.app/r/palomar/PALOMAR-2026-12-20-000059) was visible in search excerpts only, leaving its exact thresholds unverified. Priority remains open.

[Finite tests](reverse.py) check all $27$ triangle words. On a mixed [mesh](tiles.py) with $65536$ triangles from edges $`0\to2,3\to1`$, the independently computed side proposals are reciprocal and return precisely the expected two sinks and one noninitial source with both bits present. Six synthetic NAND diagrams include missing moves, paths, cycles, disconnected edges and mixed colours. The tests compare $1332$ directed transitions both ways, $1342$ one-coordinate perturbations of a small example and $14916$ choices of input pair and counter, including unrelated partial traces. They propagate the union of input names through both branches of each displayed operation to check the widths. These tests are separate from the hand proof for arbitrary sizes.

[Lean guard proof](Guards.lean) establishes the exact mutual-edge equivalence for arbitrary predicates. [Lean clock proof](Clock.lean) checks the unary counter and mask formulas at arbitrary lengths given the indicated reset, start and hold flags. Lean 4.19.0 reports `propext` and `Quot.sound` for `mutual_iff`, plus `Classical.choice` for `masks`, `forward` and `backward`. The geometric graph, trace consistency, data updates, translation and size accounting are hand proofs. The two Lean checks and the [forward checks](geometry.md#evidence-and-comparison) do not constitute a formalization of the full result.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-simplex
python3 -B "$d/reverse.py"
(cd lean && ~/.elan/bin/lean "../$d/Guards.lean" && ~/.elan/bin/lean "../$d/Clock.lean")
node graph/github_math.cjs "$d/geometry.md" "$d/reverse.md"
```
