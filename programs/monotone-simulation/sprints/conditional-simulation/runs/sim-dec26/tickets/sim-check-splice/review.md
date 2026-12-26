# One copy of the binary gates per addressed comparison

**Confirmed under the stated hypotheses.** The variable-address test costs at most $`S+40(K+d)`$ beyond the supplied wires. Its inverse has the claimed ordered NOT inputs. The K3 construction meets both the size and integer NOT bounds at the matched lengths. A useful simplification emerged in the check. At the first erroneous substitution, the true and altered ranks both lie strictly on the correct side. The backward majority pass in [the pinned proof, (5)](https://github.com/amcnamara/research-complexity/blob/fc76f87beb67becb79a098dd13a2f02f6ce22b98/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-address/splice.md) can be omitted.

I checked `sim-synth-address` at `fc76f87beb67becb79a098dd13a2f02f6ce22b98`, including its [K3 assembly](https://github.com/amcnamara/research-complexity/blob/fc76f87beb67becb79a098dd13a2f02f6ce22b98/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-address/result.md) and [result record](https://github.com/amcnamara/research-complexity/blob/fc76f87beb67becb79a098dd13a2f02f6ce22b98/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/results/sim-synth-address.json). All nine digests matched. This verdict concerns only the three assigned upper bounds. It excludes the restricted access results, lower bounds and comparisons of relative size.

**Independence.** The [frozen test and exposure](../../results/sim-check-splice.json) preceded disclosure. I had substantial exposure to the ingredients through earlier reviews of intervals, transfer, layers and masks, including transcript cuts and the small-seed argument. This review began with the statement alone. The adverse test was to force either a negative address wire or repeated source gates, then to look for a hidden table or auxiliary-length cost. I tested a second carry calculation and terminal circuit alongside the pinned construction.

## What the comparator can observe

Use exact nonuniform DAGs of arbitrary depth. Binary AND and OR and unary NOT each cost one, including input negations. Constants, wires and fan-out are free. A positive circuit uses zero NOTs. Logs are binary except $`\ln`$.

Take a size $S$ source with answer $f$ and $q$ NOTs. Read their inputs in topological order as the integer $h$, most significant first, without compressing gaps. A separate positive DAG of size $T$ supplies $`U_i=[r\ge i]`$ and arbitrary pairs $`P_i,Q_i`$ for $`0\le i\lt K`$, with $`0\le r\lt K`$. Define

```math
F=\mathrm{Maj}_3(P_r,Q_r,f),\quad
d=\lceil\log(K+2^q-1)\rceil,\quad
W=2^d-1-\ell .
```

Supply only the $d$ bits of $W$ and the bit $e$ as extra inputs. The answer required on the whole cube is $`[2(r+h)+F\ge 2\ell+1-e]`$. In particular an address above the attainable range must give zero.

**First error.** Copy the binary gates once. When reaching the NOT at weight $`2^j`$, its input $`p_j`$ under earlier substitutions is available. Write $`A_j=\sum_{a\gt j}2^a p_a`$. At every consumer replace the output by

```math
z_j=[r+W+A_j+2^j\ge2^d]=[r+A_j+2^j\gt\ell].
\qquad (1)
```

Let $`H=\sum_j2^jp_j`$ and $g$ be the resulting answer. Until the first mistake, all earlier replacements give the actual NOT outputs. At the mistake the true and altered input words agree **through** bit $j$. The wrong replacement has $`p_j=z_j`$.

* If both are one, both totals $`r+h,r+H`$ are at least $`r+A_j+2^j\gt\ell`$.
* If both are zero, both totals are at most $`r+A_j+2^j-1\lt\ell`$.

Thus both strict signs survive arbitrary later behavior. A tie in either computation forces the entire true history and $`g=f`$. This is stronger than the condition needed for the backward pass. That pass is also correct, since the earliest error overwrites its suffix and every earlier majority has complementary first arguments.

**Terminal.** Take $`D(i)=[W+H+i\ge2^d]`$ through index $K$. At the largest enabled index $r$, the tests $`D(r),D(r+1)`$ mean strict and weak comparison respectively. In the parent's (4), these give $C$ and $B$ after taking the two unions. Only the slot $r$ survives the weak guard at equality. As a separate implementation I used

```math
\bigvee_{i=0}^{K-1}
U_i\land\Big(D(i)\lor
  \big(D(i+1)\land(e\lor\mathrm{Maj}_3(P_i,Q_i,g))\big)\Big).
\qquad (2)
```

Below the cut all enabled terms vanish. Above it the strict term at $r$ suffices. At equality every lower index fails the weak test. This proves correctness even with independently wrong bits in every other slot.

## Finite arithmetic and gate inventory

At a column with $b$ bits left, let $c$ be the unary carry, $`0\le c\le N`$. Initially $`(b,c,N)=(d,r,K-1)`$. Write the remaining address as $`2V+w`$, with low bit $w$. Pad $H$ above the source by zeros since $`q\le d`$. Send the upper columns the unary representation of $`\lfloor(c+w)/2\rfloor`$, bounded by $`N'=\lceil N/2\rceil`$. For $`t=0,1`$ define

```math
C_t(i)=\left[\left\lfloor\frac{c+w+t}{2}\right\rfloor\ge i\right]
=[c\ge2i-t]\lor(w\land[c\ge2i-t-1]).
\qquad (3)
```

Set slot zero to one and out-of-range high slots to zero. Sending $`C_0`$ costs $`2N'`$ gates. All such rows can be made before reading any source gates.

On returning from the higher columns let $X$ be their altered word and $`E(i)=[V+X+i\ge2^{b-1}]`$ their demand row through $`N'+1`$. The base with no bits has row $`[i\ge1]`$. For a proposed next input bit $p$ use

```math
\begin{aligned}
a&=\lfloor k/2\rfloor,\qquad
v=\begin{cases}w\land p& k\text{ even},\\[0pt]w\lor p& k\text{ odd},\end{cases}\\[0pt]
D^p(k)&=E(a)\lor(v\land E(a+1))\\[0pt]
&=[2V+w+2X+p+k\ge2^b].
\end{aligned}
\qquad (4)
```

Indeed $`a+v=\lfloor(k+w+p)/2\rfloor`$. For $`k\le N+1`$ even the larger index fits. Store $`D^p`$ for the actual incoming wire, using zero in padding positions, at cost $`3(N+2)`$. In the last row this gives the terminal $D$.

The replacement at a real position is $`D^1(c)`$. Each division in the ascent discarded a remainder below the next unit, so the threshold in (1), a multiple of that unit, is preserved. The pinned implementation takes the OR of $`[c\ge k]\land D^1(k)`$ through $N$. My replay instead uses

```math
E(0)\lor\bigvee_{i=1}^{N'+1}\big(C_1(i)\land E(i)\big).
\qquad (5)
```

This tests the quotient with the trial unit added **before** division. The last enabled index is $`\lfloor(c+w+1)/2\rfloor`$, giving exactly $`D^1(c)`$. The union in (5) uses at most two gates for each extra carry and two to combine it with its demand. The two implementations cost at most $`5(N+1)`$ and $`4(N'+1)\le5(N+1)`$ respectively. Neither reads the current or a later source input bit to compute the trial. Unwinding from high positions to low follows the given NOT order. Every intervening binary gate and every replaced output can serve all of its consumers.

Allow trials even in padding. The total arithmetic price is bounded by the recurrence

```math
C(0,N)=0,\qquad
C(b+1,N)=2N'+3(N+2)+5(N+1)+C(b,N')
\le18N+21(b+1).
```

Induction uses $`2N'\le N+1`$. The source adds $`S-q`$. The parent pays $`4q`$ for its fold, eight binary gates per slot including ORs from zero, and seven final gates. Formula (2) uses nine per slot including four for majority. Either total is at most $`S+40(K+d)`$ beyond $T$.

**Readout.** The total $`s=r+h`$ is below $`2^d`$. With $`e=1`$ ask for the known prefix of $s$ followed by one and then zeros. This returns its next bit. Feed that bit to a single NOT, retaining its output for the corresponding prefix wire of $W$. All remaining address wires are constants. The final query has $`W=2^d-1-s`$ and $`e=0`$, hence returns $F$. The ordered NOT inputs spell $s$ and the cost is at most

```math
T+(d+1)\big(S+40(K+d)\big)+d.
```

This permits $`q=0`$ or $`K=1`$. When $`d=0`$ both hold. The base row has entries zero and one, and only the final query is made.

## K3 at the specified lengths

Use [Kardeş v1, Section 3, Theorem 3.2 and (6)](https://arxiv.org/pdf/2612.00464v1#page=7) with $`\varepsilon=1`$. Keep every admissible seed choice fixed. With $`L=\log n`$, take $`w=\lfloor\sqrt{n/8}\rfloor`$, $`Q=\binom w2`$, $m$ the least prime at least $`L^2(\log L)^3`$, and

```math
j=\lfloor\log(Q/m)\rfloor,\qquad B=2(2^j-1),\qquad
D=\lfloor L/\log m\rfloor,\qquad K_0=\lceil Bm/D\rceil .
```

Here $D$ is the interval width. The two majority trees contain $B$ seed occurrences in total. The third root input is HALF-CLIQUE on the $Q$ labelled edges at threshold $`\lceil w/2\rceil`$. The remaining $`n-Bm-Q`$ bits stay ignored. Assume ordinary size at most $`n^A`$ for a fixed $A$ at **every sufficiently large length**. Use the given graph circuit of size $S$ with $q$ NOTs and $`2^q=O(n)`$ only at its matched lengths.

### Simultaneous seed cost

The [fixed seed definition](https://arxiv.org/pdf/2612.00464v1#page=6) gives an increasing function, false at zero, with witnesses of size at most $`k=\Theta(\sqrt m)`$. Here is why the ordinary price entering the interval bound is $`m^{O_A(1)}`$. As in [ROOT's restriction](https://github.com/amcnamara/research-complexity/blob/40ee8b94d0988157f75059c3344fc976b24ac424/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-restrictions/restrictions.md), verify a candidate polynomial's evaluations, distinct image size and containment in a Boolean mask dominated by the input. This needs polynomially many gates in $m$. Use one part of a consistency graph per local constraint, an accepting output constraint, a part for each mask bit, and an anchor. Vertices record satisfying local assignments. Join compatible vertices of different parts, gating each edge from the anchor to a mask-one choice by its corresponding data bit. A clique meeting every part is exactly an accepting witness.

For $p$ parts on $U$ vertices, add $`U-2p`$ universal vertices if nonnegative and $`2p-U`$ isolates otherwise. The resulting half threshold tests the old $p$-clique condition exactly. Its vertex count $`v=2\max(p,U-p)`$ grows and is polynomial in $m$. Restrict K3 at length $`8v^2`$ to that graph by setting the two other votes to opposite endpoints. Their seeds need only attain those endpoints. The graph verifier uses the **original** seed parameters. This use of the all-length hypothesis avoids paying $`n^A`$ for each seed.

Apply [the simultaneous short-witness estimate (1)](https://github.com/amcnamara/research-complexity/blob/647cfb257b1e233fb7c5604131acb93175eb324d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-margin/bands.md) with depth $`D-1`$. I had [previously checked that lemma](https://github.com/amcnamara/research-complexity/blob/fe6688bebaf823a245d48492a5da273d60beb975/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-masks/review.md). A direct estimate at this depth suffices. Put $`\lambda=\log m=\Theta(\log L)`$. Since $`m=\Theta(L^2(\log L)^3)`$,

```math
J=\lceil \mathrm e(k+1)\ln(2m)\rceil=\Theta(L\lambda^{5/2}),
\qquad D=\Theta(L/\lambda).
```

Eventually $`1\le D\le J/2`$. The logarithm of the number of mask sets is bounded by

```math
\log\sum_{a=0}^{D-1}\binom Ja
\le \log(D+1)+D\log(\mathrm e J/D)
=O(D\log\lambda)=o(L).
```

All remaining factors per seed are polynomial in $m$ for fixed $A$. Thus all starts at all $`B\le 2Q/m`$ occurrences cost at most $`n^{1+o(1)}`$. Positive weight thresholds by prefix counting add $`O(Bm^2)`$.

### Recovering every seed at the final address

For a seed answer $a$ at weight $t$ let $`s=\lfloor(\max(1,t)-1)/D\rfloor`$ and $`u=\lfloor(m-1)/D\rfloor`$. The even cuts $`[s\ge i]`$ for $`1\le i\le u`$ are $`[t\ge iD+1]`$. The odd cuts $`[2s+a\ge2i+1]`$ for $`0\le i\le u`$ are the clipped answers on $`[iD+1,(i+1)D]`$, truncated at $m$. This includes weight zero because its answer is zero.

Sort the $Bu$ even cuts in descending order, padding by zeros. They give $`U_i=[r\ge i]`$ for the sum $r$ of these seed ranks, with $`U_0=1`$ and $`K=Bu+1`$. The exact slot bound follows from $`B\gt0`$ and

```math
BuD\le B(m-1)\lt Bm\le K_0D,\qquad
K\le K_0,\qquad
d\le\lceil\log(2^q+\lceil Bm/D\rceil-1)\rceil .
```

This retains the strict inequality even when $D$ divides $m$. [Batcher's bitonic sort](https://doi.org/10.1145/1468075.1468121) needs $`O(K\log^2(K+1))`$ binary gates since each merge uses logarithmically many linear rounds of max and min. Retain the comparator inputs.

All $d$ prefix queries can use constant branch pairs because $`e=1`$. In the last query the recovered address forces $`H=h`$ and $`g=f`$. Before forming any branch vote the terminal demand row already contains

```math
[W+H+i\ge2^d]=[i\gt r]=\neg U_i,\qquad 1\le i\lt K .
```

Append ones for the padded positions. For a comparator on $x,y$ with outputs $`a=x\lor y`$ and $`b=x\land y`$, recover $`\neg x=\neg a\lor(y\land\neg b)`$ and symmetrically $`\neg y`$. Reversing all comparator steps uses four positive gates per pair. For each seed take the OR of its odd cuts at $i$ masked by the recovered complement of $`[s\ge i+1]`$, with final mask one. Smaller indices are blocked by the mask and larger indices by the odd cut. This recovers every answer together. Evaluate the original trees once and fan their two outputs to the terminal slots. This order shows why no cycle or table indexed jointly by seed and total rank is needed.

Beyond the seed and weight tables the cost is at most

```math
(d+1)\big(S+40(K+d)\big)+d+
O\big(K\log^2(K+1)+B\big).
```

There are $`B(u+1)=Bu+B`$ local slots, and all routing and tree costs fit the last term. With $`K=O(n)`$ and $`d=O(L)`$ this gives **total size** $`O((S+1)L)+n^{1+o(1)}`$ with the claimed NOT cap. The seed charge and forward sort are shared throughout. Only the final query uses the reverse network.

## Verification and scope

From the repository root run

```sh
p=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-splice
python3 -B "$p/replay.py"
(cd lean && for file in Unwind Carry; do
  ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$p/$file.lean" || exit 1
done)
node graph/github_math.cjs "$p/review.md"
```

* [Unwind.lean](Unwind.lean) models an arbitrary causal source at fixed data by the wire seen after a history of replacement outputs. It proves agreement or two equal strict signs, (2) with an arbitrary slot vote, the ordered transcript and final address under the even-cut contract, the arithmetic cost recurrence, both budgets and strict integer rounding.
* [Carry.lean](Carry.lean) proves the low quotient, both trials and the complete family of bounded row identities by induction, for any supplied and altered words. The nine axiom reports across both files on Lean 4.19.0 use only `propext`, `Classical.choice` and `Quot.sound`. Translating a shared DAG into the causal model, scheduling and charging actual gates, sorting and the K3 asymptotics are hand arguments.
* [Independent replay](replay.py) evaluates binary gates on packed truth tables. For $`0\le q\le4`$ and $`1\le K\le5`$ it covers free transcript inputs and every sequence of AND or OR choices in the tested dependent chain, including fan-out. All $`2K`$ branch bits vary independently. Across 180 parameter sets, 256,776,160 addressed rows and 4,740,768 signed readouts passed. Checks include both signs, equality output, the complete NOT word and gate counts. Another 5,186,664 rows in 20 synthetic tree cases checked sorting, padding, reverse masks and final assembly above the supplied tables.
* I replayed the pinned [comparison checks](https://github.com/amcnamara/research-complexity/blob/fc76f87beb67becb79a098dd13a2f02f6ce22b98/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-address/splice.py) for `free` and `cascade` through four NOTs at $`K\in\{1,2,3,4,5,9\}`$, [merge checks](https://github.com/amcnamara/research-complexity/blob/fc76f87beb67becb79a098dd13a2f02f6ce22b98/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-address/merge.py) and [five Lean declarations](https://github.com/amcnamara/research-complexity/blob/fc76f87beb67becb79a098dd13a2f02f6ce22b98/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-address/Splice.lean). The runs matched 1,478,480 queries, 42,600 readouts, 17,864 merged rows and 96,480 rounding cases. The separate hidden-interface experiment was excluded. Finite tests do not establish the general theorem.

### Relation to previous results

[Nunley, Section 11](https://hexagonmath.org/pdf/2612.04373v1#page=18) and [Fathi v1, Lemma 7](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8) treat fixed transcript cuts. Fathi gives polynomial rank addition in [Proposition 11](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=11) and recovers the bits with gaps in [Section 23](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=31). The low carry is a specialization of [Beimel and Weinreb, Section 2](https://www.cs.bgu.ac.il/~beimel/Papers/monoIPL.pdf#page=4). [GLOBAL's address inverse](https://github.com/amcnamara/research-complexity/blob/71b866ef57964fd83517c1373d40da46d361d282/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/address.md) accounts for the $`d+1`$ queries. [GLOBAL's sum, (5)–(7)](https://github.com/amcnamara/research-complexity/blob/a198d84b73b830537497bfac770d9605355f4ada/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/sum.md) already uses opposed tests and the reverse sort.

At the [ROOT cap](https://github.com/amcnamara/research-complexity/blob/40ee8b94d0988157f75059c3344fc976b24ac424/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-restrictions/transfer.md), [GLOBAL (6)](https://github.com/amcnamara/research-complexity/blob/e2cb00848c107b77aa7779027dfb5d8b8e990921/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/result.md) charged $`O((S+1)L^2)+n^{3/2+o(1)}`$. The pinned contribution uses the actual incoming wires in a single pass per query and pays for the short-witness tables once. Removing the backward pass and moving the trial unit to the low quotient are independent checks of that price. Priority remains open.

On 26 December 2026 I checked the programs index, broader lexical and semantic searches, Lean hits and academic metadata for transcript cuts, inversion complexity, monotone thresholds and sorting. Some local vectors were stale. Coverage included S2AG CS v2 dated 10 November 2026, citing years from 2020, Crossref to arXiv through July and arXiv updates through 25 December. Citation and reference queries included both [conference](https://doi.org/10.1109/CCC.2005.12) and [journal](https://doi.org/10.1016/j.ipl.2005.09.008) identifiers for the carry paper, Batcher, both Kardeş identifiers and Fathi's version and concept identifiers. Local reference coverage was sparse and the recent works lacked resolved S2AG IDs. OpenAlex listed five citing records for [Kardeş](https://api.openalex.org/works/W7242030351) and zero for [Fathi](https://api.openalex.org/works/W7254190665). The Nunley locator is on Hexagon.

**Decision for `reuse`.** Use the price with a supplied native graph DAG and the stated ordinary premise. This resolves the cost of that assembly. It leaves open how to obtain a native circuit meeting a smaller assigned NOT budget and whether different addressed calls can share the same binary gates.
