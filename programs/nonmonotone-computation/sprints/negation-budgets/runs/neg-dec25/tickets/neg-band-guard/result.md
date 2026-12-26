# When can a growing band tolerate one negated signal?

**BAND · middle · candidate.** Bounded height of disagreement transfers efficient elimination from one guard to another. This gives polynomial positive circuits for a class with exponentially many minimal ones and maximal zeros, including examples where every common construction using only insertions or only deletions at the frozen branches needs superpolynomially many calls. The unrestricted question for a polynomial source with one arbitrary NOT remains open.

## One common circuit on the whole interval

Take binary AND/OR DAGs with constants, free wires, unrestricted depth and fan-out, and one NOT on a positive signal $G$. Count all gates, including the NOT, in the supplied size $s$. Assume the single output $F$ is increasing on the **whole cube**. Freezing that one gate simultaneously at every use gives positive $`A\le B`$, with $F=A$ when $G=1$ and $F=B$ when $G=0$. We require exact answers on all weights $`[a,b]`$ at once. Put $`d=b-a`$. The first growing test below uses even $n$, $`a=n/2`$ and $`d+1=\lfloor\log_2\log_2\log_2 n\rfloor`$.

Choose a positive guard $H$ of size $h$. Let $t$ count the largest number of words on a strictly increasing chain in the band where $G$ and $H$ disagree. The [replacement theorem](height.md) moves the NOT from $G$ to $H$ at total size

```math
O\left(h+(s+n^2+1)\sum_{j=0}^{\min(t,n)}\binom n j\right).
```

It produces ordered positive branches for a total increasing extension, zero below the band and one above. A wrong answer surviving the deletion recursion would force a descending chain of high disagreements. A missed true answer gives an ascending chain of low disagreements. Weight tests inside every state terminate these chains at the band boundaries. Sharing states indexed by subsets pays the binomial sum. For fixed $t$ any polynomial elimination theorem for $H$ transfers, with one degree independent of width if the representative theorem has that property. The representative may be supplied nonuniformly. This argument does not find it.

The [pivot criterion](core.md) gives one source of representatives. It combines the positions common to all minimal high witnesses inside a word with a menu of insertions. A successful insertion fixes the word and makes those common positions high. [The dense construction](dense.md) combines this criterion with height one. It uses collisions, full blocks and a predicate on complete choices, then changes the outer layers. Even the parity choice has both boundaries exponential. For every compatible source the binary gate cost is $`O(n^3(s+n^2+1))`$. In the same family every positive DNF or CNF representative at any fixed disagreement height needs superpolynomially many entries. No two fixed bounds on the numbers inserted and deleted per site suffice, even if both kinds of change are allowed simultaneously. The polynomial construction sometimes inserts an entire block.

## Sharp obstruction for common branch access

Here one site receives a word computed positively from the raw input and earlier replies and returns both frozen branches on it. The construction can depend on the guard. It is common to all compatible branch pairs. Every upper construction above pays for gates and copies. The following site lower bounds allow free positive processing and even a common distribution of constructions with a cap on each draw and fixed pointwise success above one half.

At the first growing width, for $`1\le t\le\lceil d/2\rceil`$, the [two-cutoff guard (11)](prices.md) agrees with one projection except on two strips of height $t$. It also has both boundaries exponential. The minimum site counts satisfy

| Available queries | Sites |
|---|---|
| Arbitrary positive queries | $`n^{t+o(1)}`$ |
| Only subsets, or only supersets, of the raw word | $`n^{d-t+1+o(1)}`$ |

The upper bounds need only polynomial further cost per site. At height one the mixed cost is linear. The lower bounds compare two legal targets at comparable inputs. Before any reply drops, their queries remain ordered. The first drop forces both images into the input interval on the same side of the guard. Counting how many pairs one site can cover gives the bounds. The witnesses individually have small positive descriptions, so a compiler inspecting the branch circuits can evade this argument.

[The interval theorem](interval.md) also makes this condition sufficient for a fixed list of positive query maps with identity and unrestricted processing. With radii $p,q$ measured from the raw word, **every** low-to-high interval must allow either raising its bottom by at most $p$ insertions or lowering its top by at most $q$ deletions, inside the interval. Adaptivity leaves feasibility unchanged. For arbitrary guards on $`1\le d\le n/4`$, putting $`k=\lceil d/2\rceil`$, the logarithm of the worst minimum site count with free processing is $`k\log_2(n/k)+O(k)`$. The general upper bound may spend exponentially many gates after the queries.

At unit radii the condition says that the restriction to each subcube inside the band is linear read-once. [Disjoint threshold trees](interval.md#polynomial-cost-for-a-tree-of-threshold-gates) and [weighted thresholds](weighted.md) admit polynomial gate implementations whenever the condition holds. For general guards there is a specific trap. The [exact lower-witness bit (19)](witness.md) can cost $`2^{\Theta(d\log(n/d))}`$ binary gates in a common positive construction for growing $d$, even on legal replies and even though one insertion round suffices for the **final** answer. Only this separate gate lower bound uses the external sparse matching premise. The graph indexes the branches. It lies outside the bits counted in the band.

## Remaining test

The [comparison](comparison.md) distinguishes the earlier full-cube majority price, the mask identities, the signed-call obstruction and the common-degree criterion. Universal branch access cannot prove the desired common degree at arbitrary guards. Unrestricted rewriting can use the two DAG descriptions. The first missing implication is a positive circuit of fixed polynomial degree for every such pair on some diverging band, or an obstruction surviving that redesign. Even a resolution for one NOT would leave the unrestricted ordinary-source premise of the general saving argument open.

A narrower next decision concerns all guards passing the unit-radius condition. Can a polynomial positive circuit separate the legal true and false replies **only where** $`A(x)=0,B(x)=1`$? Outside that set the branches already decide. A separator there suffices by AND with $B$ followed by OR with $A$. The hard instance for (19) has $`A(x)=B(x)=1`$ at the encoding point. It pinpoints why charging for the entire intermediate bit can give the wrong prediction.

## Verification and replay

* [Height.lean](Height.lean) proves `down_chain`, `up_chain` and `transfer` for the actual directed recursions and clipped ordered branches. [Sites.lean](Sites.lean) proves `fix`, `first_drop` and `interval` for the pivot formula, ordered query comparison and existential separator. Lean 4.19.0 reports only `propext`, `Classical.choice` and `Quot.sound` for each of the six declarations. The gate counts, adaptive counting, threshold implementations, dense examples and matching reduction are mathematical arguments outside those checks.
* [check.py](check.py) covers all 20 increasing three-input guards, 2,288 legal triples, 2,784 crossing and budget combinations, 63,416 pivot checks, 100,008 table outputs and 457,600 transfers across guards and intervals. Removing the per-state cutoffs gave 1,274 erroneous evaluations. A separate 16-bit example used the pivots alone, a block and a pair on 14,406, 13,596 and 31,360 high words respectively.
* [gates.py](gates.py) builds binary circuits for two projection targets per parameter triple $`(n,d+1,t)`$. At $`(8,3,1),(10,4,2),(12,5,2),(12,6,3)`$ it used respectively 17, 111, 157 and 597 sites and 454, 3,153, 6,722 and 17,684 gates. All eight full truth tables matched the clipped targets. Shortening each depth by one produced errors in all eight controls.
* [prefix.py](prefix.py) agrees with direct minimization in 786,432 five-bit tests, including arbitrary replies, zero weights, ties and a weight of $`2^{67}`$. [witness.py](witness.py) checks 156,416 reply cases on a four-row cycle host. At the common top word the witness exists for 31 of 256 subgraphs while the output is always one. This small host checks the encoding only.

From the repository root run

```sh
T=programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-guard
python3 -B "$T/check.py"
python3 -B "$T/gates.py"
python3 -B "$T/prefix.py"
python3 -B "$T/witness.py"
(cd lean && ~/.elan/bin/lean "../$T/Height.lean" && ~/.elan/bin/lean "../$T/Sites.lean")
python3 -B -m unittest discover -s research -t .
node graph/github_math.cjs "$T"/*.md
node --test graph/test_markdown_math.cjs
```

This is a candidate for independent checking. Verification of the local lemmas, the external premise and literature priority are separate questions.
