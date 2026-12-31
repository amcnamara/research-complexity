# A distribution cannot rule out the required splits on the selector rows

**BALANCE · [Cover](../../../../../../OBLIGATIONS.md) · Structural lower bounds only.** The [sprint decision](../../../../SPRINT.md) stays **open**. The proposed choice of law fails as an obstruction based on the number of factors and the two support inequalities alone. The counterexample works for all admissible laws, even when the law follows a list of factor choices.

## What is ruled out

Write $`C=C_n`$ for the convex hull of binary singles and their unordered products, $D=n(n+1)/2$, $R=C+Q$. Count physical inequalities in arbitrary real lifts with free equations, affine outputs and unrestricted fibers. The two lifts are fixed before all objectives. Use any of the prescribed panels with $`k=\lceil24\log_2 D\rceil`$, $m=4k$ data labels, a separate selector and the prices $`w_A`$ reading $`-(z-\sum_{i\in A}x_i)^2`$. Let $\pi$ be any probability on those nonempty rows. Write $\beta$ for the maximum mass of a family shattering no $k$-set. One may choose $\pi$ after seeing every factor. The mass restriction $\beta\le1/D$ suffices for the sprint extraction test.

* [One split for every such law](orders.md), revision `22c7ba44392c98c4e143d6642b008a3209c584f4`. For **any** list of at most $`D^{7/4}`$ row orders, one signed allocation on the support of $\pi$ has nonnegative sum on every prefix of every order separately for each column. Its profit is at least $(6/5-o(1))(1-\beta)$, exceeding $1-1/D$ eventually. In particular all thresholds of each nonnegative feature in a list of that total width pass together. Except for the origin, positive entries use single hits and negative entries use disjoint pairs. The sum of absolute entries on each row is at most $17/5$ times its mass. This is stronger than knowing the optimum is large. It restricts the **form** of the obstruction.
* [Prescribed prices](prices.md), revision `8ea99ba25464ee6f14095bccf0e16c163ddc768d`. For a specific admissible law and $r$ orders, a single split realizes exact preassigned amounts on all but at most an $`rD^{-6}`$ fraction of $\binom{4k}{k}$ prescribed positive price rays. Thus to exclude a fraction $`D^{-4}`$ with one fixed multiplier choice would cost at least $`D^2`$ rows. This does not protect any particular ray from redesign. The exceptions follow the list, as required by [SYNTH's adverse test](https://github.com/amcnamara/research-complexity/blob/72334fc7699e5816daaaae853f14c071a04ad56e/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-synth/prices.md). Any inner polytope $0\in K\subseteq C$ of cost $h$ can meet at most an $`hD^{-6}`$ fraction in positive support, independently of the existence of a cheap pair.
* **Support comparison.** The following control shows why insisting on the actual geometric gap at all the split prices does not rescue the law test. Even a positive body of exponential cost passes it for every admissible law and arbitrary additional lists of subcubic total width. The slack factorization on all prices would be an extra hypothesis. No example here meets that cost.

## The existing moving cube passes the support comparison term by term

Use the [moving cube of the program controls](https://github.com/amcnamara/research-complexity/blob/992bb80a75c7a56a9dd0028b4c80212d6e4aaed1/programs/geometric-complexity/CONTROL.md#why-this-cannot-settle-the-problem). It has generators $`g_i=(n+1)e_i-\sum_{j=1}^n e_j`$ on the singles and is $`Z=\sum_i[0,g_i]`$. Its given cost is $2n$. Take $Q=Z$ for now.

Fix **any signed** measure $f$ supported on one panel. Require that the total on each of the four patterns of each pair of data membership bits is nonnegative. No independence or positivity on individual rows is assumed. Put $`p=\sum_A f(A)w_A`$. We claim

```math
f^\top h_Z-h_Z(p)\ge h_C(p).                                      \qquad (9)
```

Here the first support is the vector evaluated on the original panel. Write $`a_i=1_{i\in A}`$ and use brackets for integration with respect to $f$. Let $\lambda=[1]$, $`\mu_i=[a_i]`$, $`\mu_{ij}=[a_i a_j]`$ with $`\mu_{ii}=\mu_i`$. Two-bit positivity implies

```math
0\le\mu_i\le\lambda,\qquad \max(0,\mu_i+\mu_j-\lambda)\le\mu_{ij}\le\min(\mu_i,\mu_j).
```

For a data label $i$ the segment reading at row $A$ is $`1+|A|-(n+1)a_i`$. Write $`X_i,Y_i`$ for the integrals of its positive and negative parts, taking both parts nonnegative before integration. With sums over data labels,

```math
X_i=\lambda-\mu_i+\sum_j(\mu_j-\mu_{ij})\ge\lambda-\mu_i,\qquad Y_i=(n-m)\mu_i+\sum_j(\mu_i-\mu_{ij})\ge\mu_i.
```

The segment contributes $`X_i-\max(0,X_i-Y_i)=\min(X_i,Y_i)`$ to the left of (9). The selector reading is $`-(n-|A|)`$ and the remaining readings are $`1+|A|`$. Their means retain the indicated signs by the first-moment bounds, so their contributions vanish. Thus the left side covers $`\sum_i\min(\mu_i,\lambda-\mu_i)`$.

For a binary word with selector zero the score at $p$ is nonpositive by the first and second moments. With selector one and data support $T$ it is

```math
-\lambda+\sum_{i\in T}\mu_i-2\sum_{i\lt j,\ i,j\in T}\mu_{ij}.
```

The empty $T$ is immediate. Otherwise take $h\in T$ of largest $`\mu_h`$. For $i\ne h$ in $T$ the difference between $`\mu_i`$ and $`\min(\mu_i,\lambda-\mu_i)`$ is $`\max(0,2\mu_i-\lambda)\le\mu_{hi}`$. The one remaining difference is at most $\lambda$. This proves (9) on every word, including ties. No step used a Jensen inequality for signed weights.

## Why this defeats the distribution test across choices

Any list of $r$ orders may now be augmented for the proof with the $4\binom m2$ pattern indicators, each sorted decreasingly. Their one-sets are prefixes. Provided $`r+4\binom m2\le D^{7/4}`$, the all-law theorem gives a profitable split $`(f_B)_B`$ passing the original orders and all pattern tests. The same argument with that total width gives the exceptional fraction in (7) for the prescribed-price law. Put $`p_B=\sum_A f_B(A)w_A`$. By (9) **each term** satisfies $`f_B^\top h_Z\ge h_{C+Z}(p_B)`$. Summing, with $`c_B`$ the sprint column and $`c_\star=0`$, gives

```math
\mathbb E_\pi h_Z(w_A)-\sum_B h_Z(p_B) \ge \sum_B h_C(p_B)\ge\sum_B p_B\cdot c_B\gt1-1/D.
```

It also gives the trimmed support test [equation (8)](prices.md#4-an-obstruction-expressed-only-with-support-values) with the exceptional fraction for the augmented list. For $Z$ alone it suffices to use the pattern orders with no other list. They cost $4\binom m2=o(D)$.

This is the same numerical comparison as [MATRIX, Section 4](https://github.com/amcnamara/research-complexity/blob/2e0e3bb79a2d9d2a30f2587aa1bfab475074c40a/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-matrix/proof.md#4-both-support-inequalities), now forced for the control without a cheap positive formulation. It even implies nonnegative pairing of each signed vector with every translated slack column on the panel by evaluating $`h_{C+Z}(p_B)`$ against each point. Off-panel rows get zero signed mass. Arbitrary extra prices therefore do not help **this comparison**. They matter for the existence of the postulated full factorization.

The example is a genuine separation. Because all pair coordinates of $Z$ vanish, the [pinned-price lower bound](https://github.com/amcnamara/research-complexity/blob/992bb80a75c7a56a9dd0028b4c80212d6e4aaed1/programs/geometric-complexity/CONTROL.md#a-pinned-variable-repairs-this-failure) gives $`\mathrm{xc}(C+Z)+2\ge(3/2)^{n-1}`$. Briefly, replace the positive singles in the ordinary disjointness rows by pairs with a fixed outside label. The support is one on $C$ and zero on $Z$. Fix that outside bit to one in every column and use one common point of $Z$. The positive support slacks vanish at one hit and equal one at disjointness. One lift factor per inequality and a slot for the missing empty row give a rectangle cover. [Kaibel and Weltge, Theorem 1 and Section 3](https://arxiv.org/pdf/1307.3543v6#page=3) give the stated exponential obstruction.

**Other body choices.** The argument also tests an arbitrary existing negative body $`Q_0`$ of cost $`a_0`$ with this common padding. Include $`a_0`$ more orders of its support multipliers on the panel. Every $`f_B`$ pairs nonnegatively with every slack of $`Q_0`$, so $`f_B^\top h_{Q_0}\ge h_{Q_0}(p_B)`$. By additivity (9) persists for $`Q_0+Z`$. The bookkeeping is $`r+a_0+4\binom m2`$ orders and the existing moving cube costs $4n$ across the two sides. For a hypothetical original pair of costs $`a_0,b_0`$ the same test after the sprint's coupled padding and this common addition uses negative cost at most $`a_0+b_0+2n`$ and positive cost at most $`b_0+2n`$. Even with the original orders entirely separate, the added comparison uses only $`a_0+b_0+4\binom m2`$ further orders. All are within the bound along the hypothetical subcubic sequence. Replacing either factorization just changes the list to which the argument applies. Removing a common summand can change the gap, so the argument does not cover a hypothetical minimality theorem forbidding such additions.

**Decision and reopening condition.** Retire the inference from low width plus the support inequalities to one successful law on the original panels. The split exists even when all tests above are imposed at once. A proof for the unrestricted pair must derive an additional restriction, for example from the actual nonnegative representation of off-panel slack columns with the same factors. It would suffice for SYNTH to exclude the amounts in (7) on a $`D^{-4}`$ fraction of labels for one actual list costing $O(a+b+D)$, chosen after the bodies. That would give $`D^2\le O(a+b+D)`$, impossible on a subcubic sequence. The examples show why the stated numerical inequalities and protection of a cheap inner polytope cannot supply such a restriction. No lower bound of that strength on $a+b$ has been established.

## What survives localization

In all three statements, pick the panel and law and restrict the chosen arrays to the support of that law. Any order there may be extended arbitrarily to the remaining rows. Columns zero on that support require no order. More generally any number of columns decreasing weakly along the same order require just that one order, since all their superlevel sets are prefixes. Hence the proofs still apply if only a small part of a very large array is active there. A signed column supported on those rows has zero image on the inactive coordinates. It cannot spend multipliers from another facet by virtue of those coordinates merely existing.

For each replacement or list, use the count on this panel. Different panels can reuse every physical inequality. No count here sums their incidences, assumes localization for all presentations, or exchanges the choice of factors with that of the signed split. The proofs do not require that an inactive coordinate stay inactive after redesign. They give feasible splits, with no assertion about where **all** exact optimizers can be supported.

**Application to RED, conditional on that author's result.** In [the published localization test, Section 1](https://github.com/amcnamara/research-complexity/blob/e56f70aaa9361bd97f44c40083a4b5fa7a625ded/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-red/localization.md#1-the-claim-and-the-charge-it-excludes), take its starting negative body to be a point. For any one choice of original optimal multipliers on those particular padded lifts, at most $400D$ coordinates can be active on the panel. Equation (7) in [the prescribed price result](prices.md) therefore realizes the entire fixed family except for at most a $`400D^{-5}`$ fraction in one feasible split, even on this expensive positive example. RED's separate identity (1) reads the resulting prices from at most $288D$ coordinates. The positivity test uses the full $400D$ allowance. Change the multipliers and the exception set may change. Change the presentation and the active width must be checked anew. The preceding proofs are independent of RED.

## Relation to earlier work and checks

The simultaneous threshold and price statements use [orders.md](orders.md) and [prices.md](prices.md) with their dependency pins. [SYNTH](https://github.com/amcnamara/research-complexity/blob/72334fc7699e5816daaaae853f14c071a04ad56e/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-synth/prices.md) also gives a common violation after concatenation and shows why a chosen ray need not persist. [PRICE](https://github.com/amcnamara/research-complexity/blob/68ca6e1363dfa270003dc41e5ee385992b1c3e00/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-price/point.md) has a related signed average of **points** against variable separating prices. Here the exact objects are **prices** in one allocation of a prescribed row law. The proof must restore their joint row totals. Neither result licenses exchanging the two sets of quantifiers.

For the control, the earlier [pivot identity (13)](https://github.com/amcnamara/research-complexity/blob/4508d253cdbcad025c179c64da823afbc0fe6a4b/programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-entropy/translations.md) concerns disjointness slacks at original supports with translations. The signed gap (9) uses only the two-bit inequalities and the unchanged moving cube. The [KERNEL control](https://github.com/amcnamara/research-complexity/blob/fd2a8c31f284c40e7c842815fd541ad105558565/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-kernel/deficit.md) concerns reoptimization in a specified full factorization. Here no array has to factor the whole positive table for the support test to pass.

I checked program records, cumulative and semantic search, the offline academic index and public primary statements on unique disjointness, clipping and rank. The snapshots included S2AG CS dated 10 November 2026, arXiv 316 through 29 December 2026, July 2026 Crossref links and selected updates. The local cumulative collection warned of staleness. Reference and citation lookups included `1307.3543`, `10.1007/s00454-014-9655-9`, `1204.0957`, `10.1287/moor.2014.0694` and `10.1007/s00453-016-0132-0`. Older outgoing records were sparse and the FOCS identifier `10.1109/FOCS.2013.79` did not resolve locally. [Braun et al., v3, Lemma 4](https://arxiv.org/pdf/1204.0957v3#page=10) compares nonnegative products under two laws. [Braun and Pokutta, revision 5, Theorem 4.4](https://eccc.weizmann.ac.il/report/2013/056/revision/5/download/#page=14) prices shifted tables. The new proofs use the local comparison argument as identified in the first note. No comprehensive priority or edition review, or independent check of this ticket, is claimed.

**Verification.** [Cube.lean](Cube.lean) checks the bound on each word from the pair inequalities and both segment readings. The earlier notes identify the exact scope of [Balance.lean](Balance.lean) and [Moments.lean](Moments.lean). Across the three files Lean 4.19.0 with trust zero and warnings fatal reports only `propext`, `Classical.choice` and `Quot.sound` for the eleven printed declarations. The signed marginal identities from the prices, entropy, continuous fixed point, transitivity, asymptotics and lift transfers are hand proofs.

[checks.py](checks.py) verifies the exponential comparison with rationals, checks the slice inequalities at $44\le k\le1024$ and independently sums signed moments in one representative column at $k=4,5$. It compares the segment readings in two ways. The unmodified reference already fails a two-bit test at $k=4$ with minimum $-1/10$ and passes at $k=5$ with minimum zero. These finite cases check signs and counting only. They do not verify the asymptotic split.

```sh
p=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-balance
python3 -B "$p/checks.py"
(cd lean &&
 export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 for f in Balance Moments Cube; do
   "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$p/$f.lean" || exit 1
 done)
node graph/github_math.cjs "$p"/*.md
node --test graph/test_markdown_math.cjs
```
