# What one-bit selection already gives for a growing endpoint set

[Sharing and uniformity](../../../../../../OBLIGATIONS.md) · [Candidate compared](https://github.com/amcnamara/research-complexity/blob/c40eaa38f1502ad1c5944b91869e67a36e0a1338/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-growing-choice/evidence.md) · [Primary sources and coverage](sources.md)

**Finding.** [Grishin and Zabokritskiy, v1, §3](https://arxiv.org/pdf/2612.40947v1#page=7) already allow **different witnesses for different bits**. Given legal bits, their proof supplies both the odd-product estimate and a list hitting a small unknown set before testing any listed word for membership. The [earlier internal comparison](https://github.com/amcnamara/research-complexity/blob/790b23967a1880989666a6c128dd671d731a0c2f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-source-scope/agreement.md) already recognized the logarithmic-count corollary for total PPAD relations. Applying the preprint's list argument twice and using the [labelled graph construction](https://github.com/amcnamara/research-complexity/blob/b986bfa61e7b6d0555982b68efde59e1a41b0185/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-agreement/two.md) gives the polynomial joint-choice comparison with linear vertex expansion under a logarithmic cap. The proof below isolates the extra cost and promise hypotheses for printed graphs. It is an attribution and conditional derivation. There is no review verdict or priority claim.

| Decision | What follows and on which terms |
| --- | --- |
| [Can unrelated bits give a joint word?](composition.md) | Yes, by a list and verification. For every permissible true count $`1\le t\le R=O(\log m)`$ the same family works without learning $t$. Each call has **exactly** $t$ other endpoints, even if its label is constant and even if several answers give the same intermediate symbol. |
| [How many copies?](price.md) | Applying the earlier power-vector lemma to the header and bit columns of a packed sum suffices with $`O_C(m^3R^4 16^R)`$ copies with explicit point maps. One common identifier links every bit. This estimate uses the binary concatenation theorem as a premise. |
| [What if we choose matrices nonuniformly?](maps.md) | The candidate's matrix argument with a larger alphabet lowers this to $`O_C(m^3R^3\lceil\log_2(R+1)\rceil 16^R/\lceil\log_2(m+1)\rceil^2)`$ in the logarithmic regime. Compare $`O(m^3R^5 16^R)`$ in the [original display](https://github.com/amcnamara/research-complexity/blob/c40eaa38f1502ad1c5944b91869e67a36e0a1338/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-growing-choice/transfer.md#domains-prices-and-the-width-change). All are copy budgets with additional polynomial work. |
| [Does logarithmic advice add power here?](advice.md) | The earlier common-length argument extends to these caps given a deterministic uniform list and a clock. Every original count must be covered at some reachable target width. A separate deduction permits a legal vector from a polynomial menu at only an inverse-polynomial fraction of outer positions. Mere bitwise coverage fails. |

## Why the odd sum is already present

Fix one position, $t$ true code signs $`s_i\in\{-1,1\}`$ and a reply $f$ equal to some $`s_i`$ there. The product $`\prod_i(1-fs_i)`$ vanishes. Expanding as in [Lemma 3.1, p. 7](https://arxiv.org/pdf/2612.40947v1#page=7), then indexing the even sets by their intersection with $`\{2,\ldots,t\}`$, gives

```math
\sum_{|D|\ {\rm odd}} f\prod_{i\in D}s_i
=\sum_{|D|\ {\rm even}}\prod_{i\in D}s_i
=\prod_{i=2}^t(1+s_1s_i)
=2^{t-1}[\text{all signs agree}].
```

Dividing by $`2^{t-1}`$ gives exactly the [candidate's sign average](https://github.com/amcnamara/research-complexity/blob/c40eaa38f1502ad1c5944b91869e67a36e0a1338/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-growing-choice/transfer.md#the-sign-identity). Its parametrization by a subset of indices after the first includes index one precisely when needed for odd parity. This enumerates every odd set once. With every binary linear form at every field point, the mean of an even product is zero or one at a fixed field point, according to whether the corresponding symbol sum is nonzero or zero. The empty product alone therefore guarantees mean at least one on the right. Some odd product has correlation at least $`2^{1-t}`$. Neither this identity nor its margin uses the parity of $t$ or any joint witness. What requires further work is representing the odd sum so that a single member can be obtained with the priced labels.

The exact [three-answer comparison](https://github.com/amcnamara/research-complexity/blob/424c4b7d9ae7bacd2ad66410c5ddf25f6c81867b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-prefixes/unrestricted.md#turning-independent-mixed-replies-into-one-word) already combines independent position lists by agreement. A scan of triples over an alphabet of polynomial size is cheap there. Scanning every tuple of logarithmically many symbols over a polynomially growing alphabet can be superpolynomial. The [two-stage derivation](composition.md#use-the-list-on-short-symbols) gets a hitting list for each symbol set from Algorithm 2, then uses Lemma 3.3 again on the outer word. This recovers polynomial cost without the scan. The [marked blocks](https://github.com/amcnamara/research-complexity/blob/c40eaa38f1502ad1c5944b91869e67a36e0a1338/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-growing-choice/transfer.md#a-fixed-family-of-blocks) and [packed columns](price.md) give separate numerical estimates.

## Three different promises on replies

**One bit per question.** For $E$ the set of valid answers, a separator on a compiled Boolean label $L$ supplies $`y_L`$ with

```math
\forall L\ \exists x\in E,\quad L(x)=y_L .
```

A choice of one member underlying the entire transcript would require $`\exists x\in E\ \forall L,\ L(x)=y_L`$. A single deterministic program that repeats its answers on identical inputs need only satisfy the first condition. The distinction is already in [selection](https://github.com/amcnamara/research-complexity/blob/239b40ae67e14d37b9503d9173393baed1771451/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-selection/selection.md). The [common-rule theorem](https://github.com/amcnamara/research-complexity/blob/8690a75663fcca6ba4c5e52926dfcb83aae8dd85/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-joint-answers/rule.md) further characterizes simultaneous legal Boolean replies across a family by pairwise intersection when all Boolean functions are available. Its hitting argument with every possible question imposes no polynomial price on scanning the transcript.

A small test uses $`S(a,b,c)=(1,b,1)`$ and $`P(a,b,c)=(b,b,0)`$. Its only mutual edges are $`000\to101`$ and $`110\to111`$. All three nonzero endpoints have first bit one. Use the single rule $`y_L=\min L(E)`$. On the three coordinate labels it returns the bits of $100$, an isolate. All promised bits are respected. This defeats direct concatenation. An actual final output of the list argument can differ from the witness to any particular query.

**A block of forced values.** The [profile list for a block](https://github.com/amcnamara/research-complexity/blob/717bff1404b2d3980f33efe1937b91c0ca1f3e57/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-pair-advice/calibration.md#a-sharp-list-for-a-block-of-forced-bits) uses a fixed menu of $q$ tests and gives at most $q$ possible words containing an output that is constant on all valid tuples. The ability to apply further predicates to a *fixed* output is essential there. The coordinates of an unknown endpoint generally vary. A list hitting the endpoint set in that case needs another argument.

**A predicate of several distinct answers.** The [printed product](https://github.com/amcnamara/research-complexity/blob/0eb6bbbcb294ec30b0b4eff356935c8220f2d589/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-parallel-labels/product.md) represents ordered tuples with every combination allowed. Orientation signs multiply. Width is linear in the sum of vertex widths and gate counts including the labels, and the explicit print has the additional logarithmic factor. Counts multiply too. Two copies of a triple have nine answers. Squaring a count of order $`\log m`$ eventually exceeds any fixed logarithmic cap at polynomially bounded target widths. Even repeated identical inputs can use different answers, so the XOR of two copies of a varying coordinate can take either value. On the diagonal alone it would be zero.

By contrast, [Theorem 9.1, p. 33](https://arxiv.org/pdf/2612.40947v1#page=33) assumes one-bit selection, a total relation with polynomial-time computable count bounds $`L,U`$ on **every** length, $`1\le L\le U`$ with $U$ polynomially bounded and $`(U-L)^2=O(U\log n)`$. It uses predicates of $L$ **distinct** solutions. In [Remark 9.4, pp. 35–36](https://arxiv.org/pdf/2612.40947v1#page=35), the least of $L$ distinct guesses ranges over at most $`U-L+1`$ names, sufficient at logarithmic gap. Repetition destroys this narrowing.

There is a concrete obstruction even if the enlarged cap is granted. For $`j=0,1`$ use the locality-one maps

```math
S(a,b,c,d)=(1,b,b,bj),\qquad P(a,b,c,d)=(b,b,0,bj).
```

The only mutual edges are $`0000\to1000`$ and $`110j\to111j`$. The OR of the last bits of any two **distinct** nonzero endpoints is forced to $j$. Yet the two ordered squares share $`(1000,1000)`$. No common Boolean predicate of the tuple alone can be forced to opposite values on those squares. The constant diagonal also persists for any positive number of factors. Thus this product does not implement the distinct-set promise simply by changing the tuple predicate. The example leaves open transformations reading the original descriptions or altering which endpoints survive.

## Which costs survive the conversion?

At fixed locality $`K\ge2`$ use the [complete print and strict source condition](composition.md#price-in-the-printed-graph). Let $F$ price a forced colour on unanimous rows and $W$ price one whole endpoint even on mixed rows. The first bit gives $`F\le W`$. Conversely each proposed upper bound pays for each separator on a full transformed print, name and table generation, all lists, original incidence checks and a single proposal index for every output wire. A fan-in-two DAG can share arbitrarily and every physical gate counts once. The estimates exhibit possible implementations. The optimum can redesign them completely. The [prefix deletion consequence](https://github.com/amcnamara/research-complexity/blob/c40eaa38f1502ad1c5944b91869e67a36e0a1338/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-growing-choice/transfer.md#what-transfers-to-sharing) additionally uses the earlier deletion comparison for jointly chosen words. Individual existential coordinate bits carry a different requirement.

For the [advice consequence in the candidate](https://github.com/amcnamara/research-complexity/blob/c40eaa38f1502ad1c5944b91869e67a36e0a1338/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-growing-choice/advice.md#relation-to-advice-per-printed-length), the key prior step is [common-length enumeration for triples](https://github.com/amcnamara/research-complexity/blob/2a785879b4886536b4a8fb0e5a8c6d88a24d0985/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/reports/2026-12-29-060248-alignment.md#a-uniform-consequence-for-triples). One correct string of length at most $`a(n')=O(\log n')`$ for the whole target length $`n'=N_K(M)`$ is among $`2^{a(n')+1}-1`$ strings. Run every clocked trial and validate words on the original graph. The correct trial forces each unanimous query and allows every mixed reply. The other trials cannot make a false word pass. A nondecreasing cap suffices because the compiler preserves $t$. A common length alone fails if the target cap is below $t$. [Trying each reachable width separately](advice.md#selecting-the-length) extends the argument to some irregular schedules. Arbitrary nonuniform DAGs provide no such clock or short string.

## Which lower bound was known?

[Definition 9.5 and Theorem 9.6(b), p. 36](https://arxiv.org/pdf/2612.40947v1#page=36) give a lower bound $`\exp((U-L)^2/(4U))/7`$ for $`N\ge2^{3U}`$ names, even for quantum success at least $`2/3`$. They price predicate and membership queries to fixed legal tables on **all** sets of size between $L$ and $U$. The predicates have one layer and cannot inspect other answers. At $`L=1`$ this already gives exponential dependence on the cap in that model. It does not place the hard set among explicitly printed graphs of the required width.

The [candidate's finite inequalities](https://github.com/amcnamara/research-complexity/blob/c40eaa38f1502ad1c5944b91869e67a36e0a1338/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-growing-choice/limits.md#two-finite-inequalities) use $`t=2g+1`$ independent choices from classes of size $`2^\ell`$ on a particular printed family. For exact deterministic success with $Q$ label questions, $b$ extra arbitrary bits from the print and $V$ word trials including guesses, the stated adaptive and fixed-stock conditions respectively are

```math
2^b(Q2^{-t}+V2^{-\ell})\ge1,\qquad
\binom{2^bV+1}{2}\big(2Q4^{-t}+t2^{-\ell}\big)\ge1 .
```

This prices a different observation model from the [earlier unlimited-call obstruction](https://github.com/amcnamara/research-complexity/blob/239b40ae67e14d37b9503d9173393baed1771451/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-selection/observations.md) and from the preprint. The chosen printed family has an easy head with full access. These bounds leave both unrestricted obligations open. A useful next comparison would fix a polynomial budget in $`m,R`$ for actual word trials, then ask how few fixed labels can still hit all such sets. The present upper estimates allow polynomial dependence on $`2^R`$ in the checking work. Compare the fixed-stock inequality only at matched trial costs.

## Evidence boundary

[Finite checks](controls.py) cover the two graph examples, the sign identity, common identifiers and the menu quantifiers. [Arithmetic checks](budget.py) cover the changed matrix price. [Pooling](Pooling.lean), [menus](Menus.lean), [columns](Columns.lean) and [collisions](Groups.lean) verify the finite implications named in the respective notes, with replay commands there. The list theorems, compiler, resource conversions and asymptotic arguments remain premises or hand deductions. No correctness assessment of the compared ticket follows from this attribution.
