# A linear width benchmark at the same lengths as the narrow control

**WIDTH · hand proof with a Lean lemma and finite checks.** Write $W(F)$ for resolution refutation width and $`w(S_F)`$ for the subcube width of finding any falsified input clause. In the binary model below these numbers coincide. The following bounds count every variable, including all helper coordinates.

| Contradiction | Variables | Clauses | Occurrences per variable | Width |
|---|---:|---:|---:|---:|
| Cubic Tseitin $`F_q`$ | $`n=12q^2`$ | $`32q^2`$ | 8 | $`W\ge n/135`$ |
| Four copies per edge $`R_q`$ | $`N=288q^2`$ | $`4N/3`$ | 4 | $`W=W(F_q)\ge N/3240`$ |
| Length matched $`R(N)`$ | $N$ | $`4N/3`$ | 4 | $`W\ge N/6480`$ |
| [Archived control](https://github.com/amcnamara/research-complexity/blob/b013d5cfb2037c12dfa4676bfb46210b08a179e0/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-twelve/review.md) | $`N=\Theta(t^3)`$ | $`4N/3`$ | 4 | $`W\le6`$ |

Every clause has three distinct variables. Take any integer $`q\ge1`$ in the first two rows. The third row works for **every** multiple of three $`N\ge2598`$, including each full control length for $`t\ge512`$. All widths are at most the corresponding number of variables, by the complete decision tree. This gives a choice of two benchmarks with the same alphabet, arity, occurrences, input length and number of answer labels. No signed proof parameter enters either width estimate.

## What Theorem 11 measures

Use the full Boolean cube with no promise. Each leaf names a single input clause false on every point there. Any such clause is legal. The source is the full cube. Each internal subcube is contained in the union of its two children, which may overlap, grow outside it and be reused. Width counts the largest number of fixed coordinates of any one node, including leaves. This is the Boolean specialization of [de Rezende and Vinyals, CCC 2025, §2, Theorem 11](https://drops.dagstuhl.de/storage/00lipics/lipics-vol339-ccc2025/LIPIcs.CCC.2025.36/LIPIcs.CCC.2025.36.pdf#page=6). Their brief definition leaves the full source implicit. See [Garg, Göös, Kamath and Sokolov, Theory of Computing 2020, §§2.1–2.2](https://theoryofcomputing.org/articles/v016a013/v016a013.pdf#page=3) and [Itsykson and Riazanov, MFCS 2022, Definition 3 and Proposition 4](https://drops.dagstuhl.de/storage/00lipics/lipics-vol241-mfcs2022/LIPIcs.MFCS.2022.59/LIPIcs.MFCS.2022.59.pdf#page=5) for the rooted model and the equivalence. Dropping the root condition would allow a single local falsifier.

Here are both directions with the width convention made explicit. Resolution uses clauses as sets of literals on existing variables, unrestricted reuse, and binary resolution. Count every used axiom and derived clause. Allowing weakening by adding literals leaves the minimum unchanged.

* Read a refutation backwards. Label each clause by its falsifying cube. The empty clause gives the full source. Every falsifier of a resolvent falsifies one premise, according to the pivot. A weakening gives a single covering child and can be bypassed. Empty falsifier sets of tautologies can be discarded. Whenever only one child is needed, redirect incoming edges to it. If this happens at the root the surviving child is itself full. Width never increases.
* Conversely write $`C_U`$ for the clause falsified exactly on cube $U$. Work from leaves up, deriving **a subclause** of each $`C_U`$ without weakening. At a leaf use its label. If a child contains $U$, keep that child's derived subclause. Otherwise both intersections with $U$ are proper subcubes of at most half its cardinality. To cover, they must be disjoint halves, so they fix opposite values of one coordinate free in $U$. All other child literals belong to $`C_U`$. If a derived subclause lacks its pivot literal, keep it. Else resolve the two derived subclauses to get a subclause of $`C_U`$. At the root this forces the empty clause.

Thus $`w(S_F)=W(F)`$ exactly. There is no extra node that must remember a whole parent pattern together with its pivot. This reasoning uses Boolean fan-out two.

## The explicit cubic graph

Put $`h=q^2`$. On $`(\mathbb Z/q\mathbb Z)^2`$ use the four permutations in the order shown, with $`a=0,1`$ in each pair.

```math
(x,y)\longmapsto (x+2y+a,y),\qquad
(x,y)\longmapsto (x,y+2x+a).
```

Each forward arc gives one undirected edge, with multiplicities retained and each loop contributing two incidences. The external spectral input is [Hoory, Linial and Wigderson, Bull. AMS 43 (2006), Construction 8.1 and Theorem 8.2, p. 503](https://webusers.imj-prg.fr/~julien.marche/Ref_GL_GT/LinialHooryWigderson_expander_survey.pdf#page=65). For these maps **and their inverses** the unnormalized adjacency operator off the constants has eigenvalues at most $`5\sqrt2`$. We use the published statement, with factor two in both shears. For a base set $T$, apply the Laplacian to the indicator centered by $`|T|/h`$. Its quadratic form counts the crossing edges once and the squared norm is $`f(|T|)`$, where $`f(x)=x(1-x/h)`$. Hence

```math
|\delta_G(T)|\ge (8-5\sqrt2)f(|T|)\ge \tfrac89 f(|T|).
```

Replace each point by an eight-cycle numbered zero through seven. Match port $i$ at the tail of permutation $i$ to port $`i+4`$ at its head for $`0\le i\lt4`$. These edges form a perfect matching by bijectivity. A loop joins opposite ports, so no matching edge is a cycle edge. Parallel base edges use different ports. The result $H$ is simple and cubic, with $`8h`$ vertices and $`8h+4h=12h`$ edges.

**Cut estimate.** Given $`S\subseteq V(H)`$, put $`s=|S|`$ and count its crossing cycle and matching edges as $b$ and $c$. Round each cycle to its majority side, breaking ties toward exclusion, and let $T$ be the included base points. The number $d$ of moved ports is at most $`2b`$, since a split cycle has at least two crossings and at most four ports move. Thus $`\left|s/8-|T|\right|\le d/8`$ and $`|\delta_G(T)|\le c+d`$ because each moved port affects one matching edge. The function $f$ is 1-Lipschitz on $`[0,h]`$ by factoring the difference. Consequently

```math
\tfrac89 f(s/8)\le c+d+\tfrac19 d\le c+\tfrac{20}{9}b,\qquad
|\delta_H(S)|=b+c\ge\tfrac25 f(s/8)=\frac{s}{20}\left(1-\frac{s}{8h}\right).
```

This gives edge expansion at least $`1/40`$ on sets of size at most $`4h`$, hence connectivity. For $`8h\le3s\le16h`$ the last expression is at least $`4h/45=n/135`$ by concavity. At sizes zero and $`8h`$ the cut is empty. At sizes one and $`8h-1`$ it has exactly three edges. A bound linear in $s$ without the correction for the complement would fail.

## The contradiction and the width witness

Use one Boolean variable $`x_e`$ per edge of $H$. Set charge one at port zero of $`(0,0)`$ and zero elsewhere. The row at $v$ requires the XOR of its three incident bits to equal its charge. For each of the four wrong three-bit words include the clause false exactly on that word on the star. Use a positive literal for a zero bit and a negative literal for a one. Distinct stars and distinct words give $`4\cdot 8h`$ distinct clauses. Each edge occurs four times at each endpoint.

XOR over all rows gives a contradiction, since each edge is counted twice. Any proper set of rows can hold simultaneously. Root a spanning tree at an omitted vertex, put zero on all edges outside the tree and proceed up from the leaves. The edge to the parent can always make the current nonroot row hold. In particular even deleting just one row suffices.

For a subcube $U$ let $`\mu(U)`$ be the smallest number of rows that cannot hold simultaneously anywhere in $U$. This is the [Ben-Sasson–Wigderson support argument, JACM 2001, Theorem 4.4 and §6.1](https://people.inf.ethz.ch/emo/SatSem05/Papers/BensassonWidgerson01.pdf#page=13) applied directly to the node sets.

1. The full source has measure $`8h`$. Every nonempty leaf has measure one, witnessed by the row of the output clause. No nonempty node has measure zero.
2. If $`U\subseteq U_0\cup U_1`$, the union of two witnessing row sets blocks all of $U$, so $`\mu(U)\le\mu(U_0)+\mu(U_1)`$. In an order with children first, the first node with $`3\mu(U)\ge8h`$ must be internal. Its children have smaller measures than the threshold, so $`3\mu(U)\lt16h`$. This uses one node of the actual DAG even if that node has many parents.
3. Choose a minimum blocking set $S$ for that node. Let $e$ cross its boundary with endpoint $`v\in S`$. Minimality supplies a point of $U$ satisfying $`S\setminus\{v\}`$. It must fail the row at $v$. If $e$ were free, flipping just that bit would repair the row and leave every other row of $S$ unchanged, still inside $U$. This is impossible.

Thus all $`|\delta_H(S)|`$ crossing coordinates are fixed together. The cut estimate gives $`w(S_{F_q})\ge4h/45`$. The proof uses neither a restricted query order nor a count of paths.

## Preserving the exact width with four occurrences

Index the eight occurrences of each edge in a fixed order, for example lexicographic by vertex and forbidden word. Replace that bit by four new copies, giving two occurrences to each copy. Require the four implications around a directed cycle of the copies. For each arc $`u\to v`$ use five fresh variables $`t,a,b,c,d`$ and the following seven clauses. The last six are the [Berman–Karpinski–Scott enforcer, 2003 report, §2.1](https://theory.cs.uni-bonn.de/ftp/reports/cs-reports/2003/85249-CS.pdf#page=3).

```math
\begin{aligned}
&(\neg u\lor v\lor\neg t),\\[0pt]
&(t\lor a\lor\neg b),\quad (a\lor b\lor\neg c),\quad
(b\lor c\lor\neg d),\quad (b\lor c\lor d),\\[0pt]
&(t\lor\neg a\lor\neg d),\quad(t\lor\neg a\lor d).
\end{aligned}
```

Each copy now has four uses. The five private variables have counts $`4,4,4,3,4`$. Group the $`4n`$ distinct variables playing the role of $c$ in consecutive triples and add one all-positive clause per group. This works since $`3\mid n`$. All clauses use three distinct variables. They are distinct because the copied originals project to distinct clauses, the arc clauses use private variables, and each added triple uses three separate arcs. The counts are

```math
N=4n+5\cdot4n=24n,\qquad
32h+7\cdot4n+4n/3=32n=4N/3.
```

**Upper bound on width.** Resolve the two clauses that differ only in the sign of $d$ and contain both $b$ and $c$ to get $`b\lor c`$. Resolving successively with the clauses containing $`\neg c`$ and $`\neg b`$ gives $`a\lor b`$ and then $`t\lor a`$. The last two clauses give $`t\lor\neg a`$. Resolve to get $t$ and then $`\neg u\lor v`$. All widths are at most three. By chaining these binary clauses along simple directed paths, derive implications in both directions between a chosen representative and each other copy. For each copied original, replace one literal at a time by the corresponding signed representative using one appropriate implication. The other two underlying variables are distinct, so the replacement leaves width three. This recovers the original formula on representatives and proves unsatisfiability on **all** inputs, allowing arbitrary inconsistent copies and helpers. Appending a minimum-width refutation gives $`W(R_q)\le W(F_q)`$ since every refutation of $`F_q`$ uses a width-three axiom.

**Lower bound on width.** Map each old assignment to equal copies and all private bits one. Every auxiliary clause holds, and a copied original fails precisely when its old clause fails. Pull back each node of any subcube DAG for $`R_q`$ along this map. A cube becomes empty or a cube with at most as many fixed bits. Covers and the full root survive inverse image. Discard empty nodes and bypass single-child steps as above. Every remaining leaf necessarily names a copied original, so relabel it by the old clause. The resulting DAG solves $`S_{F_q}`$. This proves the reverse inequality without giving the solver a consistency promise. In particular $`W(R_q)=W(F_q)`$.

**Matching a prescribed length.** For $`3\mid N`$ and $`N\ge2598`$, take

```math
q=\left\lfloor\sqrt{(N-6)/288}\right\rfloor,\qquad
r=(N-288q^2)/3.
```

Then $`q\ge3`$, $`r\ge2`$ and $`N\lt288(q+1)^2+6\le576q^2`$. Pad disjointly with $`3r`$ variables in three groups $`A_i,B_i,C_i`$ indexed modulo $r$. For every index and $`j,k\in\{0,1\}`$ include $`A_i\lor B_{i+j}\lor C_{i+k}`$. These $`4r`$ triples are distinct and use each new variable four times. A refutation can ignore them. Conversely set all padding bits to one in the same pullback. Width stays exactly $`W(F_q)`$, so $`W(R(N))\ge4q^2/45\ge N/6480`$.

## Why the control stays narrow

Use the [three-component formula and independent trace, revision b013d5cf](https://github.com/amcnamara/research-complexity/blob/b013d5cfb2037c12dfa4676bfb46210b08a179e0/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-twelve/review.md#resolution-using-only-binary-resolution-steps), writing $t$ for its size parameter. Its full variable count is $`N=21H_0+11Z+37D`$ with $`H_0`$ parity coordinates, $Z$ switches and pads, and $D$ occurrence leaves, including contributions from all three components. Indeed, before filling there are $`H_0+Z+17D`$ variables and $`4H_0+2Z+4D`$ missing incidences, each costing five private variables. Every clause has three distinct variables and every variable has four incidences, hence $`3\mid N`$. The pyramid alone already has $`t(t+1)`$ parity coordinates.

The refutation uses only the pyramid component. Its singleton intervals are true, two immediate predecessors imply their parent interval, and the apex is false. Truth is encoded by odd parity of a pair. As above, recover the copy implications in width three. Along the archived relay triangles these give both directions between each leaf and its representative. Replace copied literals by representatives, resolve the two pad values for a pair, and resolve consecutive switches for a length-six word. The partial word plus its outstanding switch fits in six positions. This recovers the parity encodings of the pyramid clauses.

To remove a true predecessor pair $`a,b`$ use $`a\lor b`$ and $`\neg a\lor\neg b`$ with the recovered $`a\lor\neg b\lor C`$ and $`\neg a\lor b\lor C`$. Resolving on $b$ twice gives the two signs of $a$ with $C$, so a third resolution leaves $C$. For each forbidden even word of a consequent, eliminate the first predecessor for both odd words of the second and then eliminate the second. Induction gives truth of the apex, contradicting its encoded falsity by the same elimination. Each interval costs constantly many steps since copy paths have bounded length. This is a width-at-most-six proof with $`O(t^2)`$ inferences and no weakening. The other components and every helper remain in the domain. No lower bound on the optimal width of this control is needed.

## Use in lifting

For a formula on $L$ variables in the table, give Alice all addresses in $`[m]^L`$ and Bob all $L$ tables of $m$ bits, independently unrestricted. The lengths are $`L\lceil\log_2 m\rceil`$ and $`Lm`$ bits, excluding unused address codes. Return any original clause false on the indexed word. Theorem 11 uses the actual $`w=w(S_F)`$ and outer alphabet size two. For example at $`m=L^2`$ its base $`m/(2Aw\log(mL))`$ is at least $`L/(6A\log L)`$ by $`w\le L`$. For large $L$ this exceeds one, so for the hard rows the exponent can be bounded below by $`L/6480`$. At fixed $m$ or $`m=\lceil(\log L)^3\rceil`$ the displayed base at the actual linear width tends to zero. This observation concerns direct substitution only. A useful smaller-gadget bound on physical rectangle DAG nodes would require a further argument. There is no circuit conclusion here.

## Attribution and checks

The expander spectrum is an established external input. The balanced-support method and the Boolean width equivalence are established as cited above. The [earlier pointer comparison, revision ad22606d](https://github.com/amcnamara/research-complexity/blob/ad22606d54e6ab33601a9e61b3446b3e5fbfcdf2/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-synth-pointer-bits/width.md#keeping-exactly-four-occurrences) already uses port cycles and projection of regular triples for a real-degree test. It chooses permutations by existence and spends 317 variables per edge. Here the explicit eight-port construction, grouping of occurrences into four pairs, 24 variables per edge, width equality and padding give the matched resolution comparison. No priority claim.

[CSLib Frontier at 5e232e88](https://github.com/cslib-community/cslib-frontier/blob/5e232e88820c060d511553d42682003091bc816a/CslibFrontier/Logics/Propositional/Resolution/Tseitin.lean#L221) has the multigraph resolution lemma `minBalancedCut_le_of_refutableInWidth` in a later toolchain. [Alexandrov, v1, December 2026](https://arxiv.org/abs/2612.19438v1) treats finite resolution tests in Rocq. Neither is used as a dependency. The search included the shared program and Lean indices, semantic results where available, S2AG CS v2 dated 2026-11-10, arXiv updates through 2026-12-25, and references and citing leads for the JACM and CCC articles by DOI. Older citation edges and local vectors were incomplete. No separate updated edition was assumed.

[Support.lean](Support.lean) checks `LiftWidth.balanced` and `LiftWidth.paid_cut`. The hypotheses use a finite cover ranked downwards, a full root, a failed row on each leaf, satisfiable proper row sets, and edge flips that preserve a node when the edge is unpaid and toggle only the inside endpoint on each cut. Take the paid set to be the fixed edges, or the underlying edges of fixed copies after pullback. Empty preimages are allowed. Both declarations use only `propext`, `Classical.choice` and `Quot.sound`. The graph, parity instantiation, width equivalences, numerical bounds and control remain hand arguments. Independent review of this ticket is open.

[checks.py](checks.py) tests all base cuts for $`q=1,2,3,4`$, every cycle pattern, every support and all 4,096 edge words at $`q=1`$ (minimum balanced cut four, 128 odd defect sets). Of 6,507 ordered covering triples of three-bit cubes, 6,021 admit a bypass and 486 require a split. It checks the local implication table, incidence counts and symbolic projection at selected lengths. The archived trace replays widths six at sides 2, 3, 4 and 8. At the side-eight **pyramid component** length of 61,494 variables and 81,992 clauses, $`q=14`$ gives a matched lower bound of 18. At the **full** control length for $`t=512`$, the inventory gives 56,391,345,186,354 variables. The arithmetic gives $`q=442496`$ and width at least 17,404,685,335 without materializing that instance.

Run from the checkout root with the pinned sibling Mathlib checkout.

```sh
set -eo pipefail
work="$PWD/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-width"
ref=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-twelve
git diff --exit-code b013d5cfb2037c12dfa4676bfb46210b08a179e0 -- "$ref/inventory.py" "$ref/resolution.py"
python3 -B "$ref/inventory.py"
python3 -B "$ref/resolution.py"
python3 -B "$work/checks.py"
node graph/github_math.cjs "$work/width.md"
export PATH="$HOME/.elan/bin:$PATH"
cd ../math
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean --version
lean -t 0 -DwarningAsError=true -j 2 --root="$work" "$work/Support.lean"
```
