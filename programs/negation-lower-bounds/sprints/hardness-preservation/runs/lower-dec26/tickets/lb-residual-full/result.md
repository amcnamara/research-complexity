# Positive preprocessing for a fixed K3 subtree

**RESIDUAL · candidate obstruction.** No fixed exact subtree with constant score on losers can compress the high words by combining pairs of source bits. More generally the obstruction covers mixtures of arbitrary bounded-support positive functions, arbitrary conjunctions and disjunctions, and ordered signals including all thresholds of the source weight. Each high word can use **every** source position. The argument covers alternatives between incomparable leaves and includes the fresh words.

For unrestricted positive preprocessing there is a necessary joint gate count of $`3s/2-o(k)`$, where $`s=\lceil k/2\rceil`$. This is far below the allowed polynomial budget. **Existence for an unrestricted joint polynomial positive DAG remains open.** The current result rules out classes of constructions, with no increase in the negation lower budget.

## Exact model

Take [the same fixed family](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/result.md#the-claim-and-its-witnesses) at $`\varepsilon=1`$ from [Kardeş v1, §3](https://arxiv.org/pdf/2612.00464v1#page=6). Logs are binary. The prime $m$ is the least at least $`(\log n)^2(\log\log n)^3`$. Keep $`k=\Theta(\sqrt m)`$ and $`c=\Theta(k/\log m)`$ with the prescribed choices. On an $m$-bit word $h$ tests containment of the image of $`1,\ldots,k`$ under some polynomial of degree below $c$ over $`\mathbb F_m`$, with at least $s$ distinct image points.

Fix $`B=2^\ell`$ independently of length. The subtree has $B$ bottoms and $`B-1`$ fresh leaves. One nonuniform positive binary DAG of at most $`n^A`$ gates for fixed $A$ on **one source word** $x$ supplies all their positions. Count each AND and OR once, with arbitrary depth, fan-out, sharing and redesign. Constants and wires are free. No NOTs or other inputs are supplied. Each leaf on $y$ answers $`h(y)`$ and scores $`[|y|\ge s]`$. At a parent take majority of the two children and its fresh leaf, with score $`\max(0,s_1+s_2+s_3-1)`$. Ask for

```math
T(x)=h(x)\quad\text{on the entire cube},\qquad
S(x)=S(0)\quad\text{whenever }h(x)=0, \qquad (23)
```

where $`T,S`$ are the root values. All data choices may vary with length. The distributions below are used to prove existence of tests. The computation is deterministic and exact.

## Which full-support words are excluded

Call a leaf high if it scores one at zero. It must spend at least $s$ slots on constant ones since its supplied functions are increasing. Its remaining slots can all have full collective support. The [previous projection proof](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/line.md#applying-it-to-an-arbitrary-fixed-projected-subtree) used a fixed large set of ignored positions at each high leaf. That implication fails already for $s$ disjoint pair gates and singleton wires on the remaining positions.

Here is one direct sufficient hypothesis for **impossibility** at every sufficiently large length. Impose it on all high words, with no further restriction on low words. Each supplied position of a high word can be any of the following, in any mixture.

1. An increasing Boolean function of at most $r$ source bits for fixed $r$, or a conjunction or disjunction of any subset of raw bits. In particular different pairs may overlap and an arbitrary number of gates may share a raw argument.
2. A signal increasing under [the replacements in (14)](partners.md). For each word choose its own partition of the source into $`o(k/(\log m)^2)`$ blocks and $d$ orders per block, with $d$ fixed. Removing a present position and adding $d$ distinct absent positions in its block, one later in each order, must never decrease any of these signals. This includes all thresholds of block counts, and arbitrarily many thresholds of a fixed number of nonnegative weighted sums. The partitions and orders need not agree between leaves.
3. Any signal from a joint list of at most $`\gamma c/\log n`$ unrestricted positive outputs, for some sufficiently small fixed $`\gamma\gt0`$ depending on the fixed parameters. This permits a growing number of outputs depending on the entire word, since $`c/\log n=\Theta(\sqrt{\log\log n})`$. A shared signal can serve any number of consumers.

These conditions concern the computed functions. For example, implementing a large conjunction with binary ANDs is allowed. A binary gate on two arbitrary **computed** signals need not fall in the first class. All physical gates, including implementations of weighted thresholds, must still fit the original joint budget.

The stronger sufficient hypothesis is a factorization of each high **answer** as in [the simultaneous comparison](swap.md). Its local data may consist of up to $`m-\sigma k`$ bits of the first kind for any fixed $`\sigma\gt0`$. Its ordered data and its common positive controls may be used in any way increasing in the ordered data for fixed other arguments. In the direct application take $`\sigma=1/2`$ and use $h$ itself for this readout. The factorization only describes the answers in the proof. It supplies no extra physical input.

## Why the answer cannot be exact

Add the auxiliary control $`[S(x)\gt S(0)]`$ to the list in the proof. Its positive size is polynomial by the unary score computation, using $`O_B(ms)`$ gates for the leaf thresholds and a bounded amount depending on $B$ for the remaining scores. This increases the polynomial exponent by at most a constant and fits [(13)](transfer.md#one-interval-for-all-outputs) after decreasing $`\gamma`$ to leave room for one bit.

Apply [(16)](swap.md) to the fixed list of high leaf answers $`F_j`$. Pad with a dummy constant if necessary. We get a winner $P$ and loser $`N_0`$ on which the controls agree, with $`F_j(P)\le F_j(N_0)`$ for all high leaves. By (23) the auxiliary control vanishes on $`N_0`$, hence on $P$. Since scores are increasing, both scores equal $`S(0)`$. Minimize $P$ among winning subsets and maximize $`N_0`$ among losing supersets. All actual high answers are increasing, so the resulting minimal winner $`P_*`$ and maximal loser $`N_*`$ satisfy

```math
S(P_*)=S(N_*)=S(0),\qquad
F_j(P_*)\le F_j(N_*)\quad\text{for all }j . \qquad (24)
```

At base score [erasing every low answer leaves the root answer unchanged](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/line.md#applying-it-to-an-arbitrary-fixed-projected-subtree). This uses only the score rule, that leaf scores dominate their answers, and that scores never fall below base. The majority expression on the remaining answers gives $`T(P_*)\le T(N_*)`$, contradicting (23). The argument includes $`B=1`$.

### How the comparison is obtained

* [Pivotal counting](patterns.md) and [a quadrature estimate](groups.md) supply many local assignments that hide toggles from a whole shorter vector. The assignments can be needed at the same time in different words. A conditional probability increase handles common controls even with unbounded fan-out.
* [The affine estimate](incidence.md) centers the number of passing tests at its actual value under each relabelling. [The embedding](embedding.md) uses it to find private positions in the polynomial image seed even when the masking tests use the same background as the witnesses.
* [Reserved partners](partners.md) allow a private deletion to preserve or raise all the ordered signals for the corresponding leaf. [The second output closure](transfer.md) and [(17)](swap.md#deleting-partners-from-the-bottom-of-the-interval) keep the unrestricted positive controls constant despite adding images and removing partners.
* [One combinatorial line](swap.md#the-line-with-replacements) compares the full rows of a winner to different losing endpoints, all having the same vector of leaf answers. This gives one common comparison. It needs no fixed choice of which leaves make the subtree pass.

## A cost that applies without the classification

For a high word ignore constant positions. Let $g$ count the binary gates in its input circuit and $l$ count the distinct gates directly supplying at least one position, including any of these reused internally. By [the sibling subtree count](gates.md), the same proof applies to any high vector satisfying $`2g-l\le3s-\epsilon k`$ for fixed $`\epsilon\gt0`$, even if its positions have none of the three forms above. The two sufficient hypotheses can be used on different leaves in the same tree.

Thus along any unbounded sequence of exact constructions obeying (23), some high word at each length must have $`2g-l\ge3s-o(k)`$, as otherwise a subsequence has a fixed fractional shortfall for all high words. This gives the $`3s/2-o(k)`$ lower bound on the joint circuit by taking a maximum. It does not sum costs of shared gates.

## Consequence for the residual question

[The earlier sufficient condition (15)](https://github.com/amcnamara/research-complexity/blob/32c46314a1a243d4820e21451c49dafd7e1e00d9/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-mixed/local.md#what-a-successful-local-construction-would-buy) would use $`\lfloor D/(4B)\rfloor`$ such local copies with raw words and a graph projection to recover at least $`D+D/(4B)-o(D)`$ source words. Here $D$ is the bottom count of one full physical tree. The [pinned proposal calculation](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/result.md#consequence-for-the-two-proposals) uses one continuation, supplies the first proposal to the second NOT input, and charges eight wrapper gates while removing two NOTs. Its proposals $`(0,1)`$ are legal for $`2P_0\le W\lt3P_0`$ and the wrapper returns one on the upper overflow. This is a conditional construction. The obstruction above occurs before the proposal step. There is no new claimed query or restriction on outside redesign.

[The sorted and affine-plane controls](boundary.md) show exactly why individual hidden coordinates and a direct partition of the physical slots cannot be assumed for a general positive DAG. The first open implication is to force a simultaneous comparison for the actual answers of arbitrary jointly prepared words. A distinct next test is overlapping threshold supports with no common order, using the line example to distinguish a cheap answer from easy individual slots. A growing subtree or one query mixing many different sources also falls outside the fixed one-word argument.

[Reproduction, prior comparisons and formal coverage](checks.md) separate the Python and Lean results from the hand proofs. Independent verification and priority remain open.
