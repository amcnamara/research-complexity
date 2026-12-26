# How many gates above a tree can matter?

**Supervisor calculation for [reuse](../../../../../OBLIGATIONS.md).** A total increasing bit with $n$ essential inputs and a circuit of size $`n-1+k`$ has a positive circuit of size at most $`2(n-1+k)+2^{9k+1}`$. This works at any NOT budget. In particular logarithmic excess gives polynomial positive size even if all shared wires and all NOTs change. For any fixed $`\delta\gt0`$, a polynomial bound for removing the last NOT on essential inputs with at most $`n^\delta`$ excess would imply polynomial deletion at every budget. The gap between these two regimes remains open.

Here size counts binary AND and OR and every unary NOT, including input complements. Inputs, constants and fan-out are free. All results are exact, nonuniform and for one output, with no depth bound. Take $`n\ge1`$. Fix inessential variables to constants first. Constant outputs need no gates.

## Two positive maps and a smaller circuit

Propagate constants and drop unreachable nodes. Denote the remaining binary and unary counts by $B$ and $q$. Count outgoing wires with multiplicity and merge repeated input nodes of the same name. Every vertex except the root has at least one outgoing wire. Subtracting the number of nonroot vertices from the number of wires gives

```math
e=(2B+q)-(n+B+q-1)=B-n+1,\qquad e+q\le k.
```

Mark each vertex with at least two outgoing wires and each NOT. Cut every outgoing wire of these marked vertices, leaving a formal leaf at each consumer. The leaves keep their sources' names, including repeated names. There are at most $`L=2e+q`$ such leaves because $`d\le 2(d-1)`$ at outdegree $`d\ge2`$. The resulting trees have at most $`e+q+1`$ roots in total. Each tree is positive except for a possible NOT at its root. Set aside that NOT for reattachment. An isolated raw input can itself be a tree.

In each positive tree with $j$ formal leaves, keep the branches joining two subtrees containing formal leaves. For $`j\ge1`$ there are $`j-1`$ such forks. The paths from leaves and forks to the next fork or to the top give at most $`2j-1`$ segments, including empty ones. Along a segment the carried bit $v$ encounters AND and OR with private side trees. No raw variable in those trees is used elsewhere, since repeated inputs were marked. If $j=0$, use a single new input in place of the whole positive tree.

For a segment write $h(v)$ for the result when its private inputs are fixed. Empty segments do nothing. Use these replacements on the others.

| Operations present | New expression | Positive encoding from the old inputs |
|---|---|---|
| AND alone | $`b\land v`$ | $`b=h(1)`$ |
| OR alone | $`a\lor v`$ | $`a=h(0)`$ |
| Both | $`a\lor(b\land v)`$ | $`a=h(0),\ b=h(1)`$ |

Use fresh bits on every segment. Restore all cut wires and root NOTs. Call the smaller circuit $g$. The positive encoding $E$ evaluates every private tree and the indicated cofactors with at most $2B$ binary gates together. Consequently $`f=g\circ E`$.

**The crucial reverse test.** The pair $`(a,b)=(1,0)`$ is never an ordered cofactor pair. To see why $g$ is still increasing on its entire cube, construct a positive map $R$ from the new inputs to the old ones. Fill a tree having no formal leaves uniformly with its new bit. For a single-operation segment set all private variables to its new bit. For a mixed segment fill every side tree feeding OR with $a$ and every one feeding AND with $`a\lor b`$. At $00$ the path forces zero, at $01$ it passes $v$, and at $10$ or $11$ it forces one. Both gate types occur, and an all-equal setting gives that common bit throughout a positive side tree. The assignments are disjoint. Induction through the reconnected DAG yields $`g=f\circ R`$ with at most one positive gate per mixed segment in $R$. It follows that $g$ is increasing, including at the otherwise missing pair. Treating each use of a cut wire as an independent input to $g$ would break this proof.

The gate and input bounds are

```math
\begin{aligned}
m&\le 4L+e+q+1\le 9k+1,\\[0pt]
s(g)&\le L+4L+q\le 10k,\\[0pt]
S_i(f)&\le 2B+S_i(g),\qquad S_i(g)\le 2L+S_i(f)\quad(i\ge0).
\end{aligned}
```

Here $m$ counts fresh inputs. A fork costs one gate, and a segment costs at most two. The two size inequalities follow by wiring in the corresponding positive map. Positive expansion of an increasing bit on $m$ variables costs at most $`2^{m+1}-2`$ gates by recursively combining the ordered restrictions at one bit. Stopping at one variable, where the bit is free, improves this to $`2^m-2`$ for $`m\ge1`$. This proves the stated bound.

## A direct comparison with the last NOT

For an independent check of the adjacent reduction, take any circuit of size $s$ with $`p+1`$ NOTs. Regard the first $p$ NOT outputs in topological order as independent inputs $u$. Write $`G_i`$ for their now positive input wires and $Y$ for the output with the last NOT still present. Use

```math
C=\bigvee_{i=1}^p (G_i\land u_i),\qquad
D=\bigwedge_{i=1}^p (G_i\lor u_i),\qquad
T=C\lor(D\land Y).
```

Empty tests give $`T=Y`$. A fall of $T$ on comparable words forces $`C=0,D=1`$ at both endpoints by positivity. All prefix pairs must then be complementary at both endpoints, hence the two histories are genuine by induction. On genuine histories $T$ agrees with $f$, precluding a fall. Conversely, neither test alone suffices. Take $`G_1=x`$ and $`Y=\neg(x\land u_1)`$. Omitting $C$ gives a fall from $01$ to $11$. With $`Y=\neg(x\lor u_1)`$, omitting $D$ gives a fall from $00$ to $01$. On genuine histories the answers are constant one and zero respectively.

The construction removes $p$ gates and adds at most $4p$ binary gates. Feed the actual prefix, costing at most $`s-1`$, into any positive rewrite of $T$. Thus

```math
S_1(T)\le s+3p,\qquad S_p(f)\le s-1+S_0(T).
```

The argument also works when $f$ increases only on comparable inputs with the same genuine prefix, since comparable genuine words in the enlarged cube have identical prefixes. The first differing prefix output would have to decrease. The [earlier common-wire argument](https://github.com/amcnamara/research-complexity/blob/d0df0b59d09178c47b79b656cfde1475f31d56b6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/transfer.md) already uses the occupancy test to certify proofs. Here the conflict test makes the whole new function increasing without any width assumption.

Apply this to $g$ above when $`q\ge1`$. The result is one increasing bit on at most $`10k`$ inputs, with at most $`13k`$ gates and one NOT. Any positive rewrite of size $P$ gives $`S_{q-1}(f)\le 2B+10k+P`$. The small instance therefore depends on excess, even when the input length is much larger. This comparison is one-sided for a fixed prefix.

## Essential inputs with small polynomial excess

Suppose a fixed power suffices for positive redesign of every increasing bit on $N$ essential inputs with $`S_1\le N-1+N^\delta`$, eventually, for any one fixed $`\delta\gt0`$. Starting with $`S_q(f)\le n^a`$, skip the conversion if the circuit already uses fewer than $q$ NOTs. Otherwise apply the direct comparison. Its new size $t$ is at most $`4n^a`$. Fix inessential inputs of $T$ and let $m$ remain. If $T$ is constant, use it directly. Otherwise choose

```math
N=\max\left\{n,m,\left\lceil(t+1)^{1/\delta}\right\rceil\right\}.
```

Disjoin $`N-m`$ fresh bits, paying one gate each. Every old bit remains essential when the new bits are zero, and every new bit matters at an old false input. The size is at most $`t+N-m\le N-1+N^\delta`$. Set the extra bits to zero in the promised positive rewrite and reattach the prefix. Since $`m\le n+q-1`$ and $`q\le n^a`$ in this case, one polynomial and one onset suffice for every $q$. The converse follows by taking $`q=1`$. This is an equivalence of universal bounds. It supplies neither bound and makes no uniform generation claim.

## Verification and priority

[Finite checks](surplus.py) cover 4,080 representative tests and 174,760 cofactor tests through eight gates per segment, and 29,524 comparisons through four retained NOTs, including the two omitted-test counterexamples separately. On 1,912 generated DAGs containing a reachable NOT, the same script checked both maps on all 10,696 original and 8,504 compressed assignments in aggregate. The maps are tested even on nonmonotone circuits. [Lean](Surplus.lean) checks cofactor recovery, the necessary conditions for a fall, and the two count inequalities given the forest estimates. Lean 4.19.0 with `-t0 -DwarningAsError=true` reports only propositional extensionality, classical choice and quotient soundness across the three declarations. The decomposition, maps, DAG costs and asymptotic consequences are hand proofs. No independent verdict yet.

The [prior fixed-budget discussion](https://github.com/amcnamara/research-complexity/blob/b324db8a895f2e73ae287de5ba46b7959a931809/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-eliminate/budgets.md) iterates clipping a constant number of times. The [retained rank comparison](../../../../negation-budgets/runs/neg-dec25/tickets/neg-synth-iteration/ranks.md) uses a separate selector for each record. The two tests above avoid enumerating records and count only the original distinct gates. This run's COMPOSITION, SEPARATION and RANDOM also obtained routes to the adjacent reduction. Count that conclusion once. Priority for these deductions is open.
