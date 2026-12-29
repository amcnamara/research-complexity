# What positive preprocessing can cover, and a way to use a veto

**GUARD · candidate.** In the [two-law report](../../reports/2026-12-29-014629-two-laws.md#consequences-and-an-explicit-escape-on-this-law) at `286ea4a5045cc5bb4b229b3f4002f02ecc89fc5b`, the paragraph beginning “A broader sufficient upper target” asks for a classifier sound on every residual negative and covering mass $\tau$ under any positive law. It allows positive preprocessing before logarithmic monotone predicates on the computed signals. **Under the three inherited inputs this target fails even at exponentially small coverage** for suitable fixed constants. This concerns the stated sufficient premise. The receiver implication remains valid.

Use [the exact family, three lower premises, gate price and residual notation](law.md#setting-and-conclusion) of `f98282f0ead0081fb585f01a3ab58eac1ac340f5`. All comparisons below concern both full closures $U,V$ with the same first-core charge. The two laws may depend on the size allowance and the fixed host, never on the chosen tests. All sampling describes laws or fixes a deterministic circuit in advance.

## An obstruction even on computed inputs

For sufficiently small fixed $`\eta\gt0`$ let a network have at most $`2^{\eta P}`$ nodes. It has all raw inputs, positive gates, and arbitrary **increasing** predicates of at most $`\eta P`$ input wires each. A predicate can take intermediate outputs. Count nodes once regardless of use, with arbitrary wiring and depth in a directed acyclic graph. Waive the internal costs of the extra predicates for this obstruction. Every such network expands to positive binary size at most

```math
 2^{\eta P}\big(2+(\eta P+1)2^{\eta P}\big).
```

Replace each predicate by the OR of its minimal positive terms **on its own incoming wires**. Reuse the signals already constructed. It is immaterial how many underlying raw ports can affect each wire. This argument needs increasing predicates on their formal arguments, or an increasing extension compatible with the reachable arguments.

Consequently on [the same positive law as (3)](law.md#control-laws) any such network rejecting all $Y$ hits mass at most $`2^{-\Omega(P)}`$. The control proof only needed the final size after expansion. In particular this rules out **any fixed number or polynomial number of successive positive layers of logarithmic predicates on computed signals**, with polynomially many gates altogether, for uniform $`\tau=\Omega(1/\sqrt{\ell})`$, constant $\tau$, or even inverse-polynomial $\tau$. This is independent of whether an implementation can clip the successive layers with a common selector. A single predicate may still depend on the whole raw vector through its arguments. Unrestricted signed preprocessing or a claim valid only on a selected weight cell has different hypotheses.

### Even imperfect global classifiers

Here is a second choice of laws, useful to test the role of the veto. Use [one linear direct piece on the stem](../../reports/2026-12-29-003129-core.md#what-each-permission-word-means) and keep exterior padding independent at any of a linear range of offsets, with a common law on the two sides. The [direct price](../l3-product/product.md#the-map-and-constants) excludes any positive separator of the coherent logical rows from failing table columns below $`2^{\gamma P}`$ for a fixed positive $\gamma$. Set $`\chi=\gamma/20`$, shrinking $\gamma$ if necessary. There are laws $`\mu_0,\nu_0`$ on these positive and negative words for which

```math
                 \mu_0 H-\nu_0 H\le 2^{-\chi P} \qquad (9)
```

for **every** positive circuit $H$ of size at most $`2^{\gamma P/3}`$. Indeed use the same finite minimax and threshold argument as [on the sweep](law.md#the-sweep), now with margin $`2^{-\chi P}`$ and $`n=\lceil4(P+1)2^{2\chi P}\rceil`$ draws. The price $`n2^{\gamma P/3}+n(n+1)`$ is below the lower price. Padding can then be fixed arbitrarily at the same setting on the two sides and averaged, since the laws on permissions do not depend on any circuit. Every setting used lies in $Z$. For sufficiently small $\eta$ the expanded networks above fit (9), with no soundness assumption. In particular $`\mu_0 H-2\nu_0 H\le 2^{-\chi P}`$.

**What must a varying veto do?** For any hit indicator $`D=A-B`$ and any such positive $H$,

```math
 \mu_0 D-2\nu_0 D
 \le \mu_0[D=1,H=0]+\nu_0[D=0,H=1]-\nu_0D+2^{-\chi P}. \qquad (10)
```

This follows by inserting both expectations of $H$. A positive classifier that covers the hits with few losses on positives must therefore pay at least the claimed margin plus the actual negative hit probability, up to the losses and exponential term, in extra acceptances on negatives. Taking $`H=A`$ sharpens directly to $`\Phi(D)\le\nu_0 B-\mu_0 B-\nu_0 D+2^{-\chi P}`$ by subtraction, here using the new laws. More generally if one globally computed classifier $H$ is clipped into cells, positive and negative errors in different cells need not cancel in a *selected* cell. Applying (9) to each clipped hit would be invalid.

**A linear price that escapes (9).** In the same installation require the fixed one ports and a nonempty permission list at each socket. Also require at least one common allowed edge label at each link and cycle edge, by OR over labels of the two endpoint availability tests ANDed together. Call the conjunction $G$. Let $B$ test whether any socket permits two distinct tuples. Put $`A=B\lor G`$. Then a hit requires exactly one tuple per socket with all labels agreeing. Restoring pins and dropping optional padding gives a coherent assignment below the word. Thus no word of $V$ hits, even outside the support of either law. Every row in $`\mu_0`$ hits. All gates including the collision test cost $`O(P)`$ since the alphabet, degree and cycle length are fixed. Here $`\Phi(D)=1`$ while (9) forbids even an inverse-polynomial positive advantage on the **same two laws**. The high rejection on failing columns must use $B$. This is why an obstruction to the proposed global classifier cannot decide the general game.

## A positive pair for a range of signed computations

The following test allows a classifier to be **signed** on a whole part of the data. Its score may come from just a few cells, with arbitrarily bad answers elsewhere. It extends [the two-count escape](law.md#a-physical-pair-escaping-the-cut-restriction) to varying large-task counts and correlated or overlapping observations.

Fix a positive preprocessing DAG with at most $`P^4`$ gates and two lists of $`O(P)`$ outputs each, written $u,z$. Repetitions, arbitrary overlap of underlying inputs and shared gates are allowed. Consider an ordinary classifier $F$ using these quantities as follows.

* Give it both signs of $u$, more raw positive wires, and the positive values of $z$. It can use $`P^4`$ additional binary AND and OR gates. Thus any ordinary signed computation on $u$ fits up to the factor two for retaining both gate orientations.
* Also allow at most $`P^2`$ predicates $`f_i(u,z_{I_i})`$, each of ordinary signed circuit size at most $P$, with $`|I_i|\le H\ell`$ for a fixed constant $H$. Require monotonicity in the displayed local $z$ variables at each fixed $u$. No monotonicity in $u$ is required. Their **positive** outputs enter the outer computation. The supports in $z$ may overlap.
* There is no global correctness hypothesis. The written circuit and parameters can depend on both laws. When used as a sound test its correctness must be checked on all required negatives in the selected cells.

With $`w=\lfloor d\ell\rfloor`$ for a small fixed $`d\gt0`$ depending only on $H$, put

```math
          S=w|u|+|z|,\qquad C_j=[jw\le S\lt (j+1)w].
```

For **any one** index $j$, we can implement $`D=C_j F`$ by two positive circuits costing $`O(P^4\ell^2)`$ each, with $`B\le A`$ everywhere. In particular the literal $`P^6`$ budget per test holds eventually. Here is the construction.

1. Set $`B=[S\ge(j+1)w]`$, $`A=B\lor([S\ge jw]\land\widehat F)`$. Compute score thresholds on the list containing $w$ copies by wiring of each $u$ entry and one copy per $z$ entry. Its length is $`O(P\ell)`$. Quadratic prefix tables suffice.
2. At a negative $u_i$ literal use $`[S-wu_i\ge jw]`$, formed by omitting just the designated $w$ occurrences. This is a positive test, exact on the whole selected bin. All such tables cost $`O(P^3\ell^2)`$. Any inputs correlated with the omitted ones keep their own multiplicities.
3. For a local predicate make all unary cuts of $`|z_{I_i}|+wf_i`$ by the [regional recursion](../../reports/2026-12-29-013129-game.md#why-changing-the-sweep-alone-cannot-improve-this-test). Use the already supplied signs of $u$ unchanged at every cleared subset. The proof only requires correctness at the actual $u$ of the outer word. On that bin it is fixed during the recursion, even if some of its producers also feed $z$. Clear the formal local arguments and apply monotonicity in those arguments. The two-rail induction gives the exact cuts there. For $`d\lt H/2`$ and $`d\log_2(eH/d)\lt1/2`$ there are at most $`P^{1/2}`$ states eventually per local cut, with $`O(P+\ell^2)`$ gates each and $`O(\ell)`$ cuts. Form the outside count with just those local $z$ positions removed, keeping all $u$ copies, at cost $`O(P^2\ell^2)`$. OR over splits of the cut at $`(j+1)w`$ to test $`S+wf_i`$ there. This returns precisely $`f_i`$ on the selected bin.
4. Use the positive outer circuit once. Away from the bin, lower and upper guards guarantee zero difference. This accounts for preprocessing, every sign, all local computations and both guards. The physical circuit never subtracts.

For any set $\mathcal J$ of $t$ bins let $\tau$ be the positive probability of $`F=1`$ there minus twice the negative probability of $`F=1`$ there, evaluated jointly with membership in the chosen bins. Some pair thus has score at least $`\tau/t`$ whenever $`t\gt0`$. For example a constant excess concentrated where $`|u|`$ runs over $b$ consecutive values gives

```math
               \Phi(D)\ge\Omega\big(1/(b+P/\ell)\big) . \qquad (11)
```

This is additive in the two ranges. Taking separate simultaneous bins and averaging over their Cartesian product could instead multiply them. With $`b=O(P/\sqrt{\ell})`$ or $`O(P/\ell)`$ the two upper targets follow **if** the condition holds for every pair of laws. With $`b=o(P)`$ it gives an unbounded saving. More generally the saving is $`\log_2(P/(t/\tau+P/\ell))-O(1)`$ whenever this diverges. Apply the [relative receiver](../../reports/2026-12-29-014629-two-laws.md#from-a-relative-margin-to-the-literal-cap) at $`P^6`$, retaining $`o(P^8)`$ total cost in the diverging regime. The implementation exponent is independent of the saving. An assumption only along a subsequence would give the corresponding subsequence.

On [the joint placement](law.md#install-three-large-pieces-alongside-the-sweep) take $u$ to be the permissions of the three large systems plus any chosen padding, $z$ the small ones, and $F$ the fixed-one test AND (2). The large systems have ordinary cubic price. Thus (11) applies even if compensation is inaccurate across as many as $`O(P/\sqrt{\ell})`$ successive large counts, for every positive law supported on successful placement words in that range and **arbitrary negatives**. The calculation covers arbitrary changes in which large system is successful, every permission pattern with those counts and independent shifts from any ignored padding. The fixed-one test ensures that a hit extends a successful word as in (5). This is a restricted guarantee. In particular concentrating the counts by deliberately chosen padding need not work for a given pair of laws.

### Pool placements while paying the actual vetoes

There is also a test for overlapping certificates without guessing a single most frequent placement. Form up to $P$ candidate pairs as above, allowing unrelated observations, indices and classifiers. Let $r$ be a positive integer. Suppose a mass $\alpha$ of positives hits some candidate while fewer than $r$ candidate vetoes fire. Assume $`\sum_i\nu D_i\le\alpha/8`$. No independence between their values is assumed.

Select each candidate with probability $`p=1/(2r)`$, independently before the input. Use $A$ the OR of the selected upper tests and $B$ the OR of the selected vetoes, allowing the empty OR. On each of those positives keep one designated hit and avoid all firing vetoes. The hit itself has veto zero, so this event has probability at least $`p(1-(r-1)p)\ge p/2`$. Every negative hit needs at least one selected hit. The union bound gives expected negative hit probability at most $`p\alpha/8`$. Fixing a successful choice gives

```math
                \Phi(D)\ge\alpha/(8r)
```

at total cost $`O(P^5\ell^2)=o(P^6)`$. Hence constant $\alpha$ and $`r=O(P/\sqrt\ell)`$ or $`O(P/\ell)`$ would suffice respectively, even if the individual hits reach much smaller sets. No assertion that these overlaps are small for arbitrary laws is used. On the hard law of (1) any such bank must have $`r=\Omega(\alpha P/\ell)`$, and its selected pair must also obey the long trace bound. Mere availability of many candidate hits says little without the number of vetoes. For instance with all exact raw weight bins, on weight $i$ every one of the $i$ earlier upper guards already fires.

## First missing premise and checks

The two-law criterion needs an adequate score **on the selected cells** or a bank with the certified overlap and false-positive counts. Neither property is established for an arbitrary residual law. A global positive classifier with soundness everywhere cannot guarantee even the proposed starting mass. The marked-count escape and (11) use true vetoes and explicitly signed continuations. Their upper implications concern the full zero-error receiver only after the universal quantifier over laws is met.

[Scores.lean](Scores.lean) checks omission, the shifted local cut, probability arithmetic for pooling, (10) and single-label agreement. Lean 4.19.0 with trust zero and warnings as errors reports at most `propext`, `Classical.choice` and `Quot.sound`. [scores.py](scores.py) checks 24,576 weighted-bin cases, 1,154 random-subset probability calculations by enumeration of counts and every one of the 4,096 two-letter list systems on a triangle. All asymptotic arguments and the application to the full graph are hand deductions. The grid principle for signed observations is related to [MERGE's joint count](../l3-changing-layers/guard.md#expose-the-requested-complements). It there serves a single full signed circuit by a selector. Here a selected weighted bin supplies law-dependent hits, allows signed parameters inside each local predicate and permits a separate placement at each pooled pair. The projection and sampling precedents in [the main law](law.md) apply unchanged.

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-weak-guards
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Scores.lean")
python3 -B "$d/scores.py"
node graph/github_math.cjs "$d/computed.md"
```
