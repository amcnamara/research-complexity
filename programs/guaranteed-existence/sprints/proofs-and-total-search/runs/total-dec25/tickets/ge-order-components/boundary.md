# What the component threshold rules out

The [four-vertex bound](four.md) and [five-vertex construction](five.md) separate bounded and unbounded ratios to the number of oriented triangles. A different question is whether any fixed component bound permits **superpolynomial** growth. Here is a simple barrier on the same assignment space.

Suppose only tournaments whose strongly connected components have size at most $k$ may receive negative weight. Let $k\ge3$. The mass on the minimum-free domain is at most

```math
\sum_{s=3}^{k+1}\binom ns 2^{\binom s2}.
```

In particular this is $O_k(n^{k+1})$. It gives a polynomial ceiling on the restricted dual, leaving the unrestricted question open.

For each $s$ between three and $k$, sum the indicators of specified strong tournaments on $s$ labels that also beat all labels outside the set. These are literal refinements of cycles since every nontrivial strong tournament contains a directed triangle. The sum $E$ indicates exactly that the leading component has size at most $k$. Indeed each set realizing a summand is the entire leading component, and on the minimum-free domain that component has at least three vertices.

Add the indicators of all specified strong tournaments on $k+1$ labels, with no requirements on the cut. A strong subset must be contained in one component. Thus the added sum vanishes everywhere negative weight is allowed. If the leading component has more than $k$ vertices it contains a strong subset of size $k+1$. Consequently the total is at least one on every allowed positive input and exactly one on every allowed negative input. Summing the column bounds proves the displayed inequality.

For completeness, in a nontrivial strong tournament a shortest cycle has length three by shortcutting a chord or obtaining a shorter triangle. Any cycle shorter than the order can be lengthened by one. Insert a mixed outsider between consecutive vertices that beat it and lose to it respectively. If there is none, the outsiders split into those below the cycle and those above it. Strong connectivity forces both groups and an edge from a lower vertex to an upper one. Replace a single cycle vertex by these two in that order. This proves the required pancyclicity directly. See also [Moon, On Subtournaments of a Tournament (1966)](https://doi.org/10.4153/CMB-1966-038-7).

All summands above are unit columns. The cut tests have degree $\binom s2+s(n-s)$, and the last terms have degree $\binom{k+1}2$ when present. Enumerating the label choices and internal orientations and checking strong connectivity takes polynomial time in $n$ per choice for fixed $k$. No extension variables or dynamic inferences enter.

## Leading component alone

Even if only the **leading** component of a negative tournament must have size at most $k$, a polynomial bound holds for fixed $k$. In fact for $3\le k\le n$ one obtains a bound uniform in $k$, both on the minimum-free domain and in the full model. Write $C_n=2\binom n3$. The bound is

```math
C_n+\sum_{s=1}^k (2n)^s(2^s+C_n) .
```

To see this, extend $E$ to include a singleton leading component in the full model. It is the union of all events that a specified nonempty set of at most $k$ vertices beats its complement. Every such set contains the leading component. Two incomparable sets impose opposite orientations on a pair from the two differences. Thus inclusion-exclusion leaves only strict chains. For largest set size $s$, choose its labels, order them, and insert breaks between successive groups of new vertices. This covers every chain using at most $\binom ns s! 2^{s-1}\le (2n)^s$ choices, allowing overcounts **only in the estimate**. Use each chain once with sign determined by its length.

Let $V$ count cycles. The majorant $E+(1-E)V$ equals one wherever negative weight is allowed, and elsewhere is at least one because absence of a minimum implies a cycle. Products of chain tests with a cycle indicator are zero or allowed columns. For a bare chain test, insert the [Potechin–Zhang identity, Theorem 32](https://doi.org/10.4230/LIPIcs.ICALP.2024.117) on its smallest set at cost at most $2^s$, using the star partition for size one or two. Any local outgoing star there is a full star after imposing the cut. Such columns vanish on the minimum-free domain. All other terms are cycle refinements. This proves the bound. The quantitative variant uses only this published identity as an external comparison step. For fixed $k$ the full enumeration of internal orientations described above also suffices on the smallest set.

In particular superpolynomial mass requires unbounded leading components on negative inputs. There is also a quantitative test against the [quasipolynomial upper construction](../ge-primal/proof.md) reviewed in [ge-check-two](../../results/ge-check-two.json). With $t=\log_2 n$, matching total weight $2^{t^2/2-O(t)}$ would require

```math
k\ge t/2-O(1)
```

since the logarithm of the displayed bound is at most $k(t+2)+3t+O(1)$. This implication concerns a hypothetical lower witness at that scale. It does not assert tightness of the upper construction.

[Cut replay](cuts.py) checks every labeled tournament from three through six labels for each applicable cap. It compares the chain indicator with reachability, tests both inequalities on their domains, and tests the fixed-component equality condition. It does not enumerate the expansion of the external identity.
