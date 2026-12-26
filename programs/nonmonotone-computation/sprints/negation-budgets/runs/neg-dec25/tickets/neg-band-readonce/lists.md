# When the weighted test beats first-hit lists

Consider [the disjoint rows (4)](rows.md). Compare with [CHAIN's first-hit sweep](https://github.com/amcnamara/research-complexity/blob/354acd5210b66ff782944a7cff762d7417c26a32/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-distance/sweep.md). A rule accepts when all bits of a set are on, or rejects when all bits of a set are off. Take the first matching rule. Count the default as one unconditional rule. Denote the shortest length by $`L_*`$.

## A polynomially equivalent price for this list model

Let $`u_i=\prod_j r_{ij}`$, the number of minimal ones of row $i$. Define

```math
K=\min_{S\subseteq [m]}
   \left(1+\sum_{i\in S}u_i+\prod_{i\notin S} b_i\right),
\qquad L_*\le K\le (n^2+n+1)L_* . \qquad (8)
```

Here $m$ counts rows. For the upper bound accept on every minimal one in $S$. Then reject on all ways of specifying an empty clause in each remaining row. Default to acceptance. An empty product gives one vacuous rejection rule.

For the converse restrict to any nonempty row subset $T$ by setting all other bits to zero. Delete impossible rules and simplify the others. For each retained row $i$ the high test family consists of single-port choices in every clause of that row, with other rows empty. There are $`u_i`$ such words. The low test family consists of words with exactly one empty clause per row and every other bit on. There are $`v=\prod_{i\in T} b_i`$ such words.

Read the rules until either a row has had at least $`1/n`$ of its high family decided, or at least $`1/n`$ of the low family has been decided. Include the rule reaching this threshold.

* An accepting rule serving a previously undecided high word in row $i$ can name only its chosen ports. If it leaves out a whole clause, at least $`1/b_i`$ of the low family matches it, by choosing that clause empty in row $i$. Some such word is still undecided, impossible. Thus the entire high word must be named. The rule serves at most one new high word.
* A rejecting rule serving a previously undecided low word can name only absent ports in its selected holes. If it omits even one absent port in some row $i$, a high word of row $i$ using that port matches the rejection, regardless of its choices elsewhere in the row. This accounts for at least $`1/r_{ij}`$ of that high family, where $j$ is the hole. Again some such word is undecided. Thus all selected holes must be named in full, and at most one new low word is served.

Since the denominators in this argument are at most $n$, the stopping point gives

```math
n L_*\ge \min\left(\min_{i\in T}u_i,\ \prod_{i\in T}b_i\right). \qquad (9)
```

Take $`S=\{i:u_i\le nL_*\}`$. If the complement is nonempty, (9) bounds its product by $`nL_*`$. Otherwise the product is one. Since $`m\le n`$, this proves (8). In particular polynomial first-hit lists exist exactly when some cut of the rows has both charges polynomial. This deals with arbitrary interleaving, and the original rules may refer to positions in many rows. The criterion concerns the signs and answers in the definition above.

## One example separating the tests

Take integer $k$ large, $`M=2^k`$, and use distinct variables in all clauses. There are three parts of the same OR in (4).

* An intermediate collection has $`a=\lceil k/\log_2\log_2 k\rceil`$ rows of $`b=\lceil k\log_2 k\rceil`$ clauses, all of size three.
* One long row has $M$ clauses of size three.
* There are $M$ short rows each with three clauses of size three.

There are $`n=3ab+12M=\Theta(M)`$ inputs. Every input is essential to the guard, since it can be the only way to fill one clause of the only potentially full row. The binary guard costs $`n-1`$ gates. The construction uses no ignored padding.

**Polynomial positive DAG.** At $`d=k`$ in (5) the short rows contribute zero, the long row contributes $`O(k)`$, and the intermediate rows contribute $`O(a\log\log k)=O(k)`$ in all. For smaller $d$ use the cap $d$, and for larger $d$ use monotonicity of the sum. Thus $`\tau=O(k)=O(\log n)`$. Every polynomial source with this guard admits a polynomial simulation. In the original orientation this is a read-once AND of ORs of three-input conjunctions.

**Superpolynomial first-hit cost.** Take just the intermediate rows in (9). Their individual count is $`3^b`$ and the low count is $`b^a`$. Even divided by $n$, the smaller is $`2^{\Omega(k\log k/\log\log k)}`$. This exceeds every fixed power of $n$. In particular a first-hit list followed by the linear sweep cannot explain the polynomial gate bound here. This is a lower bound on the representation length before any circuit simplifications.

**Exponential optimized boundary price.** Use [the full-cube price](https://github.com/amcnamara/research-complexity/blob/ab05faa20400f8c36cb2f7fc9d5e143bbebd20bb/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-distance/transfer.md) $`P(G)`$, minimizing over all increasing replacements $H$ the smaller boundary count plus one, multiplied by $`\sum_{j=0}^t\binom n j`$. Height $t$ counts words in a chain of disagreements. For $`t\ge M`$ the binomial charge alone is exponential in $n$. Otherwise do the following two restrictions.

1. Leave the long row free and force all other rows to fail by emptying one clause of each. In the short rows this leaves $`6M`$ inactive positions. Fix at least $M$ of those positions on and at least $M$ off. Every input of this face can be raised and lowered by $t$ such positions without changing $G$. A disagreement would persist through $`t+1`$ words by raising a low word or lowering a high word. Hence $H$ agrees on this face, so it has at least $`3^M`$ minimal ones.
2. Leave all short rows free. Force the long row and the intermediate rows to fail by emptying one clause of each. The remaining $`3(M-1)`$ long-row bits again provide the required slack. Hence $H$ agrees on the short rows and has at least $`3^M`$ maximal zeros.

A restriction cannot increase either boundary count since one can restrict the original minimal-term DNF or maximal-zero CNF. Therefore $`P(G)=2^{\Theta(n)}`$, including both directions optimized together.

**Exponential explicit two-port row lists.** [SIGN's two-port row cover](https://github.com/amcnamara/research-complexity/blob/c113d262ec3b2848ba59da2e69b7088e9d5d231a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-tribes/mixed.md) allows repeated labels in its explicit rows. Even such lists cannot represent this example succinctly. Restrict (4) to the long row by emptying all other rows. Every satisfiable 2-CNF disjunct must imply occupancy in each triple. On the assignment with just that triple empty and all other variables on, some clause must fail, so on single-port orientations at most two choices in that triple are possible. Thus at least $`(3/2)^M`$ rows are needed. This argument uses positive labels and constants. For the dual restrict to the dual of the short rows. Each of its $M$ factors requires one of three complete triples. Any 2-CNF row implying the guard permits at most two of the choices per factor on words with just one triple per factor. Otherwise the coordinatewise majority of three solutions with distinct choices in that factor makes it empty. A 2-CNF is closed under this majority, since two strict majorities out of three intersect. Hence at least $`(3/2)^M`$ rows are needed for the dual, exponential in $n$.

The polynomial construction uses general clause sizes directly. The list and price comparisons survive exchanging the two orientations because duality exchanges the rule types and the two boundaries. All lower bounds here concern specific representations, while the upper bound supplies an ordinary circuit for every choice of the branches.
