# CHECK of average prefix error and sparse promised errors

**Confirmed with the allowed losses in positive exponents.** The [pinned comparison](https://github.com/amcnamara/research-complexity/blob/fe49b77c93c24cb32c90f7ce7ee544ca8d4f69b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-shell/shell.md) is an equivalence of existence statements. In particular, a small number of errors per description can give a small number of exceptional lengths in common after changing the test. The original error sets can cover the entire shell.

| Direction | Verdict | Parameters and dependencies |
| --- | --- | --- |
| (i) to (iii) | Confirmed | Use the exact graph image. For delay-table constant $`C_g`$, any positive rationals with $`(3C_g+1/2)\eta+\gamma\lt\delta`$ suffice. |
| (iii) to (ii) | Confirmed | Same replies, parameters and running time. This also gives (i) to (ii) after the first step. |
| (ii) to (iii) | Confirmed | No graph assumption. Keep the old deadline on the calls, then change the test. The new parameters can be $`\eta'=\epsilon`$ and $`\gamma'=g/2`$ as below. |
| (ii) to (i) | Confirmed | Use the exact graph image. A decay exponent $`\min(g/4,\lambda\epsilon/2)`$ suffices. This also gives (iii) to (i) by restriction. |

## Scope and exposure

I froze the adverse test and prior exposure at 03:44:27 UTC on 28 December 2026 and pinned `fe49b77c93c24cb32c90f7ce7ee544ca8d4f69b0` at 03:44:58 UTC. I verified the eight pinned digests against `git show`. The verdict covers the three statements and their resource bounds. It excludes the separate individual-length recovery and repetition claims.

I had reviewed the CLOCK syntax, prefix and census results, [pointwise rates](https://github.com/amcnamara/research-complexity/blob/e101a50bc3747b7523f231976cd149f8dc987b3f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-rate/review.md), [the pointwise gap comparison](https://github.com/amcnamara/research-complexity/blob/6e6b2b3e948abc3e4789691e9284bd4769541ae2/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-bit/review.md) and unrelated named-ball questions. Earlier searches could also have shown fragments. This is a reused reviewer with exposure to the supporting results. I challenged concentration on the endpoints, incompatible horizon answers, disjoint exceptions, the changing clock, and repeated use of one bad length. My [separate proof](charges.md) uses disjoint sets of individual prefix positions in one direction and sums capacities at a fixed data length in the other.

Use the [stated unary syntax](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language), $`P(x)=1^{|x|}0x`$, $`k=|e|`$ and $`r=|w|`$. Count a word once for existence of a legal joint path through $`2^a`$ transitions, including time zero and the last tick. Call that count $`A_e(r,a)`$ and the sum over $`2k+2r+a+2=\ell`$ the mixed total $`T_e(\ell)`$. Invalid frames contribute zero. For comparisons involving (i) assume the exact image

```math
 S(j)=2c(2j+4+(j+2)^d)^2,\qquad B(S(j))=U(y)
 \quad\text{for the numeral }1y\text{ of }j\ge1 .
```

Here $B$ tests exact half on one subcubic graph using all its singletons and vanishes elsewhere, including zero. Take $`p=2d`$, $`\rho=1/(2p)`$, $`C(x)=\sum_{n=1}^x B(n)`$, and $`z_h=\sqrt h\,2^{-\rho h}E(h)`$ for the absolute error averaged over all $`0\le x\lt2^h`$. A shell $`I_M`$ contains the integers from $M$ through $`2M-1`$, for dyadic $M$. All implied constants and onsets are uniform over eligible descriptions.

## From the batch to simultaneous replies

Set $`R=r+1`$ and $`a=\lfloor(1+\eta)\log_2 R\rfloor`$. The [two delayed descriptions](https://github.com/amcnamara/research-complexity/blob/ddd15b13c4e46fdd42beb96066d3bc0491b0c94a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-rate/gate.md) have lengths $`k_\pm\le C_g(k+\sqrt{a+2})`$. The [forward proof](https://github.com/amcnamara/research-complexity/blob/fe49b77c93c24cb32c90f7ce7ee544ca8d4f69b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-shell/forward.md) needs the exact identity

```math
 T_{v_-}(\ell_-)-T_{v_+}(\ell_+)=A_e(r,a),\qquad
 \ell_\pm=2k_\pm+2r+a+b+2 .
```

I checked three potential sources of failure in using this dependency.

1. With $`D_0=2^b\ge4`$, $`H=2^a`$ and $`T=D_0H`$, the two preparation costs lie in $`[T/2,3T/4]`$ and $`[3T/2,7T/4]`$. At source time $t$ the charged time is $`\max(P+t,D_0t)`$ for the actual preparation cost $P$. Indeed writing $`P=(D_0-1)n+m`$ with $`0\le m\lt D_0-1`$ gives $n$ ordinary ticks followed by a transition taking $`D_0-m`$ ticks and then full blocks. The first version includes $`t=H`$. The second misses even an initial success at that budget. At shorter data lengths the budgets are at least $`4T`$, making both cutoffs identical. At longer ones they are at most $`T/4`$, below either start. This works because each side uses its own listed length.
2. Preparation leaves the source heads and data unchanged. All its ticks count toward $P$. Merging identical initially blank tape columns preserves joint legality, including left exits. With $`L=1+\lfloor\log_2(a+1)\rfloor`$, the distinct work columns of length at least $`L/4`$ pay for the $L$ digit rows. The shorter columns cost $`O(L2^{L/4})`$ extra bits. The $v$ remaining higher symbols satisfy $`v^2\le2k`$, so $`vL+L^2=O(k+\sqrt{a+2})`$. The low-numbered preparation states and constant number of copies of each source state keep the unary costs of ordinary rows linear. The stationary guards preserve the entire read tuple until the joint move. These features give the uniform listing bound used above.
3. With $`J=2^{\ell_\pm}`$ each call averages a difference over $`Q=2^{\ell_\pm-2k_\pm-1}J^{p-1}/4`$ pairs of prefix arguments at $`h_\pm=p\ell_\pm+h_0`$. The two empty initial quarters and an offset $`2^{h_\pm}\gt S(2J)`$ suffice even if the next bin is invalid. Each rational mean estimates its own true total. No cancellation of errors between horizons is assumed.

Compare the difference divided by $`2^r`$ with one half. A promised error costs at least $`1/6`$ in fraction error. The normalized loss multiplier for one call is $`O(2^{3k_\pm}\sqrt{2^a/h_\pm})`$. Uniformly for $`r\in I_M`$ this is at most $`M^{(3C_g+1/2)\eta+o(1)}`$. Each horizon is $`2pr+O(\log M)`$. For each integer shift the map from $r$ is injective and has image in a fixed number of comparable dyadic shells, also for non-dyadic $p$. Summing over the shifts as in the parent, or [charging one pair of windows per failure](charges.md#a-prefix-argument-belongs-to-at-most-one-selected-pair), bounds the number of lengths with any promised error by

```math
 M^{1-\delta+(3C_g+1/2)\eta+o(1)} .
```

Coincident calls only change a constant. Choosing strict slack yields the first verdict. For $`\eta=u/v`$ the floor uses integer bit length of $`R^{u+v}`$ minus one, then integer division by $v$. Overflow on a scan beyond $R$ bits of the input table, malformed syntax, bins too small or horizons above $`8pR`$ may give zero. These guards are eventually inactive on eligible valid inputs. Both unary horizons, both complete batch outputs, rational summation and comparison fit $`2^{O(R)}`$ time even for very long binary estimates.

## From separate errors to simultaneous replies without graphs

For the given parameters of (ii) put

```math
 g=\min(1,\gamma),\qquad \nu=\min(\eta,g/2),\qquad
 0\lt\epsilon\lt\min\{1/2,\eta/3,\nu/(2C_v)\}
```

with rational $`\epsilon`$ and the absolute listing constant $`C_v\ge1`$ in the [threshold table](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/table.md). Here $B$ denotes the base of the shell of query lengths. In a query shell $`I_B`$ there are at most $`2B^\nu`$ descriptions of length at most $`\nu\log_2 B`$. Apply (ii) with its original deadline. Outside at most $`O(B^{1-\gamma+\nu})=O(B^{1-g/2})`$ lengths **every** promised reply on these descriptions is correct. The bound counts literal strings and already includes all the thresholds that fit. Uniform onset and constants are essential.

For data length $r$ check the [grid comparison](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/bit.md#a-growing-grid-from-the-bit) at $`L=4R`$ for all $`k\le\epsilon\log_2 R`$ and $`H=2^a\le R^{1+\epsilon}`$. Write $`q=2^{\lceil\epsilon\log_2 R\rceil+2}`$ and $`m=2q^2`$. Each grid test compares the number of successful sample indices with $`2iq`$ for $`1\le i\lt q`$.

**Resources of the comparison.** The stored payload has the table and binary fields for $`a,q,i`$. Here $b$ denotes the address width. An address of $b$ bits selects among $`2^b`$ tapes by leaving just that head at the origin. A wrong bit would require a forbidden left move there. Restoring the other heads preserves the selection. The least $b$ fitting the framed payload in $`b2^b`$ bits gives unary listing cost $`O(b^2+b2^b)`$, linear in the payload. The interpreter uses a common proposed row list on all source tapes, so incompatible per-tape histories cannot pass. Acceptance at zero is included and a last successful row at $H$ is checked. The list and each tape are processed by sequential passes with only short fields rescanned per step. There are at most $k$ source tapes, and one pass per tape per selected index fits the stated bound including reset. These are hand checks of the dependency on [the literal layout](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/table.md#paying-for-the-payload-in-unary-syntax).

The full listed size and all-branch time are bounded respectively by

```math
 2C_v\epsilon\log_2 R+O(1+\log_2\log_2(R+2)),\qquad
 O\big(R^{1+3\epsilon}(\log_2(R+1))^{c_1}\big).
```

Indeed $`m=O(R^{2\epsilon})`$ and $`k+a+\log_2(R+1)+\log_2(q+1)=O(\log R)`$. The base of the shell containing $L$ satisfies $`2R\lt B\le4R`$. The size fits $`\nu\log_2 B`$ and the time fits the original inclusive deadline, strictly above $`(L+1)^{1+\eta}/2`$. There is no extension of the internal cutoff $H$. The seed needs $`2r+m-1`$ bits, eventually at most $L$.

**Population and forced replies.** The windows on the seed string, masked by the same uniform word, are pairwise independent. For a pair starting at $`j_1\lt j_2`$, prescribe both target words. Given the first $`j_2`$ bits of the string, each successive bit at $`j_2+t`$ is forced by the earlier bit at $`j_1+t`$ and the two target letters. This also fixes the mask. All later and unused bits are free, giving $`2^{L-2r}`$ seeds per ordered pair. Each sample index contributes the indicator of existence for its word, including repetitions as separate indices. Path multiplicities never enter. The variance of the sample fraction is at most $`1/(4m)`$. Hence deviations of at least $`1/q`$ have probability at most $`1/8`$.

For true fraction $f$, grid replies are therefore forced to zero if $`qf\le i-1`$ and one if $`qf\ge i+1`$. The largest yes index $D$, default zero, satisfies $`|D/q-f|\le2/q\le R^{-\epsilon}`$. Otherwise either $D$ or $`D+1`$ gives a forced breach as checked in [Replies.lean](Replies.lean). This permits arbitrary reversals in the free region. Only the bit calls are made. No random bits or path information are supplied.

**Length accounting.** For $`r\in I_M`$ the map $`r\mapsto4(r+1)`$ is injective into $`I_{4M}`$ together with the first member of $`I_{8M}`$. Accounting for the second shell gives $`O(M^{1-g/2})`$ bad data lengths simultaneously over the full grid and all allowed inputs. This step includes the last $r$ exactly. The $`q-1`$ calls, listings, unary inputs, scans and dyadic output cost $`2^{O(R)}`$ altogether. Rational parameter comparisons use fixed integer powers, and overflow of the fields beyond $R$, ill-formed input or insufficient seed space can give zero. No list of exceptional lengths is used.

For (iii) with $`\eta'=\epsilon`$, the **new** data deadline and description bound are within this grid's coverage. Error below $`1/6`$ separates both closed promise regions by comparison with half. The reverse restriction (iii) to (ii) is immediate on the original sets.

## Why one cannot identify the error sets

Here are two controls for the distinction in [the per-table example](https://github.com/amcnamara/research-complexity/blob/fe49b77c93c24cb32c90f7ce7ee544ca8d4f69b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-shell/lengths.md#per-table-versus-simultaneous).

* Take $`\eta=5`$, $`\gamma=1/4`$, $`M=2^n`$ and $`s=\lfloor n/4\rfloor`$. Use two states, one tape, three symbols and $`2s`$ rows from start to halt reading and writing blank. Each pair has a stay and a right move, listed in either order. There are $`2^s`$ distinct literal descriptions of the **same** length $`10+17s\le5n`$ eventually. No row applies to a nonempty input. For each length return one only for the member indexed by $`(r-M)\bmod 2^s`$, returning zero on the other members. This costs at most $`2M^{3/4}`$ errors per member while covering every length. It is a uniform, recognizable edit to any qualifying procedure on these parameters, conditional on one existing.
* Keeping replies and merely shrinking $`\eta`$ also changes their meaning. A fixed table can count the input by copying a unary strip on a blank tape, reset and for each input letter make one return sweep of that strip before accepting. An origin flag allows one-sided resets. This takes $`\Theta(r^2)`$ ticks on every word. At $`\eta=5`$ the fraction is eventually one and at $`\eta'=1/2`$ it is eventually zero. The table is eligible at both scales. The same bit cannot serve both promises at a common good length.

For $`\gamma\gt1`$ integrality already forces no errors eventually, and whenever the original union bound has slack it can be used directly. The examples show why a blanket claim about arbitrary unchanged replies is unwarranted.

## From separate errors back to the batch

Use the estimates above with the exact graph image. The counting and placement use no witness graph.

**Capacity and clipping.** For a mixed bin include the [short part](https://github.com/amcnamara/research-complexity/blob/aaf0162b402d2512ded54f3cad21c1728e96e53d/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-scale/mass.md#a-polynomial-size-bound-on-all-short-histories) exactly when $`(k+1)2^a\le\ell`$. Its stated resource charge holds since each word there has at most $`2^\ell`$ padded row lists and polynomial checking cost per list. Count a word only once. On each remaining term, rounding and clipping the scaled estimate bounds the error by $`2^r`$ even at a bad length. The guards ensure this also for small $r$ and very large $a$.

For any subset of remaining terms at a fixed description and band, let $m$ be the largest data length, so $`H_*`$ is the smallest deadline there. The data lengths are distinct and $a$ changes by two per unit change in $r$. With $`W(\ell)=2^{\ell/2}/\sqrt\ell`$ the normalized capacity satisfies

```math
 \sum 2^r/W(\ell) \le 2^{m+1}/W(\ell)
 = 2^{-k}\sqrt{\ell/H_*}\le2^{-k}\sqrt{k+1}.
```

The [grammar sum](https://github.com/amcnamara/research-complexity/blob/aaf0162b402d2512ded54f3cad21c1728e96e53d/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-scale/mass.md#a-summable-description-tail) is essential. At $`z=101/200`$ the unrestricted unary weight is $`u=z/(1-z)`$ and the move weight is $`v=z+z^2+z^3`$. A row on $`t\ge1`$ tapes has weight at most $`u^2(u^2v)^t\le u^4v\lt1`$. Fixing the four header entries fixes the numbers of rows and tapes. Thus for valid table counts $`n_k`$, $`\sum_k n_k z^k\le u^4`$, giving $`n_k2^{-k}\le u^4 2^{-\lambda k}`$ for $`\lambda=\log_2(101/100)`$. Consequently

```math
 Y_\ell=\sum_e|\widehat T_e(\ell)-T_e(\ell)|/W(\ell)=O(1).
```

**Band losses.** For $`\ell\in I_M`$, lengths $`k\ge\epsilon\log_2(\ell/4)`$ cost $`O(M^{-\lambda\epsilon/2})`$ in this bound after absorbing the square root. For smaller descriptions, deadlines above $`(\ell/4)^{1+\epsilon}`$ cost $`O(M^{-\epsilon/2})`$ by the middle capacity expression summed over descriptions. In the rest $`2k+a=O(\log M)`$ and $`r+1=(\ell-2k-a)/2\ge\ell/4`$ eventually. Both grid bounds hold and $`M/8\le r\lt M`$. At a good length fractional error including integer rounding is $`O(M^{-\epsilon})`$ since the rounding adds at most $`2^{-r}`$. The capacity sum covers all such terms together.

For bad lengths use the three shells with bases $`M/8,M/4,M/2`$. Each such $r$ reaches only $`O(\log M)`$ bands via $`\ell-2r=2k+a+2`$, so the parent's use of the uniform bound on exceptional bands is valid. Independently, the [weight sum at fixed data length](charges.md#one-bad-data-length-across-all-receiving-bands) costs a constant per such $r$ over the whole receiving shell. Either bound gives

```math
 M^{-1}\sum_{\ell\in I_M}Y_\ell=O(M^{-\sigma}),\qquad
 \sigma=\min(g/4,\lambda\epsilon/2).
```

Because $`0\lt\sigma\lt1`$, summing dyadic bounds up to and including the last partial shell gives $`\sum_{\ell\le x}Y_\ell=O(x^{1-\sigma})`$ for positive bands. Nonnegativity lets us use a whole last shell.

**Horizons and output.** I checked [placement at the right edge](https://github.com/amcnamara/research-complexity/blob/7a8ec2e40dd724bdea53082bfa275ed605f4f07a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/census.md#from-totals-back-to-a-table) against partial bins. For $`J=2^\ell`$, the $r$ initial ones of a word field put every corresponding index within $`D/2^r`$ of the exclusive right edge of its bin of width $D$. The fixed polynomial $S$ has gaps $`O(J^{p-1})`$ there. At most $`2^r`$ events can move that far for one term, and truncation by the horizon can only reduce the affected interval. Each bin has at most $`\ell+1`$ terms, and disjoint bins have combined width at most $J$. The mean displacement cost is therefore

```math
 O\left(2^{-h}\sum_{1\le\ell\le h/p}(\ell+1)2^{p\ell}\right)=O(h+1).
```

No larger band enters since $`S(j)\ge j^p`$. The normalized displacement cost is summable in $h$. A delayed total error persists at later horizons, but its normalized weight at delay $`m=h-p\ell\ge0`$ is

```math
 \sqrt h\,2^{-\rho h}W(\ell)
 =\sqrt{p+m/\ell}\,2^{-m/(2p)}
 \le(p+m)2^{-\lfloor m/(2p)\rfloor}.
```

The majorant sums to $`16p^2-2p`$ by grouping consecutive blocks of length $`2p`$. Each band uses any delay at most once. Summing over $`h\in I_M`$ therefore costs at most a constant plus that factor times $`\sum_{\ell\le 2M/p}Y_\ell`$, giving (i). The optional additional projection onto an interval containing the truth can only lower error. It is unnecessary for the implication.

There are $`2^{O(h+1)}`$ possible fields and calls with common cost $`2^{O(h+1)}`$ per call. This includes all short contributions, guards and arithmetic, even if totals are recomputed. Accumulation and writing all $`2^h`$ binary entries fit the same total bound. A zero array at non-dyadic horizons is allowed. The resulting procedure is polynomial in unary $X$. The rational choices can be fixed once under the existential hypotheses. No effective extraction of an unknown rate, shell-specific advice or free preparation is assumed.

## Closest comparisons

[Hirschfeldt, Jockusch, McNicholl and Schupp, v1, Lemma 5.9](https://arxiv.org/pdf/1505.01901v1#page=12) compare the limsup of block densities with upper density within a factor of two. The [author version, Lemma 5.10](https://www.math.uchicago.edu/~drh/Papers/Papers/coarsebound.pdf#page=12) numbers the statement differently. [Das, Ghosal and Som, v1, Definition 3.1](https://arxiv.org/pdf/1605.05555v1#page=5) recall a power normalization for exceptional counts at fixed deviation thresholds. Here the extraction threshold varies with the description and shell, and the reverse bound integrates the actual losses at later horizons. [Goldsmith, Ogihara and Rothe, Theorem 3.5(1)](https://www.cs.uky.edu/~goldsmit/papers/tallysets.pdf#page=11) concerns exact polynomial censuses and distinct outputs on tally inputs. A mean additive estimate with sparse exceptions gives a different guarantee.

I checked the program index and semantic matches for shell exceptions, census approximation and dyadic blocks. I sampled references and citations for the three comparisons by preprint and publication identifiers, including [the density article](https://doi.org/10.3233/COM-150035), [the statistical convergence article](https://doi.org/10.1016/j.ajmsc.2014.06.002) and [the census article](https://doi.org/10.1006/inco.1999.2810). The snapshots include S2AG CS v2 of 10 November 2026 with citing years since 2020, arXiv 316 through 25 December, July 2026 Crossref links and selected OpenAlex updates. Local history and DOI vectors were stale. The statistical convergence record lacked a resolved S2AG identifier and outgoing coverage was incomplete. I read the primary locators separately. These are comparisons only. Priority remains open.

## Verification limits and decision

I replayed the five [Transfer lemmas](https://github.com/amcnamara/research-complexity/blob/fe49b77c93c24cb32c90f7ce7ee544ca8d4f69b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-shell/Transfer.lean) and the `clip` part of [Copies](https://github.com/amcnamara/research-complexity/blob/fe49b77c93c24cb32c90f7ce7ee544ca8d4f69b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-shell/Copies.lean) from the pin. The four relevant [control functions](https://github.com/amcnamara/research-complexity/blob/fe49b77c93c24cb32c90f7ce7ee544ca8d4f69b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-shell/controls.py) reproduced 110,400 synthetic calls, 31,132 data terms, 14,976 projections and 385,426 band and horizon pairs. [Charges.lean](Charges.lean) adds four finite lemmas and [Replies.lean](Replies.lean) adds `wrongReply` for integer numerators and `pullback` for the exact last query. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` checked these twelve declarations with trust zero and warnings as errors. The axiom reports contain `propext` and `Quot.sound`, plus `Classical.choice` except for `sameSource`.

The [window and capacity controls](charges.md#formal-and-finite-checks) are independent of [promises.py](promises.py). The latter checked 4,630 permitted arrays including 632 reversals, 43,686 large deviations each with a forced breach, and 1,320 endpoint cases. The equal-length edit covered 2,031,616 positions across five shells. The clock control brackets a supplied quadratic profile at 65,472 lengths. It does not simulate a table. The literal constructions, population interpretation, eventual inequalities, graph premise and common time accounting are outside the Lean checks. No acceptance search was implemented.

**Decision.** Retain the shell equivalence under the stated quantifiers. It gives a necessary comparison for any exact unary size decider, since repeated exact decisions and cumulative sums meet (i) with zero error. The equivalence supplies neither a qualifying procedure nor a lower bound. A claim about every length would require an additional argument controlling individual exceptions. For example, when $`0\lt\gamma\le1`$, changing all answers on just the first length of every shell adds at most one exceptional length per shell.

## Replay

```sh
set -eo pipefail
rev=fe49b77c93c24cb32c90f7ce7ee544ca8d4f69b0
src=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-shell
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-shell
git show "$rev:$src/controls.py" | python3 -B -c 'import sys; exec(compile(sys.stdin.read(),"controls.py","exec"), d:={"__name__":"replay"}); [d[f]() for f in ("gate_offsets","data_shifts","clamping","kernel")]'
(
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  "$HOME/.elan/bin/lean" --version
  git show "$rev:$src/Transfer.lean" | "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 --stdin
  git show "$rev:$src/Copies.lean" | sed '/^-- r = /,$d' | { cat; printf '#print axioms clip\nend ClockShell\n'; } | "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 --stdin
)
python3 -B "$here/weights.py"
python3 -B "$here/promises.py"
(
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  "$HOME/.elan/bin/lean" --version
  for name in Charges Replies; do
    "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 --stdin < "../$here/$name.lean"
  done
)
node graph/github_math.cjs "$here"/*.md
node --test graph/test_markdown_math.cjs
```
