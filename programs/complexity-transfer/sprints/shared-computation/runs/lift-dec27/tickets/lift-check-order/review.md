# Restricted Index lifting through order $k$

**Confirmed for the assigned inequality.** I checked [the estimate and proof in sharp.md](https://github.com/amcnamara/research-complexity/blob/527950f70d521c404d8752e527eb3761f9957f32/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-order/sharp.md#L1-L80) at `527950f70d521c404d8752e527eb3761f9957f32` and the inputs it uses from [bound.md](https://github.com/amcnamara/research-complexity/blob/527950f70d521c404d8752e527eb3761f9957f32/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-order/bound.md), [integral.md](https://github.com/amcnamara/research-complexity/blob/527950f70d521c404d8752e527eb3761f9957f32/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-order/integral.md) and [equation (2) in entropy.md](https://github.com/amcnamara/research-complexity/blob/527950f70d521c404d8752e527eb3761f9957f32/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-order/entropy.md#restriction-and-information). This is a review of the one statement below. The other results in the pin have no verdict here.

## Claim and model

All logarithms are base two. Fix $`C\ge1`$ and take $n$ sufficiently large depending on $C$. Write

```math
m=\lceil(\log n)^3\rceil,\quad a=\log m,\quad b=\log a,\quad k=\lceil m/a\rceil .
```

Alice has a row in any nonempty $`A\subseteq[m]^n`$. Under its uniform law every specified pattern on any $`j\le k`$ positions has probability at most $`C m^{-j}`$. Bob has all $nm$ independent table bits with no restrictions. On input $`(x,y)`$ a correct answer is any one input clause of the unsatisfiable Boolean CNF $F$ that is false on $`z_i=y_i[x_i]`$.

Both DAGs have their full domain at the root, binary covering children, and a fixed answer valid on the entire region of each sink. Overlap, reuse and enlargement are allowed. The source regions are subcubes on all Boolean words, and width counts fixed coordinates at the widest node including sinks. The lifted regions are rectangles and $D$ counts physical nodes including sinks, once each. Under source minimum width at least $3k$ the exact lifted cost obeys

```math
\log D\ge k(b-\log b-20/b).
```

The uniform laws are counting devices. There is no error or distributional promise.

**Exposure.** My 08:55:05 UTC freeze on 27 December 2026 records substantial prior exposure. Earlier CHECK work covered TRACE, SIGNED, two-address hosts, Boolean range, the regular family, certificate-free estimates, the bare pyramid, literal maps, masks and one-bit products. I had seen related assignments, program state, search results and commit text. I knew the Index, restriction, width, rectangle and density arguments. I had not audited this precise order and error term. I froze the correlated-support, conditioning, cover and rounding tests before disclosure, then pinned at 08:59:06 UTC and verified all 28 digests including the result.

## Where dependence can enter

A sum-zero block on $`k+1`$ positions modulo $m$ with a free suffix has exact uniform marginals through order $k$, including for composite $m$. Each specified block pattern of size at most $k$ leaves a free entry to enforce the sum. After fixing $k$ block entries the last address is determined. Fixing just that table cell can then prevent a requested bit. Thus even $C=1$ cannot justify continuing to use uniform conditional marginals.

The proof reserves positions for the next request. Let $`\ell=\lceil32kb/a\rceil`$, $`t=k-\ell`$. Call a row group with constant addresses on $J$ suitable if $`|J|\lt t`$ and every specified pattern of $`j\le\ell`$ other addresses costs at most $`r^{-j}`$ in its uniform law. Here $r$ is fixed below. For a set $U$ of rows, give each row any suitable group inside $U$ containing it if one exists. This choice is independent of the column.

The unsupported part has ambient row mass at most $`C(r/m)^t`$. Otherwise, **inside that part**, take a pattern on the largest possible number $`j\le k`$ of positions having conditional probability at least $`r^{-j}`$. The empty pattern is available. With $`\mu`$ the ambient row law and $E$ the unsupported part, the selected fiber has mass between $`\mu(E)r^{-j}`$ and $`C m^{-j}`$. Thus $`\mu(E)\le C(r/m)^j`$, forcing $`j\lt t`$ since $`r\lt m`$. On the matching group a violation of suitability would extend this pattern to at most $`t-1+\ell=k-1`$ positions, contrary to maximality. This supplies a suitable group inside $U$ after all. No conditional cap was assumed.

## One deletion bound for the column side

For any common live column set $V$, take all table cylinders of width at most $t$ for which the intersection with $V$ has ambient mass at most $`\eta`$. Order them once. Use $`p_i`$ for the mass of the first hit on cylinder $i$ in the **full cube**. Fix each bit to a random fair value with probability $`\lambda`$, independently, leaving it free otherwise. Let $`q_i`$ be the probability that some completion has this first hit.

I checked $`q_i\ge p_i^\lambda`$ by slicing any event in one bit. For slice densities $`s\ge u`$ the free-bit case contains a slice of density $s$. By induction the success probability is at least
```math
(1-\lambda/2)s^\lambda+(\lambda/2)u^\lambda
\ge ((s+u)/2)^\lambda .
```
For $`s\gt0`$, divide by $`s^\lambda`$, use $`(u/s)^\lambda\ge u/s`$ and the tangent at one for the concave power. The zero and dimension-zero cases are immediate.

When the hit is possible, force its at most $t$ literals. The original witness still works, and the earliest cylinder forced on **every** completion is exactly $i$. Hence the forced images for different indices are disjoint. Given the outside restriction, the forced pattern has probability at least $`(\lambda/2)^t`$ compared with at most one for its preimages. Thus $`\sum_i q_i\le(2/\lambda)^t`$. Charging a point of the deleted union by its first hit bounds the total mass by
```math
\sum_i\min(\eta,p_i)\le\eta^{1-\lambda}(2/\lambda)^t .
```
The common $V$ ensures the first hit accounts for the point. This argument makes a single charge for all row groups at that node.

## Range of a row-dependent request

Write $H$ for the column log density loss, reserving $D$ for the graph size. Assume $`kb/2\le H\le2kb`$, $`r=(1+b^{-2})H`$, and let $B$ be any column set of density at least $`2^{-H}`$. For a law of requests of size at most $2k$, suppose that every specified set of $`j\le\ell`$ distinct cells is included with probability at most $`r^{-j}`$. I checked that some supported request has **every** bit pattern realized by $B$.

Take the family of requests missing a pattern. If it is empty we are done. Choose one missing signed pattern per member and change all required signs to one, one cell at a time. On a two-point fiber the union can only shrink. A term ignoring that cell still covers both values when it applies, and otherwise the surviving signs coalesce. Thus the new avoiding set has density at least $`2^{-H}`$. Its uniform string $Y$ has divergence from the fair cube at most $H$ bits. The supports of the requests have not changed.

### Comparing the two observations

In this range argument alone $J$ counts rounds. Use the parameters from [the marking argument](https://github.com/amcnamara/research-complexity/blob/527950f70d521c404d8752e527eb3761f9957f32/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-order/integral.md#two-marking-laws),

```math
J=\lceil\log(2k)\rceil+1,\quad \alpha=b^{-5},\quad p=\alpha/J,\quad
\zeta=m^{-(1+\alpha/4)} .
```

Each cell independently draws one time. Each of the $J$ rounds has probability $p$, and the remaining probability gives no round. Its mark appears only in its assigned round and only for a one. The true law $P$ uses $Y$. The comparison law $`\rho`$ independently replaces each bit by a fresh fair bit with probability $`\zeta`$ once before reporting. The posterior used below always concerns the **original** $Y$. Only marks and their times are visible.

For a prefix through round $j$ set $`u=jp`$. To bound divergence reveal the selected cells, their times and their reported bits including zeros just for the calculation. The selected set $R$ has independent inclusion rate $u$. At fixed $R$, convexity in the reference law bounds divergence by the mean over sets $L$ of unreplaced cells of
```math
d_R-d_L,\qquad d_S=|S|-\mathsf H(Y_S).
```
Indeed that reference component is the original marginal on $L$ times fresh bits on its complement in $R$. The selection times have identical laws in both experiments. For an independent sample of rate $v$ let $`g(v)`$ be the expected $`d_S`$. Its derivative sums the expected increments from adding one coordinate to a random sample of the others. Each increment is one minus a conditional entropy, increasing with the conditioning set. Thus $g$ is convex. By comparing consecutive secants, forgetting the extra observations gives
```math
\mathrm{KL}_2(P_j\Vert\rho_j)
\le g(u)-g(u(1-\zeta))\le\frac{u\zeta}{1-u}H
\le4\alpha\,m^{-\alpha/4}.
```
In particular the total variation at each prefix is $`o(b^{-c}/J)`$ for every fixed $`c\gt0`$, since $`a/b^5\gg\log(Jb)`$. The square-root bound follows already by grouping on the positive probability difference and using the second derivative of binary divergence, at least $`4/\ln 2`$. The true probability of prefixes with $`P_j(w)\gt2\rho_j(w)`$ is at most twice the variation.

### An independent charge for the first flag

At each prefix flag an unmarked cell if its comparison posterior one probability is below $`\alpha`$. Let $E$ be the union, recording each cell once. For an independent check of the expected size I used an explicit likelihood ratio at the **end**.

Under fair independent input with the same noisy channel, the terminal posterior is product. Each unmarked bit has mean
```math
\beta=\frac{1-\alpha(1-\zeta/2)}{2-\alpha}.
```
This follows by conditioning on no mark at that bit. For each full transcript, change the reference posterior mean to $`\alpha`$ just on flagged cells that are still unmarked. Leave all other factors alone. The expected log likelihood ratio of this modified posterior to the reference, evaluated at the original $Y$ under $`\rho`$, is at most $H$. Indeed, subtract the nonnegative divergence to the modified posterior from the divergence to the reference, and use the chain rule on input and transcript. The channel is the same given the input.

A charged bit contributes
```math
c_0-Y_i c_1,\qquad
c_0=\log\frac{1-\alpha}{1-\beta}=1-O(\alpha),\qquad
c_1=\log\frac{\beta(1-\alpha)}{\alpha(1-\beta)}=O(\log(1/\alpha)).
```
Both constants are positive eventually. Given a first-flag prefix the conditional chance of a later mark at this bit is at most $`\alpha/(1-\alpha)\le2\alpha`$, even conditional on its replaced value. The assigned time of a one is conditioned only on not yet being marked. Also, the chance that the original bit is one **and** remains unmarked is at most $`\alpha`$ by the flag test. Summing over disjoint first-flag prefixes for each cell gives
```math
\big((1-2\alpha)c_0-\alpha c_1\big)\mathbb E_\rho |E|\le H .
```
The coefficient is $`1-o(b^{-2})`$. Markov therefore gives probability $`\Omega(b^{-2})`$ of $`|E|\le(1+1/(4b^2))H`$. This event depends only on the transcript, so its probability under the true law is also bounded below by a positive constant times $`b^{-2}`$. Neither posterior independence under $`\rho`$ nor a separate budget for each round is required.

### Counting the remaining obstructions

Initially no demand is empty, and the ones of $Y$ contain no demand. In a true round with new marks $W$, for each current set $S$ choose a smallest $`T\subseteq S\setminus W`$ for which $`W\cup T`$ contains a current set. Use a fixed tie rule. Such a $T$ exists by taking the full remainder. It is nonempty, and the remaining ones cannot contain it, since together with $W$ they would have contained a current set. With rank bound $h$, record distinct remainders of size $`z\gt h/2`$, passing the others to the next round with rank bound $`\lfloor h/2\rfloor`$. Starting from $2k$, within $J$ rounds each original demand contains a recorded remainder.

For fixed earlier rounds and augmented last round $`Q=W\cup T`$, the current family is known. Choose any current member inside $Q$. **Every** possible $T$ lies inside that member, since intersecting $T$ with it still suffices, and a proper reduction violates minimality. Recover $`W=Q\setminus T`$. This counts at most $`\binom hz\le4^z`$ pairs for fixed augmented prefix and $z$. It counts distinct remainders without a factor for how many requests created them. The earlier rounds must stay visible in this encoding.

For $`1\le z\le\ell`$, include only prefixes $w$ satisfying the probability comparison and remainders disjoint from current flags. Write $`w^+`$ for the augmented prefix. Given original $Y$, the likelihood ratio per added cell in round $j$ is
```math
\frac{p v_i}{1-jp v_i},\qquad v_i=(1-\zeta)Y_i+\zeta/2 .
```
The prefix ratio under $`\rho`$ is the posterior average of the product. Concavity gives a lower bound on the logarithm of the average by the average logarithm. Each cell has posterior one probability at least $`\alpha`$, so
```math
\frac{\rho_j(w^+)}{\rho_j(w)}
\ge\big[p(\zeta/2)^{1-\alpha}(1-\zeta/2)^\alpha\big]^z
\ge m^{-(1-\alpha/2)z}.
```
In the last step $`(1-\alpha)(1+\alpha/4)\le1-3\alpha/4`$ and $`1+\log(1/p)=o(\alpha a)`$. Multiplying posterior marginal probabilities directly would be unwarranted. Assign each recorded set price $`r^{-\min(z,\ell)}`$. Summing by augmented prefixes, the expected included price in a round is at most
```math
2\sum_{z\ge1}(4m^{1-\alpha/2}/r)^z=o(b^{-c}/J)
```
for every fixed positive $c$, since $`\log(m/r)=O(b)`$.

For $`z\gt\ell`$ use the fair-input true-channel prefix law $`\pi_j`$. Conditioning on avoidance gives $`P_j(w)\le 2^H\pi_j(w)`$. Adding a mark multiplies the reference weight by $`p/(2-jp)`$. Summing the binomial costs directly bounds the expected price, without excluding any flags or prefixes, by
```math
2^H r^{-\ell}(1+2/p)^{2k}\le 2^{-10kb}.
```
Here $`\log(1+2/p)\le2b`$ eventually and $`\ell\log r\ge16kb`$ because $`\log r\ge a/2`$.

A union bound and Markov cost $`o(b^{-2})`$ in probability for all prefix comparisons and total recorded price at most $`1/(4b^2)`$ outside $E$. This leaves a true transcript with the size bound on $E$ as well. Freeze that transcript. A bad request meets $E$ or contains one of the remaining recorded sets. For any longer set use just a fixed $`\ell`$ of its cells in the inclusion test. The failure probability is at most
```math
\frac{|E|}{r}+\frac{1}{4b^2}
\le\frac{1+1/(4b^2)}{1+1/b^2}+\frac{1}{4b^2}\lt1 .
```
Thus there is a request with full range. This is a statement about a single supported request with a possibly different column per pattern.

## Per-node accounting and the source proof

Set
```math
\begin{aligned}
d&=\lceil k(b-\log b-20/b)\rceil,\qquad B_0=\lceil b\rceil,\qquad\lambda=1/B_0,\\[0pt]
H&=\frac{d+4+t\log(2B_0)}{1-\lambda},\qquad \eta=2^{-H}.
\end{aligned}
```

Suppose $`D\le 2^d`$. In an order with children first maintain global live rows and columns. At each node intersect both sides with the current live sets. Store row groups and column cells from those intersections. Remove unsupported rows globally and remove globally the union of the small cells of the node's column side. The row loss is at most $`2^{-d-3}`$ by the calculation below. The column loss is at most $`2^{-d-4}`$ by the first-hit estimate. The total losses are at most $`1/8`$ and $`1/16`$ respectively. The argument charges each physical node once, regardless of its number of parents.

A surviving pair at the node therefore has a group remembering the same addresses on some $J$, and a stored column cell of mass above $`\eta`$ fixing the corresponding table bits. The assigned group is chosen from the row alone. At the root use the final live product with empty memory. Since $`r/m\to0`$ and $C$ is fixed, $`(8/7)Cm^{-j}\le r^{-j}`$ for $`1\le j\le\ell`$. The root state satisfies the same requirements.

At any such state **all pairs in the stored product were live just after processing either child**. Later deletions do not alter this fact. For each row, request the table cells it uses on the union of both children's assigned memories outside $J$. Omit a child only if the row is outside its row side. The request has size at most $2k$. Inclusion of distinct compatible cells forces precisely the corresponding addresses on those positions, while different addresses on one position cannot both occur. Suitability gives the required inclusion bound through $`\ell`$.

By the range argument fix one row for all patterns. Query the union outside $J$ while keeping $J$. For any branch choose a witnessing column. The covering condition supplies a child accepting the pair. The remembered bit values agree on the overlap and the queried values fix the rest of that child's memory. Its stored cell exists by survival. Passing to the entire child subcube is valid because it contains the branch. The choice of child can depend on the column. In particular, there is no factor of two loss from restricting to one child ahead of the test.

Each branch uses at most $`3(t-1)\lt3k`$ fixed bits. When no fresh bits are needed, put the chosen child's proof on the smaller old cube by restricting its top node, retaining its two descendants or its valid sink. This also covers the full-root case. The source proof can duplicate continuations. At a sink a fixed true literal would already contradict the rectangle label. For any free literal, a singleton request gives a pair making it true, also impossible. Thus the whole remembered cube falsifies the clause, including for clauses of unbounded arity. This gives a binary source proof of width below $3k$, a contradiction.

## Rounding and the last inequality

The ratio $`H/(kb)`$ tends to one since $`\ell/k\to0`$, $`\log(2B_0)=o(b)`$ and $`d/(kb)\to1`$. This justifies the interval used in the probability estimates. For a direct check of the lower-order term I used $`\log(1+x)\le2x`$ for nonnegative $x$, from $`\ln 2\ge1/2`$. For $`b\ge16`$, $`k\ge10`$,

```math
\begin{aligned}
H(1-1/b)&\le d+4+k(1+\log b+2/b)\le k(b+1)+5,\\[0pt]
H&\le k(b+3),\qquad r\le k(b+4).
\end{aligned}
```

In particular $`r/m\to0`$. Since $`ka\le m+a`$ and eventually $`ab\le m`$,

```math
\frac mr\ge\frac{a}{b(1+1/b)(1+4/b)},\qquad
\log(m/r)\ge b-\log b-10/b .
```

This weaker intermediate constant suffices. Eventually $`\ell b\le k/b`$ because $`\ell b^2/k\le32 b^3/a+b^2/k\to0`$. Also $`4+\log C\le9k/b`$ for each fixed $C$. Hence

```math
t\log(m/r)\ge k(b-\log b-11/b)\ge d+3+\log C.
```

This proves $`C(r/m)^t\le2^{-d-3}`$ with both ceilings paid. It follows that $`D\gt2^d`$, which implies the assigned bound. The threshold for $n$ may depend on $C$.

## Verification record

**Local Lean.** I ran [Memory.lean](Memory.lean), [Remainder.lean](Remainder.lean) and [Cost.lean](Cost.lean) with Lean 4.19.0. The printed dependencies are contained in `propext`, `Classical.choice` and `Quot.sound`.

* `OrderCheck.simultaneous` constructs the binary transition in an inductive subcube proof, including empty fresh sets and enlarged children. Its hypotheses include one row with the required range, the cover and the children's continuations.
* `OrderCheck.countCodes` bounds the number of possible last-round pairs at fixed earlier history, augmented set and size. It permits ties.
* `OrderCheck.rate` and `OrderCheck.rowCost` prove the real inequalities above given the rounding bounds and the stated eventually valid side conditions.

I separately replayed [Cap.lean](https://github.com/amcnamara/research-complexity/blob/527950f70d521c404d8752e527eb3761f9957f32/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-order/Cap.lean) and [Rates.lean](https://github.com/amcnamara/research-complexity/blob/527950f70d521c404d8752e527eb3761f9957f32/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-order/Rates.lean) with [Columns.lean](https://github.com/amcnamara/research-complexity/blob/4b97a4a662721f65f5d7e658a887d7d958346c74/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-localize/Columns.lean) and [Rows.lean](https://github.com/amcnamara/research-complexity/blob/4b97a4a662721f65f5d7e658a887d7d958346c74/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-localize/Rows.lean) at `4b97a4a662721f65f5d7e658a887d7d958346c74`. `OrderCap.clean` uses rational parameters and mass relative to the entire row cube, so the input factor must include the domain mass. `OrderRates.deletion` uses a reciprocal integer restriction rate and a rational power threshold. For the latter, approximate the appropriate root from above. For the former, the maximal-pattern proof given above works directly for real parameters. The replays used `git show` to extract the four files to one temporary directory, adding it to `LEAN_PATH`, setting `--root` there and producing each `.olean` there in order Columns, Rows, Cap, Rates. The same trust and warning flags as below passed.

**Finite controls.** [audit.py](audit.py) tests 5,095 projected patterns over five modular-sum examples. On two live rows and four live columns, with one extra input on each side, it finds 2,864 ordered covers, including 2,000 with overlap and 2,645 with enlargement. It tests 366,592 combinations with rows and child memories, including cases where both children are needed at the chosen row.

It also aligns missing patterns on all 255 nonempty column sides on three cells and four selected sides on four cells. With identical aligned cases grouped on three cells, the 23 families use three rounds, $`\alpha=\zeta=1/8`$ and $`p=1/24`$. Exact integer weights test 1,177 possible true prefixes, 415 first-flag events, 373 distinct augmentation pairs and 86 unflagged ratio tests. These small controls target conditioning, counting and the sign of inequalities. They make no claim of a finite threshold for the asymptotic result.

From the repository root the independent checks run as follows.

```sh
set -eo pipefail
d=programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-check-order
python3 -B "$d/audit.py"
node graph/github_math.cjs "$d/review.md"
test "$(git -C "$HOME/Workspace/math/.lake/packages/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(
  cd lean
  "$HOME/.elan/bin/lean" --version
  for f in Memory Remainder Cost
  do
    "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j 3 "../$d/$f.lean"
  done
)
```

The entropy and observation arguments, asymptotic side conditions, global storage invariant and instantiation of the Lean hypotheses remain hand proofs.

## External inputs and attribution

**ESTABLISHED.** The proof uses elementary finite probability and entropy, including the chain rule, the log-sum inequality, conditioning reducing entropy on average, Jensen and Markov. I checked the needed restriction, compression and marking estimates above. No conjecture, general lifting theorem or quantitative sunflower bound is required for this verdict.

The first-hit method is related to [Lovett, Wu and Zhang, v2, Lemmas 2.7 and 2.12](https://arxiv.org/pdf/1909.10658v2#page=8). The random restriction parameter there is the free probability. I checked the constant used here directly. The remainder encoding follows Park and Pham as presented in [Bell, v2, Proposition 4](https://arxiv.org/pdf/2210.03691v2#page=3). That proof counts sets for a uniformly chosen fixed-size sample. Here the earlier observations are part of the code and the likelihoods require separate bounds.

For comparison [de Rezende and Vinyals, CCC 2025, Theorem 11](https://drops.dagstuhl.de/storage/00lipics/lipics-vol339-ccc2025/LIPIcs.CCC.2025.36/LIPIcs.CCC.2025.36.pdf#page=6) use full Index. Even at full domain their displayed base for Boolean width at least $3k$ is $`O(a/\log n)=o(1)`$ in this regime. The assigned statement allows restricted addresses and asks about rectangles. My program and public searches included restricted Index, projection caps, small gadgets, decision lists and sunflower lifting, with references and citations for the [2022](https://doi.org/10.4230/LIPIcs.ITCS.2022.104) and [2025](https://doi.org/10.4230/LIPIcs.CCC.2025.36) lifting papers and both encoding references. S2AG CS v2 dated 10 November 2026 and arXiv metadata through 25 December 2026 have incomplete coverage, including no offline outgoing references found for the decision-list record. Priority remains open.
