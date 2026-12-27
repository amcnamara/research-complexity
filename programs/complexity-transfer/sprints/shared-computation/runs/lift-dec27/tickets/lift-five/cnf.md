# Counting supports after an adaptive loss

Use [the full binary model](split.md), with $k=4$ or $5$. A support $G$ is a set of original ports meeting every positive row. For any nonempty class $W$ of negatives put

```math
h_k(y)=\min\{|G|:G\text{ is a support},\ \sum_{j\in G}y_j\le k\},
\qquad H_k(W)=\max_{y\in W}h_k(y).
```

This measures the smallest contradictory list of forbidden address tuples, with at most $k$ exceptions to the actual zeros of the given column. It is between eight and $L$ since all original zeros together meet every row. Every separator must use at least $`H_k(W)`$ different inputs. Indeed for a given edited negative take the used inputs zero on it. If some row missed them all, on the used inputs the negative would dominate that row, contradicting monotonicity. The used inputs can be taken just in the output cone, so $`g_k(W)\ge H_k(W)-1`$.

On $`V_\oplus`$ the value $`h_k`$ is independent of the column. Flip all addresses by the offset to recover the original signs. Thus it is the minimum size of a contradiction made of **some** original clauses and at most $k$ further forbidden triples on available scopes. The extra tuples get real occurrence labels. There is no need for different labels on a scope to permit several extra tuples. By the [constant-table argument](split.md#columns-containing-constant-tables),

```math
H_5(V)=H_5(V_\oplus).
```

At four this deduction does not follow. One must also count restrictions having constant tables and jointly unate binary constraints if the split test fails.

## A sharp size criterion for shared monotone CNF

Let $C$ minimize physical binary gates over separators represented as ANDs of ORs and admissible maps on the full set $V$. Any binary AND network can combine the clauses. OR gates may share arbitrary subcomputations among clauses. Put $`H=H_k(V)`$, $`P_k(L)=\sum_{j=0}^k\binom Lj`$ and take $`\alpha=3/4`$ at five and $`\alpha=1/4`$ at four. Then

```math
(8-k)p-1\ \le\ g_k(V)\ \le\ C\ \le\ L H^2\,96^{2H}.
```

Moreover for $H\gt8$,

```math
C \ \ge\ \frac{2^{\alpha(H-k)}}{P_k(L)}.
```

Both support estimates work also for the all-mixed class alone, using its own $H$ and $`\alpha=3/4`$ at either budget. The first lower bound in the display uses private constant words and is asserted only for the full problem.

**Counting small supports.** A support minimal under inclusion is connected in the graph joining ports whose scopes share a variable. Otherwise different components use disjoint variables, and partial assignments missing each component could be combined to miss the whole support. A minimizer defining $`h_k`$ is inclusion-minimal. The closed neighborhood of any port has size at most 96. For $r$ ports, record a starting port and a walk traversing each edge of a spanning tree twice. The visited set recovers the support. There are at most $`L\cdot96^{2(r-1)}`$ such walks. AND the ORs of all connected supports up to size $H$. Charging $r$ gates per support suffices. On each distinct word erase the ones on a first minimizing support. This proves the upper bound with the specified map quantifier.

**Necessity.** Take a hardest column and one table preimage. Keep constant tables fixed. At five we can take an all-mixed preimage. Vary independently the orientation of every mixed table. All these columns have the same $`h_k`$ by address flips. They need not be different words. Use the uniform distribution on the orientation bits only as a counting device.

Since $H\gt8$, no block can have four or more zeros. Otherwise its own eight ports would work. Every active block therefore has at least two mixed variables and at most two original zero ports. For any one OR clause of the separator its distinct inputs form a support, since every positive satisfies that clause. If it can reject any edited word in the orbit, its support has size $`r\ge H`$. Guess at most $k$ exceptional inputs among its ports. For the clause to reject after editing, the remaining $`R\ge H-k`$ ports must all have originally been zero for some such guess.

For a feasible guess, every one of these $R$ positions prescribes at least two mixed orientations, and each orientation occurs in at most four blocks with at most two such positions per block. Hence at least $`R/4`$ independent bits are fixed. In the all-mixed case each port prescribes three bits and a variable can be used at most four times, giving $`3R/4`$. Thus the rejecting fraction for one clause is at most $`P_k(L)2^{-\alpha(H-k)}`$, even allowing arbitrary choice of losses. All orientations must be covered. Each distinct support needs a distinct OR output gate since $r\ge8$, regardless of sharing. This proves the lower estimate.

Consequently **polynomial shared CNF cost is equivalent to $`H=O(\log N)`$**, and cost $`2^{\Omega(N)}`$ is equivalent to $`H=\Omega(N)`$. For unrestricted alternation of monotone gates the upper bounds persist. The OR counting lower argument ends at the CNF subclass. Expanding a general shared DAG into an AND of ORs has no such cost guarantee.

## Tests on candidate encodings

* On the all-mixed class a sublist of $m$ clauses whose satisfying assignments project onto at most $k$ words of one available scope gives $`H_k(V_\oplus)\le m+k`$. Add exactly those prohibitions. The projection can include variables unused in the sublist, counted with both values. For example, locally forcing one variable gives at most four words on any incident triple. A four-pattern definition, including a binary parity gate with its output, already suffices at four. At five, $`m=O(\log N)`$ gives polynomial full cost. This proves the supervisor's projection test with a size estimate.
* In the other direction, suppose for **every** choice of at most $m$ occurrence labels there is a distribution of assignments satisfying those clauses with probability one and giving each tuple on **each chosen scope** probability at most $`1/(k+1)`$. Then $`H_k(V_\oplus)\gt m`$. Take the labels of a proposed small support, including those of the extra tuples. The original zeros cannot cover an assignment in the distribution and the extra tuples together have probability at most $`k/(k+1)`$. The same law must control all the chosen scopes simultaneously. This criterion is sufficient only.
* For instance, on an incidence forest of distinct scopes with original forbiddances contained in a complementary pair per scope, put the uniform law on the other six words at each triple. Each single-bit marginal is fair. Root each component at a variable with a fair bit, then extend each triple conditionally on the already assigned parent. Induction gives the specified six-word marginals. The argument works also if the triples have consistent coordinate flips making them not-all-equal and a three-coloring with all three colors present on each scope. Give the colors one uniform nonconstant three-bit word and undo the flips. These are local feasibility tests. Extending such a law to the entire contradictory formula is impossible. In particular a supply of six choices checked separately at each triple gives no such conclusion.

These criteria impose no distribution on positive or negative inputs of the separation task. The estimates do not exhibit a family with linear $H$ or transfer a CNF lower bound through arbitrary alternations.
