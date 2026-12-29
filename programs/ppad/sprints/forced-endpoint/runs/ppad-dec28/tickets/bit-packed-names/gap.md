# Three copies need more than seven halves

**Candidate for lift.** In the [ordered three-input format](joint.md#1-model-and-experiments), with a fixed signed literal projection using each source position at most three times, I obtain

```math
\liminf_{k\to\infty}\frac{N}{L}\ge\frac{32}{9},
\qquad
\liminf_{k\to\infty}\frac{m}{s}\ge\frac{16}{9}. \qquad (1)
```

This is a gap of $1/18$ above $7/2$ in printed length. It rules out the proposed leading factor even for **colour on unique six-edge paths**. On those inputs require a legal, source-valid target and the correct first bit on every nonzero endpoint, with no conditions on other inputs. In particular the obstruction applies to preserving a bijection of all nonzero endpoints with directions and first bits on every valid input.

The source has $`s=2^k`$ wires including the three input wires, $s-3$ binary gates with ordered earlier arguments and output maps $F,G$ on the last six wires. The target lists $S,P$ have $m$ records each. With $`w=\lceil\log_2 m\rceil`$ the costs are

```math
L=(s-3)(2k+4),\qquad N=2m(2w+4).
```

Both arguments and all four truth bits are charged on every record. This includes repeated names, constant slots and dummy data in both directions. Copying either polarity costs one literal use. The layout can be arbitrary for each size. The number of evaluations of an already printed name is unrestricted.

The [previous bound](../bit-leading-length/length.md) at `0d67d8af482c7374ab8a398fc4af8a05fabf7211` counted up to two full source arguments per opposite-map read. This is attainable as a **slot count**. What limits the usefulness of these slots is that, when this is the only read, the record and its reader can sometimes be tested by a single output bit. We couple two source gates and vary their demands. That single bit then has to serve both at once. The [joint test](joint.md) takes account of fixed-address inputs that could change which joint function is tested. The [packing argument](packing.md) allows readers to change their addresses when a later selector points to a new gate.

## 1. Quantities being charged

It suffices to work on an arbitrary subsequence with bounded $N/L$. Here $m=O(s)$, and conversely bounded $m/s$ gives bounded $N/L$. Use the prior [distinct-record count under uniqueness](../bit-leading-length/six.md#the-promised-version-of-the-two-record-test) at the revision above. All but $o(sk)$ source argument positions are good, meaning that their three copies are in names in three different records. This gives $`m\ge s`$ eventually, $w=k+O(1)$.

Write $R$ for one map, $J$ for the other. Count in $`n_R`$ all **slots** of $R$ names copying source argument positions. Let $`u_R=2mw-n_R`$. Use the same definitions for $J$. Thus

```math
n_R+n_J=(6-o(1))sk,\qquad u_R+u_J=4mw-n_R-n_J . \qquad (2)
```

For $`0\lt\epsilon\lt1/1000`$ use the weak fields of [the packing argument](packing.md#1-fixing-a-family-of-experiments). If $`W_J`$ is their number in $J$, then

```math
wW_J\le u_J+2\epsilon k W_J\le u_J+O(\epsilon sk). \qquad (3)
```

Throughout the proof $o(sk)$ is for fixed positive parameters. Constants in $`O(\epsilon sk)`$ and $`O(\sqrt{\epsilon}\,sk)`$ can depend on an upper bound for $m/s$, uniformly for small $`\epsilon`$. In particular the threshold $`\alpha`$ from [within-record concentration](joint.md#4-concentration-within-records) affects only the vanishing errors at fixed $`\epsilon`$.

We will prove two inequalities. The first holds for either direction. The second needs only one, selected by the distribution of copies in a short suffix of the source.

```math
\begin{aligned}
n_J&\le 2sk+2u_R+O(\sqrt{\epsilon}\,sk)+o(sk),\\[0pt]
n_R&\le mw+2u_J+O(\epsilon sk)+o(sk). \qquad (4)
\end{aligned}
```

## 2. One selector for either direction

Prove the first inequality with the map letters interchanged. For each good argument position $p$ let $r(p)$ count its copies in $R$. We need only account for $`(r(p)-1)_+`$ beyond one slot per source position. In particular a position with three copies in $R$ costs two beyond this baseline.

Put $`\gamma=\sqrt{\epsilon}`$. Call a good position marked if $`r(p)\ge2`$. If there are fewer than $`3\gamma sk`$ marked positions the bound follows directly, including $o(sk)$ for nongood positions. Otherwise reserve the source ends as in [the experiment](joint.md#1-model-and-experiments) with a fixed dyadic fraction $`\tau\le\epsilon^4`$ and $`t=\tau s`$. Read the middle gates backwards to obtain a late interval with between $`\gamma sk`$ and $`\gamma sk+2k`$ marked positions. Enough remain earlier to have $`\Omega(s)`$ possible gates $G$, taking the entire earlier middle interval. There are at least $t$ late gates having $`\eta k`$ marked positions in one argument for $`\eta=\gamma/8`$. Indeed all gates failing this test together contribute at most $`2\eta sk`$ positions. Use such late gates for the $t$ selectors. For small enough $`\epsilon`$, $`\eta\gt4\epsilon`$.

Use [one free selector](packing.md#3-leaving-selectors-free). Among the candidates $`M_*`$ all but an expected $o(sk)$ have at most one $R$ occurrence outside the fixed reader list $F$. Every remaining marked position therefore has at least $r(p)-1$ of its slots in records read by this list. The entire list reads at most $`2wW_J`$ source argument slots. The costs of omitted marked positions are as follows.

* The late interval and reserved ends exclude $`O(\gamma sk+tk)`$ marked positions.
* Discarding high positions, positions of nonusable records, weak fields, failures of within-record concentration, gates already chosen by the frozen selectors and indices in the set $B$ of the packing argument costs $`O(\epsilon sk+tk/\epsilon)+o(sk)`$ positions.

Multiplying losses by at most three and taking expectations gives $`n_R\le 2sk+2wW_J+O(\gamma sk)+o(sk)`$. Apply (3) and interchange the letters. This proves the first line of (4). It does not require many selectors of the desired orientation at the very end.

## 3. Pick one direction with late selectors

Take the last $`\lfloor\epsilon s\rfloor`$ gates of the middle interval. In this interval at least $`(2\epsilon-o(1))sk`$ positions are good for fixed $`\epsilon`$. For some choice of $R$ at least $`(\epsilon-o(1))sk`$ are marked for $R$ since each good position has a majority map. We can choose $t$ selectors there with $`\eta k`$ marks in one argument for $`\eta=1/4`$. Gates in this interval failing that test together contribute at most $`\epsilon sk/2`$. Let $G$ be all earlier middle gates.

Use the [two-selector experiment](packing.md#3-leaving-selectors-free) for this $R$. The candidates $`M_*`$ omit only $`O(\epsilon sk)+o(sk)`$ source argument positions in the **entire** input. This uses $`t\le\epsilon^4 s`$, the exclusions already listed and the fact that the whole late interval is short. Write $a(p)$ for the number of $R$ occurrences of $`p\in M_*`$ outside the fixed list $F$. A candidate is regular if $a(p)=1$. The two estimates from [the packing proof](packing.md#4-two-free-selectors-bound-the-block-size) are

```math
\mathbb E|\{p\in M_*:a(p)\ge2\}|=o(sk),\qquad
\mathbb E\sum_b(n_b-2k)_+=o(sk). \qquad (5)
```

Here $b$ ranges over usable $J$ records with all their weak fields in $F$ reading distinct, uniquely read, usable $R$ records outside $B$ with two concentrated inputs. There must be at least one weak field. Such a block consists of the parent and all these children. The number $`n_b`$ counts regular occurrences in the block. The extra one or two possible indices from the selectors were allowed in proving (5). No independence from the selected gate indices is being assumed for those reads.

If the direction alternates with size, apply the estimates on each subsequence of constant orientation. All the counts in (2) are for the original layout, so the source instances in the two arguments for (4) need not agree.

## 4. Charge a repeated index only once

Work for now with a fixed partially specified injection in Section 3. For every $R$ coordinate named in $F$, assign each of its slots carrying candidates to one occurrence of that index in $F$. With a unique name assign all such slots to it. With at least two names, split the at most $2w$ slots so each name receives at most $w$, possible even using only two of those names. Thus no capacity is duplicated. The split is only for counting.

For one $J$ record let

* $`d\in\{0,1,2\}`$ count its weak fields, including any absent from $F$,
* $`t_0`$ count all candidate slots assigned to its fields,
* $`v_0`$ count the regular ones among those assigned slots plus the regular occurrences within the $J$ record itself,
* $`e_0=(n_b-2k)_+`$ if the record heads a block in (5), zero otherwise.

The following bounds hold simultaneously.

```math
t_0\le 2wd,\qquad v_0\le t_0+(2-d)w,\qquad
2t_0+v_0\le (2+4d)w+e_0. \qquad (6)
```

The first two follow from the capacities of two names per child and from excluding candidates touching weak fields. For the third, if there is a block, $`v_0=n_b\le 2w+e_0`$. With $d=0$ we have $`t_0=0`$. In any remaining case at least one weak field receives at most $w$ slots. Indeed a name outside $F$ gets none, a repeated index gets at most $w$ by the split, a child in $B$ or nonusable has no candidate slots, and a child with a weak field has at most one remaining name for candidates. If none of these apply, the record heads a block. So in this remaining case $`t_0\le(2d-1)w`$. For $d=1$ this gives $`t_0\le w,v_0\le2w`$. For $d=2$ it gives $`t_0\le3w,v_0\le3w`$. Both suffice for (6). This last case explains why merely giving every record a uniform bound on regular occurrences would be too strong.

### Sum over the two lists

For each candidate, count its contribution to the left side of the third inequality of (6) summed over $J$.

* If $a(p)=0$, all $r(p)$ occurrences in $R$ are assigned and contribute $2r(p)$.
* If $a(p)=1$, it has $r(p)-1$ assigned occurrences and $3-r(p)$ local occurrences in $J$. These sum to **two** regular occurrences. Together with the doubled assigned count the contribution is again $2r(p)$.
* Each candidate with $`a(p)\ge2`$ costs at most six units of error.

This argument needs no classification of the potential truth functions of the records. In particular it includes duplicated arguments and fields read by many other records. Take expectations, use (5), and restore the $`O(\epsilon sk)+o(sk)`$ missing positions at a cost of at most six each. We get

```math
2n_R\le 2mw+4wW_J+O(\epsilon sk)+o(sk).
```

By (3) this proves the second line of (4).

## 5. Length and width

Add (4), substitute $`u_R+u_J=4mw-n_R-n_J`$, and apply (2).

```math
18sk\le 3(n_R+n_J)+o(sk)
\le 9mw+2sk+O(\sqrt{\epsilon}\,sk)+o(sk).
```

First let $k$ grow at fixed $`\epsilon`$, then take $`\epsilon`$ arbitrarily small. This gives $`\liminf mw/(sk)\ge16/9`$. Since $w=k+O(1)$ on the subsequence, $`L/(sk)\to2`$ and $N/(sk)=4m/s+o(1)$, this proves (1). This also forces at least $(10/9-o(1))sk$ constant slots in target names at linear length, by the cap of three copies and $4m$ target names. Source truth positions can supply only $12(s-3)$ copies.

**A stronger bound for a particular distribution.** Suppose for each sufficiently small fixed $`\epsilon`$ both directions have, in the last $`\lfloor\epsilon s\rfloor`$ source gates, at least $`\rho_\epsilon s`$ gates with $`\eta_\epsilon k`$ positions of their own majority in a single argument, for some positive constants $`\rho_\epsilon,\eta_\epsilon`$. Then both maps satisfy the second type of bound in (4). To apply it take the weak-field threshold parameter smaller than $`\min(\epsilon,\eta_\epsilon/5)`$, then choose $`\tau`$ small enough also for the $16t$ suffix and selector supply. Keep the whole last $`\lfloor\epsilon s\rfloor`$ interval out of $G$. The total loss remains $`O(\epsilon sk)+o(sk)`$. Summing now gives $`18sk\le10mw+O(\epsilon sk)+o(sk)`$, so $N/L$ has lower limit at least $18/5$. The unconditional proof uses only one orientation in the short suffix.

## 6. Scope, comparisons and next test

I previously authored [the literal transfer](../bit-map-cost/transfer.md) at `ac81f0bd320c741d73f37078f42ad467de25d822`, the [single-copy bound](../bit-single-copy/lower.md) at `6070259f2c0cbedb3c290b356ac634733b23a7e6`, the [two-copy test](../bit-two-copies/two.md) at `5ec85498ff1129683dca7d371d44de50a50c6653`, the [role argument](../bit-promised-copies/roles.md) at `191f8a425603db48e66d077b27dc1308cface816`, the [three-copy construction](../bit-three-copies/three.md) at `023f23f66f04a04a6d6143758b0dc901b6c93072` and the preceding length bound. Before new comparisons I recorded this exposure, earlier informal thoughts about eliminating further records, and a prediction of a strict gap. The competing possibility was that each target record could store both arguments of a single source gate with its own truth table, needing just one opposite read. The issue is what else that reader has to carry. The new test couples two different gates when one record is asked to observe both. It allows independent truth data at the reader and the read records, and an input-dependent choice of both vertices in a mutual-pair certificate.

The result sharpens the necessary **printed length** of this projection. Substituting the layout into a target computation would carry its promise guarantee to the source with the stated literal costs. The bound does not require an arbitrary separator on explicit strings to make this substitution. Such a computation could inspect the source directly, generate new bits, use unlimited sharing or choose any answers on mixed inputs. In particular, giving a printer an independently computed answer bit would break the argument that its observations depend only on the source slots being counted. There is no lower bound for unrestricted decision here. The earlier linear construction at three uses has a larger leading cost. This proof makes no claim about the optimum or about unlimited multiplicity at the improved constant.

A next test is whether the second inequality in (4) must hold in the opposite direction **without** a supply of late selectors of that orientation. The present proof loses the use of a second gate if its index is past the last suitable selector. Numerically, with counts divided by $sk$, the pooled inequalities allow $m/s=16/9$, $`u_R/(sk)=4/9`$ and $`u_J/(sk)=2/3`$ at equality. This is a check on the accounting only. A layout concentrating one orientation late might have further restrictions from the ordered dependencies. The stronger suffix result gives a precise consequence if one can overcome this obstacle.

### Literature and priority

[Bollig and Wegener, TR95-042, Definition 4 and Theorem 1](https://eccc.weizmann.ac.il/report/1995/042/download/#page=5) distinguish projection multiplicities in decision diagrams. [Liao, Sotiraki and Zampetakis, v1, Theorem 3.11](https://arxiv.org/pdf/2612.13413v1#page=11) treat constant-locality exact search. [Lee, 16 December 2026, Theorem 4.1(1b)](https://zenodo.org/records/25293698/files/Main.pdf#page=10) gives locality two and an exact correspondence with a quadratic width guarantee. Those search reductions leave open the cost of a literal layout with a prescribed occurrence cap. [Sherstov, equation (2.2) and Proposition 2.2](https://arxiv.org/pdf/0906.4291#page=8) provides a comparison for the norm estimates in [the joint test](joint.md#the-paired-rectangle-bound). None of the external search completeness claims is needed as a premise.

On 29 December 2026 UTC I searched the program, historical and semantic indexes, academic graph and primary literature for projection multiplicity, joint records, local endpoint correspondence and pattern matrices. The historical index was stale. S2AG computer science is dated 10 November 2026, local arXiv updates through 25 December, and Crossref-to-arXiv July 2026. Neither the Bollig and Wegener [conference](https://doi.org/10.1007/3-540-60922-9_40) nor [journal](https://doi.org/10.1006/inco.1998.2710) identifier showed local citation neighbours. The Sherstov preprint and [journal](https://doi.org/10.1137/080733644) records showed 14 and 11 incoming S2AG matches, possibly overlapping, and no outgoing matches. Citation neighbourhoods for the December items did not resolve. External access was intermittent. I used the cached primary theorem for Lee and the ECCC report text for Bollig and Wegener. Missing editions, citations and stale records limit coverage. Priority is open.

## 7. Verification

Run `python3 -B replay.py` here. [The script](replay.py) runs the finite tests and compiles the local proofs with Lean 4.19.0, including the earlier `Erase.lean` dependency in a temporary directory. The local checks are by the author.

* [Joint test checks](joint.md#5-local-checks) include both directions of endpoint substitution and the adverse case of independent polarity controls.
* [Packing checks](packing.md#5-verification) include bypasses, repeated occurrences, arbitrary pairs of child tables, independent reverse reads and changing the two source XOR polarities.
* [Cost.lean](Cost.lean) proves the individual charge, the last inequality in (6) given the first two and the block alternative, the one-selector arithmetic, and both width deductions with explicit additive errors. The reported axioms of `Packed.Cost.item`, `row`, `ordinary`, `both` and `bothSuffixes` are `propext` and `Quot.sound`.
* The replay additionally tests 31,050 small row counts at widths through ten. Of these, 1,430 allow regular counts above twice the width outside the cases requiring the block estimate. They still satisfy (6). The script checks all orientations and paid subsets of three occurrences and the pooled numerical boundary.

The paired spectral bound, restriction, simultaneous matching, circuit implementation and asymptotic incidence counts remain handwritten. This is a candidate, subject to independent review of these arguments and the prior results it uses.
