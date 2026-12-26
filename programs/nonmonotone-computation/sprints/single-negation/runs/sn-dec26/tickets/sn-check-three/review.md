# Strict success on three blocks

**CHECK · saving · confirmed.** All five comparisons in `sn-check-three` hold at the [pinned revision of sn-strict-success](https://github.com/amcnamara/research-complexity/blob/f44425c942e7430204e523885aee20354b2731c2/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-strict-success/three.md), `f44425c942e7430204e523885aee20354b2731c2`. In particular, a positive predictor on **any one** of the three blocks suffices for the converse. Extraction in the other direction promises **some** block. The family implication is conditional. No such universal law or unconditional polynomial simulation is proved here.

Take $`F=h_1\lor h_2\lor h_3`$ for arbitrary nonconstant increasing Boolean functions on disjoint raw inputs. Use nonuniform DAGs with unrestricted depth, sharing and redesign. Each binary AND or OR and each unary NOT, even on an input, costs one. Inputs, wires, constants and fan-out are free. Write $`S_j`$ for the minimum exact gate count with at most $j$ NOTs, $`s_i=S_1(h_i)`$ and $`B=2\sum_i(s_i+1)+80`$. An input-independent draw chooses a whole circuit. The NOT budget applies on every draw. Success applies on every input. The drawn bit can be nonmonotone. Prices below apply separately to maximum and mean cost, with arbitrary real probabilities.

## Independence and adverse tests

The statement-only freeze precedes this review's access to the parent and deferred brief. Prior exposure includes the same session's pair, adjacent-budget and signed-list reviews, the program and sprint background, related search hits, positive cofactors, shared gates, threshold prices and amplification. After freezing I also saw the supervisor's reference to earlier stopping work. I worked out simultaneous guard inversion, a single-cofactor argument, a four-draw weighted threshold test and the padded-family test before reading the pinned proof. The losing-prefix idea overlaps earlier work. I learned the weighted converse and uniform reweighting step from the parent. The seven-gate improvement below combines that reweighting with the single cofactor.

The frozen shared-switch objection is real for three tests at the same bottom. Let each block have a winning bit and an ignored bit, with guard the OR of all ignored bits. Each isolated losing replacement can spend the entire guard increase. After one such replacement the guard is already high. The proof needs one fixed losing prefix, selected for the whole law. It avoids averaging independent contexts, which would not by itself give the claimed support. A hard input distribution on every block would also have to defeat the pointwise guarantee on that selected block.

## Exact source and forward transfer

1. **Exact.** In [the two-cut proof](https://github.com/amcnamara/research-complexity/blob/f44425c942e7430204e523885aee20354b2731c2/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-strict-success/three.md#two-cuts-per-draw), write $`y=H(x,\neg g)`$, with guard $g$ and continuation $H$ positive. For a positive source take guard zero. The positive bits $`L=g\lor H(x,1)`$ and $`D=g\land H(x,0)`$ have values $`g\lor y`$ and $`g\land y`$. Each costs at most the original size by replacing the NOT with one binary gate. For a dummy guard take $y$ and zero. Both bits and the guard fit within $`2(s_i+1)`$ on source $i$. With $`A=\sum_i g_i`$ and $`W=\sum_i(L_i+D_i)`$, we have $`W=A+\sum_i h_i`$. The two-bit encoding of $A$ uses one NOT for the upper bit's complement and another for the lower bit's complement. When $`A=j`$, the selected odd cut $`[A\ge j]\land[W\ge j+1]`$ is exactly $F$. Tables, odd cuts, complements, low bit, masks and final OR use at most $`12+42+4+2+3+8+3=74\le80`$ gates beyond the three bundles. Thus $`S_2(F)\le B`$. [Direct inversion](independent.md#direct-inversion-of-three-guards) also gives $`S_2(F)\le\sum_i s_i+28`$.

2. **Forward.** For $`0\lt\epsilon\le1/3`$, take a one-NOT law at $`2/3+\epsilon`$ on $F$, with at most $t$ atoms and price at most $u$. The [prefix argument](https://github.com/amcnamara/research-complexity/blob/f44425c942e7430204e523885aee20354b2731c2/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-strict-success/three.md#extracting-one-positive-law) allows ties. Three increases each strictly above $`1/3`$ cannot fit in the mean guard $U$. On the selected block let $l$ be the bottom mean, $`T=l+2/3`$ and $Y$ the acceptance probability. Every guard increases weakly from the bottom, so $`U+Y\ge T+\epsilon`$ on winners. On every loser $`U+Y\le T-\epsilon`$. The two cuts per draw at a quarter of its mass each, and constants one and zero with masses $`(2-T)/4`$ and $`T/4`$, give acceptance $`1/2+(U+Y-T)/4`$. This yields success $`1/2+\epsilon/4`$, support at most $`2t+2`$ and maximum at most $u$ or mean at most $`u/2`$. The [single-cofactor proof](independent.md#one-restriction-before-seeing-the-input) strengthens success to $`1/2+\epsilon/2`$ with at most $`t+2`$ atoms at the same prices.

## Converse from one weak block

3. **Reverse.** In [the pinned converse](https://github.com/amcnamara/research-complexity/blob/f44425c942e7430204e523885aee20354b2731c2/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-strict-success/three.md#a-positive-advantage-in-just-one-block-suffices), relabel the designated block first. Let $P$ be its positive predictor at success $`1/2+\delta`$ with $`0\lt\delta\le1/2`$. The calculation below is pointwise, so neither symmetry of the blocks nor independence across different input words is required.

Set $`a(b)=2(P\land b_1)+b_2+b_3`$, $`W'=1+a(L)`$, $`Q=\bigvee_i D_i`$ and $`V=a(g)`$ except that $`V=3`$ on the all-high guard tuple. Although $V$ has an override, its three cuts are positive. Each is the corresponding cut of $`a(g)`$ OR the all-high flag. For uniform $`j\in\{1,2,3\}`$ the output is

```math
Q\lor[W'\ge j+3]\lor([W'\ge j]\land\neg[V\ge j]).
```

If $Q$ holds, every row accepts correctly. Otherwise $`0\le V\le3`$ and $`V\le W'\le5`$. The two tests pick the residues of the integers from $`V+1`$ through $`W'`$ modulo three. There are $`\min(3,W'-V)`$ accepting rows. At a loss the count is one unless all guards are high, in which case it is $`2P`$. Its expectation is at most one. A first-block win gives at least $`1+2P`$ votes, and any other win gives at least two. These are simultaneous lower bounds if several blocks win.

The second branch uses no predictor. Score the other pair by twice its guard sum plus its OR bit. Each of the four rows in [audit.py](audit.py) rises, falls once and rises again. The row with transition positions $`l,j,t'`$ computes $`C_{t'}\lor(C_l\land\neg C_j)`$ on the positive score cuts. All four are correct at the two endpoints and three at each interior score. Thus a uniform row succeeds at least $`3/4`$ on the full target except at a sole first winner.

Use this pair branch with probability $`\alpha=8\delta/(9+8\delta)`$. Charge it zero successes on a sole first winner. The two worst bounds agree,

```math
(1-\alpha)(2/3+2\delta/3)
=(1-\alpha)2/3+3\alpha/4
=2/3+2\delta/(27+24\delta).
```

Only one cut is complemented on either branch. The weighted tables cost at most 40 binary gates, plus two products with $P$, three gates for the override, two for $Q$ and four final gates including the NOT. The pair needs at most $`6+20+3+3=32`$ above its bundles. Both fit $B$. The predictor is computed once and shared even where counted twice. At most $`3t+4`$ circuits occur. Maximum is bounded by $`B+u`$ and mean by $`B+(1-\alpha)u\le B+u`$ under the respective hypotheses. The branch, row and predictor draw are independent of the input.

**Distinct test.** I fixed each of the 64 joint guard and target patterns and evaluated the actual pair rows against the full OR. With $`p=\Pr[P=1]`$, multiply success by $`9+8\delta`$ and subtract $`6+6\delta`$. This slack is affine in $`(\delta,p)`$. The allowed polygon is a triangle for each value of the first bit, including the zero-margin boundary for continuity. Its vertices are $`(0,1/2),(0,h_1),(1/2,h_1)`$. All 192 rational vertex tests passed, 50 at equality. This covers real predictor probabilities, even with arbitrarily small improvement. Deleting the override fails at an all-high loss with $`\delta=1/6`$ and $`p=1/3`$. The weighted error is $`4/9`$ and the full mixture succeeds at $`18/31`$ against a required $`21/31`$. The correction is present at the pin.

## Four draws and the family implication

4. **Four draws on copies.** Let $`M=S_0(h)`$, maximum $b$ and mean $u$. Ignore zero weights. Above the error cap $`1/3-\epsilon`$ a heaviest atom is exact. Its mass is at least $`1/4`$. [Restricting that draw alone](independent.md#four-atoms) gives an exact positive circuit of no greater size. Otherwise, including equality with the cap, there are four atoms. Bounding the other three forces each mass to be at least $`3\epsilon`$. Bounding the complementary pair forces each pair above the error cap. Hence at most one draw errs per input, even if the lightest atom has very small mass. Reweight uniformly only for extraction. At the stopped block the integer guard count with bottom value $l$ rises by at most one on a loser. The [pinned eight-cut test](https://github.com/amcnamara/research-complexity/blob/f44425c942e7430204e523885aee20354b2731c2/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-strict-success/law.md#three-or-four-atoms-at-arbitrarily-small-excess) separates at $`l+3`$ for cost at most $`2\sum_i u_i+72`$ with original sizes $`u_i`$. Since $`\sum_i u_i\le4b`$ and $`u\ge3\epsilon\sum_i u_i`$ at original weights, this proves

```math
M\le8b+72,\qquad u\ge\min\{M/4,3\epsilon(M-72)/2\}.
```

Using one cofactor for each row makes a three-of-four threshold suffice. The resulting stronger prices are $`M\le4b+7`$ and $`u\ge\min\{M/4,3\epsilon(M-7)\}`$. Both arguments allow the heavy case even with fewer than four draws.

5. **One polynomial.** Assume every increasing family satisfying $`S_2\le n`$ eventually has one-NOT laws of polynomial mean and pointwise success $`2/3+n^{-c}`$ eventually, for family-dependent bounds and $`c\gt0`$. [The maximization argument](https://github.com/amcnamara/research-complexity/blob/f44425c942e7430204e523885aee20354b2731c2/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-strict-success/result.md#uniformity-and-the-one-family-that-suffices) is valid because a size-$s$ output cone can depend on at most $`s+1`$ variables. Maximizing $`S_0`$ under $`S_1\le s`$ thus takes a finite search space. The single family uses the triple of a maximizer at every $`n=6s+86`$ for positive integer $s$, with constants elsewhere. The padding fits and the exact source costs at most $n$. Fix only the spare inputs and keep the guarantee at the padded length. One exponent and one polynomial therefore cover all sufficiently large $s$, even a sparse sequence of hard sizes. On each finite cube pool identical truth tables at minimum cost. Positive sampling and the Markov cost bound must hold on the same list. [A direct proof with a prefix table](independent.md#one-family-and-one-polynomial) gives that list and one polynomial $p$ bounding $`S_0(h)\le p(1+S_1(h))`$ for every increasing bit, including constants and the finite initial exceptions.

## Prior work and limits

* [Artsemyeu v1, Theorem 1.5(i), proof on pp. 8–9](https://hexagonmath.org/pdf/2612.06086v1#page=8) uses signed positive counts and a common losing restriction for packed copies, with bounded per-outcome size and empirical gap one sixth at success $`2/3`$. [Fathi v1, Lemma 7 and Theorem 9](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=9) supply positive cuts and deterministic width addition. I used the indexed v1 texts for these comparisons.
* [The hierarchy comparison, Lemma 4.1](https://github.com/amcnamara/research-complexity/blob/e2dddc7de005e0035eeb1a77443ae3463d225de9/preprints/NegationHierarchy.pdf#page=3) gives $`3(J-2E)\gt J`$ at three copies and one NOT. This is $`J\gt3E`$ for $J$ rows with at most $E$ errors. The [dyadic CHECK](https://github.com/amcnamara/research-complexity/blob/2f90744cff7ffeb096ca9557e533aaa64c9429f3/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-dyadic/review.md#independent-stress-test-for-the-stopping-claim) already tests the losing prefix. These are substantial overlaps. The converse here needs a construction starting with an advantage on just one block. Priority remains open.

This verdict covers only the five assigned comparisons. It excludes same-input width claims, optimality, other thresholds and other family variants. The missing implication for the saving obligation is existence of the required laws, even on the one extremal family. The next test is whether the strict advantage survives on that family with polynomial mean cost. Merely attaining two thirds gives no positive gap in this extraction.

## Replay and formal boundary

* The pinned `controls.py` replay gave 512 exact cases, 1,024 conditional counts, 3,072 rational mixture checks and six terminal restrictions at each of three margins. With guards and frozen outputs supplied, the exact circuit, pair row and weighted row cost 80, 36 and 57 gates including two, one and one NOTs respectively. These numbers include the gates forming the positive cuts. The weighted count also takes $P$ as supplied. Pinned `cells.py` reported 13,900 forced-exact and 3,650 reweighting cases in its four-atom test.
* Pinned `Three.lean` checks `slice`, `positive`, `cuts`, `voteBounds` and `mixture`. The forward weights use a common denominator. The votes quantify over all Boolean guard, answer and predictor patterns. `Support.lean` checks `heavyThree`, `lightFour` and `fourCut` for counts. The other declarations `oddCut` and `single` are outside this verdict.
* [Extractor.lean](Extractor.lean) checks the stopping disjunction, single-cofactor inequality, finite real-weight transfer, mean price, light masses, threshold truth table, numerical case split and simultaneous inversion identities.
* [Mixture.lean](Mixture.lean) verifies the entire pointwise success inequality for the displayed weighted rows and four pair rows over real probabilities. It uses the predictor's correctness probability $`q\ge1/2+\delta`$. The vertex weights at $`(0,1),(0,1/2),(1/2,1)`$ in $`(\delta,q)`$ coordinates are $`2q-1-2\delta`$, $`2(1-q)`$ and $`2\delta`$. They are nonnegative and sum to one. This handles the expectation given the uniform row choices and the mixture probabilities.

The axiom reports use only subsets of `propext`, `Classical.choice` and `Quot.sound`. The parent's `cuts` and `voteBounds` and the independent `seven`, `inversions` and `vertices` are axiom-free. The DAG interpretations, gate budgets, realization of the laws, support, sampling and family quantifiers are hand arguments.

Run in Bash from the repository root with the pinned Lean 4.19.0 toolchain for the parent and the sibling math checkout for the real-weight proof.

```sh
set -eo pipefail
r=f44425c942e7430204e523885aee20354b2731c2
s=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26
p="$s/tickets/sn-strict-success"
d="$s/tickets/sn-check-three"
for f in controls.py cells.py; do git show "$r:$p/$f" | python3 -B -; done
for f in Three.lean Support.lean; do
 git show "$r:$p/$f" | (cd lean && "$HOME/.elan/bin/lean" -t0 -DwarningAsError=true --stdin)
done
python3 -B "$d/audit.py"
base=$PWD
export PATH="$HOME/.elan/bin:$PATH"
cd ../math
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean -t0 -DwarningAsError=true -j 2 --root="$base/$d" "$base/$d/Extractor.lean"
lean -t0 -DwarningAsError=true -j 2 --root="$base/$d" "$base/$d/Mixture.lean"
```
