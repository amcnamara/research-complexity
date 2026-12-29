# One pair of laws for all regional scores

**GUARD · reuse · candidate.** The simultaneous score test from [the preceding regional construction](../l3-routed-vetoes/regions.md) at `30fcce9a9be368500eb3a589eab2aa85ac28a11a` fails. At every sufficiently large order one pair of laws on the actual residual defeats the individual positive and negative concentration criteria and cheap positive witness tests. Even arbitrary polynomial banks of exact scores with overlapping groupings cannot make any growing gain if they preserve the free projections on positive inputs. The obstruction has a quantitative boundary for filters discarding those projections. Another shared correction achieves the endpoint on the same laws. Uniform conversion of the reviewed pair to one decision on the two full closures remains open.

Use the [fixed family and accounting](faces.md) at `c060812c806717c8acbca153a2de1d39121b3dfc`. Retain the ordered split graph, requests and matching, the first-core singleton charge, both whole closures and all three lower premises. The original $`P=16v`$ counts raw ports. Write $`\ell=\log_2P`$ and $`L=\log_2\ell`$. Count binary AND, binary OR and unary NOT once per actual gate including shared producers and raw complements. Fix $`a\ge8`$ before choosing the laws. Use $`a=8`$ at the literal cap. Constants never depend on the desired saving.

## What fails simultaneously

Take [the same positive and negative draws](laws.md) before all tests. The long forced stem, separated core paths, variable tuple permissions and changing carrier all use the original host. No grouping is supplied to the circuit, and the order and failing location are hidden. The tests below can know both laws and hardwire their own choices.

* Every fixed increasing raw subword filter and legal partition has $`\Pr[Q,T\in S]\le C|S|/P`$ on either sign. Here $Q$ is table nonemptiness and $T$ is the regional branching score. The identity also has $`\nu Q\ge1-\varepsilon`$, with $`\varepsilon=P^{-4a-20}`$. Thus $`\gamma/t`$ cannot grow beyond order $`1/P`$, and negative concentration on $`t=o(P)`$ scores fails. [Inequality (9)](laws.md#joint-restrictions-at-low-drift) treats the spurious concentration from empty tables in the complete gap test.
* A fixed coherent row covers exponentially little. Even one positive circuit of price $`P^a`$ selecting among arbitrary implicit witnesses has positive mass at most negative mass plus $\varepsilon$. Full-price sequential positive removals take at most $\varepsilon$ of each sign. A pair with a substantive veto is a different case. We explicitly allow such vetoes below.
* In [a bank of exact-score alternatives](faces.md#sharing-at-a-level) write $\alpha$ for the positive union hit mass on $b$ selected counts of the total number of vetoes. Each hit requires a viable specified score, and may use additional raw acceptance and veto gates. Counts can be arbitrarily high. Labels identify the filter, grouping and score, with only $`P^A`$ different filters and groupings at any fixed exponent $A$. Suppose each covered word has multiplicity at most $r$ and some hitting alternative with at most $m$ forced crossings on free paths. Then

```math
   \frac{\alpha}{b}\le
   \frac{C_{a,A}}{P}
   \min\left\{1+\log_2 r,\quad
         1+\frac{\ell}{1+\log_2(P/(m+1))},\quad\ell\right\}. \qquad (13)
```

The first two bounds also apply to just the mass satisfying the respective restrictions. They need no negative error hypothesis. In particular one fixed filter and partition with arbitrarily many exact-score labels has multiplicity at most one. A bank expecting gain $`g=P\alpha/b\to\infty`$ needs, on a common half of its successful mass, $`2^{\Omega(g)}`$ simultaneous labels and at least $`P\,2^{-O_{a,A}(\ell/g)}`$ forced crossings for **every** hitting alternative.
* This includes all groupings with identity and all filters keeping table nonemptiness on every $X$. Indeed, a forced singleton at a free crossing precludes table nonemptiness after fixing just that edge to the opposite bit. That Cartesian subword is still in $X$ by the same stem proof, whether or not it occurs in the law. More locally, any label retaining nonemptiness under these single-bit choices except at $m$ edges satisfies the stated loss bound. Arbitrary nonlocal positive raw access is permitted. One can, for example, reject some positive words and prune choices on entire prescribed sets of $`P^{1-\delta}`$ edges, with $`\delta\gt0`$ fixed, and still face the endpoint obstruction if all other free crossings are retained. The bound concerns actual projections **after** stabilization.
* For general positive pairs, including those with no score requirement, [inequality (11)](laws.md#a-general-price-comparison-and-a-raw-zero-drift-control) bounds $`\alpha/b`$ by $`O_a(\ell/P)`$ at total individual negative error $`\eta\le\alpha/4`$. Positive witness extras with no veto incur at most their share of this error plus negligible mass, so (13) up to constants still applies to a mixture of the specified exact hits and these extras at the same error budget. The estimates allow arbitrary sharing. Counting only distinct ordered gate outputs gives at most $`(P^a+P+2)^2`$ choices. A purported bank using more analytic descriptions per output must satisfy the stated label hypotheses separately.

The new ingredient in (13) is [restoration in reverse order](restore.md). The core has a linear expanding auxiliary graph represented by bounded paths. After widely separated path fixes and small further losses it still has a large bridgeless part. Restoring a typical packet creates a terminal at a crossing, unless the filter had already forced some crossing. Count unchanged veto levels backwards, and charge those exceptional choices forwards at their actual number. This handles a polynomial list even when all its hits overlap. [The first-visit estimate](faces.md) gives the complementary bound for low overlap without limiting the number of forced edges.

## Consequences at physical price

For the upper comparison take the [relative margin receiver](../../reports/2026-12-29-014629-two-laws.md#from-a-relative-margin-to-the-literal-cap). For a bank use positive pairs $`[\sum A_i\ge q+1],[\sum B_i\ge q+1]`$ at the $b$ chosen levels $q$. Each covered positive contributes at least one hit in this sum, and each negative contributes at most its number of individual hits. Some margin is at least $`(\alpha-2\eta)/b`$. The uniform hypothesis $`\alpha/b=\Omega(g/P)`$ with $`\eta\le\alpha/4`$, at $`P^6`$ including both selected tests and all their producers, would give a single exact full separator with

```math
    k\le\ell-\log_2 g+O(1),\qquad
    O(P^8/g+P^4)=o(P^8),\qquad 1\ll g\le\ell .
```

The $`O(P^2/g)`$ receiver samples, quadratic counts, reviewed pair and shared selector are included. Equation (13) excludes this **sufficient hypothesis** at any diverging gain for the indicated endpoint classes. It does not exclude a better exploitation of the same gates through an unrelated test.

For the lower comparison let $H$ be the binary integer of the actual $k$ NOT **inputs** of a signed decision $C$ in a fixed topological order. Use the [word comparisons](../l3-independent-bins/decisions.md#from-simultaneous-changes-to-a-strict-grid-of-actual-words)

```math
        A_j=[2H+C\ge 2j+1],\qquad B_j=[H\gt j],
              \qquad 0\le j\lt2^k .
```

Each is positive at the original price by substituting complements of the guessed digits and folding the tested inputs backwards with AND for a guessed one and OR for zero, using the output or zero as tail. At a first difference the true input decides the comparison. Thus $`G=\sum_jB_j=H`$ is monotone. Hits partition the positives and vanish on the negatives. Assume $`k\le2\ell`$ since larger counts already exceed the claims. There are at most $`P^2`$ comparisons, each separately priced. Hence (11) gives $`k\ge\ell-L-O_a(1)`$ even on the two law supports.

Now suppose accepting visits on these positive draws carry the labels of (13), with the following precise restriction. Each label given at a smaller word must still hold at an earlier larger draw on the same core sequence with the same $H$. It suffices that each actual accepting comparison cell implies one fixed viable score for its own partition and filter. It also suffices that a polynomial list of positive subtests of acceptance in the cell covers its hits with the required labels whenever the cell holds. In this second case unchanged $H$ preserves the cell and increasing subtests preserve each asserted label. The proof uses no bound on how many non-hitting candidates the circuit computes. Merely assigning a favorable treatment afresh on each word does not qualify.

With $D$ the minimum in (13), $`\alpha=1`$ and $`b=2^k`$ give

```math
                      k\ge\ell-\log_2D-O_{a,A}(1). \qquad (14)
```

It suffices for a constant fraction of the mass to have the stated low multiplicity or a small-loss witness, using the respective term and retaining the inheritance of the labels. In particular the endpoint $`\ell-O(1)`$ follows for bounded multiplicity **or** $`m\le P^{1-\delta}`$. The lower midpoint $`\ell-L/2-O(1)`$ follows for $`\log_2 r=O(\sqrt\ell)`$ or $`m\le P\,2^{-\Omega(\sqrt\ell)}`$. The improvement $`\log_2(\ell/D)-O(1)`$ diverges for $`\log_2 r=o(\ell)`$ or $`m=o(P)`$. These are class bounds at every fixed polynomial price, including subsequences where the hypotheses hold. They are independent of the proposed upper conversion.

The endpoint class contains an actual full decision. Use the [identity branch tests](../l3-routed-vetoes/regions.md#price-depends-on-the-surviving-incidences) at all $`O(P)`$ scores with a binary tree selecting the true score. Take the right comparison at each depth as one NOT input. The actual word is the score and every positive has nonempty tables. Select the corresponding positive hit calculation at the leaf. This costs $`O(P^{17/4})`$ gates and $`\ell+O(1)`$ NOTs. The branch construction is sound on all $V$ and complete on $U$.

## What still escapes

The [alternative using the raw weight](escape.md) has order $`\ell/P`$ per veto level, including one individual pair of that order. It uses a positive Cartesian-face test on the exterior, an exact linear computation on the carrier and clipped tests on all small expanding layouts. It reaches $`\ell-L+O_a(1)`$ NOTs and $`O_a(P^{9/2})`$ gates with the positive residual restricted as there and the full opposite closure. A separate gate reaches the same figures with the negative residual restricted and the full positive closure. Both include the reviewed outputs and handle both signs away from the residual. This is a restricted gain for every fixed degree above $`9/2`$, with no special subsequence required. No unbounded unrestricted gain in either direction follows at $`P^8`$, at another fixed degree or on a subsequence.

The [low-drift transport](laws.md#joint-restrictions-at-low-drift) preserves the signed weight difference and all directed positive-test advantages of arbitrary direct permission laws. A hypothetical failure of the mean premise there would therefore coexist with failure of the branch test, even through the specified removals. The concrete laws have adjusted drift of order $\ell$, including the separate control with zero raw drift. They give no such failure. The first unresolved upper step is a uniform paid choice outside the characterized class, in particular on low adjusted drift. For a lower argument one would have to obstruct the escape or prove an inheritance and projection-loss condition for a much broader class of decisions. [Checks and prior evidence](checks.md) delimit the formal and empirical coverage.
