# Exact inspection by simultaneous cancellation

Start with any two-variable counting sentence $`\Phi`$ with $k$ designated successors. For disagreement, take $`\Phi`$ to assert both evaluations at a marked exchange of neighboring ranks of the first successor. Fix a positive integer $n$ in unary.

The [profile construction](profiles.md) gives the finite profiles $`\mathcal P`$, classes $e$ and a semilinear set $L$ of admissible profile counts. A **configuration** on $`[n]`$ assigns one profile per vertex with counts in $L$ and chooses a bijection between the opposite slots in each class. A matched pair carries its entire designated bundle, including its directions. Any such assignment has at least one completion of the other data. This remains true for every choice of the bijections independently.

The calculation below is [Jeż, Michaliszyn and Witkowski, Section 4, Lemma 3 and equation (2)](https://arxiv.org/pdf/2610.19943v1#page=10) applied to this new family. The extra gate is membership of the unmarked count vector in $L$. The value counts configurations without cycles. It need not count completed models, witness selections or distinct pairs of orders.

## Why all cycles disappear at once

Each designated graph has one root path and possibly cycles. Mark an arbitrary subset of all cycles, indexing each cycle also by its relation. Give a configuration with $s$ marked cycles weight $`(-1)^s`$. For that fixed configuration the sum is one if there are no cycles. Otherwise it is zero, since toggling a particular cycle pairs opposite signs. Two relations using the same vertices, even the same edges, count as separate choices.

Add $k$ bits to a vertex profile to describe this marking. A one-bit for relation $i$ requires both its incoming and outgoing slots. On every pair carrying $`S_i`$, require equal bits for $i$ at the two ends. Thus each bit is constant along components and vanishes on the root path. This gives exactly the possible markings, with no guessed matching of components.

Let $`\Gamma`$ be the set of these extended profiles and $`u_\gamma`$ their counts. For each $u$ test all of the following.

1. The entries are nonnegative and sum to $n$. Forget the bits by summing over extensions of each profile and require the resulting vector to be in $L$.
2. Refine each class $e$ to a class $c$ by recording the bits **only for the relations it carries**. Check that the low and high side totals for every $c$ agree. Denote the common number by $`m_c`$. A bijection in a refined class then respects all bit tests on that pair. These bijections together give one of the unmarked configurations, so its ordinary data can still be completed.

Marking the entire diagram does not require equality between unrelated bits. For example two vertices sharing just an $`S_1`$ edge may belong to different $`S_2`$ components.

## Summing without iterating over the bijections

For a fixed assignment of the extended profiles, let $`V_i`$ denote the vertices marked for $i$. Their $`S_i`$ edges form a permutation $`f_i`$ of $`V_i`$. If it has $`s_i`$ cycles then

```math
(-1)^{s_i}=(-1)^{\lvert V_i\rvert}\mathop{\mathrm{sgn}}\nolimits(f_i).
```

This follows by multiplying the signs of the disjoint cycles and holds also on the empty set. Let $`t_c`$ be the number of marked relations carried by class $c$.

Exchanging the high partners of any two low slots in $c$ switches two images of $`f_i`$ for each forward marked relation, or two arguments for a reverse marked relation. Either operation negates its sign. No other marked permutation changes. Therefore the weight changes by the factor $`(-1)^{t_c}`$. The whole bundle moves together. A switch can affect an unmarked path or an unmarked cycle, and the argument places no connectivity assumption on such components.

* If $`t_c`$ is odd and $`m_c\ge2`$, use a fixed pair of low slots of that class. The switch is a fixed-point-free involution cancelling **all** contributions for this assignment.
* Otherwise every odd class has a unique bijection. In every even class, including any with no marked relations, the weight is constant over all $`m_c!`$ bijections, since partner exchanges connect them. In particular two marked directions shared on a large class contribute the full factorial.

For a surviving $u$, place the extended profiles in fixed consecutive groups and pair the two sides of every class in vertex-number order. Count the cycles on the marked vertices in each of the resulting $k$ permutations, obtaining a single weight $`\sigma(u)`$. This is the common weight for **all** assignments of those multiplicities. Indeed relabelling carries any assignment to any other with a transported choice of matching, preserving the cycle counts, and different matchings for one assignment already have equal weight. There is no need for the stronger periodic sign formula used for recurrence bounds in the cited preprint.

The exact integer is therefore

```math
C(n)=\sum_{u}
  \frac{n!}{\prod_{\gamma\in\Gamma}u_\gamma!}\,
  \sigma(u)
  \prod_{c:\ t_c\ \mathrm{even}} m_c! ,
```

where the sum uses the two tests above and discards the cancelling cases. The quotient counts assignments of extended profiles. This computation groups the inclusion-exclusion sum, so $`C(n)\ge0`$ and

```math
C(n)\gt0\quad\Longleftrightarrow\quad
\Phi\text{ has an intended model on exactly }n\text{ vertices}.
```

A single balanced vector or a single nonzero summand is insufficient. The [split example](diagrams.py) has two local configurations and zero surviving configurations.

## Uniformity and bit cost

All description-dependent data above are effective. In particular $L$ is computed for the local counting problem **before** enforcing any spanning condition. Put $`d=\lvert\Gamma\rvert`$. For the following cost estimates the description is fixed. There are at most $`(n+1)^d`$ vectors to test. If $L$ is stored as a finite union of linear sets, discard zero period vectors. Every coefficient of a remaining period vector can be taken at most $n$ for a vector of total size $n$, by nonnegativity. For at most $p$ period vectors per piece this gives a membership test by at most $`(n+1)^p`$ trials per piece. Charge membership just once as a Boolean condition, even if there are multiple representations. Integers in this step have $`O_\Phi(\log(n+1))`$ bits.

All slot totals are at most $n$. The canonical matching and the marked permutation tests use at most $kn$ edges and polynomially many operations on vertex indices. They can be done by direct scans. Factorials up to $`n!`$ have $`O(n\log(n+1))`$ bits. The denominator product divides $`n!`$, and the total number of paired slots is at most $kn$, since each such pair uses at least one designated edge. Thus $`\prod_c m_c!\le(n+1)^{kn}`$. Partial products, each summand and the running signed total, including a factor $`(n+1)^d`$ for the number of summands, have $`O_\Phi(n\log(n+1))`$ bits. Exact multiplication, division by the factorial denominator and signed addition have polynomial bit cost, even with elementary sequential algorithms.

Consequently a deterministic algorithm takes polynomial time per fixed description on unary $n$. For example, enumerating vectors and membership certificates as above gives a bound of the form $`O_\Phi((n+1)^{d+p+c})`$ for an absolute constant $c$ allowing scans and integer arithmetic. This includes a finite preprocessing cost depending only on the sentence. No fixed exponent across all sentences, succinctness or feasible combined bound is asserted. Summing answers by disjunction over the smaller sizes preserves the per-description guarantee. The finite-size calculation itself gives no terminating negative test for existence at **any** size.
