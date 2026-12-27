# CHECK of the inverse-power gain for all raw pairs

**Confirmed.** Fix any $`c\gt0`$ and $`k\ge2`$. The following are equivalent in the assigned model.

1. A single polynomial in $`N+B+1`$ bounds the positive size of every increasing answer $`f(x)=H(x,\neg G(x))`$ on the full cube.
2. At every sufficiently large length, every such source admits a common law of positive vectors on its raw inputs. One polynomial in $`N+B+1`$ bounds the expected joint binary size. For each pivot and each unordered pair of distinct raw positions, simultaneous replacement by the complements of the two original signals preserves the supplied guard with probability at least

```math
b_N+cN^{-k},\qquad b_N=\frac12+\frac{\lfloor N^2/4\rfloor}{N(N-1)}.
```

Both statements allow exact nonuniform DAGs of unrestricted depth with arbitrary redesign. The source pays for $B$ joint binary AND or OR gates and one unary NOT including any input negation. Positive circuits have no NOT. Charge each physical gate once. Constants, inputs, wires and fan-out are free. The law may depend on the source but must precede both the input and the tested pair. Its support and maximum price are unrestricted.

This is a verdict on the two implications at [the assigned pin](https://github.com/amcnamara/research-complexity/blob/57c0d05c9cb1321c177bc565ddd29b4af20d4320/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-counted-inputs/deletion.md), with no assertion that either universal bound holds. For the reuse obligation the missing step is to achieve the positive gain for all sources at polynomial mean price, or exclude such laws on a suitable sequence. A different margin, restricted support, a claim about later extensions and priority are outside this verdict.

## Scope and exposure

The first test and previous exposure were frozen at 00:45:47 UTC on 27 December 2026, before the source assignment in the [supervisor record](https://github.com/amcnamara/research-complexity/blob/77469559ec350e727812844e7f4d445a8af7c65a/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/reports/2026-12-27-004346-balance.md#L3). I pinned `sn-counted-inputs` at `57c0d05c9cb1321c177bc565ddd29b4af20d4320` at 00:54:14 UTC. Its seven files at that revision contain the argument and checks. There was no result JSON at that pin. I used the pinned bytes.

I had reviewed `sn-check-pairs`, `sn-check-adjacent`, `sn-check-signed`, `sn-check-three`, `sn-check-one-pair`, `sn-check-cells`, `sn-check-six` and `sn-check-code`. I knew the pivot condition, the strict-success comparison, deterministic pair rules and related summaries about randomized preservation. I revisited my earlier four-position proof after freezing. I had no recollection of a proof of this exact gain. The broadcast, balanced rule, lost-coordinate calculation and small-cube checks in [the test record](checks.md) precede reading this proof. The second-moment argument there uses the disclosed projection construction.

## Implication from positive size

Broadcast the same positive circuit for $f$ to all positions. On a pivot the guard and answer are opposite. Replacing two bits by the guard value cannot change an increasing guard. This gives a point mass of the original positive price, with success one. For fixed $c,k$ the required probability is below one eventually. [Pair.lean](Pair.lean) checks this step. The balanced rule in [the test record](checks.md) also explains why the precise excess over $`b_N`$ matters.

## Implication from the vector law

Start from an arbitrary seed with $n$ inputs and $B$ binary gates. Denote its two positive cofactors by $`A=H(\cdot,0)`$ and $`D=H(\cdot,1)`$. A pivot means $`A=0,D=1`$. The output there is $`1-G`$. A single positive bit correct there may be shared at all uses of the original complemented wire. At every other word the two cofactors agree.

### Testing data and marker positions too

I checked [the lift (1)–(6)](https://github.com/amcnamara/research-complexity/blob/57c0d05c9cb1321c177bc565ddd29b4af20d4320/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-counted-inputs/projections.md) with the following quantifier order. Choose a single enlarged source before drawing any vectors. Its raw coordinates range over all $N$ positions. There is no pair selector input.

* For each pair and each disjoint label of size $`\ell`$, the wiring needs a set containing the pair and avoiding the label. The pinned count $`t=\lceil 8\ell^2(\ell+2)\ln N\rceil`$ suffices. With inclusion probability $`1/\ell`$ the chance of satisfying a given requirement in one row is at least $`1/(4\ell^2)`$. The union bound over at most $`N^{\ell+2}`$ requirements is at most $`N^{-(\ell+2)}`$. A forbidden pair may itself be enlarged to an $`\ell`$-set disjoint from the pair to include.
* Decode $n$ data and $`2t`$ marker bits on disjoint squares of side $`h\gt\ell`$ by OR of row ANDs. For a pair $e$ write $`E_e`$ for rows of the separating family containing it and $`I_X`$ for rows hitting a label $X$. With marker outputs $p,q$, the positive bit $K$ asks for some present pair with all its $`E_e`$ first markers on. The positive bit $L$ asks that every absent pair have some second marker on in its $`E_e`$.
* With data decoded as $x$, the guard $`K\lor(G(x)\land L)`$ and continuation $`A(x)\lor K\lor(D(x)\land L\land z)`$ give $`A(x)\lor K\lor(f(x)\land L)`$ after substituting the complemented guard for $z$. The identity holds even on arbitrary malformed squares. Thus the new answer increases everywhere. Decoder cost is at most $N$. Separately retaining the guard with one cofactor and copying the other costs at most $`2B`$. Each of $`K,L`$ costs at most $`\binom N2(t+2)`$ gates including the final reduction. The remaining six binary gates and one NOT give the claimed price.

On a positive request start with the label $X$ present and pair $e$ absent. Desired marker sets are $`E_e,\overline{I_X}`$. Fill one random row avoiding $e$ in each square needing a one. On a negative request start with label $C$ absent and pair $d$ present. Desired sets are $`I_C,\overline{E_d}`$. Clear one random cell outside $d$ per row of each square needing a zero. In either direction $`h\gt\ell`$ prevents the label alone from spoiling the required decoded value. Choose the row or cells even when unused. In each data square the resulting coordinate is constant or copies the corresponding uncomplemented seed bit. The choices are independent of the seed.

Both words have $`K=0,L=1`$. On the positive word present pairs miss $e$ and absent pairs miss $X$. On the negative word present pairs miss $C$ and absent pairs miss $d$. Separation gives the required disabled first marker and enabled second marker, respectively. Thus every seed pivot projects to pivots of the same source. Inserting $e$ on the positive word forces $K$ by persistence of its first markers. Deleting $d$ on the negative word kills $L$ by persistence of its zero second markers and cannot turn on $K$. These implications hold **even if the changed pair alters the decoded data**.

### Order and coverage

For pairs $`\{i,j\}`$ and $`\{i,k\}`$ with distinct indices, impose $`k\in X`$ and $`j\in C`$. The marker sets are ordered by $`E_{\{i,j\}}\subseteq I_C`$ and $`E_{\{i,k\}}\subseteq I_X`$. At a fixed seed word, fix an entire realization of one projection and sample the other with its required inclusion. The possible failure of raw order is bounded by

```math
\rho=\frac{(\ell-1)(\ell+N/h)}{N-3}+\frac{\ell}{h-2}.
```

The first term counts collisions of the free label positions with the fixed sparse side, using the complement when that side is high. The required label position is protected by the other pair. At most $`\ell+N/h`$ positions are sparse because every square contributes at most $h$ extra ones or zeros. For the second term, in a square with a new full row the fixed upper bit must decode to one. Only the fixed label can remove a cell there. Dually a square receiving new zeros must have lower decoded value zero, so only the fixed lower label can supply a one there. Each such collision costs at most $`1/(h-2)`$. This proves both conditional estimates, including when the fixed side is chosen for having a particular signal. No condition is placed on the fresh signal.

For fixed seed and vector let $`R_+`$ be the probability of a one signal at either endpoint on a positive projection, $`R_-`$ the probability of a zero signal at either endpoint on a negative projection. I checked [the count (7)–(10)](https://github.com/amcnamara/research-complexity/blob/57c0d05c9cb1321c177bc565ddd29b4af20d4320/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-counted-inputs/coverage.md) as follows.

1. For a fixed position, each opposite partner with mark probability above $`\tau=e^{-\ell/256}`$ witnesses all but at most $`N/128`$ partners, using the avoidance probability for a uniform label without replacement. For $`s\gt0`$ such opposite partners, at most $`N/64`$ partners can have fewer than $`s/2`$ witnesses, by counting missing incidences.
2. Select the capped subset in (9) before the fresh sample. With $u$ the expected number of selected positions included, $`u\le9`$. Missing all costs at most $`e^{-u}`$. A mark with some inclusion costs at most $`u\rho`$ by the fixed-side estimate. The same argument applies after interchanging signs. For $`\rho\le1/2048`$ this forces a missing fraction at least $`\min(u,1)/2`$. If $`s\gt N/64`$ and $`\ell\ge1280`$, each well-witnessed partner has $`u\ge8`$, so the mark probability there is below $`1/128`$. Otherwise the opposite weight is bounded by $`s+N\tau\le N/32`$, including $`s=0`$.
3. In any set of at least $`N/4`$ partners, at least $`15N/64`$ are well witnessed. The missing weight is at least $`(15N/128)\min(\ell s/(2N),1)\ge\min(s,N/32)`$. Thus a minority of weight at most $`N/32`$ is paid by missing marks up to $`N\tau`$ per position. Any cut has at most $`\lfloor N^2/4\rfloor`$ crossing pairs. For a part smaller than $`N/4`$, the bound $`3N^2/16+N^2/32`$ still fits under that floor. The total possible overcount is $`N^2\tau`$ in signed-pair units.

Consequently $`(R_++R_-)/2\le b_N+N\tau/(N-1)`$. My [second proof](checks.md#using-all-witnesses-at-once) uses all witnessing partners together. Its adverse control shows why the unconditional probability of order failure alone would be insufficient.

### Extracting one common positive circuit

Apply the law to the enlarged source. Independently draw a fair sign, a uniform pair, a uniform label outside it and projection coins. Output the OR of the two low signals for the positive sign and the AND of the two high signals for the negative sign. The cost beyond one vector is at most one gate. Fixing a seed pivot and averaging gives probability of output one

```math
(1+\mathbb E R_+-\mathbb E R_-)/2.
```

On a true pivot, an uncovered positive request would insert both endpoints and change the guard. Thus $`\mathbb E R_+\ge b_N+cN^{-k}`$. On a false pivot the analogous deletion gives $`\mathbb E R_-\ge b_N+cN^{-k}`$. In either case the correct prediction probability is at least one half plus $`cN^{-k}-N\tau/(N-1)`$. The coverage bound applies before averaging over the vector. This is where using one law for both signs and every pair matters. Success need only hold separately on each test.

With $`\ell=\lceil256(k+2)\ln N\rceil`$ and $`h=16384\ell`$, the error $`\rho\le2\ell^2/N+4\ell/h`$ is eventually at most $`1/2048`$. The marker area is $`O_k(\log^6 N)`$ and the data area is $`O_k(n\log^2 N)`$. The near-linear choice (14) works by first choosing its leading constant and then a uniform floor for the remaining small lengths. A simpler check takes $`N=\max(N_0,(n+1)^2)`$, so $`n\le\sqrt N`$ and both areas together fit for all sufficiently large $`N_0`$. Include the starting length of the hypothesis in this floor. Also $`\tau\le N^{-k-2}`$, giving advantage at least $`\gamma=c/(2N^k)`$ after enlarging the floor. The lifted gate price is at most $`2B+O_k(N^2\log^4 N)`$. This choice is uniform even when $B$ is large relative to $n$.

Take $`J=\lceil4(n+1)N^{2k}/c^2\rceil`$ independent draws of this predictor. At any one pivot write $`p\le1/2-\gamma`$ for its error probability. Each specific error pattern of weight at least half has probability at most $`(p(1-p))^{J/2}`$. Summing at most $`2^J`$ patterns gives $`(1-4\gamma^2)^{J/2}\le e^{-2J\gamma^2}`$, including ties. A union bound over all seed pivots costs at most $`2^n e^{-2(n+1)}\lt1/2`$. If $w$ bounds the expected vector size, Markov bounds the probability of total predictor price above $`2J(w+1)`$ by one half. The two bad events need no independence. Fix one list avoiding both. Rare expensive vectors and unbounded support cause no further charge.

For (15), pad with zeros to $`2^a`$ positions for $`a=\lceil\log_2 J\rceil`$, sort and read the strict majority rank of the original $J$ positions. A bitonic merge compares antipodal bits, sending smaller and larger bits to separate halves. On a cyclic interval of ones, either all smaller bits are zero or all larger bits are one, and the other half still has a cyclic interval. Recursing and joining oppositely sorted halves yields $`a(a+1)/2`$ layers. Each costs at most $`2^a`$ binary gates since each comparator uses AND and OR. Adding at most $B$ gates for the continuation, the total positive price is at most

```math
B+2J(w+1)+2^a a(a+1)/2.
```

This is one polynomial bound in $`n+B+1`$ for the fixed constants under the hypothesis. No step charges one copy per use of the old complemented wire.

## What was verified

At the pin [Raw.lean](https://github.com/amcnamara/research-complexity/blob/57c0d05c9cb1321c177bc565ddd29b4af20d4320/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-counted-inputs/Raw.lean) checks the guard identity, marker order, both starting conditions given separation and decoding, and the two necessary endpoint-mark statements. [Overlap.lean](https://github.com/amcnamara/research-complexity/blob/57c0d05c9cb1321c177bc565ddd29b4af20d4320/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-counted-inputs/Overlap.lean) checks square monotonicity and decoding given the label sparsity conditions, both collision implications and a finite union count for selected witnesses. These are eleven printed statements. The trust-zero Lean 4.19.0 replay with warnings as errors printed no axioms beyond `propext`, `Classical.choice` and `Quot.sound`.

[replay.py](https://github.com/amcnamara/research-complexity/blob/57c0d05c9cb1321c177bc565ddd29b4af20d4320/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-counted-inputs/replay.py) reproduced 40 image tests on 28,561 positions with 1,014 separating sets and 2,030 squares. Four forced changes affected the selected decoded blocks. [conditional.py](https://github.com/amcnamara/research-complexity/blob/57c0d05c9cb1321c177bc565ddd29b4af20d4320/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-counted-inputs/conditional.py) reproduced five triple placements on one square with both conditional failure rates at most $`3/11`$ against a bound of $`49/66`$, 45,050 witness counts and twelve integer parameter checks. The small square is a check of the conditional mechanism. It does not meet the asymptotic error requirement.

My [separate verification record](checks.md#verification) gives the exact hypotheses of the additional Lean lemmas, adverse examples and replay commands. Circuit prices, the probability estimates from the projection law, the passage from finite incidence sums to the full model, list selection and polynomial quantifiers remain hand arguments. No end-to-end formal circuit theorem is claimed.

To replay the source from the checkout root use

```sh
set -eo pipefail
r=57c0d05c9cb1321c177bc565ddd29b4af20d4320
s=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26
p=$s/tickets/sn-counted-inputs
export PATH="$HOME/.elan/bin:$PATH"
for file in Raw Overlap
do
  git show "$r:$p/$file.lean" | (cd lean && lean -t0 -DwarningAsError=true -j 2 --stdin)
done
for file in replay conditional
do
  git show "$r:$p/$file.py" | python3 -B -
done
```

## Dependencies and priority

The earlier [balanced choice](https://github.com/amcnamara/research-complexity/blob/49b3e588e7c0e8241f9cc8b35f9ed10fbb80b09e/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-all-pairs/transfer.md#L19-L36) coincides on pivots with the rule in my tests. At a pivot $`A(x+i)\le D(x-i)`$ because an original one makes the left side zero and an original zero makes the right side one. The [earlier count](https://github.com/amcnamara/research-complexity/blob/49b3e588e7c0e8241f9cc8b35f9ed10fbb80b09e/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-all-pairs/score.md#L70-L87) already charges each crossing pair only once per sign. The [previous predictor (22)](https://github.com/amcnamara/research-complexity/blob/49b3e588e7c0e8241f9cc8b35f9ed10fbb80b09e/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-all-pairs/markers.md#L68-L99) loses the difference between the cut probabilities at the tested and total lengths. The current projections include every raw position. The [earlier strict improvement](https://github.com/amcnamara/research-complexity/blob/49b3e588e7c0e8241f9cc8b35f9ed10fbb80b09e/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-all-pairs/calibration.md#L3-L22) can have exponentially small excess and hence does not supply this hypothesis.

The separating sets match [Bshouty and Gabizon, Definition 1, July 2015 preprint](https://arxiv.org/pdf/1507.07368v1#page=2) with two required ones and $`\ell`$ required zeros. I checked the [publication record](https://doi.org/10.1007/978-3-319-57586-5_13) separately. Existence here follows by the elementary union bound above. [Hoeffding, 1963, Theorem 1 (2.3)](https://userpages.cs.umbc.edu/lomonaco/f08/643/hwk643/Hoeffding.pdf#page=3) gives the tail used at the pin. The binomial calculation above checks the needed special case. [Batcher, 1968, Figure 6 and equations (1)–(2)](https://www.cs.kent.edu/~batcher/sort.pdf#page=3) gives the merge recursion.

The shared history and programs searches included signed coverage, cover-free projections and balanced pair probabilities. I consulted the academic index by title and checked references and citations under the preprint and conference identifiers for the cover-free result and the two classical DOIs. Local vectors were partly stale. S2AG CS v2 dated 2026-11-10 restricts citing years to 2020 onward. The Crossref to arXiv data cover through July 2026, arXiv metadata through 2026-12-25. The index did not resolve the Hoeffding DOI to an S2AG ID. Several reference lists were empty and citation searches were bounded. The external comparisons address ingredients. Priority remains open.
