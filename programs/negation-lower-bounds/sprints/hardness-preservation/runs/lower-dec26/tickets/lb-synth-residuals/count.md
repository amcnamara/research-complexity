# How many mixed clauses can the proposed list handle?

SYNTH · candidate for [family](../../../../../../OBLIGATIONS.md). There is a working transfer from disjointness under product distributions, and a matching obstruction on one fixed region. Use [the law and list definition](address.md), with $`\mu(F)\ge n^{-A}`$ and price at most $`n^A`$. This comparison concerns **density only**.

## Threshold for a common regional side

Let all regional tests read one common largest region $H$ of the prescribed partition, and let all raw literals be outside $H$. For an integer $`L\le N\le L\ell^{3/2}`$, consider terms with at most $N$ mixed clauses. For arbitrary fixed $`A\ge1`$,
```math
\max_F\log_2 M(F)=\Theta_A(\sqrt{NL}). \qquad (15)
```
The lower construction uses just disjunctions of positive raw literals, or just negative ones, of width $`O(1+\log_2(N/L))`$ and one scalar regional sum with membership per occurrence. The upper bound allows unrestricted width and both signs. Extra purely raw and purely regional clauses within the price bound are harmless.

With $`\chi=2^{-19}`$, the critical count for the list $`\lfloor 2^{\chi c\nu}\rfloor`$ is therefore, up to constants,
```math
N_*=(c\nu)^2/L=\Theta(L\ell\nu^2) . \qquad (16)
```
Indeed $`L=o(N_*)`$, $`N_*=o(L\ell^{3/2})`$, and $`N_* / (c\nu)\to\infty`$. For sufficiently small fixed multiples of $`N_*`$ the list suffices, and for sufficiently large fixed multiples it can fail. The constants depend on $`\chi`$, $A$ and the fixed seed parameters. The conclusions extend to smaller and larger counts respectively by nesting, using the examples already at the threshold. Our result does not identify the constant at the transition.

## A one-sided form of the product bound

The tool is Hunter, Milojević, Sudakov and Tomon's [Lemma 3](https://arxiv.org/pdf/2603.19490v1#page=3) and the halving step in their [proof of Theorem 2](https://arxiv.org/pdf/2603.19490v1#page=4). We include the argument to specify the direction of error, the number of rectangles and their validity even on inputs of zero mass. We work directly with a list. The two sides may have very different sizes.

Suppose the row and column data have any product law, each side determining a set of failures in a common universe of size $j$. A pair passes if its sets are disjoint. For integer $`D\ge1`$ there is a list of full passing rectangles missing at most
```math
2(2+\log_2(j+1))2^{-D}
```
of the product mass of the entire space in passing pairs. Its log size is $`O(\sqrt{jD})`$ for $`j\ge D`$, and at most $j$ otherwise. A full rectangle passes at **every** cross pair. We can discard zero-mass rows and columns.

If $`j\le D`$, enumerate the row failure sets, taking all disjoint columns for each. Otherwise put $`\rho=2^{-D}`$. On a current product rectangle normalized to probability one, if the passing fraction is at most $`\rho`$, discard it. Else sample $`t=\lceil\sqrt{j/D}\rceil`$ independent row sets and take their union $U$. The expected column mass avoiding $U$ is at least $`\rho^t`$, by averaging the $t$-th power of the passing fraction for each column. The probability that the row mass contained in $U$ is less than $`\gamma=2^{-D-(j+1)/t}`$ is at most $`2^j\gamma^t=\rho^t/2`$, by summing over possible unions. Some union therefore has row mass at least $`\gamma`$ inside it and column mass at least $`\rho^t/2`$ disjoint from it. Both are at least $`\tau=2^{-4\sqrt{jD}}`$.

One of $U$ and its complement has size at most $`j/2`$. If $U$ is smaller, remove the strip of **all** rows contained in $U$, paired with all current columns. On this strip only intersections in $U$ remain possible. In the other case remove the analogous column strip and keep the complement as the new universe there. Both the strip and remainder are rectangles. Recurse on the strip, continuing with the full current universe on the remainder. This requires no balance assumption on the sets or the data lengths.

At most $`\lceil D/\tau\rceil`$ strips at the current level leave mass at most $`\exp(-D)\le\rho`$ if the process has not already stopped. Discard that remainder. At each halving depth the input rectangles are disjoint, so discarded passing mass is at most $`2\rho`$ per depth. The log of the number of leaves is bounded by the sum of $`O(\sqrt{jD})`$ at successively halved universe sizes plus the last enumeration, giving the assertion. Every retained leaf is a full passing rectangle. This last property, stronger than just a numerical error bound, is needed for the transfer.

## Price of moving to the planted law

We use two estimates for the unconditioned variables of [equations (3) and (4)](address.md#the-part-of-the-planting-law-used-here). In this section $U$ again means $`C\cup S`$. For any fixed $`J\subseteq[m]`$ of size at most $`C_1 m L/k`$, and any fixed $`a_0\gt0`$, there is a constant $`C_2`$ depending on $`a_0,C_1`$ such that for any event $E$ on $J$,
```math
\mu(E)\le 2^{-a_0L}+2^{C_2 L}\Pr_\beta(E). \qquad (17)
```
For $`t=\lceil C_3 L\rceil\le c`$, the chance of at least $t$ changes being possible on $J$ is at most
```math
\binom{|J|}t(2k/m)^t\le(2\mathrm e C_1/C_3)^t .
```
Choose $`C_3`$ large enough for exponent $`a_0+1`$. Otherwise there is a completion inside $`U\cap J`$ of probability at least $`64^{-t}`$ for every outside pattern that can realize $E$ on success. Average over $`C,S`$ before dividing by $`\Pr(\mathcal S)\ge 2^{-o(L)}`$. This proves (17) with independent background bits on the right. The exception is charged once for the event that the **whole** list misses. If $`|J|=L\ell^{O(1)}`$, we may use $`t=\lceil L/\sqrt\ell\rceil`$ instead. Then the error is $`2^{-\omega(L)}`$ and the multiplier is $`2^{o(L)}`$, also when the product bias is replaced by $`\sigma`$ since $`|J|k/m=o(L)`$.

**Long raw clauses.** Remove repeated literals and set aside raw tautologies. For $`a_0=2A+4`$, choose a constant $`C_4`$ such that
```math
(63/64)^{\lfloor C_4 L/2\rfloor}\le2^{-a_0 L}.
```
Each clause with more than $`C_4 L`$ distinct raw positions is raw-true except on mass at most $`2^{-(a_0-o(1))L}`$. Indeed fix $`\lceil C_4L\rceil`$ positions from it. The chance that at least half are in $U$ is $`2^{-\omega(L)}`$ by (3). Given the plant, the unchanged bits must all fail their literals to falsify the raw clause. Use their product bound and then pay for conditioning. We can therefore include all long raw clauses in every $G$ at total loss $`o(n^{-A})`$, even with $`n^A`$ such clauses. Pure raw clauses can also be included, since we only need coverage on inputs accepting $F$. Pure regional clauses are true there.

**Short mixed clauses.** Let $J$ be the union of their raw and regional positions. Under (15) its size is at most $`C_4 LN+b=O(mL/k)`$. On the product law of (17) take the disjointness universe to be the indices of the remaining mixed clauses. The row failure set consists of the indices with false raw part and the column failure set of those with false regional part. The two sets are independent under this law. Choose $`D=\lceil (C_2+A+4)L\rceil`$ and $`a_0=A+3`$ in (17), determining $`C_2`$ first. The full passing rectangles just constructed miss $`o(n^{-A})`$ of the actual winner law on inputs passing these clauses, with log list size $`O_A(\sqrt{NL})`$. If $`N\lt D`$ one simply enumerates at log cost $`N\le\sqrt{DN}`$.

For each rectangle take all raw clauses true everywhere on its row factor. For every other short mixed clause some row makes the raw part false. Crossing this row with every column proves the regional test everywhere on that column factor. Include also the long and pure raw clauses as above. This gives one **permitted** $G$ per rectangle. Additional implications on the slice can only relax the outstanding tests. No assumption of product structure on accepting winners, and no choice of list after seeing the plant, is used. This proves the upper bound of (15).

**More general transfer.** For $`N\le n^A`$, the same argument works whenever the remaining positions meet the size condition of (17). If the raw and regional sides overlap in $`s_0`$ positions, fix them first, using at most $`2^{s_0}`$ lists. Average product error over that assignment before (17), so the log list cost increases by at most $`s_0`$. Instead of bounding clause count one may supply for each such assignment a cover by $N$ rectangles of **exactly the failing pairs** of the remaining mixed clauses on the full private product. Use those rectangles as failure coordinates, one factor on each side. Translate each resulting full passing rectangle using the **original** clauses. This permits, for instance, repeated raw tests with many different regional tests. If $`s_0/L\to\infty`$, the cost of overlap can be reduced to $`(H_2(\sigma)+o(1))s_0`$ by [listing only typical assignments](matrix.md#local-estimates-under-the-successful-draw). The additional exceptional mass is $`2^{-\omega(L)}`$.

In fact, we can allow the auxiliary failure rectangles to cover **extra** pairs if this removes just $`o(n^{-A})`$ mass of accepting inputs under the actual law. Their union must contain all original violations on the full product of each pair of factors to which the crossing argument is applied. For example, take both row and column data to be copies of the whole input, and the mixed failure relation on rows $x$ and columns $y$ to be
```math
\exists i,\quad r_i(x)=0,\quad p_i(y)=0 .
```
It suffices to meet the support and overlap bounds for the two sides of the **auxiliary** labels. An accepting product rectangle in those labels lifts to a full rectangle on the two copies, restricted to the fixed overlap values on both sides. Use (17) on the label supports to control passing labels omitted by the list, and charge the extra rejected mass on the actual diagonal separately. The raw clauses in the resulting $G$ are still chosen from the original term. Correct labels only on the diagonal of winners would not ensure this crossing.

## Matching lower bound by blocked disjointness

Use
```math
B=\max\{2,2^{\lfloor\log_2\sqrt{N/L}\rfloor}\},
\quad s=\lfloor LB/64\rfloor,\qquad
\zeta=1-\sigma\ \text{or}\ \sigma,\qquad
a=\left\lceil\frac{\log_2 B}{-\log_2\zeta}\right\rceil .
```
Here $B$ denotes the alphabet size, independent of HOST's notation for the background. We have $`sB\le N`$ and $`s=\Theta(\sqrt{NL})`$. For each of $s$ groups make an address in $`[B]`$ inside $H$ by [the carry construction](address.md#lower-example-by-blocked-disjointness), renumbering outputs from one. Use $`\log_2 B`$ digits with $`\lceil128\lambda\rceil`$ repetitions. The addresses occupy $`O(s\lambda\log B)=o(b)`$ positions and the largest unreduced sum is $`O(\lambda B)=o(m)`$. On independent bits of bias $`\sigma`$, each address atom has probability at most $`(1+o(1))/B`$ by (5).

Each of the $`sB`$ outside slots now contains $a$ fresh positions, disjoint across all slots. For the first choice of $`\zeta`$ let $`r_{iz}`$ be the disjunction of their positive literals. For the second choice use the negative literals. Take
```math
F=\bigwedge_{i=1}^s\bigwedge_{z=1}^B
(r_{iz}\lor[\mathrm{address}_i\ne z]).
```
Under independent bias $`\sigma`$ the raw failure probability lies in
```math
q=\zeta^a\in[1/(32B),1/B].
```
The description uses $`m^{O(1)}`$ bits with full literal, partition, wire and scalar test charges.

**Density on the actual law.** Randomly inject the outside positions as in (6). At a fixed input of weight $p$, expose just the addressed slots in order. At every step and after every possible history, failure on the next slot has conditional probability at most
```math
\left(\frac{m\zeta}{m-|H|-sa}\right)^a
\le (1+o(1))q\le9/(8B).
```
This uses $`a=O(1+\nu)`$ and $`(|H|+sa)/m=O(\ell^{-5})`$. Therefore the probability of acceptance is at least $`(1-9/(8B))^s\ge 2^{-4s/B}\ge n^{-A}`$. For the middle inequality use $`-\ln(1-x)\le x/(1-x)`$ and $`B\ge2`$. By averaging over the actual law fix an injection attaining the stronger lower bound $`(1-(1+o(1))q)^s=(1-q)^s\exp(-o(s))`$ from the same product estimate, in particular at least $`2^{-4s/B}`$. Lower-bounding the density under the independent approximation alone would not justify this step.

**All lists.** For any $G$ let $`I_i`$ be all slots in group $i$ whose raw clause is implied on the slice. Coverage requires the address to belong to $`I_i`$ and all those slots to be raw-true. With $`z_i=|I_i|/B`$ the product probability for the necessary tests of that group is bounded by
```math
(1+o(1))z_i(1-q)^{Bz_i}
\le (1+o(1))(1-q)\exp(-1/128).
```
Indeed $`z_i=0`$ gives zero. For $`0\lt z_i\le 3/4`$, $`Bz_i\ge1`$, so after division by $`1-q`$ the remaining factor is at most $`3/4`$ before the vanishing slack. For $`z_i\gt 3/4`$, use $`Bz_i-1\ge B/4`$ and $`q\ge1/(32B)`$. Keeping $`1-q`$ in the estimate matters for constant $B$. The tests across groups are independent under the product law. Their positions, including all address bits, form a fixed set $J$ of size $`L\ell^{O(1)}`$. Use the small-set version of (17) for the **union** of the necessary tests over a list of length $M$. Its actual covered mass is at most
```math
2^{-\omega(L)}+2^{o(L)} M(1-q)^s\exp(-s/128+o(s)). \qquad (18)
```
Divide by the density just proved. Since $`s=\Omega(L)`$, any list covering half the accepting mass has $`\log_2 M=\Omega(s)`$. This proves (15).

**Loser comparison.** All but a vanishing fraction of these accepting winners admit a losing exchange preserving all the currently selected tests. Avoid $H$ and the $`sa=o(k)`$ positions of the addressed slots in both choices of the exchange in [the one-literal example](address.md#what-fails). At the threshold (16) the raw width is only $`O(\nu)`$, within the separate short outside test range in [HOST's extension](https://github.com/amcnamara/research-complexity/blob/0a6f729e8af128ba3a664a907f299c265bafcff3/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-regions/extension.md). That claim requires rejecting the specified losers. Equation (15) concerns a different hypothesis and gives no improvement on that rejection bound.

## What the checks establish

[Count.lean](Count.lean) checks the reduction of the universe on a strip, lifting one-sided failure labels to the original crossing property, and choosing a single subcollection before the accepting input is known. At trust zero `restrictUniverse` needs no axioms. `liftFailures` and `boxIdentifier` use only `propext`, `Classical.choice` and `Quot.sound`. The [finite checks](count.py) compare 160 exact product examples with unequal factor weights, zero masses and repeated samples against the union and halving identities. They also check 1,020 normalized slot factors at the two endpoint failure rates for powers of two through 256. These deterministic checks leave the probability tails, sampling argument, halving cost and asymptotic application to the hand proof.
