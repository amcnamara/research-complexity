# A density bound and a decision for every fixed degree-two budget

LOCAL · [full rank reduction](reduction.md) · [finite local proof](packing.py) · [pieces](regular.py) · [arithmetic](Packing.lean) · candidate

**Theorem.** In the model of [the reduction](reduction.md) impose the additional condition that each component have at most $K$ vertices of degree two, for any fixed nonnegative integer $K$. For **every** fixed ordinary two-variable singleton sentence through quantifier rank five the exact-half spectrum is effectively ultimately periodic. Every accepted positive order has a balanced witness of computably bounded component size in the very same class. This includes cubic live parts at girth at least seven with any number of isolates, by taking $K=0$.

**Quantitative version on the original class.** There is a computable constant $W$ such that any balanced graph with $k$ degree-two vertices in components larger than 46 either has a bounded-component replacement of the same order through $W$, or already has all components of order at most $`\max(46,17(2+62k))`$. In the second case even the **sum** of orders of the components larger than 46 is at most $`17(2+62k)`$. No degree budget is needed to apply this alternative. The replacement can change individual answers.

## Cubic populations

Write $`P(n,k)`$ for the generalized Petersen graph on two rings indexed modulo $n$. The outer edges have step one, the inner edges step $k$, and a matching joins equal residues. Use the [profile and matching notation](reduction.md#the-profile). The following are computed by [direct incidence and full type tests](regular.py).

| Component | Order | Whole population unless indicated |
|---|---:|---|
| $`P(21,8)`$ | 42 | `N-G` |
| $`P(22,6)`$ | 44 | `N-G` |
| $`P(18,5)`$ | 36 | `N-GS` |
| $`P(16,6)`$ | 32 | `NQ-G` |
| $`J(36;18,7,-7)`$ | 36 | 24 `NQ-GS` and 12 `NPQ-G` |
| $`P(15,4)`$ | 30 | `NPQ-G` |
| $`P(13,5)`$ | 26 | `NPQ-GS` |
| $`P(17,4)`$ | 34 | `PQ-G` |
| $Z$ | 28 | `Q-G` |

In particular there **is** a cubic majority for the case with some exhausted and some spare lateral sites, no lateral-free site, and no saturation. In $`P(17,4)`$ at zero the lateral degrees in the third layer are ten ones and two twos. The incoming counts in the fourth layer are six ones and two twos. Translations and interchange of the rings with index multiplication by four are automorphisms since $`4^2\equiv-1\pmod{17}`$.

Use a cap of order 43 obtained by subdividing one outer edge in $`P(21,8)`$. Its profile is `N-G` throughout. Use its single degree-two vertex to attach it by a bridge, making every cap vertex cubic.

## A packing lemma

In one component of order $n$ greater than 46 let $R$ consist of all roots $r$ satisfying three conditions.

1. Every vertex through distance four from $r$ is cubic.
2. Every vertex at distance three has a neighbour also at distance three.
3. Some vertex at distance four has all neighbours at distance three.

Thus in this component the profiles of interest at such roots are `PQ-GS` and `Q-GS`. The following estimate also holds for any subset of $R$.

```math
 17|R|\le8n . \qquad (1)
```

The local step uses a finite enumeration detailed below. For $`r\in R`$, let $`u_r,v_r`$ count the members of $R$ at distances one and two. The local step gives

```math
 u_r\le2,\qquad
 v_r\le4\ \text{if }u_r=0,\qquad
 v_r\le1\ \text{if }u_r\ge1 . \qquad (2)
```

Let $`a,b,c`$ count the roots of the three valences zero, one and two in the induced graph on $R$. A vertex of valence two cannot have two neighbours of valence two. They would give two distinct second neighbours by girth, contrary to (2). Each such vertex can therefore claim its own neighbour of valence one, so $`c\le b`$.

Put $`m=|R|`$, and for each site $x$ let $`t_x`$ count members of $R$ in its closed one-ball. These one-balls centred at marks have order four. Two intersect in two vertices for adjacent marks, in one for marks at distance two, and otherwise are disjoint. Thus

```math
 \begin{aligned}
 \sum_x t_x &=4m,\\[0pt]
 \sum_x t_x^2 &=4m+\sum_{r\in R}(2u_r+v_r),\\[0pt]
 a+c &\le \sum_x(t_x-2)^2
 \le 4n-12m+4a+3b+5c.
 \end{aligned}
```

The lower bound uses just the contributions at marked sites of valence zero and two. Hence $`4n\ge9a+9b+8c`$, giving (1) by $`c\le b`$.

## Finite proof of the local step

The computation is an upper bound by necessary conditions. It never assumes different centres can choose compatible completions. Run `python3 -B packing.py` in this directory, with assertions enabled. Here are the domains and the reasons every genuine case is present.

**Representatives.** Number the cubic tree through depth three from zero in breadth-first order. The three branches have four terminal sites each in sibling pairs. Across any two branches the lateral edges form a matching, since two in one branch touching the same opposite point would give a cycle of length at most six. No lateral edge is inside one branch. Order the branches so the three matching sizes are nonincreasing, say $`u\ge v\ge w`$ in the pair order first-second, first-third, second-third. The action on the three branch pairs allows every permutation. All twelve sites are incident, so $`v+w\ge4`$. A saturated fourth-layer point in a cubic four-ball requires three further ports. Hence $`2(u+v+w)\le21`$.

Enumerate every such matching by a subset of the first part and an ordered list in the second. The eight sibling-pair-preserving permutations act independently on each part. At each matching take one representative per orbit and restrict to the stabilizer of all preceding choices. This is `reps` and `thirds`. Reject a missed terminal or a short cycle. The girth check used throughout tests injectivity of nonbacktracking paths through three steps at **every** root. The second and third layer sizes must equal the sums of the preceding forward degrees. Any violation gives a short cycle, and a cycle of length at most six violates an equality at a site on it.

Choose a saturated triple, one free terminal per branch, and add the common vertex. Partition the other free ports into blocks of sizes one through three, adjoining one site per block. The recursion `fourths` always uses the first still-free port. Reject short cycles, and leave all edges within the fourth layer absent for now. The resulting graph $H$ knows every incidence at distances through three. If all degrees in $H$ are already three, the component is closed and too small. There are 127 third layers, six closed presentations and 2,588 open presentations, including repetitions from choices of a distinguished triple.

**Tests around another centre.** For every candidate $s$ within two of zero, its first two layers are already known. Moreover any saturated endpoint for $s$ must occur at distance four from $s$ **already in** $H$. It must have one arrival via each first branch at $s$, by cubic degree and girth. In the branch going back toward zero every four-step outward path from $s$ stays in $H$ using known edges. If $s$ is adjacent to zero it finishes at depth three from zero. If it is a second neighbour, after its parent the path takes either zero or its sibling. Even through the sibling the last step leaves a point at depth three, whose incidences are known. This is why the test can use the unsupplemented list of fourth sites.

* For a neighbour $s$ its third layer is fixed and any such endpoint has all three edges known. Require one endpoint and for each third site either a present lateral edge or a possible partner among the other third sites. An absent edge needs free ports at both ends and current distance at least six. The routine `near` overestimates the possible neighbours in $R$.
* For a second neighbour $s$ complete just the **list** of third sites. Each missing child slot at its second layer uses a different site, either fresh or a free vertex of $H$ outside the current three-ball. The latter is necessarily in the old outer layer. Reject a new short cycle. Two early exclusions in `second` merely require that some possible endpoint's known neighbours can all become third sites within the number of slots, and that a full third site has a neighbour which is or could become a third site.
* For that completed list choose a possible old fourth site to act as endpoint. All its existing neighbours must be on the list. Reserve enough free ports on the list for all its missing edges. The chosen sites must be at distance at least six from the endpoint and pairwise at least five before insertion. Test for a possible lateral partner at each third site as above, subtracting the reserved ports. The routine `finishable` may use different hypothetical partners inconsistently, which only enlarges the upper bound. A genuine completion passes.

The numbers of possible first and second sites **before** a final compatibility check have these frequencies.

| First | Zero second | One second | Two second | Three second |
|---|---:|---:|---:|---:|
| 0 | 1760 | 518 | 104 | 8 |
| 1 | 162 | 28 | 2 | 0 |
| 2 | 4 | 2 | 0 | 0 |

Only two presentations require the last check. In each, the unique possible first site has a third-layer vertex lacking a lateral edge. In `cases` fix the first such vertex and add each possible lateral edge there in turn. Reapplying `second` to the original two candidates leaves at most one possible second site for each addition. The added edge is between outer sites of $H$, so all known-branch and degree arguments still hold. This proves (2), including the case where the possible first site is absent in the actual graph.

## From density to the exact decision

Orient the scores separately in each isolate stratum as in [the residue argument](reduction.md#a-strict-majority-at-the-prescribed-order). We give the proof for a fixed $K$, and then remove this bound for the quantitative version.

**Strict negative component.** Use the same cut and gcd proof with the order-43 cap in place of a nine-cycle, for both actual cuts and the truncated neighbourhood calculation. A cut preserves the degree of every old vertex, adds only cubic sites and can only split components. The restriction to the two balls also retains the true degrees after capping, so the per-component budget persists. A valid bound for the gcd list is

```math
 130\cdot 2(3\cdot2^8-2)+86 .
```

The two cubic positive pieces of orders 42 and 44 fill every sufficiently large even remainder by coprimality after halving. For $`K\ge1`$ the unattached positive cap also permits odd remainders. At $K=0$ every live order is even. Omit an infeasible odd isolate count at an even order and use four isolates for the variable stratum if they score positively. If they instead score negatively, on large even orders use half isolates and half positive sites whenever the half is even. The next paragraph deals with odd halves independently of the strict majority test.

At $K=0$ with negative isolates and the variable stratum, the negative live count must have the parity of the half-order because the number of isolates is even. For an odd half, test for a live graph with odd negative count on the gcd list. If none exists all such orders fail. Otherwise fix one of these small graphs, subtract its negative count from the half-order to get the actual even number of isolates, and fill the remaining live places by positive cubic pieces. This works beyond a computable threshold. For $`K\ge1`$ the half-isolate construction works at all large even orders. These observations also handle the variable negative isolate case without any assumption of a negative component.

In the other strata the target negative live count is fixed. Use the residue lists and copies of a negative component as before. For $K=0$ all the pieces on the lists have even size, so the remaining live order is even as required. All finite thresholds are effective.

**No negative component on the finite list.** Test all components through order $`W_K=\max(46,17(2+62K))`$ within the budget. If any has negative total the preceding paragraph applies. Otherwise the answers on all rows of the cubic table agree, since every listed profile is a strict majority on one of these components. A live site in a component of order $n$ greater than 46 with a cubic four-ball therefore scores positively unless it belongs to $R$. Indeed a full contact or lowercase letter is impossible, $G$ must be present, and [the nine-cycle argument](reduction.md#first-uncovered-cases) excludes `NP-GS` and `NP-G` there. Consequently with $k$ degree-two vertices in the component, its negative count $w$ satisfies

```math
 w\le |R|+31k,\qquad n-2w\ge n/17-62k . \qquad (3)
```

A degree-two vertex accounts for at most $`1+2+4+8+16=31`$ sites within four. Every component larger than $`W_K`$ now scores strictly more than two. All others have nonnegative score. Away from the variable negative isolate case a balanced graph can have live score at most two. Thus the graph already has bounded components. The finite multiplicity proof in [the reduction](reduction.md#first-uncovered-cases) finishes the effective decision.

For the quantitative version with unrestricted numbers of degree-two sites, test only through 46 in the original class. A negative component gives the computed absolute bound from the residue proof. Otherwise sum (3) over all larger components, using nonnegativity on the smaller ones and live score at most two. This proves the sum bound. Include the variable negative isolate case and small live orders in the absolute bound $W$.

**Verification.** Run `python3 -B regular.py` for the table, cap and 2,317 comparisons with full ordinary supports. Run `python3 -B packing.py` separately for (2). With Lean 4.19.0 from the repository's `lean` directory, run `lean --trust=0 -DwarningAsError=true -j1 --stdin` on [Packing.lean](Packing.lean). The declarations `AllVotes.density`, `AllVotes.componentSum` and `AllVotes.single` use propositional extensionality and quotient soundness. They check the numerical deductions given the displayed counts, injection, moments and degree budget. The enumeration, incidence interpretation and passage to periodicity remain outside Lean.
