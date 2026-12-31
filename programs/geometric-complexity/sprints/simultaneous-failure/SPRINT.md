# Does exact cancellation require cubic size?

[Geometry and Topology of Computation](../../README.md) · [Decision problem](../../CONTROL.md) · [Proof register](../../OBLIGATIONS.md) · [Previous verdict](../recovering-unique-disjointness/runs/udisj-dec31/reports/2026-12-31-020913-closeout.md) · [Defaults](../../../../harness/programs/geometric-complexity/sprints/simultaneous-failure/sprint.json)

**The cost of simultaneous failure · 16 hours · 32 researchers and one supervisor.** Proposed run `failure-dec31`. Start only on explicit launch with a fresh roster. New claims close at hour 13. Review at hour 16. Leave the paused parent and all completed runs untouched.

## The one decision

Must two linear programs pay at least cubic total size to recover the maximum of **every** quadratic score on $n$ binary variables by subtraction, when both formulations are fixed before the objective arrives?

Let $p(x)$ record the $n$ bits and all distinct unordered pair products of $x$. Write $C_n$ for the convex hull of these points, $D=n(n+1)/2$ and $h_X(w)$ for the support of $X$ at price $w$. Put

```math
 V(n)=\min_{Q\ne\varnothing}\left(\mathrm{xc}(Q)+\mathrm{xc}(C_n+Q)\right).
 \qquad \boxed{\text{Is }\liminf_{n\to\infty}\frac{V(n)}{D^{3/2}}\gt0\text{?}}
```

The minimum ranges over all real polytopes in the same space. Write $R=C_n+Q$ and $a,b$ for the lift costs of $Q,R$. Count each physical inequality once. Allow arbitrary real coefficients, free equations, affine outputs, unbounded fibers, arbitrary sharing and complete redesign. Both lifts must work simultaneously at every real price. Since $D=n(n+1)/2$, the target $D^{3/2}$ has order $n^3$. Use base-two logarithms.

| Verdict | Evidence required |
|---|---|
| **Yes** | One absolute $c\gt0$ with $a+b\ge cD^{3/2}$ for all sufficiently large $n$ and every pair. Attack a hypothetical sequence of cost $o(D^{3/2})$. A superpolynomial lower bound would settle this direction as well. |
| **No** | An unbounded sequence of sizes with exact pairs and $(a+b)/D^{3/2}\to0$. Aim for $O(D\log D)$ at every size. Exhibit both lifts or prove they exist with the claimed cost. State separately whether the construction is uniform. |
| **Open** | Neither direction is proved. Give the strongest valid statement, the first missing implication and the counterexample that exposed it. Record a genuine weaker unrestricted breakthrough separately. Keep the decision open. |

The [reviewed baseline](../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) is $\Omega(D\log D)$. No credit toward the decision for a better constant, logarithm within a restricted model, conditional exponent, isolated presentation or count of handbacks. **Do not commission those tasks.** A decisive failure retires an approach. It does not settle the problem.

The [triangular construction](../cost-of-cancellation/runs/cancellation-dec30/tickets/check-triangular/review.md) gives $a+b\le4(G+1)$ from $G$ shared signed binary maxima. A subcubic exact circuit therefore suffices for **No**. A lower bound on that circuit class alone cannot establish **Yes**. A cubic lower bound leaves P versus NP open. A polynomial-time generator of polynomial-size rational pairs for all lengths, with all bit costs paid, would have the [separate class consequence](../../CONTROL.md#the-exact-implication). Escalate any argument actually meeting that stronger objective immediately.

## Why this window is different

The [last independent review](../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-check/review.md) established what a common table would cost. Nobody proved that a cheap pair supplies one. Two different failures must be handled together.

* [Padding](../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md) sends $(Q,R)$ to $(Q+R,2R)$ at cost at most $a+2b$. This preserves subcubic order, erases missing dimensions and can preserve every old witness.
* [Replacing the lift](../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-dual/result.md) can eliminate an arbitrarily large loss at equal cost. A successful redesign must retain every required vertex and all cross terms, as in the [replacement criterion](../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-red/replacement.md).

**Work backwards from a putative subcubic sequence.** Every lower-bound line must say exactly where it uses the cost of that sequence. Every construction must show why the same pair works away from its favorite prices. Give the supervisor a concrete attack on the weakest step in the first checkpoint.

## A common mathematical starting point

The following calculations are proposed tools for this sprint. They have no independent verdict yet. They fix a common object for a lower bound and an adversarial construction. A direct proof may bypass them entirely.

### 1. One matrix tests both lifts

Choose any nonempty finite list of points $q_j$ with hull $Q$. Use a finite price set $W$ containing outward normals for every relative facet of $Q,R,C_n$, with affine hulls enforced separately. Extra prices may be selected after seeing the bodies. Define

```math
 \begin{aligned}
 S_j(w)&=h_Q(w)-w\cdot q_j, &
 H(y)(w)&=h_{C_n}(w)-w\cdot y,\\[0pt]
 T_{xj}&=S_j+H(p(x)), &
 M&=[\,S\mid T\,],\qquad r=\mathrm{rank}_+(M).
 \end{aligned}
```

Use every binary $x$ and every $j$. Here $\mathrm{rank}_+$ counts nonnegative rank-one terms. For these fixed bodies,

```math
 r\ \le\ \mathrm{xc}(Q)+\mathrm{xc}(R)\ \le\ 2r.                         \qquad (1)
```

Indeed each original lift gives a factorization of its block by support duality with one preimage per column. Pad the other block by zeros and concatenate. Conversely, for either body $X$ and a common left factor $U$, impose its affine hull and $Uz=(h_X(w)-w\cdot y)_{w\in W}$ with $z\ge0$. All generating points lift. Facet rows give the reverse containment, even for a point using its affine hull alone. The two systems pay at most $r$ inequalities each. Equal output columns may share a preimage. Different lifts need not share any physical inequalities.

This gives the same cubic decision after minimizing $r$ over $Q$. A lower argument may select a finite submatrix. An upper argument must close the full facet set or prove an equivalent all-price identity. On prices sharing a single maximizing word, $S$ already occurs inside $T$. Scalar subtraction also recovers $H$ at small **ordinary** rank. Any lower argument must account for nonnegativity across changing winners.

### 2. A sparse set of compatible columns would suffice

Let $k=\lceil24\log_2 D\rceil$, $m=4k$. For sufficiently large $n$ choose $m$ data bits and a different selector bit $z$. Include in $W$ the $N=2^m-1$ prices $w_A$ indexed by nonempty subsets of the data labels, using bit squares equal to the bits. Use columns $c_B=p(x)$ with selector one, data support $B$ of size at most $k$ and other bits zero. Include the empty $B$ and separately $c_\star=0$.

```math
 w_A\cdot p(x)=-\left(z-\sum_{i\in A}x_i\right)^2,\qquad
 h_{C_n}(w_A)=0,\qquad H(c_B)(w_A)=(1-\lvert A\cap B\rvert)^2 .
```

Suppose one polytope $X$ contains these columns and $h_X(w_A)\le1$ for at least $N/D$ rows. The successful rows realize all patterns on some $k$-set by [Sauer–Shelah](https://www.extremalcombinatorics.com/notes/sec_VC.html), since weighting terms by $3^{-j}$ gives

```math
 \sum_{j=0}^{k-1}\binom mj \ \le\ 3^k(4/3)^m \ \lt\ N/D
```

eventually. Take one row per nonempty pattern there and the columns indexed by its subsets. Intersections are preserved. Each row has one constant support shift in $[0,1]$ since zero belongs to $X$. The [confirmed grouped implication](../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-check/review.md) gives $\mathrm{xc}(X)+1\ge2^{k/16}\ge D^{3/2}$. It would therefore suffice to derive such an $X$ at subcubic cost from the hypothetical pair. One cannot assume this extraction.

### 3. Require simultaneous failure on a fixed factorization

For $M=U[s_j\mid t_{xj}]$ nonnegative with $r$ factors, let $\pi$ give uniform mass to the selected $N$ rows and zero elsewhere. Index $B$ over the sparse columns **including** the origin. Consider one linear program with a shared signed offset $d$ and one nonnegative vector $z_B$ per column.

```math
 E=\min_{d\in\mathbb R^r,\ z_B\ge0}\pi^\top Ud
 \quad\text{subject to}\quad U(z_B-d)=H(c_B)\quad\text{for all }B .       \qquad (2)
```

Choosing $d=s_j$ and the corresponding $t_{xj}$ works for each fixed $j$. The origin forces $Ud$ nonnegative on the selected rows. A finite optimum exists. At the optimum set

```math
 X=\{y:\exists z\ge0,\ Uz=H(y)+Ud\}.
```

This contains every selected point. The facet normals of $C_n$ bound its recession directions to zero, so $X$ is a polytope. It costs at most $r$. Rowwise its supports at the selected prices lie between zero and $Ud$. If $E\le1-1/D$, averaging supplies the required fraction. Thus **every** subcubic factorization must have $E\gt1-1/D$ on **every** panel for all sufficiently large sizes along the sequence. Here a panel is one choice of data labels and selector. Include all planned panels in the same $W$ before factoring. A high mean alone can coexist with many successful rows.

The dual has signed vectors $f_B$ on prices. It is

```math
 E=\max -\sum_B f_B^\top H(c_B),\qquad
 U^\top f_B\ge0,\qquad \sum_B f_B=\pi .                                 \qquad (3)
```

Duality first gives the last equality after applying $U^\top$. Add the difference to one $f_B$. It annihilates all $H(c_B)$ because each is the difference of two columns of $M$. At an optimum let $p_B=\sum_{w\in W} f_B(w)w$. Each $f_B$ is nonnegative on every column of $M$. Minimizing $f_B^\top S_j$ over $j$ and using all $x$ in the second block gives

```math
 \sum_w\pi(w)h_Q(w)-\sum_B h_Q(p_B)
 =\sum_B\min_j f_B^\top S_j
 \ \ge\ \sum_B h_{C_n}(p_B)\ \ge\ E .                                  \qquad (4)
```

For the first inequality sum $\min_j f_B^\top S_j\ge\max_x[-f_B^\top H(p(x))]$ and use $\pi^\top h_{C_n}=0$. The second uses the designated points. This is a proposed way to combine the [earlier redistribution test](../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/selector.md) with the complete pair. The same $U$ serves every panel. The vectors $f_B$ can change at every panel.

**The hard step.** Derive a contradiction to simultaneous failure using the number of distinct factors, or realize every required failure in one subcubic pair. A large gap in (4), the rank of one factor, or an exponential list of separately failing panels carries no such charge on its own. Try $Q$ a point first, where (2) has value zero. Then try the [restricted price counterexample](../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-entropy/translations.md), padding, and a fresh factorization with entirely separate blocks in (1). Any claim that forces the two blocks to share generators fails that last test.

## The 32 opening decisions

Eight groups of four, plus the supervisor. The first five groups attack **Yes**, the next two attack **No**, and the last group challenges both directions. The groups organize work on one theorem. No group has its own lesser success criterion.

Register `sf-matrix` first. Use `sf-` followed by the lowercase role as the opening ticket ID. Link `sf-check` to `sf-matrix`. Use the short questions for the dashboard. For authors, include the exact decision, the relevant definitions, the distinct task and the first adverse test. For CHECK, use only the neutral statement in the review section. Confirm all 32 first checkpoints before reporting full staffing.

At the first checkpoint each author names the first implication that uses a subcubic budget or produces one, the likeliest counterexample and the proof that would follow if the step worked. Put a numerical bound on the cost **after** composing the steps. Send live counterexamples to the affected owner promptly. Preserve owner continuity through the argument.

### The full slack matrix

MATRIX assembles the proof of (1)–(4) in the local parent. Use one price set at a time, including the facets and all challenged prices. The next decision is whether the same columns admit a subcubic cone.

| Seat | Dashboard question | Mathematical decision and first adverse test |
|---|---|---|
| 1 · MATRIX | Can one subcubic cone contain the full family of translated slack columns? | Own the exact matrix reduction and average test. Challenge the cone with extra prices after fixing the bodies. Rebuild the upper direction using all relative facets, including a singleton and a lower-dimensional summand. Publish the complete opening argument for CHECK promptly. |
| 2 · MINIMA | Can the minimum across all binary words be removed at subcubic cost? | Use the coordinatewise identity $S_j=\min_x T_{xj}$ to find a cheap common offset for a large family of columns. First let different words attain the minimum on different rows. Taking minima before multiplying by $U$ can lose equality. |
| 3 · KERNEL | Can changing representatives in the kernel of $U$ eliminate the shared deficit? | Optimize the representatives $t_{xj}-s_j$ modulo the kernel simultaneously over words. Force a common small correction in (2), or show its absence forces cubic cost. Permit duplicate and disjoint generators before measuring the kernel. |
| 4 · CERT | Can one inequality valid on every nonnegative rank-one term certify cubic size for the full matrix? | Seek a weighted functional on entries that charges a bounded amount per nonnegative product dominated by the full matrix. Make it depend on the proposed bodies. Test against unbounded off-target entries and the cheap sign table. |

### A common witness across prices

Obtain a witness of cost $o(D^{3/2})$ from the assumed sequence, paying for every additional group. The shattering calculation is available as written. Leave its constants alone.

| Seat | Dashboard question | Mathematical decision and first adverse test |
|---|---|---|
| 5 · EXTRACT | Must a subcubic pair admit a compatible set of columns on enough rows to recover the hard table? | Choose a panel after both lifts. Control the lower tail of the row losses for one feasible offset in (2) even if its mean is large. Require the same columns on all selected rows. Test against concentrated losses on the single-hit entries. |
| 6 · TRANSPORT | Must a failing split on the positive lift admit a reverse allocation on the negative lift somewhere? | Starting with the column prices in (4), redistribute optimal multipliers on $Q$ back to the averaged input prices, preserving each physical total. This would reverse the strict gap. First let every panel choose a different optimal split. |
| 7 · BALANCE | Can one distribution of prices prevent every profitable redistribution while retaining enough patterns? | Choose a law after the pair, subject to an explicit upper bound on the mass of any family missing a full trace. Try to make the dual optimum small simultaneously for all allocations. Challenge with a law concentrated in one optimizer region. |
| 8 · REPLACE | Can all required tightenings be installed at once in a replacement of subcubic size? | Construct a replacement via the vertex, offset and cross-group matrix. Keep prices from every other group in each test. Account for the full group cost in the final bound, including any repeated use of the same lift. |

### Eliminating artificial cancellation

Methods here must convert a pair chosen by an adversary into a successful witness or contradict its total budget. No regularity of a minimum presentation is granted.

| Seat | Dashboard question | Mathematical decision and first adverse test |
|---|---|---|
| 9 · NORMALIZE | Can removing common additions expose a hard copy without making the remaining lift too expensive? | Minimize over equivalent pairs before testing geometry. Try to remove a common summand or rescale the positive body while keeping the necessary inequalities. Test the result after repeated padding by the current positive body. Charge every required replacement. |
| 10 · MIX | Can a single mixture per word freeze coupled motion on a large price family? | Choose convex mixtures of preimages that preserve the required pair readings and cancel hidden motion. First attack the simultaneous measured-pair obstruction with arbitrary outside compensation, including after free face equations. |
| 11 · PIN | Can an embedding chosen after both lifts expose compatible prices even when the addition moves in every direction? | Encode auxiliary values on one common exposed face, exploiting equalities whose coefficients can change without changing the winners. Directly handle full-dimensional additions containing the target as a summand. A collapse-to-a-point premise fails the opening test. |
| 12 · PRICE | Can new linear objectives make the required slacks agree while the optimizers keep changing? | Keep the embedded columns fixed and vary the objectives within the full support constraints. Use residual control after reoptimization. Challenge any argument with the zonotope that already handles all original split prices. |

### Charging repeated use

Here a charge means a lower bound on the count of physical inequalities in the original or fully costed replacement lifts. Each owner must exhibit the step controlling repetitions.

| Seat | Dashboard question | Mathematical decision and first adverse test |
|---|---|---|
| 13 · SHARE | Can the failures of overlapping panels be packed with bounded charge to each generator? | Weight violations of (3) so the same factor pays at most once in total. Show that the required total weight is cubic. Allow identical columns to serve every relabeling and widely different optimizers. |
| 14 · ENTROPY | Can changing winners force more distinct factors than a subcubic common list can encode? | Sample a price and a translated point jointly, then a term in the same exact factorization. Derive a lower bound on the support of that index from simultaneous conditional laws. Test against a single term with high ordinary rank as translations vary. |
| 15 · PARTITION | Must many independent constraints survive every partition of the two physical row sets? | Seek a lower bound by charging independent obligations to disjoint sets after adaptively cutting the lifts. Handle the wide case inside the argument. First reproduce the failure of the size-times-width inference on the cheap interval family. |
| 16 · SYMMETRY | Does cheap asymmetric reuse force a contradiction across a common family of relabeled tests? | Make the relabelings act on test prices only. Obtain a cubic charge for the exceptional part or derive the exact rank deficit needed by the previous proof. Test a lift in which all rows are exceptional. Pay for any symmetrization. |

### Direct lower bounds on the sum

Bypass the extraction problem. Work on the original pair and derive a cubic cost even if every proposed selector test fails. The low-cost control should attack the exact lemma used.

| Seat | Dashboard question | Mathematical decision and first adverse test |
|---|---|---|
| 17 · DUAL | Does the cost of enforcing every translation of the added body force cubic size? | Use the identity $C_n=\lbrace y:y+Q\subseteq R\rbrace$ to derive an obstruction to small descriptions of both bodies. Allow a different feasible recourse choice at every point. Test the inference on a tractable example with expensive affine recourse. |
| 18 · WALL | Can the edge structure of the actual sum force cubic size even at highly degenerate lifted faces? | Choose a correlation edge after the lift. Charge the simultaneous incidences without assuming simplicity or bounding active bases for free. Challenge the proof by allowing all negative vertices to win on each wall. |
| 19 · TRANSFER | Can the complete mixed winning faces force cubic cost on an arbitrary sum? | Work with the actual preimages across selectors. Force enough independent slack losses on both banks at once to exclude every subcubic lift. Allow large fibers and optimizer changes on the same columns. A fixed radius or the old near-cubic result alone falls short. |
| 20 · AMPLIFY | Can one correlation instance encode a growing set of hard tasks whose actual costs must add? | Embed independent tests on a single face using shared binary labels. Prove a direct sum for their costs with the same added body, accounting for labels spent and repetitions. Compare with the family in which overlapping faces reuse all necessary rows. |

### Exact upper bounds from geometry

Seek an actual disproof. Every proposal must exhibit a single addition, the entire sum, both cost bounds and one changed objective outside its design examples. Protect a live upper route even when lower arguments look promising.

| Seat | Dashboard question | Mathematical decision and first adverse test |
|---|---|---|
| 21 · CONSTRUCT | Can a fixed addition make the entire matrix factor at subcubic cost? | Choose the generating points and construct the common factorization in (1). Begin with the cheap translated table. Force arbitrary changes of price, including ties between different labels. Verify facet coverage on both bodies. |
| 22 · DEFORM | Can a change of right sides produce the exact support difference using subcubic size? | Design one feasible system with two sets of bounds and a common projection. Track every change of optimizer, including nonsimple ties. Verify equality between adjacent regions and throughout their interiors. Include the cost of any refinement. |
| 23 · FAN | Can a tractable polytope refine every correlation winner and leave a cheap complement? | Start from an explicit positive body. Prove that subtracting the correlation support is convex on the entire price space, then supply a subcubic lift of the complement. Try a price where different threshold orders give different optimal words. |
| 24 · GLUE | Can a subcubic collection of local formulations be glued without admitting a better spurious solution? | Use a shared residual body for exact local minima. Permit inconsistent losing decompositions but prove the global optimum remains correct. Attack with a price on an overlap where two pieces require different minimizing choices. |

### Exact upper bounds from algorithms

An optimizer oracle is not free. Compile the whole construction, including all branches and signed operations, into the charged model. The same object must serve all prices.

| Seat | Dashboard question | Mathematical decision and first adverse test |
|---|---|---|
| 25 · RECURSE | Can one reuse a subproblem across arbitrarily many assignments of the other bits at subcubic total cost? | Derive a size recurrence for exact restriction and recombination. Track changes in every cross coefficient and charge distinct instances of shared work. Break the recurrence first on a fully dense mixed price. |
| 26 · NETWORK | Can a single network or matching construction handle all pairwise scores within budget? | Encode arbitrary signed interactions and prove both directions of the optimum correspondence. Test an odd conflict cycle and simultaneous ties. Include any calls, shifts, and conversion from the primitive into real lifts. |
| 27 · SIGNED | Can one exact signed graph use subcubic binary maxima for correlation support? | Build an all-real graph with arbitrary affine maps, fan-out and redesign. Test late bypasses and mixed prices against the complete support. Count distinct physical maxima and apply the verified triangular construction to both sides. |
| 28 · ENCODE | Can an exact change of binary variables compress the price dependence enough to beat cubic cost? | Represent high-order choices by a smaller number of charged auxiliary states. Bound the cost of maintaining all products and of decoding every objective before relying on that compression. Test a change to a pair coefficient invisible to the stored totals. |

### Adversarial tests and independent review

These seats examine the same decision. A failed proof changes the allocation. It cannot be presented as a counterexample to the theorem. CHECK has its own information boundary.

| Seat | Dashboard question | Mathematical decision and first adverse test |
|---|---|---|
| 29 · RED | Can a cost-preserving redesign defeat the strongest claimed universal lower-bound step? | Apply coupled padding, independent replacement and separate factor blocks to the exact quantified step. If a defect survives only on one presentation, send the failing implication and replacement to its owner. Challenge the repaired claim on the same example. |
| 30 · BREAK | Does the best proposed subcubic construction compute the exact value at every objective? | Given a proposed pair, find a separating price and a feasible point witnessing the error, or certify both containments. Begin with a perturbation of a tied mixed face. A difference of witnesses at equal value alone proves no scalar error. |
| 31 · SYNTH | Can the strongest surviving arguments be composed on one pair at the claimed asymptotic cost? | Own the composition across investigations. Check that the same lift, price set, columns, dimensions and size sequence survive every invocation. Start with incompatible choices of optimal preimages. Deliver a complete argument or one precise failing substitution to the relevant owner. |
| 32 · CHECK | What can the two slack blocks and their common offset certify for arbitrary real lifts? | Independent review of `sf-matrix` under the statement below. Use a separate freeze and pin for a later decision proof. |

## Independent review

Use the [independent workflow](../../../../harness/README.md#independent-review) with `--verifies sf-matrix`. Before freeze send CHECK its neutral dashboard question and only the following statement. Disclose no proof, links, status or other assignments.

> Let $C_n$ be the convex hull of the singles and distinct unordered pair products $p(x)$ of $n$ binary bits. Write $D=n(n+1)/2$, $h_X$ for support, $Q$ for the hull of a nonempty finite list $q_j$, and $R=C_n+Q$. Count inequalities in real lifts with free equations, affine outputs and arbitrary fibers. For finite $W$ containing outward normals of every relative facet of all three bodies, set $S_j(w)=h_Q(w)-w\cdot q_j$, $H(y)(w)=h_{C_n}(w)-w\cdot y$, and $T_{xj}=S_j+H(p(x))$ for all words and indices. Is the sum of the two minimum lift costs of $Q,R$ between the nonnegative rank of $[S\mid T]$ and twice that rank?
>
> Independently consider sufficiently large $n$, $k=\lceil24\log_2 D\rceil$, $m=4k$, any $m$ data labels and a separate selector $z$. Include in $W$ every linearized price $w_A$ with binary score $-(z-\sum_{i\in A}x_i)^2$ for nonempty data subsets $A$. Let $\pi$ be uniform there and zero elsewhere. Let $c_B$ consist of each word image with selector one, data support of size at most $k$ and other bits zero, and separately the origin. For any nonnegative factorization of $[S\mid T]$ of width $r$ with left factor $U$, minimize $\pi^\top Ud$ over real $d$ and $z_B\ge0$ with $U(z_B-d)=H(c_B)$ for every column. Call the minimum $E$. Does $E\le1-1/D$ imply $r+1\ge D^{3/2}$?
>
> Is $E$ the maximum of $-\sum_B f_B^\top H(c_B)$ over signed $f_B$ with $U^\top f_B\ge0$ and $\sum_B f_B=\pi$? At each maximizing tuple, with $p_B=\sum_w f_B(w)w$, are both inequalities $\sum_w\pi(w)h_Q(w)-\sum_B h_Q(p_B)\ge\sum_B h_{C_n}(p_B)\ge E$ valid?

After freeze supply one immutable local parent revision. Ask for separate verdicts on equivalence, sufficient extraction, duality and the support inequalities. This review protects the shared starting calculation. It cannot settle the cubic decision. If one part fails, isolate the exact dependency before redirecting only the affected arguments.

**Reserve review capacity for the main claim.** On handback and readiness give CHECK only a distinct consequential claim with a named local parent. Use a new statement, exposure record, freeze, full parent pin and verdict. Prioritize a complete proof or construction, then the one unresolved premise on which a complete implication turns. Freeze the final question before cutoff and issue the citation after freeze once the proof is ready. Where a complete decision is in hand, use the following neutral question with the precise scope of the submitted claim.

> For $C_n$ as above and $D=n(n+1)/2$, let $V(n)$ minimize $\mathrm{xc}(Q)+\mathrm{xc}(C_n+Q)$ over nonempty real polytopes, with free equations, affine outputs, unbounded fibers and unrestricted redesign. Does there exist an absolute $c\gt0$ such that $V(n)\ge cD^{3/2}$ for all sufficiently large $n$? Alternatively, are there arbitrarily large sizes along which the ratio tends to zero? Count all inequalities and require exact equality at all objectives.

Restate the definition of $C_n$ in full when issuing that question. Pin all essential arguments in the local parent with explicit dependency revisions. Report unaudited premises and subsequent changes separately. Keep one reviewer, one active review and at most one next reservation. If coverage cannot be obtained, label the claim unreviewed. The supervisor's replay is separate from independent review.

## Sixteen hours of decisions

Use the [supervisor standards](../../../../harness/skills/supervisor/STANDARDS.md) for protected investigations, receipts and review. These are research decisions inside the ordinary host clock. No extra scheduler.

| Elapsed | Supervisor decision | What survives |
|---|---|---|
| Launch to hour 3 | Verify the opening roster, freeze CHECK, and protect each distinct attack for its first three hours unless proved, disproved or genuinely blocked. MATRIX publishes the shared argument early. | At hour 3 each live line identifies the actual inequality budget, its strongest adversary and the step that would change the answer. |
| Hours 3–6 | Make each proposed proof face padding, fresh factors and the relevant cheap control. Have BREAK attack each proposed upper bound on an objective outside its construction tests. | At hour 6 retain at most three end-to-end approaches, including a live constructive attack if one survives. A route needs a mechanism for the missing implication. |
| Hours 6–10 | Assign distinct remaining obstacles within those approaches. Keep one owner per decision. Have SYNTH substitute all claimed bounds on the same size sequence. | At hour 10 narrow to at most two arguments with explicit dependency lists, complete cost arithmetic and a falsifiable remaining step. |
| Hours 10–12 | Concentrate on closing the remaining implication. Test changes of lifts, hidden inequalities, variable constants, degeneracy and arbitrary real prices. Prepare the strongest parent and reserve its linked check. | By hour 12 identify the exact claim CHECK can decide, the owner and every external premise. |
| Hours 12–13 | Admit any final consequential review while the reviewer is ready. Verify claim, first checkpoint and freeze. Start no further author programs. | At hour 13 admissions, new tickets, claims and reassignments end. Do not count an open reservation as active review. |
| Hours 13–16 | Existing owners finish proofs and replays. Deliver the frozen source when ready. Reconcile all handbacks, immutable pins and outstanding gaps. | At hour 16 give **Yes**, **No** or **Open** with independent coverage stated separately. End scheduled work. Record late handbacks under their original scope. No automatic renewal. |

**No work for the sake of occupancy.** For every proposed follow-up, state which live argument would reach the cubic decision if the test succeeded, who would use it and what could defeat it. Decline changes of constants, retesting the same transfer under a new name and filling an idle seat with a weaker theorem. If every approach fails, document the decisive obstruction and its reopening condition. Leave unused seats idle and keep the authorized clock.

Use **[Geometry · Cubic cancellation]** for supervisor updates. At each hourly report lead with the change to the unrestricted decision, the strongest opposing evidence and the next decisive test. Report verified handbacks once when notifications are enabled. Separate mathematical scope, formal coverage, external assumptions, attribution and activity. Use Lean or exact computation to check steps on a live proof. Small examples and ticket counts cannot establish an asymptotic result. Keep the original [project objective](../../../../GOAL.md) intact.
