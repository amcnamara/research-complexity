# Free selection still does not cover hidden repetitions

**WINDOW · circuit · candidate.** Consider the [earlier common-variable receiver](https://github.com/amcnamara/research-complexity/blob/b4e0ce4afa1d01d652482dae1726d4637447ffbb/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-supported-signs/receiver.md#sharing-one-slope-on-many-edges). Even choosing the best trial **after inspecting the whole word for free** cannot give a polynomial cover by such trials. We allow adaptive reads at each site and shared advice. The [common detector](detector.md) escapes on the very same hidden examples. It gives a decision without requiring these local witness lists.

## Scope and conclusion

Use the [ordered host, singleton, full closures, actual residual and physical gates](detector.md#the-comparison-and-the-words). Take a bank of $T$ fixed trials. A trial may choose the following data.

* Partition into cells of at most $b$ physical vertices. Neither connectivity nor bounded diameter is required. Each crossing edge has a slope bit. Identify these bits in arbitrary classes, even nonlocally. One variable controls each class. Allow a fixed individual XOR offset in translating its value to an edge slope. Thus even signed copies are allowed.
* In a cell report conceptually one coordinate per distinct incident class and one contribution bit. Require every retained label to have a physical realization. This means an equation on each vertex's enabled tuples with the chosen incident slopes, equality of internal slopes, and sum of the right sides equal to the contribution. One fixed shift of edge addresses per trial is allowed. Agreement across cells and odd total therefore give a genuine slope witness. Empty lists cannot supply one. Count a cell as exceptional if its retained list is not the Cartesian product of all its one-bit projections.
* The retained lists are antitone under raw port additions. Use arbitrary deterministic rules for them. A cell's list can be determined by at most $R$ adaptive raw port probes. It suffices to charge just its projection on any one specified pair of class coordinates at that cell. There is no limit on the number of cells that can read a port. No claim is made that physically computing the projections costs this many gates.

There can also be $q$ common bits of completely unrestricted advice from the input. Freeze their values as part of the trial, allowing different rules, partitions and offsets in each of the $`2^q`$ cases. The list conditions must hold in each frozen trial, including at hypothetical words. A raw selector, all rank flags, or any $k$ NOT outcomes can choose among the fixed trials freely, with no extra factor if all the choices are already in $T$. There is no restriction on how the best index is found, including by a detector with unlimited raw access.

On every required residual negative outside an optional rejection branch suppose **some** trial retains an odd witness and has at most $r$ exceptional cells. The specific guarded receiver needs this condition with $`r=O(\ell)`$ at either target width. At its low guard the relaxation is exact and the exception count is bounded. We only require existence. In particular, a rejection need not persist when moving to a smaller word, and no list or witness has to be output by the circuit.

There are fixed positive constants $`c_0,c_1`$ such that, as $`P/(b^3(R+1))\to\infty`$,
```math
 r\le c_0 P/b^3 \quad\Longrightarrow\quad
 \log_2 T+q \ \ge\ c_1 P/(b^3(R+1)).                         \qquad (1)
```
For $`b^3(R+1)\le P^{1-\epsilon}`$, fixed $`\epsilon\gt0`$, and $`r=O(\ell)`$, this excludes **every** fixed polynomial bank even with logarithmic shared advice at every sufficiently large order. For fixed cells it excludes even $`R=o(P/\ell)`$ at polynomial bank size. For bounded cells and bounded reads it forces an exponential bank, even with a small fixed linear exception allowance. The bound concerns the number of trials or bits specifying them. It is not an unrestricted gate or NOT bound. In particular a bank represented implicitly with no small enumerable set of trials is a different resource.

Without a branch the result uses only the supplied geometry. Optionally allow an extra AND/OR circuit $H$ of size $`2^{o(P)}`$ on raw ports and the individual final answers of the reviewed pair. Require $H$ high on $`U\cap Z`$ and coverage only on $`V\cap Z`$ where $H$ is high. For this case retain [the three lower premises](guest.md). Gate sharing is arbitrary. We give the proof also for actual failed **whole-block** attachments, with and without $H$.

## One physical family with independent hidden lengths

Use the [core tree placement](https://github.com/amcnamara/research-complexity/blob/b4e0ce4afa1d01d652482dae1726d4637447ffbb/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-supported-signs/packing.md#repeat-one-bit-at-more-cells-than-the-exception-allowance) with
```math
                       s=8b,\qquad m=\Theta(P/s).
```
For completeness take a small fixed deletion fraction in the cubic core. Extract disjoint connected sets of size $s$ by successively taking a deepest rooted subtree of size at least $s$, keeping a connected $s$ vertices and discarding the rest of that subtree from the extraction. Each step consumes at most $`4s`$ vertices. Delete just the chosen sets. A component $D$ of more than half the core remains by expansion. Otherwise a union of components between a quarter and a half has boundary at most three times the deletion size. By the cut of $D$, the number outside $D$ is at most three times the deleted size divided by the expansion constant. Also at least a constant times the deleted size in edges joins $D$ to the chosen sets, so there are $`\Omega(P/s)`$ sets with distinct private main endpoints after discarding repeated endpoints. Keep one contact per such set. A small enough fraction leaves an anchor for the optional all-owner block and discarding one more tree avoids its endpoint. The number of owners and the core size are both linear in $P$.

Root a spanning tree of each set at its contact and order its vertices with every parent before its children. Independently keep a connected prefix of length $`l_i\in\{1,\ldots,s\}`$ on tree $i$. Apply the [physical equations](detector.md#the-comparison-and-the-words) to the prefix only. Give all omitted vertices just zero. Independently choose at each contact $`x_i\in\{\ast,0,1\}`$. At fixed lengths only the four added ports of a main vertex change from a star to a bit. The hidden lengths are part of the physical word, not extra inputs.

On every failure, every odd witness has main slope one on the internal edges of $D$. All other sites have zero enabled, so after reversing any address shift the demand site must contribute one. Its parity equation is the only generator there with right side one. The internal main incidences have one common slope at each site by the local equations and hence throughout $D$. At bit $a$ the contact slope must then equal $a$. Every edge of its prefix tree repeats that bit by the tree equations. On the **next omitted edge**, when there is one, the slope is zero. Its included end has that coordinate free. In particular shortening does not just remove a requirement. It imposes a different one.

For the optional $H$, first hold every selected set at zero singletons throughout, pin the contact addresses to zero at their main ends and keep the main parities. Use the [one whole permission block comparison](https://github.com/amcnamara/research-complexity/blob/b4e0ce4afa1d01d652482dae1726d4637447ffbb/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-supported-signs/fallback.md#hard-independent-variables) with this fixed exterior. The direct success inputs are still coherent, all failures inconsistent. The missing main defect and the support at every socket still force all individual answers constant on both sides, by the argument in the detector. Therefore a monotone $H$ passing all successes must pass some failure. Otherwise its wire substitution would give the forbidden subexponential monotone permission separator. Hold this failed permission word fixed. Every choice of lengths and states now **adds** ports, the individual answers remain constant and $H$ remains high. With no $H$ omit the whole block or use any failed setting. We have obtained only genuine residual negatives on the entire product.

## What a single trial must lose

Fix a trial and one potential tree. A crossing addition is a step $`l\to l+1`$ whose new tree edge has endpoints in different cells. There are at least $`s/b-1`$ such steps. Contract the connected cell fragments along tree edges. There are at least $`s/b`$ fragments and they form a tree.

At any length consider the distinct classes of **included crossing tree edges**, omitting the contact. For an integer $`a\ge1`$ call a length difficult if either of the following holds.

1. Both contact states cannot be represented. In particular this happens when the next omitted edge crosses and has a class already present on an included crossing edge. The omitted slope is fixed at zero. The included one has to take both values across the two words. Fixed signed offsets cannot change that conflict.
2. More than $a$ classes occur on the included crossing edges.

Here the first condition can be tested just on the crossing slopes specified above, ignoring all other conditions. Among lengths immediately before a crossing addition, at most $a+1$ are not difficult. Indeed at any such length which is not difficult its next class is new. At the last such length the earlier new classes are already included and distinct, so there are at most $a$ earlier ones. Thus for $`a=1`$ a uniform length is difficult with probability at least $`1/(2b)`$.

In the second case if both activated witnesses exist, some connected cell fragment joins two outgoing tree edges of different classes. In fact if $c$ classes occur there are at least $`(c-1)/(4b)`$ distinct such cells. The graph on classes obtained by joining those incident to a common fragment is connected by the tree. At a fragment use a star on its incident classes to give connectivity, and sum degrees of the fragments in a cell, at most $`4b`$. Every realizable label at one of these cells has a fixed XOR on the two classes, because the two physical slopes agree throughout the fragment. The two activated states require opposite values on the first coordinate, even with offsets.

Choose lengths independently and uniformly. With probability at least $`1-\exp(-\Omega(m/b))`$, a given trial has at least $`m/(4b)`$ difficult trees. For example for a sum $Y$ of independent indicators with mean $\mu$, $`\mathbb E 2^{-Y}\le\exp(-\mu/2)`$, so the lower tail at $`\mu/2`$ costs $`\exp(-(1-\ln2)\mu/2)`$. If the union bound over the bank and advice already fails, (1) follows. Otherwise fix **one** choice good for the bound against every trial.

In each trial keep one designated cell and pair per difficult tree of the second kind, using the first kind in preference when available. A cell can be designated for at most $b$ trees. Thin the second kind to distinct cells and retain the first kind. We can keep
```math
                   n=\Omega(m/b^2)=\Omega(P/b^3)
```
difficult positions in each trial. These positions can differ between trials.

## Even adaptive local probes cannot find a cover

Take independent uniform ternary states at every contact. For each of the $n$ positions of a fixed trial, predict one ternary value **without reading that position**.

* For a conflict in the first condition predict an impossible bit.
* Otherwise evaluate the selected pair projection on the word with this one contact set to star. This costs at most $R$ adaptive probes of **other** states, since the modified contact is supplied for free in the analysis. If a value needed by one of the bit activations is missing, predict such a bit. By antitonicity that bit cannot then have a witness. If both are present predict star. On a star the two coordinates are tied by a fixed XOR, and both first-coordinate values occur, so the retained list cannot be product.

Thus every hit of a prediction makes coverage by this trial impossible or costs a distinct exceptional cell. A covered word has at most $r$ hits. The predictions need not be independent. We give the sampling argument since each state can be read by arbitrarily many predictors.

Set $`d=\lfloor n/(8(R+1))\rfloor`$ and sample a uniform $d$-subset $S$ of the $n$ positions. Fix the entire assignment for a moment. For a sampled position the probability that its actual probe trace reads another sampled position is at most $`R(d-1)/(n-1)\le1/8`$. The expected number of such traces is at most $`d/8`$. On any word with at most $`r\le n/96`$ hits the expected number of hits sampled is at most $`d/96`$. Therefore with probability at least $`1-1/4-1/8=5/8`$, at least $`d/2`$ sampled traces avoid the sample, and there are at most $`d/12`$ sampled hits.

Now fix the sample and the states **outside** it. Run each sampled predictor stopping on its first query into the sample. The identities of all predictors finishing and their predictions are determined without exposing a single sampled state, including for adaptive traces. If at least $`d/2`$ finish then their independent uniform target states give a sum of hits of mean at least $`d/6`$. The same lower tail bound shows that at most $`d/12`$ hits cost $`\exp(-\Omega(d))`$ in probability. Comparing the two orders of sampling bounds the covered fraction in this trial by $`(8/5)\exp(-\Omega(d))`$. Take $`c_0`$ small enough for the displayed requirement on $r$. Union over all trials and advice proves (1).

This proof uses neither the availability of the witness as an output nor any bound on the time to select a trial. A shared producer that computes a global projection may have high query cost even with few gates. A filter that depends on such a producer need not be covered by (1). The information allowed to a cell, as distinct from the trial selector, is essential.

### Two hidden identifications with identical summaries

Include any fixed list of $`P^{O(1)}`$ possible **joint** flag values in the following test. They may be functions of the entire word, including the choices of the hidden lengths. All the final individual answers of the reviewed pair are constant already. For example, the additional flags can include raw weight, a bounded number of coarsened affine rank sums, the selectors and all $`O(\ell)`$ NOT outcomes. This statement concerns the specified summaries, not equality of all raw bits.

Under the polynomial-bank regime above take lengths and states together, before fixing the good lengths. The two probability estimates show that a fraction tending to one of the $`(3s)^m`$ physical choices are uncovered. The choices give distinct words since adding a tree vertex replaces a zero singleton by a nontrivial parity list and the contact states are distinct. In any family without two different lengths at a common bit-one position, each position allows at most $`2s+1`$ choices. Hence one flag class of uncovered words contains two different lengths with bit one at a common position. In fact one can force **two simultaneous differences**. If a class has no pair with two such differences, fix a word in it having at least $`m/4`$ bit-one positions. Except on one of those positions, every other word there has at most $`2s+1`$ choices on each of those positions. The union of these possibilities is at most
```math
          (m+1)(3s)^m\left(\frac{2s+1}{3s}\right)^{m/4-1}.
```
Words with fewer than $`m/4`$ ones are an exponentially small fraction by the elementary binomial lower tail (or apply Markov to $`(2/3)^{\#\text{ones}}`$). Polynomially many classes cannot cover the uncovered fraction this way.

At each differing length the first omitted edge has slope zero on one word and slope one on the other, in **every** odd lift. The longer tree repeats the contact slope across that edge. The shorter one forbids that identification on these words. The raw detector can distinguish inputs or simply make the same necessary decision on both. This pair test alone would not prove the bank bound.
