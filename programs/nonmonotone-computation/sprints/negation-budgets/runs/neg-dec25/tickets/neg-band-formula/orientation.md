# Paying for negative choices along a proof path

Here is a sufficient condition for a **single** polynomial monotone simulator, even when a positive proof requires many negative literals. It also specifies a gate-by-gate proposal that the [hole inputs](splice.md) defeat. No source call, oracle or advice restriction is used.

Let a binary De Morgan formula of tree size $s$ and AND depth $h$ compute a total monotone function $f$ on $N$ bits. Count leaves in $s$. Let $B$ be any set of inputs, for instance all layers in a central interval. A proof of a positive chooses one child of every reached OR and both children of every reached AND, ending in literals true at the input or constant one.

## Which negative requirements have to agree?

At each AND $g$ take the variables with complementary occurrences across its two children, in either order. Remove those already taken by strict ancestors. Call the resulting set $`C_g`$. This is computed from the whole formula. Orient each variable in $`C_g`$ either positive or negative, with a law $`\mu_g`$ fixed before the input. Correlations **within** one orientation are arbitrary. For a fixed true proof $T$ let $`p_g(T)`$ be the probability that the orientation agrees with all uses in $T$ below $g$ of the variables taken there. Use charges

```math
b_g(T)=\left\lceil\log_2(1/p_g(T))\right\rceil,
```

with infinite charge for probability zero. For example with independent fair signs this counts the distinct variables taken here that the proof actually uses. A law tilted toward positive signs may be much cheaper if the requirements are asymmetric.

**Sufficient condition.** Suppose for every positive in $B$ there exists one true proof for which the sum of charges along *each* root-to-leaf path is at most the integer $L$. There is a deterministic monotone formula exact on $B$ with size

```math
O\left((N+1)s^2\,20^L {h+L\choose L}\right). \qquad (4)
```

If each AND has a fixed integer allowance majorizing its charge in all the chosen proofs reaching it, with sum at most $L$ on every path of the source tree, the binomial factor can be dropped. This version permits arbitrary depth. In particular either fixed allowances of logarithmic path sum or proof-dependent logarithmic cost at logarithmic AND depth gives polynomial size for polynomial $s$. The exponent depends on the constants in these bounds. There is no cost for finding good laws in this nonuniform existence statement. The constructed circuit contains only fixed choices and ordinary gates.

## Construction

An orientation chosen at a gate is inherited by both children. Replace a disallowed literal by zero. Replace an allowed negative literal by one and keep an allowed positive input as itself. Unoriented literals are allowed. Constants stay unchanged.

Whatever the choices, **every** proof of the output formula determines a consistent signed proof in the original tree with all its positive leaves present. To see this, project each trial back to its source gate, choosing just one successful trial at a disjunction. Any two opposite occurrences used in the projected proof have an AND as their lowest common ancestor. That variable was oriented at that AND or earlier and both occurrences inherited the same sign. This rules out the pair. Set just the required positive variables to one. The original formula accepts that assignment, so monotonicity gives acceptance at the tested input. In particular the construction has no false positives anywhere.

Construct a random tree with remaining integer budget $l$ and requested failure probability $`0\lt\delta\le 1/2`$. Start with $`l=L,\delta=1/2`$. For each node $g$ let $`s_g`$ be its source subtree size. At an original OR use both child constructions and OR their outputs, passing the same budget and error. At an AND take the OR of the following alternatives.

* For charge zero take one fixed orientation in the support of $`\mu_g`$. Recurse at both children $v$ with budget $l$ and error $`\delta s_v/s_g`$. AND their outputs.
* For each $`1\le b\le l`$ use $`\lceil 4\cdot 2^b/\delta\rceil`$ independent trials. Each samples an orientation from $`\mu_g`$ and ANDs independent child constructions with budget $`l-b`$ and error $1/2$.

Fix a positive and its promised proof. Conditional on inherited orientations agreeing with that proof below the current node, induction gives success probability at least $`1-\delta`$ whenever all remaining proof paths fit the budget. At an OR follow the proof's child. At a zero charge every supported orientation agrees, and the two error budgets sum to at most $`\delta`$. At positive charge $b$ a trial succeeds with probability at least $`2^{-b}/4`$. The probability that all fail is at most $`\exp(-1/\delta)\le\delta`$. Leaves work by construction.

OR together $N+1$ independent root copies. The union bound over at most $`2^N`$ positives gives a fixed successful tree for the entire test. These choices are made once. The argument also permits positive inputs at different weights to use different proofs.

## Accounting

Fix a source node and a sequence of charges on its AND ancestors. At most $`{h+L\choose L}`$ such sequences have total at most $L$, including sequences with zeros. Only positive charges multiply the copy count along this path. Write $`g_1,\ldots,g_j`$ for their nodes and $`\delta_i`$ for their incoming errors. Between consecutive positive charges the error starts at $1/2$ and can shrink only by child-to-parent size ratios. Thus $`1/\delta_1\le 2s/s_{g_1}`$ and $`1/\delta_i\le 2s_{g_{i-1}}/s_{g_i}`$ thereafter. Their product is at most $`2^j s`$. Therefore the copies for that sequence are at most

```math
\prod_{i=1}^j\frac{5\cdot 2^{b_i}}{\delta_i}\ \le\ 10^j 2^L s\ \le\ 20^L s.
```

This includes the empty sequence with no duplication. Summing over source nodes counts the child copies, which also pay within a constant factor for all binary trial conjunctions and disjunctions. This proves (4). With fixed allowances keep only the assigned alternative at every AND. Its success bound remains valid, and each node now has just one charge sequence.

## Why one global orientation can be expensive

As a baseline, enumerate all sets of up to $m$ negative variables, orienting exactly those variables negatively and the rest positively. OR the resulting formulas. This costs $`O(s\sum_{i=0}^m {N\choose i})`$ and works whenever each tested positive has some proof with at most $m$ distinct negative variables. The same consistency proof gives soundness. This baseline applies to the signed example with $`m=d`$.

On the hole input of $u$ in that example, a successful orientation must preserve exactly the holes as negative choices among the $Y$ entries. Indeed the left side needs the unique marked entries of $W$ and the right side needs every other $Y$ entry. The other branches cannot accept there even after orientations, since they are positive and false. Thus a global list needs $`q^d`$ choices. More strongly, all these $Y$ entries are fresh at $`A\land B`$ and the required orientation events there are disjoint across the $`q^d`$ inputs. For every law at least one has probability at most $`q^{-d}`$. The logarithmic path condition fails on that particular signed tree. The [balanced cut bound](splice.md#splicing-after-arbitrary-rewriting) explains why arbitrary state sharing with low label overlap still fails on the interval. The [high-overlap rewrite](control.md#full-cube-upper-bound-when-the-interval-is-wide) escapes both arguments.

For a positive control take a conjunction of $m$ disjoint copies of the one-row version with $`q=16`$, eight labels and 384 bits including padding per copy. The construction works at these parameters by direct inspection of the point count and padding. The product of the hole inputs has weight exactly half the combined length. A single list of global orientations needs $`16^m`$ entries even on that layer. Yet independently at each local $`A\land B`$ choose uniformly among its sixteen hole patterns. A positive using this conjunction can always use a proof agreeing with the true hole, at cost four. All other ANDs have no fresh complementary pairs. Fixed allowances therefore have path sum four even on an unbalanced product tree. Equation (4) without its binomial gives a polynomial simulation on the entire cube. Direct local enumeration also works in this example.

This result permits many local choices in parallel. Arbitrary formulas need not meet the path condition, and a favorable restructuring must still be justified. Unfolding an arbitrary DAG can be exponentially expensive.
