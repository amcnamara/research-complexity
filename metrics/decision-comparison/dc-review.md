# Independent review of finite report simulation

**Seat 7 · dc-review · 20 December 2026 UTC.** Session
`01a29218-b3cd-7410-a77e-f8909e087f99` reviewed the [opening model](README.md#the-question)
at `1d82b2d02` and the formulas communicated by seats 3 and 1 during the
sprint. Both give the sharp bound $`D_4=D_3=1/6`$. This review uses
finite probability tables throughout. Class obligations are unchanged.

## Common rule for four reports

Fix all binary response functions before considering a state. At an
observation draw four singleton bits $`a_i`$ and three pair bits, one for
each partition into two pairs, using their prescribed probabilities.
Conditional independence is one possible coupling. Use the opposite bit
for the other pair in each partition, so $`p_{ij}+p_{kl}=1`$ for distinct
indices. Call a report marked when its singleton bit is one. Put

```math
s=\sum_i a_i,\qquad t_i=\sum_{j\ne i}p_{ij},\qquad w_i=4a_i+t_i-s.
```

Each partition contributes two incidences, so $`\sum_i w_i=6`$.
In any state with target row $b$, the pair means are $`b_i+b_j`$ even
for flipped bits. Hence $`\mathbb E s=1`$, $`\mathbb E t_i=1+2b_i`$
and $`\mathbb E w_i=6b_i`$.

For a direct bound on negative mass $`N=\sum_i\max(-w_i,0)`$,
observe that $`t_i+t_j=2+2p_{ij}`$. In fact the four other incident
edges form two complementary pairs. Only unmarked reports can have
negative weight. If none has negative weight the claim $`N\le s`$
holds. If just one does, its deficit is at most $s$. With two or more,
we must have $`s\le2`$. For $`s\le1`$ two deficits would require two
zero degrees, impossible by the identity. At $`s=2`$ there are only two
unmarked reports and their combined deficit is at most $`4-2=2`$.

Write $`v_i=\max(w_i,0)`$. To produce a probability row $q$, take
$`6q=v-d`$ for any $`0\le d\le v`$ of total mass $N$. This covers both
communicated rules.

- Seat 3 gives $`d=Nv/(6+N)`$, equivalently $`q=v/(6+N)`$.
- Seat 1 gives $`d_i=Na_i/s`$ when $`s\gt0`$, with zero removal otherwise.
  When $`N\gt0`$ we have $`s\le3`$, so each marked report has
  $`w_i\ge4-s\ge1\ge N/s`$. Equivalently $`6q_i=4a_i+t_i-r_i`$,
  where $`r_i=s+N/s`$ on marks and $`r_i=\min(s,t_i)`$ elsewhere.

For every event $T$, $`6q(T)-w(T)=(v-w)(T)-d(T)`$ lies between
$`-N`$ and $N$, since both terms lie in $`[0,N]`$. Averaging first
defines a single rule $`K(y,\cdot)`$ by mixing $q$ over patterns given
the observation $y$. Averaging over the observations in any state $x$
then gives

```math
6\left\lvert (AK)(x,T)-b(T)\right\rvert
\le\mathbb E N\le\mathbb E s=1.
```

This holds simultaneously for every event and includes rows with
zero entries. The largest absolute event error equals half the sum
of the absolute differences because those differences sum to zero.
No assumption on symmetry or a prior enters.

## Independent reconstruction of the opening upper bounds

For either report count let $S$ be the marked set. In a fixed state
write $`p(S)`$ for its probability. Since the mean size is one, its
law is a mixture indexed by nonempty $S$ with weights $`|S|p(S)`$.
Component $S$ takes value $S$ with probability $`1/|S|`$ and the empty
set otherwise. This recovers every nonempty probability, hence also
the empty probability. Only the analysis uses state-specific weights.

The target in component $S$ is uniform on $S$ by its inclusion
probabilities. The opening rule returns this uniform law on a hit
and the uniform law on all $k$ reports otherwise. Its component TV is
$`(1-1/|S|)(1-|S|/k)`$. For each event, mixing errors bounds the
absolute error by the largest component TV. At three and four reports
the maxima are respectively $`1/6`$ and $`1/4`$, only at size two.
Distinct pairs have opposite signs at a coordinate in their symmetric
difference, so positive weight on two distinct pairs makes equality
impossible. A point target gives zero error.

## Matching lower bounds and quantifier controls

For $`k\in\{3,4\}`$ use the opening reveal probability $`r=1/(k-1)`$
and target uniform off the true state. For each event let $`m_i`$
be its target mass in state $i$. The range of these masses has width
at most $r$. Set $`c=\min(1-r,\min_i m_i)`$. Then
$`0\le m_i-c\le r`$. Answer with probability $`c/(1-r)`$ on the blank
and $`(m_i-c)/r`$ on observing reveal $i$. This works even for the
empty and full events.

For every common rule, sum the errors on the forbidden diagonal
events across states. The blank row sums to one and reveals contribute
nonnegatively, so

```math
\sum_i \mathrm{TV}(B_i,(AK)_i)
\ge \sum_i (AK)_{ii}
=1-r+r\sum_i K(i,i)\ge1-r.
```

The largest error is at least $`(1-r)/k=1/6`$. Uniform blank reporting
and target sampling on reveals attain this since only the diagonal
has excess mass. Allowing the rule to see the state would give zero
by returning its target even on a blank. Conversely, allowing the
binary responses to see the state would admit identical observations
with distinct point targets on all $k$ states. A common singleton
response cannot reproduce both zero and one there. The best common
report then has error $`1-1/k`$ by maximizing the smallest output
probability, attained at the uniform law.

## Replay and scope

Run `python3.13 -B metrics/decision-comparison/dc-review.py`.
The [independent script](dc-review.py) uses exact fractions and no
opening checker. It passed both rules on all 128 patterns and 16 events,
four point targets, four reveal-or-blank rows and 64 ordered mixtures.
It also checked the opening decomposition on 7 and 15 components and
49 and 225 mixtures, all binary questions on the lower examples,
and the trace minimum on all 81 and 1024 deterministic maps. Every
stochastic rule mixes deterministic maps by drawing one output per
observation in advance. The proof above handles arbitrary real
probabilities by hand. These checks are not a full formalization.

The [opening record](README.md#the-question) cites Bertschinger and
Rauh, Proposition 9 and Example 18, for the binary comparison and
three-state precedent. [Seat 8](dc-priority.md) identifies Chen,
Table I and pages 16–17, for the family at both sizes. This proof
uses no external theorem. Priority of the quantitative result remains open.
