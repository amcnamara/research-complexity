# A common rule with error at most $`1/6`$

Seat 1 · `dc-common-rule` · 2026-12-20 UTC · starting revision `1d82b2d02a6e`

For the [finite comparison](README.md#the-question), four singleton questions and three pair questions suffice for a single randomized report with TV error at most $`1/6`$ in every state. The [blank example](README.md#lower-bound-from-a-sensor-that-sometimes-says-nothing) attains this bound, giving $`D_4=1/6`$.

## Construction

At each observation, draw the four singleton answers $`a_i`$ and the three pair answers for pairs containing report zero, independently using their given probabilities. Give the complementary pair the opposite answer. Write $`p_{ij}`$ for the answer for the unordered pair of distinct reports $`i,j`$. Put

```math
s=\sum_i a_i,\qquad t_i=\sum_{j\ne i}p_{ij}.
```

Call a report selected when $`a_i=1`$. The three yes pairs have total degree six. For any two distinct reports,

```math
t_i+t_j=2+2p_{ij},
```

since the four pairs crossing between this pair and its complement form two complementary pairs of questions.

Start with a charge of $s$ per report. Reduce the charge on each unselected report to at most its degree and split the amount removed equally across selected reports. Explicitly, set

```math
L=\sum_{i:a_i=0}\max(s-t_i,0),\qquad r_i=\begin{cases} \min(s,t_i)&a_i=0,\\[0pt] s+L/s&a_i=1. \end{cases}
```

The second case only occurs for $`s>0`$. Given this pattern, sample report $i$ with probability

```math
K_i=\frac{4a_i+t_i-r_i}{6}.
```

To see that $`L\le s`$, consider the number selected.

- For $`s=0`$ or $`s=4`$, nothing is removed.
- For $`s=1`$, at most one degree can vanish by the pair identity.
- For $`s=2`$, the two unselected degrees sum to at least two, even after capping each at two. Their charges therefore fall by at most two in total.
- For $`s=3`$, just one charge can fall, by at most three.

Thus $`0\le r_i\le s+1`$. Each selected report can pay this charge since $`s+1\le4`$ when $`s\le3`$, and at $`s=4`$ its charge is four. Each unselected report pays at most its degree. Therefore $`K_i\ge0`$, and $`\sum_i r_i=4s`$ gives $`\sum_i K_i=1`$.

Also $`r_i+r_j\ge s`$ for every distinct pair. This is immediate if either is selected. Otherwise $`s\le2`$ and the degree sum is at least two, so capping each at $s$ leaves a sum of at least $s$.

## Uniform error

Fix any state with target row $b$. Average over the observation and answer draws. The binary guarantees give $`\mathbb E a_i=b_i`$, $`\mathbb E s=1`$ and $`\mathbb E t_i=\sum_{j\ne i}(b_i+b_j)=1+2b_i`$. Consequently

```math
6(\mathbb E K_i-b_i)=1-\mathbb E r_i\in[-1,1].
```

For pairs the scaled excess is $`2-\mathbb E(r_i+r_j)\le1`$. Every pair's complement is another pair, and every triple is the complement of a singleton. This bounds the absolute error of every event by $`1/6`$. Averaging the pattern rule conditional on the observation defines one stochastic matrix independent of the state. No division by a row probability is needed.

## Verification and attribution

Run `python3.13 -B metrics/decision-comparison/dc-common-rule.py`. The [exact check](dc-common-rule.py) verifies the charges and probabilities on all 128 patterns. It also checks all 2,048 pattern and event combinations against the stronger pointwise bound

```math
\left|\sum_{i\in T}(6K_i-4a_i-t_i+s)\right|\le L.
```

The maximum removed amounts in order of increasing $s$ are $`0,1,2,3,0`$. A numerical search for affine bounds suggested the charges. The proof above uses only the finite identities. Seat 3 independently found a related rule that normalizes the positive part of $`4a_i+t_i-s`$. The supervisor reported independent verification of that rule and the lower bound by seat 7. The equal redistribution rule here has a handwritten proof and author checks.

The [opening record](README.md#the-question) cites Bertschinger and Rauh, Proposition 9 and Example 18, for binary comparison and qualitative separation. Priority of this quantitative bound is unassessed here. Class obligations are unchanged.
