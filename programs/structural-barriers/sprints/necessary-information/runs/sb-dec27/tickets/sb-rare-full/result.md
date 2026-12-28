# A shared letter set makes rare full access strictly more valuable

**Candidate answer for reuse.** The proposed lower bound fails. The [protocol](proof.md) achieves

```math
\lim q/h=0.55193\lt 2^{-3000/3499}=0.5519510282\ldots,
\qquad
\lim\theta_D=0.000960768\lt1/1000 .
```

The disclosure probability holds for **every fixed word, table and vertical**. The decision is public before any reply. On an undisclosed vertical at most two short contiguous fields suffice. On a disclosed vertical the observer may read two of those fields first and then see the whole message. The reader always gets one report of fixed length.

For growing primes $D$ the same $`h=D^3`$ supplier bits encode any word in $`[h]^h`$ on $`\mathbb F_D^3`$ before the request and binary table are known. Requests are singletons, verticals and lines of slopes $1,2,3$ in horizontal layers. Horizontal and singleton access is unrestricted. Short reads use at most $`3D^2=o(h)`$ bits each. The reader has only the request, its actual letters, the public tape and the $q$ report bits including all control. Computation and descriptions are free. The probability of **no errors jointly** is at least $2/3$ for every fixed input before public coins. Thus any permitted $`b=o(D)`$ line error allowance works.

## Where the saving comes from

Start with the [shifted strips and nested lists](https://github.com/amcnamara/research-complexity/blob/69086bf0aff6957cae2f5df7b1d9f4cda8e73323/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/rare_reads.md#matching-the-credit). In one public choice, every selected strip carries a permission set of letters. At a point in three such strips, the earlier construction pays for all three permissions and a larger layer list. In units of bits per full row, these terms cost $`5L/3`$ for a target density $d$ with $`L=\log_2(1/d)`$. A short vertical in the other parts of the union can already combine one or two permissions with its own residual field.

The new field names **one global set** $C$ for all triple intersections. In the public candidate law each letter belongs to $C$ independently with probability $2/9$. The supplier searches for a candidate that leaves few distinct full-row letters outside $C$ in every relevant block. In a comparison law, include each distinct letter occurring on the full rows with probability $1/2$, keeping every other probability unchanged. The [change of measure](proof.md#a-common-set-for-the-full-rows) gives a fixed field cost of at most $`K=\tfrac12\log_2(81/56)`$ per full row plus vanishing normalized overhead. The comparison law is used to bound search success. Nothing about the word has to be sent to specify that law.

* A disclosed vertical accepts $C$ together with the intersection of the three permissions. Each selected horizontal accepts $C$ together with its own permission intersected with the enlarged layer list.
* Among full rows, each strip or layer now needs local coverage for at most half its full row count plus a sublinear allowance in the block size, counting **distinct** letters. This makes every reserved field length a function of public geometry. In particular the short vertical addresses do not depend on $C$.
* [Equation (11)](proof.md#the-common-supplier-budget) replaces the old full-row cost by $`K+5J/2`$ for $`J=\log_2(4/3)`$. This is about $1.30384$ bits versus $`5L/3\approx1.42907`$ at the new target. [Equation (10)](proof.md#list-sizes-including-after-search) bounds the resulting density even if every letter appearing anywhere on the full rows is included. Both public choices have strict storage and coverage margins.

The common field is separate from the strip fields. Its reserved length is a **positive constant fraction** of $h$ in this choice. Even though the disclosed vertical needs only this field and the three permissions, the common field falls outside the short-read allowance. The same issue arises on the selected horizontals.

## Prediction failure and protocol gain are distinct

Consider the fresh-letter calculation before forcing, with $`s=3/4`$. The four independent local tests are three permissions of mean $s$ and the larger layer indicator of mean $`s^2`$. They share the independent global exception of mean $`g=2/9`$. Each of the three horizontal events and the vertical event has marginal $r$. The probability $P$ of all four obeys

```math
r=g+(1-g)s^3=317/576,\qquad
P=g+(1-g)s^5=3749/9216,\qquad P^3\gt r^5.
```

Thus the raw comparison $`P\le r^{5/3}`$ fails. In the [three-short-read proof](https://github.com/amcnamara/research-complexity/blob/7fdcc85d38c78b96205fdda09ef84de84aaecdd6/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-rare-vertical/proof.md#three-unrestricted-horizontals), one conditions on a bounded set of vertical windows, making the vertical event known and controlling the product of three predictions. That step has no bounded window set supplied by the new model on a disclosed vertical. The fresh-letter calculation by itself says nothing about which other conditioning arguments might work. The [fixed-length code](proof.md#one-report-format), with search, layout, list growth and success probabilities all charged, is the counterexample.

## Comparisons and remaining interval

| Guarantee on horizontal access | Guarantee on vertical access | Relevant evidence |
|---|---|---|
| Fixed cap on short reads | Full disclosure after two short reads, limiting frequency at most $1/1000$ | [Calibrated lower and upper bounds](https://github.com/amcnamara/research-complexity/blob/69086bf0aff6957cae2f5df7b1d9f4cda8e73323/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/rare_reads.md) at $`2^{-3000/3499}`$ |
| Full | At most three short reads, third of limiting frequency at most $1/1000$ | [Previous candidate](https://github.com/amcnamara/research-complexity/blob/7fdcc85d38c78b96205fdda09ef84de84aaecdd6/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-rare-vertical/result.md) at the same rate |
| Full | Optional full disclosure after two short reads, with the same frequency allowance | [Present upper bound](proof.md) at $0.55193$ |
| Full | Always full | [Four-direction obstruction](https://github.com/amcnamara/research-complexity/blob/7908c4cca50c1baf0ec2891f0f1485e51e246716/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-four-directions/proof.md) gives $`R_0\gt0.50063`$ with $`\ln(2R_0)=2(1-\sqrt{R_0})/459`$ |

The [four-direction argument](https://github.com/amcnamara/research-complexity/blob/7908c4cca50c1baf0ec2891f0f1485e51e246716/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-four-directions/proof.md#price-three-pairs-with-one-vertical-function) uses a uniform permutation and three comparisons with one vertical function. Giving the observer the whole supplier message on every request relaxes the present problem, so this obstruction still applies. A permutation test alone need not retain a frequency bound imposed only under the independent uniform word law.

A stronger lower control follows by truncation from the [two-read proof](https://github.com/amcnamara/research-complexity/blob/9c320621463f091b8648ea0d07d881f7bd211536/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-all-horizontal/proof.md#a-common-record-for-all-requests). Replace a decision to disclose by a default report. Under independent uniform letters, table and vertical with public coins the mean vertical success is now at least $`2/3-\theta_D`$. The three mean horizontal successes remain at least $2/3$. This is an average guarantee, so use the proof's list extraction directly. Its successful table mass comparison on each fixed tape, word and line gives mean short credit at least $`2/3-\theta_D-o(1)`$ after marks. The subsequent window sampling works for every trace. With $j$ counted horizontals, short credit $v$ and exceptional indicator $e$, [the point charge](https://github.com/amcnamara/research-complexity/blob/9c320621463f091b8648ea0d07d881f7bd211536/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-all-horizontal/proof.md#cost-of-the-shared-record) is $`j+2v\le 1+2(w+e)`$, with $`\mathbb E e=o(1)`$. Consequently $`\mathbb E w\ge7/6-\theta_D-o(1)`$. The same entropy estimate on each subsequence with $`q\le Rh`$ for fixed $`0\lt R\lt1`$ gives

```math
(7/6-\theta_D)\log_2(1/R)\le1+o(1).
```

This leaves the optimum between $`2^{-3000/3497}=0.5517634580\ldots`$ and $0.55193$ under the stated allowance, subject to the cited candidate proof. The counterexample is independent of both converse arguments.

## Primary sources and attribution

* [Harsha, Jain, McAllester and Radhakrishnan, author version, Lemma 1.5](https://home.ttic.edu/~dmcallester/communication.pdf#page=4) give exact rejection sampling with an expected index length controlled by relative entropy. The goal here is a fixed maximum length with negligible failure. We only need to hit the simultaneous block constraints and keep the original law off the forced letters. Equations (5) and (6) give the needed success probability directly.
* [Viswanatha, Akyol and Rose, v1, Theorem 1](https://arxiv.org/pdf/1512.01749v1#page=7) use common codewords for subsets of descriptions under rate and distortion constraints. [Noorzad, Effros and Langberg, v2, Theorem 1](https://arxiv.org/pdf/1508.03349v2#page=3) give a multivariate covering theorem with subset rate conditions for jointly typical codewords. Our searches are sequential on an arbitrary fixed word, including a constant word. One global index is charged once, and a short vertical can use a local field whose construction depended on that index without reading the index.
* [Pananjady and Courtade, v1, Theorems 1 and 2](https://arxiv.org/pdf/1504.02063v1#page=3) price mean codeword length for locally recovering a sparse binary source with bit probes. Here the observer uses intervals to find a list for a different input, and the reader has the actual letters. The [earlier strip comparison](https://github.com/amcnamara/research-complexity/blob/aec596f3a3c602438d35ee9b69e6816ac5f9db4c/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-beat-planes/result.md#relation-to-source-results) gives the closest local application.
* [Hoeffding, 1963, Theorem 2, equation (2.6)](https://userpages.cs.umbc.edu/lomonaco/f08/643/hwk643/Hoeffding.pdf#page=4) applies to independent bounded variables within each block under the changed law and to the unforced indicators after selection. [Sarkar and Colbourn, v1, section 2](https://arxiv.org/pdf/1603.07809v1#page=2) review the probabilistic covering array bound. The common report uses a direct union bound over partial binary assignments, allowing the size of the domain of each assignment to grow with $h$.

The candidate contribution is the global exception set with a simultaneous **distinct-letter** test, which preserves fixed short addresses and lowers the cost even after charging for the set. The proof does not require an unverified external theorem. **Priority remains open.** I checked the shared historical and program indexes, Mathlib, primary statements and academic reference and citation lists under available publication and preprint identifiers. Terms included combinatorial message sharing, relative entropy, rejection sampling, multivariate covering, channel simulation, local decodability and covering arrays. The local snapshots include arXiv changes through 25 December 2026, the July 2026 Crossref mapping and the 10 November 2026 S2AG computer science graph. That graph limits both endpoints to computer science, citing years to 2020 onward and abstracts to 2018 onward. Historical vectors were stale. Several identifiers and reference lists were empty or unresolved. Later versions and proceedings coverage are incomplete.

## Replay and review

Run `python3 -B check.py` and `sh replay.sh` in this directory.

* [Exact checks](check.py) test the strict inequalities and the fresh-letter example, enumerate 131,072 word and set pairs under finite block constraints and check the likelihood ratio and the full joint law of the unforced coordinates. The geometry tests count every multiplicity in 1,039 shifts. A separate arithmetic example at $`D=2^{61}-1`$ includes index and field overhead without constructing a grid of that size.
* The small layout replay uses $D=5$, six words, three binary tables, 225 requests and 55 weighted public choices. The two layouts take 97 and 40 bits before padding to 125. A 124-bit name selects an even-parity completion. All 222,750 cases pass. The extra common letter is needed by the specified lists in 7 vertical and 144 horizontal or singleton cases before varying the table. Two words agree on every field except the common index and give different lists at the same disclosed vertical. These finite dictionaries and probabilities test the access and decoding rules. They do not realize the asymptotic rate.
* [Lean](Disclosure.lean) checks the two common-set membership rules, the real likelihood bound in (6), the change of measure given an accepted mass and ratio bound, the cost identity given finite incidence counts, density and coverage inequalities, logarithm comparisons, both storage budgets and the strict rate improvement. [Replay](replay.sh) uses Lean 4.19.0 and sibling Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` with trust zero and warnings as errors. All eleven axiom checks give only `propext`, `Classical.choice` and `Quot.sound`. The geometry, probability inputs, first-success laws, layout, covering array and limits remain written arguments.

**Decision.** The assigned comparison is resolved at candidate level. Independent review should test (5) through (11) on repeated letters, including the conditional law outside the full rows and which fields the short vertical reads. The sharp rate under full disclosure remains open. No complexity-class conclusion follows.
