# Combining deletions and insertions at one negated signal

## Model

Use nonuniform Boolean DAGs with binary AND and OR, constants, unrestricted depth and sharing. A circuit of size $s$ uses one NOT, applied to a positive signal $G$. Freeze its output simultaneously at every consumer, first to zero and then to one. This gives positive $`A\le B`$, each of size at most $`s-1`$, with

```math
F=A\lor (B\land\neg G).
```

Assume $F$ is increasing **on the whole cube**. A set denotes its incidence vector. For a true $x$ with $`G(x)=0`$ we have $`B(x)=1`$ and $`A(w)=1`$ on every high $`w\supseteq x`$, where high means $`G(w)=1`$. Dually if $y$ is false, then $B$ rejects every low subset of $y$. These are the only semantic implications needed below. They apply outside the interval where the answer is requested.

A *site* evaluates the two frozen branches on one word. In a universal construction the processing between sites is positive, may depend on $G$ and the requested interval, and is the same for all compatible $A,B$. Raw inputs, repeated calls, both answers, unlimited sharing and arbitrary positive processing are allowed. Lower bounds on this model leave inspection of the branch descriptions open. The constructions themselves give ordinary positive circuits, including the charge for every branch copy.

## An exact criterion on the full cube

Let $`u_1,\ldots,u_m`$ be a menu of positive maps with $`u_j(x)\supseteq x`$. Include the identity. Supply the sites at $`x\setminus\{i\}`$ for every coordinate $i$ and at $`u_j(x)`$ for every $j$. For each high $y$ define

```math
I_y=\{i\in y:G(y\setminus\{i\})=0\}.
```

These are the positions common to every minimal high set inside $y$. Indeed an element can be avoided by a minimal high set precisely when it can be deleted without turning off $G$.

**Theorem.** A universal positive output from these sites works exactly on the whole cube if and only if

```math
\forall y\text{ high}\quad \exists j:\quad u_j(y)=y,\qquad G(u_j(I_y))=1. \qquad (1)
```

When (1) holds one can charge $`O((n+m+1)(s+1)+\sum_j\mathrm{size}(u_j))`$ binary gates on $n$ bits. The construction even works on any specified domain if (1) holds just at its high false inputs. It is enough there to replace $`I_y`$ by the possibly larger set $`\{i:B(y\setminus\{i\})=0\}`$.

**Construction.** For the proof define a decreasing set

```math
L(x)=\{i:B(x\setminus\{i\})=0\}.
```

Use the positive expression

```math
B(x)\ \land\ \bigwedge_{j=1}^m
   \big( A(u_j(x))\lor\neg G(u_j(L(x))) \big). \qquad (2)
```

No complemented signal is needed. The vector of singleton replies is the complement of $`L(x)`$. Feed it to the dual of $`G\circ u_j`$, obtained by exchanging AND with OR and the two constants. This uses the same number of gates. Compute the singleton replies once for the whole menu. A constant insertion $`u_j(x)=x\cup S_j`$ uses only wires.

Every true $x$ passes $B$ and has $`L(x)\subseteq x`$. If the guard at $`u_j(L(x))`$ is high, then the guard at $`u_j(x)`$ is high as well, so the first term passes by total monotonicity. On a false $y$ either $B$ rejects or $y$ is high. Now $`I_y\subseteq L(y)`$ since every low subset of $y$ is false for $B$. The index in (1) makes both parts of the corresponding disjunction false. This proves (2). For the branch-specific variant use the condition with $`L(y)`$ directly.

## Why missing the condition defeats all postprocessing

For a low $X$ and high $`Y\supseteq X`$ define two targets, using separate runs of the same construction,

```math
h_X(z)=[X\subseteq z],\qquad g_Y(z)=[z\not\subseteq Y].
```

For either target $f$ supply $`A=G\land f`$, $`B=G\lor f`$. These are legitimate positive branches with a one-NOT presentation of $f$, using $`O(n+1+\mathrm{size}(G))`$ gates. Demand one at $X$ in the first run and zero at $Y$ in the second. A common size cap may include unused gates. The two runs refer to different targets. The condition that $F$ is increasing therefore creates no contradiction.

In any positive construction, take the first site with a drop on either reply. Its inputs $`w_X\subseteq w_Y`$ are ordered, even if earlier calls affected the inputs. The branch values imply

```math
\begin{aligned}
A\text{ drops}&\ \Longrightarrow\ G(w_X)=1,\quad w_X\subseteq w_Y\subseteq Y,\\[0pt]
B\text{ drops}&\ \Longrightarrow\ G(w_Y)=0,\quad X\subseteq w_X\subseteq w_Y .
\end{aligned} \qquad (3)
```

This is the [first-drop argument for ordered branches](https://github.com/amcnamara/research-complexity/blob/77c773cf3b3473c8a9b6161e58d933cd1cc54521/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-pairs/calls.md#the-first-drop).

If (1) fails at $y$, take $`X=I_y`$, $`Y=y`$. The identity option ensures $X$ is low. No singleton deletion can cause an $A$ drop on a low input. A $B$ drop by deleting a pivot of $y$ would lose an element of $X$, and any other deletion keeps $y$ high. An extensive site cannot cause a $B$ drop. An $A$ drop there would give (1). Thus the replies and raw bits remain ordered, precluding the required output. The same argument excludes a distribution over these constructions with pointwise success strictly above one half by taking the same random seed in both runs. Even the two marginals cannot have the required order.

## Consequences for fixed masks and adaptive changes

For fixed insertion sets $`S_j`$ including the empty set, (1) asks that some $`S_j\subseteq y`$ raise the pivots of $y$ to high. The minimum number of nonempty sets is exactly the minimum cover by these conditions over all high inputs with low pivot set. If the menu is closed under subsets, the obstruction also holds when each site adaptively discards at most one present bit and adds positions from any one allowed mask. At an $A$ drop, the actual addition $`w_X\setminus X`$ belongs to the menu, is inside $Y$, and raises $X$. A $B$ drop would still require removing a pivot outside $X$. For an arbitrary menu the exact criterion above concerns the supplied fixed sites.

For the menu of all sets of size at most $p$, define

```math
\lambda(G)=\max_{y:G(y)=1}\ \min_{\substack{W\subseteq y\\G(W)=1}}
                 |W\setminus I_y|, \qquad (4)
```

with empty maximum zero. Then $`p\ge\lambda(G)`$ is necessary and sufficient for universal full-cube simulation even with **adaptive** positive sites allowed to discard one bit and add $p$ simultaneously relative to the original input. Indeed (3) requires either an addition inside $Y$ raising $X$, or a deletion from $Y$ avoiding $X$ that makes $Y$ low. This applies to the actual query words regardless of prior answers. Conversely (2) suffices, at cost $`O((s+1)(n+\sum_{j=0}^p\binom n j))`$ for $`p\le n`$. In particular $`p=O(1)`$ is polynomial. Arbitrarily many prior edits may not be accumulated outside the stated radius.

On a band the same obstruction requires **both** endpoints in the band. The pivot set can be much too light. A different criterion is needed there.
