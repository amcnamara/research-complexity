# One final maximum on every generic pair wall

**Confirmed for the supplied-graph statement.** I checked [the pinned result](https://github.com/amcnamara/research-complexity/blob/36f62235494ea83b670c2282df818456ce933f81/programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/results/po-edge.json), [proof](https://github.com/amcnamara/research-complexity/blob/36f62235494ea83b670c2282df818456ce933f81/programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-edge/result.md) and [radius argument](https://github.com/amcnamara/research-complexity/blob/36f62235494ea83b670c2282df818456ce933f81/programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-edge/radius.md) at `36f62235494ea83b670c2282df818456ce933f81`. All seven ticket files and the result matched the frozen review's pin.

For $`n\ge 2`$ and $`D=n(n+1)/2`$, fix **any** supplied valid $s$-gate graph. It uses only the prices and zero, binary maximum and addition, with unrestricted depth, sharing and repeats. One replacement graph works for every pair and every price generic for that graph in the specified relative interior.

| Assertion | Finding |
|---|---|
| All signed integer prices, including ties | The new output differs from the supplied value by twice an integral support value. |
| Every gate before the final maximum | Even exposed length, including inactive comparisons and intermediate additions in multipliers. |
| Final two slots | Translated segments of the same even length, with points allowed. |
| Final maximum | Strict switch across the wall and odd length. The quantifier includes points missed by the auxiliary arrangement test. |
| Paid size | At most $`C(s+D+1)^6`$ for an absolute $C$. The same bound applies with $`s=S(n)`$ to the stronger terminal minimum in the assignment. |

**First missing implication.** The replacement may be larger. To draw a size conclusion one would still need to price the simultaneous production of the two slots, or justify a bound on how many walls a gate can serve specifically in a size minimizer.

## Frozen attack on a triangle

I previously checked the opening transfer note in `po-check`, including the odd-edge rule, and had seen the sprint context. This exposure and the new test were frozen before disclosure of the present parent. I tried to force inconsistent choices of the last slot around a three-way tie. If each winning cone used one fixed slot throughout, the three pairwise transitions would require a two-coloring of a triangle.

Take the two-bit slice with prices $`(a,b,-8N)`$ where the fourth word is strictly inactive. The local support is $`A=\max(0,a,b)`$. Check also the fixed control $`3A+2\max(0,a)+2\max(0,b)`$. It preserves the local residues and introduces even bends. [The exact test](triangle.py) uses the published duplicate and flat comparisons, with the conservative eleven-gate scale for the two-variable chart. Write $`N=2^{4\ell}`$ where $`\ell`$ is the bit length of the clipping multiplier $M$ in this test. Each entry gives the second slot minus the first one step before the center, at the center and one step after it.

| Center in units of $N$ | Step | Triangle | Control with extra bends |
|---|---|---|---|
| $`(0,-1)`$ | $`(1,0)`$ | $`(-1,0,1)`$ | $`(-5,0,5)`$ |
| $`(-1,0)`$ | $`(0,1)`$ | $`(-1,0,1)`$ | $`(-5,0,5)`$ |
| $`(1,1)`$ | $`(0,1)`$ | $`(-1,0,1)`$ | $`(-3,0,3)`$ |

The right point of the first row and left point of the third row both have $a$ as strict winner. They choose opposite slots. At $`(N,-N)`$ in the same winning cone the slots tie. Thus the attempted contradiction imposes an extra restriction on the last comparison inside a cone. At the inactive hinge tests the triangle had zero change and the companion had length two. At the triple tie the test uses only the center value. These are transverse fixtures, with no claim about a global graph from the slice.

## Why the rank test protects both samples

Write $F$ for the supplied support. Here $`C_n`$ has the bit and pair-product vertices $`p(x)`$, and validity means $`F(u)\equiv h_n(u)\pmod 2`$ at every integer price $u$. There is at least one comparison since a linear form cannot have the required odd changes. Each pair has an exposed segment by the quadratic product-of-distances test. On open neighboring regions, translating a deep integer probe by a coordinate unit gives the target slope residues. Convexity and continuity then force the slope difference to be $`\lambda d`$ with $`d=p(y)-p(x)`$ and $`\lambda`$ a positive odd integer, since one singleton of $d$ is a signed unit. Initially work away from intersections of distinct formal gap hyperplanes. This is dense in each wall.

**Trial safety.** With the notation of the pinned radius proof, a positive guard separates every amplified gap $`q_i=6s_i(u)`$ strictly below $r$ or above $`2r`$ in magnitude. Equality at a threshold gives zero guard. From the center to any point of the tested segment the variation of each amplified gap is at most $`12Hr/K\lt r`$. Thus every large sign stays fixed. The two clipping widths are either zero or at least $`Mr`$. On small gaps the right input passes and the difference is recorded. On large gaps the indicated input passes and the record is zero. The frozen bounds $`Jr`$ on the first two probes and $`2m(\max_i\alpha_i)J^2r=Mr`$ on the third justify the induction, even for a repeated child. The last bound follows by applying each frozen row to the two scaled directions separately before subtracting.

**Cancellation test.** For any small index $i$, divide its third reading by the positive trial scale for analysis. The coefficient at position $`a+D(b+Dj)`$ is

```math
n_{j,a}n_{i,b}-n_{j,b}n_{i,a}
```

for a small row $j$, and zero for a masked row. The two coordinate indices lie between zero and $`D-1`$ inclusive, so reduction modulo $D$ twice recovers the ordered coordinate pair and leaves $j$. Every signed digit has magnitude less than the base $T$. A zero total forces its lowest digit to be divisible by $T$, hence zero. Iteration removes every digit. This only needs uniqueness of the all-zero expansion. Rank above one therefore gives an absolute reading at least $r$, killing the trial. At rank at most one all readings vanish. The analysis uses no division gate.

**Unreachable choices.** Fix a vector in the common kernel of the frozen small rows. Evaluate *formal* choices on that vector, regardless of whether they realize its signs. Both slots of each frozen small comparison coincide there. Varying the small choices preserves every wire value there by induction, including wires outside the active output. Thus all possible small gap rows annihilate the same kernel. When rank is one the zero sets of all nonzero rows coincide because the graph is homogeneous. Rank zero allows no cut. Transversality of the fixed direction follows by the same lowest-digit argument on nonzero formal rows. Off the possible cut, induction gives strict comparisons or local identities on ambient neighborhoods.

**Existence and ties.** At a nonzero ordinary wall point outside the excluded intersections the least positive trial exists by the norm term. Exactly the zero gaps are small, since every nonzero amplified gap has magnitude at least three times this trial. Freezing the ties preserves the values there. Any nonzero small rows therefore share a zero plane and the trial passes. Every positive passing trial at this wall must cut at the center, since otherwise $F$ would be locally linear. The maximum defining the radius is attained and bounded by the contributing trial. It is continuous even at changes of trial.

For the consecutive-dilation identity, subadditivity bounds both differences by $`F(u)`$. A half-segment without an interior cut has a common supporting slope at the center and both sample directions by continuity. Its difference equals $`F(u)`$. A zero radius gives equality on both sides by homogeneity. This proves the envelope at arbitrary prices. At a central cut both samples of each sign keep the same slope on neighborhoods. Their equal displacement terms cancel, so the two signed differences are the two linear continuations even if the radius itself bends.

## Physical gates and the exact genericity quantifier

The radius uses doubled inputs **before** any comparison. Each physical component in this part has even slope coordinates by induction, including every possible maximizing choice. The initial doublings are linear. At the shifted inputs, adding linear wires and taking partial sums preserves even jumps. In the shifted copies the two cross sums at a maximum differ by exactly the signed comparison gap. A strict choice persists. At an identical tie their physical values agree as local functions, so their one-sided slopes also agree. Both cases preserve even jumps. This argument is per physical gate and uses no cancellation between paths.

Let $`B_*`$ denote the sum of the two negative components at closure. Its jump $`J_*`$ is even. Adding it before the last maximum makes the two slots locally the linear continuations plus the common $`2B_*`$. This gives equal lengths $`2J_*`$ and translates by the two continuation slopes. The final length is $`2J_*+\lambda`$. Globally the output is $`F+2B_*`$. Both supports are integral on integer prices, and adding twice another lattice support preserves the allowed form with unrestricted lattice slack.

**Removing the auxiliary exclusions.** Take a price generic only for the resulting graph. Along a relative neighborhood in the pair wall, every exposed vertex set of every wire is constant. Strict inequalities persist by finiteness, and a tie of distinct vertices persists by the assigned definition. The two final slots tie on the entire wall by continuity from the dense set above. All earlier lengths and the terminal faces thus have the verified properties on this neighborhood.

For an explicit check of strictness, orient a coordinate to take value one on $d$. Write the two projected face intervals as $`[a,b]`$ and $`[c,e]`$. Equal even widths and odd hull width imply

```math
c-a=e-b,\qquad c-a\equiv 1\pmod 2.
```

The input faces lie in the terminal exposed segment. Their translation is therefore exactly $`(c-a)d`$. For a sufficiently small displacement $z$, all nonexposed vertices remain strictly below the exposed ones. The slot difference is $`(c-a)d\cdot z`$ because the exposed faces are translates. This proves the strict switch on opposite sides even at a price excluded by the original formal arrangement. Higher target ties need only the global value identity.

## Rate and minima

Set $`L=s+D+1`$ and write $m$ for the number of supplied maxima. Every formal slope coordinate is at most $`2^s`$, even under repeated doubling. In the radius notation the constant $`B=2^{s+2}`$ satisfies $`s+2\le L`$. The exponents of $`T=B^3`$ in the directions and row weights are bounded by $`L^3`$ since $`m\le s`$. Thus those powers are at most $`X=2^{3L^4}`$. The same bound covers $B$, $`D+1`$ and $m$. The pinned formulas give

```math
H\le J\le X^3,\qquad K\le X^4,\qquad M\le X^9 .
```

Every fixed multiplier, including $`K+1`$, needs at most $`27L^4+1`$ bits. A binary addition chain uses at most twice the bit length in additions. There are $`m+1`$ trials. Each makes three passes over the supplied graph with two input incidences per gate, a constant number of clips per comparison and linear-size sums and extrema over comparisons and coordinates. The initial gaps, four shifted copies and final operations fit in $`O(L^2)`$ total scalar operations before expanding multiples. Each signed binary operation then costs at most four positive gates with shared components. There is no traversal per formal choice, price, pair or fan-out path. This establishes an absolute sixth-power upper bound on physical gates.

The unrestricted minimum $`S(n)`$ is attained since the target support is a finite maximum of zero-one linear forms. The assignment defines $`T(n)`$ using **all** the terminal requirements, including equal translated child faces. The replacement of a minimizer satisfies these stronger requirements, while every such replacement is valid. Thus

```math
S(n)\le T(n)\le C(S(n)+D+1)^6 .
```

The rate is an upper bound relative to the supplied size. Neither optimality of the exponent nor preservation of minimality was tested or established.

## Verification and attribution

**Replay.** Both pinned Python files reproduced their recorded counts. Per form the parent replay had 150 value identities, 20 odd and four even crossings, 136 accepted rank tests and 48 rank-two rejections. The independent triangle check evaluates three exact integers per wire. A common maximizing slot at the endpoints of each half-interval certifies affinity there by induction. Thus a second difference is an exact jump. The check expanded the binary multiples and recorded 1,659,308 addition occurrences and 5,712 earlier maximum occurrences, 44 shifted flat ties and 18 rank-two rejections. These are test visits across fixtures. The size estimate above counts shared wires once.

**Lean.** All eleven parent declarations passed. [WallAudit.lean](WallAudit.lean) separately checks signed-digit vanishing, exponent separation, rejection given a nonzero minor reading, preservation on the common kernel for arbitrary formal choices, both clipping masks, strict displacement bounds, strict switching from the interval data and the fixed constant bounds. The ten new axiom reports use subsets of `propext`, `Quot.sound` and `Classical.choice`. The integer mask and sign lemmas test the local algebra. The real inequalities, identification of probe coefficients, geometric premises, whole-graph classification and operation count are written proofs. No end-to-end Lean formalization is claimed.

**Attribution.** [WALL at the cited published revision](https://github.com/amcnamara/research-complexity/blob/c691460ccd4b460f8770211cf61912e67aab2ca0/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/surviving-jumps/concentration.md) already gives the signed extrapolation, three probes, rank argument and positional minor encoding. The [opening note](https://github.com/amcnamara/research-complexity/blob/c691460ccd4b460f8770211cf61912e67aab2ca0/programs/geometric-complexity/sprints/parity-of-optimization/TRANSFER.md) supplies the pair conversion and edge parity. The audited steps include early doubling, consecutive dilations, closure before the maximum and control of every physical jump. Signed net cancellation alone would leave the intermediate parity question unanswered.

[Zhang, Naitzat and Lim, ICML 2018, Proposition 5.1 and Theorem 5.2](https://proceedings.mlr.press/v80/zhang18i/zhang18i.pdf#page=6) cover tropical rational descriptions. [Masden, v1, Lemma 16](https://arxiv.org/pdf/2207.07696v1#page=4) imposes genericity and supertransversality for its zero-count rule. Here repeated gates and open ties are allowed. The comparison used the semantic paper index and citation lookups for the two preprints, the Zhang arXiv DOI and the Masden journal DOI. The arXiv snapshot ran through 29 December 2026. Outgoing coverage for Zhang and the Masden journal record was incomplete. Later editions and all citing papers were not exhaustively reconciled. Priority remains open.

## Replay from the repository root

```sh
set -eo pipefail
rev=36f62235494ea83b670c2282df818456ce933f81
base=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets
for file in controls.py replay.py; do
  git show "${rev}:$base/po-edge/$file" | python3 -B -
done
git show "${rev}:$base/po-edge/OddWall.lean" | (cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --stdin)
python3 -B "$base/po-check-wall/triangle.py"
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$base/po-check-wall/WallAudit.lean")
node graph/github_math.cjs "$base/po-check-wall/review.md"
```
