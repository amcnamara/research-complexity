# Resolution gives a sufficient transfer, with a specific extra price

Let $Y,Z$ be the [two closures (7)](https://github.com/amcnamara/research-complexity/blob/dae211a12f12ebfd2d815c4a3d620a48410d9960/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-proof-deficit/decision.md#which-ordinary-decision-is-needed) for the global proof presentation with $m$ labels, budgets $a,b$ and positive circuits $U,V$. This argument works for **any deficit**. It concerns ordinary DAG resolution. No efficient search for a refutation or a new encoding is assumed.

## The transfer

Use shared variables $z$ for the labels. The left formula on $z$ and private variables asserts

```math
U(S)=1,\quad |S|\le a,\quad
\bigwedge_i(\neg S_i\lor z_i).
```

The right formula asserts $`V(T)=1`$, $`|T|\le b`$ and every $`\neg T_i\lor\neg z_i`$, using its own private variables. The projections are exactly $Y$ and $Z$. In particular the conjunction is unsatisfiable **if and only if** global intersection holds. Either a satisfying assignment gives a disjoint pair, or a disjoint pair can take $`z=S`$.

Take CNF with private variables recording gate values, including the prefix thresholds for the counts. Use the truth conditions for each binary gate and unit clauses for the required outputs. This costs $`O(c+m^2+1)`$ literals and variables, since constants and each gate have bounded descriptions. There is no unfolding. Shared variables have only positive occurrences on the left and only negative occurrences on the right. More generally use **any** pair of CNFs with these polarities, disjoint private variables and these same projected sets.

Given a resolution refutation with $s$ lines, feasible monotone interpolation gives a positive separator with at most $`2s`$ gates. See [Krajíček, Theorem 6.1, manuscript p. 18](https://www.karlin.mff.cuni.cz/~krajicek/interpol.pdf#page=18) for polynomial size and [Pudlák, Theorem 2 and proof, author manuscript pp. 5–6](https://users.math.cas.cz/~pudlak/interpol.ps) for the line construction. The published Lean statements for [the negative polarity](https://github.com/cslib-community/cslib-frontier/blob/6ce1d4ecf037ffd5d07161f0267d7549507f0dd2/CslibFrontier/Logics/Propositional/Resolution/Interpolation.lean#L609-L614) and [extraction](https://github.com/cslib-community/cslib-frontier/blob/6ce1d4ecf037ffd5d07161f0267d7549507f0dd2/CslibFrontier/Logics/Propositional/Resolution/Interpolation/MonotoneExtraction.lean#L276-L289) give respectively the bound and two slots per line. I compared both source files at `6ce1d4ecf037ffd5d07161f0267d7549507f0dd2`. I did not rebuild that project.

Here is the count directly. Split a line into a left part with left private literals and positive shared literals, and a right part with right private literals and negative shared literals. Maintain a gate $h$ such that a left model falsifying the left part forces $`h=1`$ and a right model falsifying the right part forces $`h=0`$. Left axioms use zero, right axioms one. Weakening preserves the gate. At a left private pivot take OR and at a right private pivot take AND. Indeed on the side owning the pivot at least one parent part must be false, on the other side both are false whenever the corresponding child part is false.

At a shared pivot $`z_i`$ with parents $`D\lor z_i,E\lor\neg z_i`$, take $`h_D\lor(z_i\land h_E)`$, writing the subscripts for the two parent lines. For a left model falsifying the residual left part, $`h_E=1`$ and if $`z_i=0`$ also $`h_D=1`$. For a right model falsifying the residual right part, $`h_D=0`$ and if $`z_i=1`$ also $`h_E=0`$. This proves both invariants with two binary gates, sharing by line. The empty clause gives the separator.

Evaluate it positively on the left tests, expose the result after the $n$ raw inputs, take both branches equal to the last port and pay even for the unused majority switch. This gives a **total** code. On every port word the output equals a projection. There are $`n+1`$ ports and at most

```math
c+2s+2(n+1)^2+3
\qquad (12)
```

gates including one NOT. The two banks were originally positive on separate abstract inputs. This circuit uses only the left bank on the actual raw input. Thus a polynomial refutation length would replace the binomial factor even with growing $d$.

## How much freedom in the CNF?

If arbitrary polynomial-size redescriptions **preserving both projected sets** are allowed, a polynomial line bound is equivalent to polynomial positive separation of (7). To see the converse let $G$ be a positive separator of size $g$. Strengthen the above pair with the following private conditions.

* On the left, some $`u\le z`$ satisfies $`G(u)=1`$.
* On the right, some $`v\ge z`$ satisfies $`G(v)=0`$.

Both projections are unchanged by taking $`u=z`$ or $`v=z`$. The comparisons give the same shared polarities. Duplicate the gate descriptions privately, once per side. Resolve through $z$ to obtain $`\neg u_i\lor v_i`$ for each input, and propagate the implication through the two copies gate by gate. At AND, the left gate implies both left children, hence both right children, hence the right gate. At OR, either left child implies the corresponding right child and hence the right gate, and the left gate implies their disjunction on the left. Each step uses a bounded number of resolutions with the binary gate clauses. Constant gates use unit clauses. The output implication contradicts the new unit clauses. This needs $`O(m+g+1)`$ lines. The original left and right constraints can remain unused.

This converse uses a separator supplied in advance. It gives no procedure to find one. Nor does a separator for (7) follow from a total code required to agree only on the raw image by this argument.

## A fixed encoding can be expensive even for a projection

The following control uses only proof length. Fix **any** unsatisfiable CNF $F$ on $p$ variables with no tautological clauses. For large $p$ take

```math
m=2p+1,\quad d=\lceil\log_2 m\rceil,\quad a=p,\quad b=p-d\ge1 .
```

Use two labels for each variable, representing its positive and negative literals, and a final label $r$. Write $`F^+`$ for the AND of the same clauses on the corresponding positive labels. Let

```math
U=r\lor\left(F^+\land\bigwedge_{i=1}^{p}(x_i^+\lor x_i^-)\right),
\qquad V=r .
\qquad (13)
```

The two labels in a pair are independent. Their left tests are both zero, the last test is the sole raw bit, and the right tests are the duals. A short left set avoiding $r$ would choose exactly one per pair and satisfy $F$. Thus **every** short accepting set on either side contains $r$, even away from the image. Each singleton $`\{r\}`$ is short, so (7) consists precisely of the two opposite faces for $r$. The raw bit and the full separator are projections. The presentation costs $`O(p+|F|)`$ with binary trees for individual clauses and conjunctions.

Fix the following direct encoding in the transfer. Express $`U(S)=1`$ by attaching $`S_r`$ to each positive clause and to each pair clause. This flat CNF for the left test is part of the choice. For the budgets use prefix threshold gates with the labels ordered by consecutive pairs, then $r$. At each position use the usual OR of the preceding entry and the AND of the new bit with the preceding lower entry. Give both gates their private defining clauses.

There is a substitution of each variable by a constant or a literal that leaves exactly $F$ after discarding tautologies, repetitions and false constants.

1. Set $`S_r=z_r=0`$, every other $`z_i=1`$ and $`T=\{r\}`$. Use $`S_{i,+}=x_i,S_{i,-}=\neg x_i`$. This is a substitution between propositional formulas for the proof-length comparison only.
2. All right counts are constants. On the left, after $i$ complete pairs the count is $i$. Immediately before completing pair $i$ the count is $`i-1+x_i`$. Thus each threshold wire is a constant or $`x_i`$. An intermediate AND at the first position of a pair is zero or $`x_i`$. At the second it is zero or $`\neg x_i`$, since $`x_i\land\neg x_i=0`$. The last position adds zero. Under these substitutions every gate clause is a tautology and both final count requirements hold.
3. The implications to the shared word and the pair clauses are true identically. The remaining left clauses are exactly those of $F$.

A resolution refutation projects without increasing its line count. For each non-tautological image keep a derived subclause. At a constant pivot use the parent whose pivot literal becomes false. At a literal pivot if a parent image is tautological while the residual union is not, the complementary pivot is already in that parent's residual. The other parent image is then a non-tautological subclause of the union and suffices. Otherwise use an existing subclause missing its pivot, or resolve the two subclauses if both pivots remain. The final image is empty. Thus $s$ for this encoding is at least the resolution length of $F$.

For concreteness take $p$ through sixteenth powers and apply [Ben-Sasson and Wigderson, Definition 4.18 and Corollary 4.20, p. 158](https://people.inf.ethz.ch/emo/SatSem05/Papers/BensassonWidgerson01.pdf#page=10) with $`\epsilon=7/16`$, density $`\Delta=p^{1/16}`$. The exponent $`p\Delta^{-4/(1-\epsilon)}`$ equals $`p^{5/9}`$. The probability of satisfiability is at most $`2^p(7/8)^{p^{17/16}}`$, tending to zero, since the clauses on three different variables are independent draws with uniform signs. Consequently there are polynomial-size choices requiring $`\exp(\Omega(p^{5/9}))`$ lines. This use of existence is compatible with exact nonuniform circuit costs. No distributional error enters (12) or (13).

Hence global intersection does not force polynomial resolution length for this fixed encoding. The same control has an immediate separator and admits a short refutation under redescription. It gives no lower bound on unrestricted positive circuits, ordinary decisions or majority extensions.

[Project.lean](Project.lean) checks the two local prefix identities after a complementary pair, the subclause case when one residual contains the opposite pivot, and the copy-or-resolve step for two subclauses. The four reports use at most `propext`, `Classical.choice` and `Quot.sound`. The encoding, induction over proof lines, gate count and application of the published proof-length theorem are mathematical arguments.
