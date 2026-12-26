# A single scalar on the fixed K3 seed

**SYNTH return for HOST · compare · candidate.** The strongest exact size test I located for a single polynomially priced rank combines [Fathi's cuts and additive width](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8) with [Artsemyeu's signed margins](https://hexagonmath.org/pdf/2612.06086#page=2). They control the actual output under redesign. The first addresses the integer width directly. The second states a converse at an integer NOT budget. Below I derive the converse for **every integer width** up to a change of polynomial degree. [An alternative formulation and Lean check](alternation.md) use a sequence of laws on the one seed.

The strongest applicable unrestricted seed lower estimate I found in the run is now $`\Omega_A((\log\log n)^{3/2})`$ in width at each fixed price $`n^A`$, from [HOST's sparse additions](https://github.com/amcnamara/research-complexity/blob/a403ae5232a097f1a4327bcba91d4dcaafeba519/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-scalar/rise.md) and the [hour-two extension](https://github.com/amcnamara/research-complexity/blob/3b4cff2a76704328ce19c46b9642db2a0898d242/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/ballot-links.md). The target order is $`\Theta((\log n)(\log\log n)^3)`$. The reviewed width theorem concerns a different resource. Neither it nor the simultaneous recursion lower bounds fill this gap.

**Decision.** For a lower bound, test one pair with small advantage in **both directions** against all positive circuits at the same degree. Under ordinary polynomial size this would force [many separate hard weight intervals](#a-local-test-on-many-disjoint-intervals). Direct reuse of the reviewed distributions or of the newer sparse masks through the common maps below cannot supply that pair. For an upper bound, ruling out the two-sided laws with the opposite constants suffices. No particular implementation of a rank is required for these tests.

## Common accounting

Use the [fixed K3 family](https://github.com/amcnamara/research-complexity/blob/4cc1215976375bb39b1e872816bf5e0d83751d69/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host/family.md) at [Kardeş v1, equation (6)](https://arxiv.org/pdf/2612.00464v1#page=7), with the program's prime, rounding and ignored suffix. Binary logs give

```math
\begin{aligned}
L&=\log n,\quad \ell=\log L,\quad m=\min\{p\text{ prime}\mid p\ge L^2\ell^3\},
\quad \lambda=\log m\sim 2\ell,\quad \tau=\log\lambda,\\[0pt]
v&=\lfloor\sqrt{n/8}\rfloor,\qquad Q=\binom v2\sim n/16,\qquad
j=\lfloor\log(Q/m)\rfloor,\qquad b=2(2^j-1)=\Theta(n/m).
\end{aligned}
```

The increasing seed $h$ on $m$ positions accepts a support containing the value set at $`1,\ldots,k`$ of a polynomial of degree below $c$ over the prime field, with at least $`\lceil k/2\rceil`$ distinct values. Keep the same fixed admissible $`k=\Theta(\sqrt m)`$, $`c=\Theta(k/\log m)`$ and $`k/2-c\log m\ge\gamma k`$ with $`\gamma\gt0`$ throughout. In particular $`c=\Theta(L\sqrt\ell)`$. There are $b$ such ballots in the two disjoint recursive majority branches and one HALF-CLIQUE ballot on $Q$ edge bits with clique threshold $`\lceil v/2\rceil`$. The constant-root controls replace that ballot with zero or one, giving respectively AND and OR of the branches. Keep length $n$.

Count binary AND, binary OR and unary NOT including input NOT once per gate in a nonuniform DAG. Wires, fan-out, inputs and constants are free. Require one answer everywhere. Positive circuits have no NOT gates. For a bit $f$ let $`w_s(f)`$ be the least $u$ admitting a single rank $`r\in\{0,\dots,u\}`$ with every threshold of $2r+f$ computable by a positive circuit of size at most $s$, or infinity. Even thresholds force monotonicity of $r$. The number of available values is $u+1$. Write $`u_A=w_{\lfloor n^A\rfloor}(h)`$ and $`v_A`$ for the same quantity on the graph, zero in a control.

Fix any common length set, and $`q=O(L)`$ a nonnegative integer budget. Polynomial feasibility at that budget is equivalent to existence of **one fixed** $A$ with

```math
b u_A+v_A\le 2^q-1 \quad\text{eventually}. \qquad (12)
```

* [Fathi v1, Lemmas 7–8 and Theorem 9](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8) order the attained transcripts and add the widths at disjoint endpoint-preserving quota votes. Apply at every internal node. The comparisons may share all gates. [GLOBAL's direct version](https://github.com/amcnamara/research-complexity/blob/e2cb00848c107b77aa7779027dfb5d8b8e990921/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/address.md) keeps gaps and gets a common positive comparator at a complemented variable address using at most $`B+4q+1`$ binary gates from $B$ binary gates and $q$ NOTs.
* [Fathi, Proposition 11](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=11) sums the local ranks and uses binary search. [GLOBAL's construction](https://github.com/amcnamara/research-complexity/blob/e2cb00848c107b77aa7779027dfb5d8b8e990921/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/sum.md) also pays for selection and reverse sorting. The local charge using separate copies is at most $`b(2u_A+1)n^A+(2v_A+1)n^A`$ even allowing a redundant graph term in a control. The remaining cost is polynomial in the number of ballots, available values and $q$. The readout needs at most $`\lceil\log(1+b u_A+v_A)\rceil`$ NOTs. This accounts for all addresses on one input, with no requirement to supply every deletion or cofactor of a cut.

Thus individual fixed comparisons and simultaneous availability of the **score cuts** differ by at most a polynomial factor here. An arbitrary positive family of cheap even and odd bits must still be the cuts of **one score**. Demanding simultaneous auxiliary functions is stronger.

Let $`B(n)=\lfloor L\rfloor-\lfloor\log\lfloor L\rfloor\rfloor`$. In the controls, a polynomial upper bound at $`B(n)+O(1)`$ is equivalent to $`u_A=O(m/L)`$ eventually for some $A$. Some diverging saving below $B(n)$ is equivalent to $`u_A=o(m/L)`$ at one degree. Conversely [HOST (3)](https://github.com/amcnamara/research-complexity/blob/119623a2073fa3a9490d6f60e628874bec400e6d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-easy/result.md#what-would-decide-the-unrestricted-comparison) asks for

```math
\forall A\gt0\ \exists\kappa_A\gt0\ \forall n\text{ sufficiently large},\qquad
u_A\ge\kappa_A m/L. \qquad (13)
```

This excludes **every** diverging loss eventually at every degree. Failure on a subsequence can defeat eventual exclusion for a suitably slow loss, without giving an eventual upper family. At width $`\Theta(m/L)`$ the individual seed readout uses $`\ell+3\log\ell+O(1)`$ NOTs by this accounting.

Full K3 also needs $`v_A=O(n/L)`$ at the stated scale. A matched native polynomial graph circuit with $t$ NOTs and $`2^t=O(Q/\log Q)`$ would suffice for that term. It gives a sufficient rounded budget $`\lceil\log(2^t+b u_A)\rceil`$. Using precisely $t$ NOTs can require slack beyond this information. The graph lower bound obtained by [pinning opposite branches](https://github.com/amcnamara/research-complexity/blob/11a835b0a8bb8b8ef4708daabf84cbff2baceab1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth/bound.md#restricting-the-fixed-output) alone imposes no seed rank bound.

## An exact signed criterion at arbitrary width

For a pair $`P,Q'`$ on actual seed yes and no words respectively, write $`a_s`$ for the largest directed difference $`\mathbb E_P G-\mathbb E_{Q'}G`$ among positive tests of size at most $s$. Write $`b_s`$ for the maximum in reverse, allowing a different test. Both are nonnegative. Consider the requirement

```math
(u+1)a_s+u b_s\ge 1\quad\text{for every pair}. \qquad (14)
```

At $`u=2^q-1`$ this is [Artsemyeu v1, Definition 1.1 and Theorems 1.2–1.3](https://hexagonmath.org/pdf/2612.06086#page=2). That theorem gives a separator with exactly $q$ NOTs up to polynomial overhead in $`s,m,2^q`$. It also handles promises. Here the two classes cover the cube. Rounding $`\lceil\log(u+1)\rceil`$ there could return width $`2^{\lceil\log(u+1)\rceil}-1\gt u`$.

**Necessity for every $u$.** The $u+1$ odd cuts minus the $u$ even cuts sum to $h$ pointwise. Taking the difference of expectations proves (14) if $`w_s(h)\le u`$.

**Converse for every $u$.** Take any [alternating list](alternation.md#finite-statement) of $2u+2$ laws on the seed, with every adjacent gap in list order at most $`\epsilon`$. Let $P$ be the average of its $u+1$ yes laws and $`Q'`$ the average of its $u+1$ no laws. Pairing adjacent positions gives

```math
a_s\le\epsilon,\qquad b_s\le(1+u\epsilon)/(u+1).
```

For the reverse inequality use the $u$ interior links and bound **one** unpaired endpoint difference by one. Under (14) this gives $`\epsilon\ge1/((u+1)^2+u^2)`$. The [finite converse (1)](alternation.md#proof) now yields $`w_{S}(h)\le u`$ for $`S=\mathrm{poly}(m,u,s)`$. The same degree works across the addresses and changing $u$ in any fixed polynomial range. The majority example there shows why price changes matter for the alternating test.

Put $`V_s=\min_{P,Q'}\max(a_s,b_s)`$. Then $`w_s\le u`$ implies $`V_s\ge1/(2u+1)`$. Conversely $`u V_s\ge1`$ implies (14). Hence at the fixed lengths, allowing a different constant at each degree,

| Statement about the seed | Equivalent test |
|---|---|
| (13) | For **every** fixed $A$, eventually $`V_{\lfloor n^A\rfloor}=O_A(L/m)`$. |
| Some fixed degree buys width $`O(m/L)`$ eventually | For **some** fixed $A$, eventually $`V_{\lfloor n^A\rfloor}=\Omega_A(L/m)`$. |

For the first row, if (13) holds, fix a test price and apply (13) at a larger degree covering the converse uniformly over $`u\le m`$. Choose $`u=\lfloor c_A m/L\rfloor`$ just below that lower bound. Equation (14) must fail at the original price, giving $`V_s\lt1/u`$. Alternatively the alternating criterion supplies the same scale with arbitrarily small forward gap. In reverse, use necessity. For the second row use necessity and, for sufficiency, round up the reciprocal of the lower estimate for $`V_s`$. The rows are compatible when the order is sharp. A forward gap alone cannot establish the first row.

## A local test on many disjoint intervals

Assume (13) and ordinary seed size $`n^{A_0}`$ eventually at one fixed degree. Then for **each** fixed $A$ and every fixed integer $`K\ge16`$ there are $`\Omega_{A,K}(m/L)`$ pairwise disjoint intervals of $`O_{A,K}(L)`$ consecutive weights, each carrying a yes law and a no law under which **every** positive test of size $`n^A`$ has absolute gap at most $4/K$. In particular even a distribution of such positive circuits with success at least two thirds on every word of an interval is impossible there. Their averaged directed gap would be at least $1/3$.

To prove it take the first row at a single larger degree covering all of the following tests. On an exact weight $i$, replace each negative input in a dual-rail copy of the ordinary circuit by the threshold that at least $i$ other inputs are one. Push internal NOTs to the input rails by De Morgan duality, using at most two gates per binary gate. AND the resulting test with the lower weight threshold and OR the upper overflow. This gives the singleton clip at a polynomial price independent of $i$. Thresholds alone and an AND of a threshold with a price-$`n^A`$ test also fit. These statements include weights zero and $m$ by using constants.

Choose a common pair $`P,Q'`$ with all these absolute gaps at most $`\delta=C L/m`$, for a fixed positive $C$ at that degree. The singleton clip minus the threshold above $i$ counts precisely yes words of weight $i$. Its expected difference is at most $`2\delta`$, so $P$ puts mass at most $`2\delta`$ on each weight.

Scan from weight zero and end an interval as soon as its $P$ mass reaches $`K\delta`$. Each full interval has mass at most $`(K+2)\delta`$. Discard the last incomplete interval of mass below $`K\delta`$. This gives at least $`1/(2(K+2)\delta)`$ full intervals eventually. Since their lengths sum to at most $m+1$, at least half have length at most $`4(K+2)\delta(m+1)`$.

For any resulting interval $I$, differences of two tail tests give

```math
|P(I)-Q'(I)|\le2\delta,\qquad
|P(G=1,I)-Q'(G=1,I)|\le2\delta .
```

The second inequality uses the same test $G$ ANDed with each tail. Both conditioning probabilities are positive. Bringing both conditional expectations to denominator $P(I)$ costs at most $`2\delta/P(I)`$ from each inequality, proving the claim. There is no need to assume different hard links already occupy different weights.

This is a necessary local test. Separate hard intervals alone do not provide the common pair in the first row. Without the ordinary upper premise the proof can fail already at the singleton clip.

## The three prices on the same input

**1. Simultaneous cofactor recursion.** [HOST's earlier upper](https://github.com/amcnamara/research-complexity/blob/119623a2073fa3a9490d6f60e628874bec400e6d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-easy/result.md#the-two-prices-at-the-same-length) with $`D=\lfloor L/\log m\rfloor`$ and $`u=\lfloor m/D\rfloor`$ uses $`\Theta(m\ell/L)`$ width. [Kardeş v1, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10) permits a polynomial price here under ordinary seed size $`n^{A_0}`$. In particular $`m^D\le n`$. The control budget $`\lceil\log(1+b u)\rceil`$ is $`B(n)+\log\ell+O(1)`$.

[HOST's barrier](https://github.com/amcnamara/research-complexity/blob/119623a2073fa3a9490d6f60e628874bec400e6d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-easy/barrier.md#which-constructions-the-claim-covers) matches that width within its method. On a face fixing $`o(k)`$ zeros it requires order by weight beyond tolerance $`g=O(L/\ell)`$. At a flat central interval the tested cut $F$ must have simultaneous wires along the specified adaptive marked paths $S$. They obey $`F(X\setminus S)\le G_S(X)\le F(X\cup S)`$ everywhere on the face and ignore a fixed positive fraction of $S$. Signed sources, branching on at least half their negative positions and the allowed local exits have explicit price caps. Gate reuse is permitted. At width $`O(m/L)`$ that interface costs $`2^{\Omega(c)}=n^{\Omega(\sqrt\ell)}`$. The first missing inference from (12) is the order and availability of those signals. Even imposing weight order leaves a missing signal hypothesis.

**2. Simultaneous clips from masks.** [ROOT's interval construction](https://github.com/amcnamara/research-complexity/blob/2d0b9c7e499708cb701612d8e34bad7e18708b70/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-margin/bands.md) for a fixed $`\alpha\gt0`$ takes span $`d=\lfloor\alpha L/\tau\rfloor`$, $D=d+1$ weights, width $`u=\lceil m/D\rceil-1`$ using [the stated convention at zero](https://github.com/amcnamara/research-complexity/blob/2d0b9c7e499708cb701612d8e34bad7e18708b70/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-margin/result.md#what-the-new-construction-buys). It buys every start for an ordinary seed price $s$ at total cost per seed

```math
O\!\left((m+1)^5(J+1)(s+1)\sum_{i=0}^{\min(d,J)}\binom Ji\right),
\qquad J=\lceil \mathrm e(k+1)\ln(2m)\rceil.
```

Since $`J=\Theta(L\ell^{5/2})`$, $`\log(J/d)=(5/2+o(1))\tau`$. The price is at most $`(s+1)n^{5\alpha/2+o(1)}`$. All starts at all $b$ occurrences cost at most $`n^{1+5\alpha/2+o(1)}`$ under eventual ordinary K3 size $`n^{A_0}`$ via [the smaller-length restriction](https://github.com/amcnamara/research-complexity/blob/40ee8b94d0988157f75059c3344fc976b24ac424/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-restrictions/restrictions.md#a-separate-restriction-for-every-small-tree) giving $`s=O_{A_0}(m^{3A_0})`$. With only current-length seed size $`n^{A_0}`$ add $A_0$ to this exponent. ROOT's full conditional circuit price given a matched graph circuit of size $S$ with $t$ NOTs, $`2^t=O(n)`$, is

```math
(q+1)S+O(nL^2)+n^{1+5\alpha/2+o(1)},\qquad q=\lceil\log(2^t+b u)\rceil .
```

Here $`u=\Theta_\alpha(m\tau/L)=o(m\ell/L)`$. The control cap becomes $`B(n)+\log\tau+O(1)`$, still above the target by an unbounded term. **Conditional counterexample to the cofactor transfer.** Assuming ordinary seed size as above, this weight-ordered rank has all its score cuts simultaneously at one polynomial price. At this width the earlier recursion hypothesis at any polynomial price would contradict its lower bound. Thus even common availability of all score cuts does not justify that recursion under the stated premise. This argument uses a separating width larger than the open $`O(m/L)`$ scale.

[ROOT's separate method barrier](https://github.com/amcnamara/research-complexity/blob/2d0b9c7e499708cb701612d8e34bad7e18708b70/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-margin/barrier.md#what-the-menu-must-cover) prices $M$ distinct cumulative erasure sets. On the specified light weights one set must contain the requested deletions while leaving an accepting subset, even allowing a new witness and the stated relaxation to an $`\eta^d`$ fraction in every large outside pool. With $`H=\log M`$ the bound $`H2^{H/d}\gt\eta c/6`$ gives $`d=O_C(L/\tau)`$ at $`M\le n^C`$. At span $`\Theta(L)`$ it requires $`H=\Omega(L\tau)`$. There is no menu extraction from a price bound on one arbitrary positive comparison.

**3. Flexible layers of nested gates.** [The width CHECK](https://github.com/amcnamara/research-complexity/blob/12d0c1f184602eefdad603c6b6ddf44efb884b73/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-width/review.md) confirms [COPY (12)](https://github.com/amcnamara/research-complexity/blob/fb7aa3d63777f89809b4401c09ad84d33b91a18e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy/tradeoff.md) for **computing the seed** by nested increasing gates each free to vary on $d+1$ consecutive input-position weights, including repeated positions and arbitrary sharing. The exponent is of order at least

```math
\min\{\sqrt m/\log m,\ m/(d+1)\}
=\Theta\!\left(\min\{L\sqrt\ell,\ m/(d+1)\}\right)
```

when the minimum tends to infinity. This is superlogarithmic in $n$ for $`d+1=o(m/L)`$. Even if such a reduction existed at $`d+1=\Theta(m/L)`$, the stated exponent there is only of order $L$ and by itself would not exclude every polynomial. For binary positive circuits alone it excludes width **zero**. One scalar odd cut need only agree with $h$ on its rank level. Combining all cuts by the parity of the score is not a positive decoder. The missing step is a small increasing circuit for $h$ in this gate model. Neither rank width nor a run of flat weights gives it.

[Drift](drift.md) instead uses the output approximation inside that proof to bound the possible witnesses for (13). [The sparse calculation](sparse.md) treats HOST's different density using the supervisor's [disjoint dilution](https://github.com/amcnamara/research-complexity/blob/3b4cff2a76704328ce19c46b9642db2a0898d242/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/ballot-links.md) and a second closure. In particular the latter is independent of any attempt to apply CHECK to sparse masks. Since the price in that calculation fixes the density parameter, the conclusion does not address arbitrary positive maps at larger exponents for the unchanged sparse laws.

## What the prior estimates buy

* [Cavalar, Kumar and Rossman v2, Theorem 2.19](https://arxiv.org/pdf/2012.03883v2#page=11) proves exponential positive size in $c$ for its specified parameters. Its small-constant choices should be checked before transferring it to a different admissible choice. The reviewed gate proof here works under the stated slack and asymptotics. A positive lower bound alone says $`u_A\ge1`$. The [formal Harnik–Raz graph family](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/RealWPluck/HarnikRazLowerBound.lean#L103) keeps the evaluation position as part of the witness. Mapping this to an unordered value set with a distinctness cutoff requires an additional reduction.
* [Sheshadri v2, Theorem 17](https://arxiv.org/pdf/2608.07611v2#page=30) alternates over disjoint copies. [Fathi v1, Lemma 12 and Theorem 13](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=12) order the laws for quota trees. That yields a contribution per hard ballot. Applying it recursively inside **one seed** requires further ballots or laws. Fathi's Theorem 46 concerns a special one-fewer-negation regime and does not supply this subdivision.
* [Artsemyeu v1, Theorem 1.6](https://hexagonmath.org/pdf/2612.06086#page=4) and the formal [sparse and colored bounds](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/SparseWindow.lean#L677) can buy clips near the endpoints. For a central interval with $`d=\Theta(L)`$, the sparse premise $`(\min(a+d,m-a)+1)^d\le m`$ fails. The colored estimate contains a factor with log of order $`d\log(m/d)=\Theta(L\ell)`$. This upper estimate alone cannot certify a polynomial ambient price there.
* [HOST (1)](https://github.com/amcnamara/research-complexity/blob/b3e2983d351ba79ca5d13dda371bc510c82a3d1b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-scalar/rise.md) iterates additions in a single seed without any order between incomparable points. For $`d=\max(4,\lceil AL\rceil)`$ it obtains $`u_A\ge\frac12\lfloor m/(2^{17}dk)\rfloor`$. This applies even with just the odd cuts of one nondecreasing rank. The [supervisor's stronger ballot calculation](https://github.com/amcnamara/research-complexity/blob/3b4cff2a76704328ce19c46b9642db2a0898d242/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/ballot-links.md) at $`d=\lceil(A+3)L\rceil`$, $`a=\lfloor m/(2^{17}dk)\rfloor`$ gives $`2^q-1\ge b a`$ for exact controls and $`2^q-1\ge\lceil b a/3\rceil`$ with two-thirds pointwise success and both caps per outcome. The exact control therefore needs at least $`\lceil\log(1+b a)\rceil=j+(3/2)\log\ell+O_A(1)`$. The remaining difference from $B(n)$ is $`\ell+(3/2)\log\ell+O_A(1)`$. The graph term is separate. The theorem for arbitrary integer width above is for deterministic exact comparisons.
* [HOST's adaptive version](https://github.com/amcnamara/research-complexity/blob/b3e2983d351ba79ca5d13dda371bc510c82a3d1b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-scalar/batches.md) reaches (13) for designs with expected probe cost $`O(L)`$ per unit of expected span reduction on the specified residual faces. That property about the rank does not follow from a positive size cap on comparisons in any argument found here. A weight rank at the target scale can meet this probe condition with cheap even thresholds while the odd prices remain unresolved.

## Source and transfer record

**Pins and prior art.** I read the proof files at the linked commits. For [the width review](https://github.com/amcnamara/research-complexity/blob/12d0c1f184602eefdad603c6b6ddf44efb884b73/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-width/review.md) I matched all eleven pinned files against `fb7aa3d63777f89809b4401c09ad84d33b91a18e`. For [the mask review](https://github.com/amcnamara/research-complexity/blob/fe6688bebaf823a245d48492a5da273d60beb975/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-masks/review.md) the three files at `647cfb257b1e233fb7c5604131acb93175eb324d` also match the [ROOT pin](https://github.com/amcnamara/research-complexity/blob/2d0b9c7e499708cb701612d8e34bad7e18708b70/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-margin/result.md). The latter confirmation covers `bands.md`, `Masks.lean` and `bands.py` only. Neither confirmation covers the new transfers. HOST's unrestricted estimates and the hour-two extension are run candidates.

The public comparisons use the 2026-12-26 search and archived PDFs. The [Kardeş v1](https://arxiv.org/abs/2612.00464v1), [Sheshadri v2](https://arxiv.org/abs/2608.07611v2), [CKR v2](https://arxiv.org/abs/2012.03883v2) and Fathi v1 files match the [document ledger](https://github.com/amcnamara/research-complexity/blob/f15a0436771080a73fd15ea04acf436351fb7098/metrics/2026-12-25-circuits/documents.tsv). For Fathi I used the archived source when live retrieval was unavailable. The [Artsemyeu preprint](https://hexagonmath.org/abs/2612.06086) matches the [earlier v1 digest](https://github.com/amcnamara/research-complexity/blob/11a835b0a8bb8b8ef4708daabf84cbff2baceab1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth/sources.md). I checked the [formal signed converse](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/SignedMargin.lean#L233) and its [sampling dependencies](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/SignedSampling.lean) at the pin used for [replay](verification.md). No superseding correction to the cited implications was identified. The [CKR journal record](https://doi.org/10.1007/s00453-022-01000-3) and preprint each gave 24 incoming and 24 outgoing local records. Searches included the semantic and lexical program and public indexes for inversion complexity, monotone ranks and comparisons, multislices, sparse windows, Harnik–Raz and difference hierarchies. The CS citation snapshot was from 10 November 2026, incoming years from 2020, Crossref links from July, arXiv metadata through 25 December. Recent links are incomplete. The comparisons establish no priority claim.

**Receiving test.** At 11:28 UTC before disclosure, the recorded HOST plan was to test scalar designs or an unrestricted width obstruction beyond [the earlier cofactor interface](https://github.com/amcnamara/research-complexity/blob/119623a2073fa3a9490d6f60e628874bec400e6d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-easy/barrier.md). The prediction was that requiring those signals is stronger than requiring cheap score cuts. [HOST's subsequent decision](https://github.com/amcnamara/research-complexity/blob/b3e2983d351ba79ca5d13dda371bc510c82a3d1b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-scalar/density.md) cites both the alternating criterion and fixed-density drift. It tests the changed leaf laws directly. The [completed HOST decision](https://github.com/amcnamara/research-complexity/blob/f046d5022599e4be9c96d8396393bb49a1c7df89/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-scalar/result.md) retires thinning independent additions while retaining both the universal local short-DNF approximation and the same output test. The [hour-two report](https://github.com/amcnamara/research-complexity/blob/3b4cff2a76704328ce19c46b9642db2a0898d242/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/ballot-links.md) uses the shared intermediate laws and gives the supervisor's dilution argument. [The sparse extension](sparse.md) uses that proposal again to price short witnesses. No acceptance of this further estimate by HOST or independent review is presumed.

**Reproduction.** Run `python3 -B intervals.py` here. [The script](intervals.py) checks 406,900 profiles of one test on alternating laws, 187 attaining the reverse bound. It checks 149,205 conditional mass comparisons and 1,496 uneven partitions with 30,734 short intervals and 10,147 overshoots. See the [alternating](verification.md), [fixed-density](drift.md#checks-and-limits) and [sparse](sparse.md#verification-and-scope) records for the separate Lean and Python coverage. The reduction to (14), the local consequence, matching of asymptotic prices and extrapolation from the cited assumptions are hand arguments.

**First open implication.** Produce the two-sided pair at scale $`L/m`$ for every degree, or show a uniform obstruction to those pairs. For instance, assume ordinary size. Suppose at one fixed degree every pair on each interval of at most $`C L`$ weights admits a positive test with absolute gap above $1/4$, for every fixed $C$ and all sufficiently large lengths depending on $C$. Taking $`K=16`$ in the local consequence would refute (13). An individual hard interval, an expensive deletion menu and a lower bound on one direction of a gap each fall short. This return settles neither (13) nor the existence of a polynomial rank at its boundary.
