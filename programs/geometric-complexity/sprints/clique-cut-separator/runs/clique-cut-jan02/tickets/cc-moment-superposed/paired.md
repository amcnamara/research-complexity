# Two equal layers need only single rows and pairs of rows

**MOMENT · [slack](../../../../../../OBLIGATIONS.md) · candidate upper bound on a family.** The equal sum of two independently relabeled clean [repeated arrays](../cc-moment-joint/copies.md#genuine-arrays) at `9407590b65c4b365badf7c2a3930cc9309087c51` has a polynomial support lift. It works for all source strings, including identical, partly shared and wholly different layouts. It needs no separation between the levels of the two summands. Even the graphs and the laws inside different copies may vary as specified below.

## The list

Work on the [registered signed grid](../../../../MODEL.md#the-registered-test). Write $R$ for mask size, $`k=3R`$, $w$ for unsigned field width, $`d=\binom{k}2`$. Subtract the fields. Impose entry signs and include every encoding of zero. For positive mass $m$, write $`z=Y/m`$ for the observed pairs, $`h_i=\sum_{j\ne i} z_{ij}/(R-1)`$ for singletons and use the diagonal convention $`z_{ii}=h_i`$. Generate

```math
 \begin{aligned}
   U_v&=\{x:z_{vx}\gt0\},\\[0pt]
   U_{vp}&=\{x:z_{vx}+z_{px}-h_x\gt0\} \quad(v\lt p).                  \qquad (1)
 \end{aligned}
```

Use every set in (1) in the [homogeneous support lift](../cc-rational/support.md#an-explicit-joint-lift) at `fad60265b5a497a5d36efbf3e7bdbb9b8c4219bd` with cutoff $`b=512`$. Include also the full set and the positive singleton support. The cutoff is conservative. The comparisons are defined on decoded integers by clearing $`m(R-1)`$ before taking signs. No layout, relative order of components or conditional triple enters the circuit.

## Why the two rows suffice

The following proof works for more general laws. Each layer chooses a copy uniformly among $C$ copies. It takes a fixed padding $`P_i`$ of $`R-r`$ labels for the whole layer $`i=1,2`$, and a random $r$-set outside this padding from the chosen copy. The positive local supports in **one layer** are disjoint. Within each copy **every positive singleton and positive pair** has probability at least $`1/B`$. No condition on the intersections across layers is imposed. Use equal layer weights. Assume $`r\gt0`$. The list works at $`b=2B`$.

Write $`X_x`$ for the indicator of a label in a sampled mask. In the proof only, match $`P_1\setminus P_2`$ bijectively to $`P_2\setminus P_1`$. There are equal numbers to match. For every matched pair $`v,p`$, every mask contains at least one endpoint, hence

```math
             X_v+X_p-1=X_v X_p .
```

Take the following nonnegative weights on masks.

* For each $v$ outside the two paddings take $`X_v`$.
* For each matched pair take $`X_v+X_p-1`$.

On either layer **the sum of the weights is $r$ on every mask**. The outside terms count all selected labels outside both paddings. The matched terms count those selected in the other layer's exclusive padding. Common padding never contributes. Thus splitting the law by these weights divided by $r$ preserves every mask weight and, in particular, every pair exactly. Equivalently, in each mask choose one of its $r$ local labels uniformly. Report its name if it is exterior, and its matched pair otherwise. Only the proof uses the matching. All possible reports are already in (1).

The singleton of the unnormalized law weighted by $`X_v`$ is $`z_{vx}`$. For a matched pair it is $`z_{vx}+z_{px}-h_x`$. Its positivity set is exactly the proposed support. The weighted laws have **unknown pair entries**. The linear lift supplies continuous variables for them and requires their simultaneous sum. A pair of rows for which neither endpoint is guaranteed need not give a valid reweighting. Its proposal is harmless by the slot conditions, and can receive mass zero.

In either layer each used weight is exactly the indicator of one local label. That label can occur in at most one copy there. Including the layer probabilities, the total mass of one weight is at most $`2/(2C)`$. Each positive weighted singleton gets at least $`1/(2CB)`$ from some copy, whether it is a padding label or a second local label. Its probability after normalization is therefore at least $`1/(2B)`$. This bound permits completely different conditional laws in the two contributions to one report. Even an overlap with many other copies does not dilute one report across those copies.

**The first adverse case.** A marker always present in a local copy in layer one can be global padding in layer two. Its raw row then sees every copy of layer two. It is paired in the proof with a label in the opposite exclusive padding. In layer two the paired weight equals just that other label's local indicator. If every marker is shared across layers but local in both, the single rows work. If different markers of one copy meet different copies of the other layer, each report still has the same mass bound. The sum identity applies before taking any averages, so the witness does not need a matching between copies.

For [the clean arrays](../cc-moment-joint/probe.md#the-arrays) at `658cdd05704324de0ca5196ceff43f0242de809d` one can use $`B=256`$. A local label is a constant, a triple, or a record fixing four bits at two vertices. Two records reveal at most two of the three positions at any vertex. At those positions the triple bits and the difference bits are independent fair bits since one unobserved difference bit still enforces the prescribed parity. Compatible record pairs thus have probability at least $`2^{-8}`$. Two triples cost at most six fair bits and a triple with a record at most seven. For the latter case at a shared vertex the full chosen triple is uniform and the one opposite position is still fair conditional on it. At one vertex two compatible opposite triples have probability $`1/32`$. This proves the claimed floor, including arbitrary selections of source bits. It also shows that all normalized clean pair values in the two-layer average are multiples of $`1/(512C)`$.

## One lift for the whole table

For each support $U$ generated by bits $`u_i`$, introduce a nonnegative mass $`a\le L=d\,2^w`$, singletons $`s_i`$ and pairs $`y_{ij}`$. Use $`0\le y_{ij}\le a`$, $`\sum y_{ij}=a\binom R2`$, $`(R-1)s_i=\sum_{j\ne i}y_{ij}`$ and

```math
  0\le s_i\le a,\quad s_i\le L u_i,\quad b s_i\ge a-L(1-u_i),\qquad
  a-s(S)+y(E(S))\ge0 \quad(|S|\le2b).
```

Require the sum of all pair arrays to equal the exact decoded input. All masses sum to its mass, so the cap suffices. Every genuine conditional law above gives feasible entries even if its mass has no short prescribed encoding. All weights may be zero at decoded zero.

For clarity on soundness, normalize any positive slot and discard inactive labels, whose incident pairs vanish. On $`s\gt t=2b`$ active labels let $`H,Z`$ denote the normalized singleton and internal pair sums. Averaging the small tests gives $`s(s-1)-t(s-1)H+t(t-1)Z\ge0`$. The difference from $`t(t-1)(1-H+Z)`$ is $`(s-t)(tH-s-t+1)\ge0`$ by $`tH\ge2s`$. So every word has nonnegative loss on every feasible slot. This is the small-cut implication of the cited support calculation. It covers fractional witnesses on binary inputs. The sum equation preserves the common winner and all mode $`01`$ readings. The other modes are covered by the registered entry check. Every negative coordinate fails and **each** strict negative word precludes the same system of equations. The free gap may receive either answer. No boundary sign is rounded.

There are $`P=k+\binom k2+2`$ supports. Form incident sums, full decoded fields and scaled comparisons by $`O(k^3(w+\log k)^2)`$ gates with schoolbook arithmetic. At binary corners impose AND by three inequalities, NOT by an equation and wire bounds throughout. The full count including the cube is

```math
 O\left(N+k^3(w+\log k)^2+
             P\left(k^2+\sum_{j=0}^{\min(2b,k)}\binom kj\right)\right).   \qquad (2)
```

The coefficients have $`O(w+\log(k+b))`$ bits. Looping over the label pairs, tests and small subsets writes all rows in polynomial time in this bound and the field width. All supports share the input circuit and each is paid for once across all words. The exponent for $`b=512`$ is large. The construction proves a polynomial price on the specified inputs. It gives no full-grid decision procedure.

## Checks and comparison

Run `python3 -B paired.py` here. [This check](paired.py) generates the entire list on five designated small layouts and 90 additional independent relabelings before using any hidden matching. It checks the weighted pair sum at all 276 positions on each. A reduced graph instance uses all 4,096 masks counted with multiplicity in two independently relabeled two-copy arrays, with different sources, 191 matched pairs of labels and 519,690 observed pairs. It checks the per-mask budget and every positive support and singleton floor on the chosen reports. It imports [the local draws](../cc-moment-joint/overlap.py) at `9407590b65c4b365badf7c2a3930cc9309087c51` and its sibling helpers.

[Paired.lean](Paired.lean) checks the endpoint product, mask budget, observed row formula, common sum for all observables and floor arithmetic. Use [the pinned command](../cc-moment-joint/probe.md#verification) at `9407590b65c4b365badf7c2a3930cc9309087c51` with `cc-moment-superposed/Paired.lean` in place of `cc-moment-joint/Probe.lean`. The five reports use only `propext`, `Classical.choice` and `Quot.sound` or subsets. The coverage, degree and cost proofs remain hand arguments.

For comparison the [private marker rule](../cc-rational/support.md#a-concrete-rule-without-a-supplied-layout) uses a marker specific to one component. The [conditioning identity](../../../../MODEL.md#conditioning-and-a-terminal-cut-test) reveals a uniformly chosen member. Here the split must avoid spending a slot on a uniformly chosen global padding member. The joint use of both rows implements a report for a local member even when the member alone is globally frequent. The weighting identity itself is standard. See [Arratia, Goldstein and Kochman, Section 2.3, equations (19) and (20)](https://dornsife.usc.edu/sergey-lototsky/wp-content/uploads/sites/211/2023/06/SizeBiasing-Survey.pdf#page=11) and [journal record](https://doi.org/10.1214/13-PS221). I checked the primary equations, searched the shared index for marker supports, conditional singletons and overlapping neighborhoods and inspected partial citation and reference results under `arxiv:1308.2729` and the publication DOI. The S2AG CS snapshot of 10 November 2026 did not resolve either to a corpus identifier. Crossref to arXiv, July 2026, had partial mined matches. ArXiv 316 reported selected updates through 29 December 2026. The legacy index reported stale. Editions and follow-ups were not exhaustively compared. Priority and independent review remain open.
