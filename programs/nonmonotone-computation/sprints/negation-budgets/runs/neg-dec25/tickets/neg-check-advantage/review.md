# Weak pointwise advantage and exact NOT budgets

**Confirmed** for the four assertions in [the assigned statement](https://github.com/amcnamara/research-complexity/blob/36e454eadc45980861efc7439745d05f1ac1a491/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-advantage/universal.md#decision) at `36e454eadc45980861efc7439745d05f1ac1a491` and the relevant [calibration](https://github.com/amcnamara/research-complexity/blob/36e454eadc45980861efc7439745d05f1ac1a491/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-advantage/calibration.md). This checks an equivalence under [saving](../../../../../../OBLIGATIONS.md). Whether any of its four assertions holds remains open.

Use one nonuniform Boolean DAG with binary AND and OR, free constants, inputs and wires, and charge every unary NOT, including on data or fair inputs. Depth and fan-out are unrestricted. Redesign is allowed. For $N$ data bits write

```math
L=\lfloor\log_2 N\rfloor,\quad r=\lfloor\log_2 L\rfloor,\quad
p_c=L-r-c,\quad K_c=2^{p_c},\quad \beta=\frac{\log_2 N}{N}.
```

All targets are total increasing single outputs. $`U_A`$ allows ignored variables and ordinary size at most $`N^A`$, for fixed $`A\ge1`$. In $`V_{a,k}`$ every variable is essential and the same source circuit has size at most $`N^a`$ and at most $`L-k`$ NOTs, with $`a\gt1`$ real and $`k\ge0`$ integral. Each guarantee uses **one polynomial and one onset for all eligible bits** at each fixed parameter choice. Advantage means twice success minus one, pointwise.

| Independent cycle | Verdict and parameters |
| --- | --- |
| $`2\Rightarrow1`$ | **Confirmed.** On the same $`V_{a,k}`$, an external finite input-independent law with polynomial mean size, at most one NOT on each draw and advantage $`\lambda\beta`$ for fixed $`\lambda\gt0`$ gives exact polynomial size at some fixed $`p_c`$. Here $c$ can be negative. |
| $`1\Rightarrow3`$ | **Confirmed.** One such exact guarantee on one $`V_{a,k}`$ suffices for every $`U_A`$ at every fixed integer margin. This is the step where both the new length and the output exponent can grow with the requested margin. |
| $`3\Rightarrow4`$ | **Confirmed.** For every $A$ and fixed $`C\gt0`$ one internal NOT and at most $`L-r+O_C(1)`$ independent fair input bits give advantage at least $`C\beta`$ at polynomial size. The tape offset is independent of $A$. |
| $`4\Rightarrow2`$ | **Confirmed.** Fix the tape in every possible way, with the uniform law, then restrict the class. For example take $`A=a=2`$, $`k=0`$, $`C=\lambda=1`$. |

I also checked the direct $`1\Rightarrow2`$ and $`2\Rightarrow3`$ arguments on the pin below. The verdict excludes other source variants, subsequent files, claims about particular families, separate layer criteria and priority.

**Independence and scope.** The [public record](../../results/neg-check-advantage.json) includes the adverse test and exposure frozen at 09:44:29 UTC on 26 December 2026. I had substantial exposure through sixteen previous reviews, including central bands, disjoint copies, exact margins and shared randomness. I had seen a reference to failed draws. I did not recall a complete proof of this comparison. Before opening the parent I derived the cycle above and tested the rank cut, replication and integer grid lemmas. I used the [supervisor's approval](../../reports/2026-12-26-095058-alignment.md) and recorded the default pin at 09:56 UTC. Only the assigned comparison and its supporting steps enter this review.

The common scale follows from $`2^L\le N\lt2^{L+1}`$ and $`2^r\le\log_2 N\lt L+1\le2^{r+1}`$. Thus

```math
2^{-c-1}\lt K_c\beta\lt 2^{1-c}.
```

I use all floor and sign conventions at sufficiently large lengths, so each fixed $`p_c`$ used below is then positive.

## From a law to one exact circuit

Here is a deterministic existence proof by averaging. It uses no encoding of the external probabilities. Fix the class and choose $c$ so that $`\lambda 2^{-c-1}\ge8`$. Write

```math
B=K_c,\quad t=1/B,\quad m=(N+2)B^2,\quad T=m/B,\quad h=m/2.
```

Eventually $`B\ge8`$ and $m$ is even. At every data word each draw has probability at least $`1/2+4t`$ of success. Let $`U\ge1`$ bound its expected number of gates. Give each draw $i$ charge $`g_i=\mathrm{size}(i)/(4mU)`$. At each data word $x$ multiply a potential by

```math
F_x(i)=
\begin{cases}
(1+4t^2)/(1+t)&\text{if correct},\\[0pt]
(1+4t^2)(1+t)&\text{otherwise}.
\end{cases}
```

**A single list.** If the success probability is $p$, then

```math
\mathbb E F_x=(1+4t^2)\big(p/(1+t)+(1-p)(1+t)\big)\le 1-t^2=q.
```

Indeed the expression in parentheses decreases in $p$. Substitution of $`1/2+4t`$ bounds it by $`1-6t^2`$ for $`0\lt t\le1/8`$.

Start each potential at one. With $j$ choices remaining use $`q^j`$ times the sum of current potentials plus charges so far. Averaging the next choice over the same finite law increases this quantity by at most $`1/(4m)`$. Fix a draw doing at least this well, allowing repetitions. At the end the sum of the final potentials and all charges is at most

```math
2^N q^m+1/4\le1/2,
```

since $`(1+t^2)^{B^2}\ge2`$ by Bernoulli's inequality and $`q(1+t^2)\le1`$. Both the cost and the error conditions now hold together. Total size is less than $`4mU`$. At any word with $S$ successes the potential is $`(1+4t^2)^m(1+t)^{m-2S}`$. If $`S\le h+T`$ it is at least one because $`(1+4t^2)^B\ge1+4t\ge(1+t)^2`$. Hence the same list has strictly more than $`h+T`$ successes everywhere.

**Coarse negative count.** For each of the selected circuits, let $u$ be the input to its only NOT. Let $a,b$ be the outputs after setting the NOT output to one and zero respectively. All three are positive circuits on the data. With no NOT take $`u=0`$ and both outputs equal to the draw. The actual vote $y$ satisfies the integer identity

```math
y+(u\land a)=a+(u\land b).
```

Sum the right sides to get a positive count $P$ of at most $`2m`$ bits. Write $Q$ for the positive count of the subtracted terms, at most $m$. The number of positive votes is $`P-Q`$. Accept iff some $`0\le j\lt B`$ passes both tests

```math
P\ge h+(j+1)T,\qquad
j=B-1\ \text{ or }\ Q\lt(j+1)T.
```

For a one, take $`j=\min(\lfloor Q/T\rfloor,B-1)`$. The first threshold is at most $`h+Q+T`$. For a zero, passing would imply $`P\ge h+Q`$, impossible. The last cell includes $`Q=m`$. This saves the final complement.

Compute both positive tables by the prefix threshold recurrence, adding an item to a count using one AND and one OR per entry. Invert the nested list $`[Q\ge jT]`$ for $`1\le j\lt B`$ together. On a decreasing list of $`2d-1`$ bits complement its middle bit to obtain $z$. Pair each earlier bit $u$ with its corresponding later bit $v$. Recursively invert the decreasing list $`(u\land z)\lor v`$. For each returned complement $w$, the original two complements are $`z\land w`$ and $`z\lor w`$, as is seen by fixing the middle bit. The recursion on $`B-1`$ entries takes $`\log_2 B=p_c`$ NOTs and linear total gates. All other gates are positive. The size is $`O(mU+m^2+B)`$, polynomial with the same bound across the class. This gives 1.

## Changing the exponent and the margin together

Assume 1 at $`a,k,c_0`$. Fix $A$ and a desired integer $c$. I use a power-of-two number of copies, extracting by the first NOT.

Let the requested length be $n$, with $`L=\lfloor\log_2 n\rfloor`$ and $`r=\lfloor\log_2 L\rfloor`$. Constants are immediate. For a nonconstant increasing $`f\in U_A(n)`$ put

```math
g(x,y,z)=(y\land f(x))\lor\left(z\land\bigwedge_i x_i\right),\qquad d=n+2.
```

All original inputs matter when $`y=0,z=1`$. At the all-ones data word, either switch matters with the other off. Setting $`y=1,z=0`$ returns $f$. Both endpoints are preserved. Thus the OR of $`R=2^b`$ disjoint copies of $g$ is essential on all $`M=Rd`$ inputs, by setting the remaining copies low.

### A source that fits

Write $`D=2^{k+1}`$ and $`u=\lceil d/D\rceil`$. For each copy partition the positive weights into $u$ bands of at most $D$ layers. The bottom endpoint of each band can be treated by a positive circuit. At weight $i$, use threshold $i$ on all other positions for each missing literal. Propagate the two signs once per original gate by De Morgan duality, swapping the signs at NOTs. The cost including threshold tables is $`O(d^A+d^3)`$ for one weight. This yields an increasing circuit on the whole cube with the desired answer at that weight.

Here is a direct extension by one layer. Suppose $H$ is such a positive circuit correct from weight $i$ through $`j-1`$. Write $`H_j`$ for the single-layer circuit at $j$. Let $`x^{s,0}`$ set coordinate $s$ low. Take

```math
\left([|x|\ge j]\land H_j(x)\right)
\lor \left[\sum_{s=1}^d H(x^{s,0})\ge d-j+1\right].
```

Below $j$ in the band, a true word has at least $`d-j+1`$ zeros that keep it unchanged. For a false word every deletion is rejected by monotonicity of $H$. At weight $j$ the first term accepts true words. On a false word all $j$ deletions of ones are false at weight $`j-1`$ by monotonicity of $g$. At most $`d-j`$ terms can accept. The threshold is therefore correct even for adversarial behavior off the previous band. Each step takes $d$ copies and polynomial overhead. All $u$ bands of a copy cost $`O(d^E)`$ with, for instance, $`E=A+D+4`$. Here $D$ is fixed.

For each band AND the result with the lower boundary threshold and the complement of the next lower boundary threshold, using one for the final upper mask. OR the results. The zero word needs no extra term. Across all copies the number of required complements is

```math
J=R(u-1)\lt M/D\lt 2^{L_M-k},\qquad L_M=\lfloor\log_2 M\rfloor.
```

To respect $a$ close to one the cost of inverting these wires matters. Pad to the next strictly larger power of two with zeros. Sort by binary comparators in descending order and discard the final zero. Use the nested inversion above, restore the complement one, and undo the comparators in reverse. Given complemented maximum and minimum for a stored pair $`v,w`$, the complement of $v$ is complemented maximum OR ($w$ AND complemented minimum), and conversely. Wires are reusable. Thus simultaneous inversion uses $`\lceil\log_2(J+1)\rceil\le L_M-k`$ NOTs and $`O((J+1)\log^2(2J+2))`$ total gates.

For the sorting cost, [Batcher's construction](https://doi.org/10.1145/1468075.1468121) sorts the two halves in opposite directions before merging. In a binary merge the ones form a circular interval. Compare opposite positions, sending maxima to the first half for descending order. If the interval has at most half the positions, its projection is a circular interval in that half and the other half is zero. Otherwise apply the same observation to zeros. The halves are now separated, each again admitting this merge. The merge takes logarithmically many linear-cost rounds. The full sort has logarithmically many merge levels.

Choose a fixed positive integer $b_0$ and take $`b=b_0 L`$. We have $`M=\Theta(n^{1+b_0})`$. Including the final OR, the source price is

```math
O(Rd^E+M\log^2(2M))=O\left(M^{1+(E-1)/(1+b_0)}+M\log^2(2M)\right).
```

Require $`1+(E-1)/(1+b_0)\lt a`$. This gives the literal cap $`M^a`$ eventually. All variables are essential and the source NOT cap has been met in this very construction.

### Recovering the bit

Apply 1 to this OR. To halve the number of copies let $H$ be the vote on one half, so the current answer is $`H(x)\lor H(y)`$. Let $G$ be the positive input to the first remaining NOT. Write $`Z(x,y,e)`$ for the rest of the computation when **all** uses of its output receive $e$.

* If $`H(x_0)=0`$ and $`G(x_0,0)=1`$ for some $`x_0`$, fixing the first half there forces the NOT output low for every second half. This leaves $`H(y)`$.
* Otherwise $`G(x,0)\le H(x)`$. Recover $`H(x)`$ as $`G(x,0)\lor Z(x,0,1)`$. When the first disjunct is zero the substitution is correct. When it is one the desired output is already one.

The residual circuit may use its substituted wire in any fashion. This is the halving argument of [Cruz, TR26-361](https://eccc.weizmann.ac.il/report/2026/361/). At each step at most one binary gate is added and one NOT removed. If no NOT remains, fixing one side low suffices. Keep the actual wire for $G$, with no duplication of its cone. After $b$ halvings fix the switches. A bound $`O(M^P)`$ in 1 costs $`O(n^{(1+b_0)P}+b)`$ here, taking $`P\ge1`$.

Let $`l=\lfloor\log_2 d\rfloor\le L+1`$. Then $`L_M=b+l`$. Require also

```math
1+b_0\ge 2^{\max(0,1+c-c_0)}.
```

This gives $`r_M=\lfloor\log_2 L_M\rfloor\ge r+\max(0,1+c-c_0)`$. For all sufficiently large $n$ the recovered NOT count is at most

```math
\max(0,L_M-r_M-c_0-b)=\max(0,l-r_M-c_0)\le L-r-c.
```

Both demands on $`b_0`$ precede the length. Each large $n$ has its own valid $M$ beyond the onset in 1. The use of disjoint copies is crucial here. Mere padding would leave the extra $b$ on the right-hand budget. This proves 3.

## From exact computation to one shared NOT

Take a circuit of size $s$ with at most $`p=p_c`$ NOTs. Write $`B=2^p`$. In topological order read the inputs to the NOTs as a binary word $v$ with the first most significant. Pad to $p$ positions by leading zeros. Append the answer $f$, obtaining $`u=2v+f`$. Every fixed cut of $u$ has a positive implementation.

Indeed fix all preceding outcomes. The next test $G$ is positive because the preceding NOT outputs have become constants. This holds for the final output test too. At a binary fork with half-span $b$, a cut at $`j\le b`$ is $G$ OR the lower child's cut at $j$. A cut at $`j\gt b`$ is $G$ AND the upper child's cut at $`j-b`$. At a leaf use constants. The comparison descends only one path. Even recomputing a circuit of size $s$ for every test costs $`O((p+1)(s+1))`$ per cut. Equivalently instantiate all NOT outputs on this path at once, taking each guard from that one frozen DAG. Prefix dependence makes these the same tests. Actual attainment of the comparison word is unnecessary.

**Independent tape.** Read $`p+2`$ uncomplemented fair bits as an unsigned integer $`z\in[0,4B-1]`$. Accept on

```math
\neg[z+2v\ge2B-1]\ \lor\ [z+2(v+f)\ge4B].
```

Comparisons to a constant on the binary tape are positive. Split on the most significant bit and recurse on only the required branch as above. For a sum with $v$ or $`v+f`$, OR the terms that test the data quantity against each possible integer lower bound and the tape against the remaining offset. Use even cuts of $u$ for $v$ and odd cuts for $`v+f`$, with constants outside the range. This costs $`O(B(p+1)(s+1))`$ gates with one NOT in total. The prefix has length $`2B-1-2v`$ and the suffix has length $`2(v+f)`$. They are disjoint because their lengths sum to $`2B-1+2f\le4B`$. There are exactly $`2B+1`$ successes for either answer. Signed advantage is $`1/(2B)\gt 2^{c-2}\beta`$. Taking $`2^{c-2}\ge C`$ proves 4 with $`L-r+2-c`$ bits.

**Pinned shorter tape.** I separately checked [the switch](https://github.com/amcnamara/research-complexity/blob/36e454eadc45980861efc7439745d05f1ac1a491/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-advantage/calibration.md#exact-to-internal) with $`H=2B`$, $`e=B-1`$ and $`w=2`$. Here $`U=2v+z`$ with $`0\le z\lt H`$. Accept when

```math
[U+2f\ge 2H-e]\lor([U+2f\ge H-e]\land\neg[U\ge H]).
```

Since $`0\le U\lt2H`$, for $`U\ge H`$ the first comparison is the desired comparison after subtracting $H$. For $`U\lt H`$ the first comparison cannot accept because $`2\le H-e`$. The residue of $U$ visits each position once. Hence there are $e$ errors on each word and advantage $`1/B`$. The two positive comparisons use $`v+f`$ and the shared guard uses $v$. This verifies the pinned $`p+1`$ tape count. It proves $`3\Rightarrow4`$ with $`2^{c-1}\ge C`$, and gives $`1\Rightarrow2`$ with $`\lambda=2^{c_0-1}`$ by freezing. For either construction freezing means replacing each tape input by its bit under an independent uniform choice of the whole string. The law is finite, fixed before the data, and the maximum size already meets the polynomial bound. This also verifies $`4\Rightarrow2`$.

## Checking the pinned direct transfer

The [direct route](https://github.com/amcnamara/research-complexity/blob/36e454eadc45980861efc7439745d05f1ac1a491/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-advantage/universal.md#transferring-the-advantage-directly) from 2 to 3 avoids the detour through 1. I checked it with the following separate accounting, using fresh notation.

1. **Source.** For the required length $m$ take $`N=m^b`$ for a fixed integer $`b\ge2`$ and $`T=\lfloor2^{L-k-1}/m\rfloor`$, with $L$ computed at $N$. Then $`N/2^{k+3}\lt Tm\le N/2`$ eventually. The lower bound uses the loss of less than $m$ when rounding. In addition to the OR of $T$ private copies, OR in the AND of a fresh bit with the OR of all other variables. Turning it on exposes each other variable with the rest zero. A spare bit with the ballots all low makes the fresh bit essential. Restriction recovers the vote.

   For each ballot the rank is its weight. An even cut is a threshold. An odd cut uses a one-layer circuit, masked below and forced high above. All missing literals at one weight use two prefix and suffix tables of quadratic cost and $`O(m)`$ splits per position. The even and odd arrays over the ballots contain respectively $S$ and $`S+Y`$ ones, for total weight $S$ and total positive ballots $Y$. After separate sorts, the bit at threshold $`j+1`$ of the latter recovers the OR at $`S=j`$. Invert the $`Tm`$ nested thresholds for $S$ by the folding construction, padding with zeros if needed, and select the correct interval. This fits $`L-k`$ NOTs since $`Tm+1\le2^{L-k}`$. The masks add linear cost. This also implements the parent's bisection bound, which uses one shared complement per depth because only one node is active. Total size is $`O(Tm(m^A+m^2)+Tm\log^2(2Tm)+N)`$, within $`N^a`$ for $`1+\max(A,2)/b\lt a`$.

2. **A law for the vote.** With $`\gamma=\lambda\beta`$ and mean size at most $s$, fix the guard and spare bits low. Take $`J=\lceil16(N+1)/\gamma^2\rceil`$ independent samples. At each word empirical success below $`1/2+\gamma/4`$ requires a downward deviation of at least $`\gamma/4`$. [Hoeffding's bounded sum inequality](https://doi.org/10.1080/01621459.1963.10500830) and a union bound give failure at most $`2^N\exp(-J\gamma^2/8)\lt1/4`$. Total size exceeding $`4J(s+1)`$ has probability at most $`1/4`$ by Markov. The events need no mutual independence. Fix one successful list. Only the empirical margin $`W/J\ge\gamma/2`$ is needed here, with $`W=J-2E`$ for maximum errors $E$. In the separate direct conversion to 1 the pin chooses $`2^{c+1}\le\lambda/2`$, so $`1/K_c\lt\gamma/2`$. Its slack is inverse polynomial there.

3. **Cuts.** Let $V$ count true guard inputs and $Y$ count outputs. For a draw with guard $u$ and frozen answers $`a\ge b`$ as above, $`u\lor a`$ and $`u\land b`$ sum to $`u+y`$. Thus $V$ and $`V+Y`$ have positive threshold tables. For rank $`\lfloor V/W\rfloor`$, the odd cut at $`2j+1`$ below the next boundary requires $`V\ge jW`$ and $`V+Y\ge(j+1)W+E`$. In that cell a zero has $`Y\le E`$ and misses by at least one. A one has $`Y\ge E+W`$ and can hit with equality. At or above the next boundary accept unconditionally. The even cuts are thresholds of $V$. This gives width at most $`J/W\le2/\gamma`$ at positive size cap $`P=O(J(s+1)+J^2)`$ per cut.

4. **Extraction and decoding.** For a bit $g$, let $`w_P(g)`$ denote the least maximum rank whose even and odd cuts each admit a positive circuit of size at most $P$. [Fathi, Theorem 9, pp. 9–10](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=9) lower bounds the width of a disjoint quota vote by the sum of the widths at the **same** cut cap. Here the quota is one. Nonconstant increasing bits preserve zero and one. Apply it only after fixing the guard and spares. I also checked precisely this case without taking a general quota theorem as a premise.

   Split off the first ballot $g$ from the remaining OR $h$. Given any rank $R$ of maximum $d$ for the joint OR, fix the second block low at $z$. Choose a rejection $a$ of $g$ with $`q=R(a,z)`$ maximal among rejections. For $g$ use the clipped rank $`\min(R(x,z),q)`$. Its cuts up through $`2q+1`$ agree with the old restricted cuts, since all larger original ranks have answer one. Higher cuts are constant zero. For $h$ fix the first block at $a$ and use $`R(a,y)-q`$. This is nonnegative because the even cuts of $R$ are increasing and $`z\le y`$. Each new cut is the original restricted cut shifted by $`2q`$. The ranks cost no extra gates per cut and have maxima bounded by $q$ and $`d-q`$, respectively. Thus the widths sum to at most $d$. Induct on the number of copies, always with the same cap $P$. This proves $`Tw_P(g)\le2/\gamma`$. In particular

```math
w_P(g)\le \frac{2^{k+4}m}{N\gamma}
\le\frac{2^{k+4}m}{\lambda b\log_2 m}
\lt\frac{m}{2^{c+1}\log_2 m}
\lt K_c(m)
```

when also $`b\gt 2^{k+5+c}/\lambda`$. Integer width plus one fits the prescribed number of records. Invert the nested even cuts and decode with the odd cuts at cost $`O((w_P(g)+1)(P+1))`$. For $`s\le N^D`$ this is at most $`O(m^{1+b\max(D+3,6)})`$ since $`J=O(N^3)`$. Constants need no reduction. Every sufficiently large $m$ occurs and every fixed choice was made before $m$. This verifies the direct implication, including the required special case of the width theorem.

## Dependencies, verification and limits

**The essential hypothesis.** The increase in exponent and change of margin need the guarantee on the enlarged ORs in the proof. They need it at every length used by the construction, with a common bound. A law on just the original target does not supply this premise. The per-draw NOT cap supplies the positive count representation, and input independence supplies a common distribution for averaging. No sparse host, hardness premise or uniform conversion is used.

**Prior comparisons.** I checked [Kardeş v1, Lemma 5.1 and Theorem 5.2, p. 10](https://arxiv.org/pdf/2612.00464v1#page=10) on fixed width and fixed savings, and the [single-output reduction of Cruz](https://eccc.weizmann.ac.il/report/2026/361/download/#page=1). The source construction above proves the needed fixed width by counting zero-coordinate deletions. The reduction here stops at a specified residual budget. The [earlier margin review](https://github.com/amcnamara/research-complexity/blob/3556959265758eadf9f1b580efc1b26075629f50/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-margins/review.md) concerns a single family. [Fathi v1, Lemma 7 and Proposition 11, pp. 8–11](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=9) give transcript cuts and rank addition. I used the locally indexed text for the statements and checked the relevant gate costs above. The parent's direct route cites the quota theorem and uses bounded sum concentration. The restriction proof here supplies the OR case of the former. The alternative proof supplies its own halving, layer, joint inversion, and averaging arguments.

I compared the program and historical index, public full text, semantic results and academic records for transcript cuts, inversion complexity, disjoint replication and weak advantage. The local S2AG snapshot is dated 10 November 2026, with arXiv metadata through 25 December and Crossref-to-arXiv links through July. The Kardeş preprint and Fathi DOI lacked resolved S2AG citation records in those checks. I did not establish priority.

**Formal coverage.** The integrated replay checks 29 new declarations and four from the pinned [grid file](https://github.com/amcnamara/research-complexity/blob/36e454eadc45980861efc7439745d05f1ac1a491/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-advantage/Grid.lean). All printed axiom sets are contained in `propext`, `Classical.choice` and `Quot.sound`.

| File | What Lean verifies |
| --- | --- |
| [Mean.lean](Mean.lean) | `Law.extract` gives a single list, the normalized cost bound and the strict success count at all words from the stated mean and pointwise inequalities, including real-weight selection and the power estimates. |
| [Grid.lean](Grid.lean) | The vote identity, both directions of the integer decision, folding a nested list and reversing a comparator. |
| [Copies.lean](Copies.lean) | The first-NOT halving dichotomy, extension given the three deletion counts, joint wire bound and residual margin arithmetic given the floor inequalities. |
| [Tape.lean](Tape.lean) | Ordered query trees give increasing cuts with correct semantics. The two intervals on the longer tape give the claimed number of successes for every valid transcript. |
| [Direct.lean](Direct.lean) | Width splitting at the maximum rejecting rank given the restricted cuts, a maximizing rejection and the lower bound on ranks after fixing it. For the shorter tape it proves the residue bijection, the switch test and both error lengths. |
| Parent grid | `Grid.transfer` gives the strict integer bound given the quota and margin inequalities. The three other declarations check numerical grid properties and do not enlarge this verdict. |

The mappings from DAGs to these data, the gate constructions and charges, the derivation of the deletion counts, the translation of the switch to gates, the parent's sampling calculation, the application of the split at each step, and parameter growth remain hand arguments. There is no end-to-end formalization of the equivalence.

**Adverse cases.** [Gate tests](gates.py) exercised 360 circuits on 113,400 data and tape assignments, including repeated and unreachable outcomes. The integer grid passed 17,910 decisions, including 470 at the positive threshold and 410 at the last negative-count endpoint. The joint inverter passed all 65,535 assignments across list lengths zero through fifteen.

[Independent controls](controls.py) checked 1,398,080 words of the pinned shorter switch, including 4,064 wrap boundaries, and 213,280 empirical odd cuts. The layer recurrence passed 1,927,110 checks through four inputs with arbitrary increasing starting circuits correct on the first layer. In 167,111 instances the preceding circuit gave the wrong answer on a newly tested word. The length control checked 8,024 signed-margin cases and 2,002 source bounds. Halving the chosen band width would fail the wire budget in 1,502 of these tests.

For a cost control on four data bits, use four three-way ANDs with different inputs omitted, of equal probability conditional on a cheap draw. With probability $`2^{-130}`$ take a correct four-way AND inflated to $`2^{130}+3`$ gates. The mean stays below four although the rare draw alone exceeds the selected list's entire budget. The potential bounds and a feasible list of length 6,144 were checked exactly. These are finite controls, separate from the all-length proof.

**Replay** from the repository root with Python 3.10 or later and Lean 4.19.0. [check.py](check.py) verifies the bytes used from the parent and runs the gate, arithmetic and Lean checks. It uses trust zero, warnings as errors and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` in the built project `../math` or `MATHLIB_PROJECT`.

```sh
python3 -B programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-advantage/check.py
```
