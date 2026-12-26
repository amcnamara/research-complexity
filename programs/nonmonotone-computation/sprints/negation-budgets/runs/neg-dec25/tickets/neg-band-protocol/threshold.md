# When can a restart keep the input words locally available?

Use the [protocol model and cost convention](restart.md). Fix even $N$, $`a=N/2`$, $`1\le r\le N/4`$, the $r=H+1$ layers starting at $a$ and a pool $R$ of $N/2$ coordinates. The requested first test is $`r=\lfloor\log_2\log_2\log_2 N\rfloor`$. The following polynomial criterion holds throughout $`r\log(2r)=O(\log N)`$. Logarithms are binary unless specified.

## The rule being tested

Use the supplied ordinary protocol on the positive and negative words. A forward answer can be returned. After a reverse answer one can clear that one on Bob's side or set that zero on Alice's side. Give the rule more freedom. It can use arbitrary history processing, forget changes and batch other genuine reverse differences. On any actual replay it must use virtual words of the form

```math
x'=x\cup A,\qquad y'=y\setminus B,\qquad A,B\subseteq y\setminus x,\qquad A\cap B=\varnothing.
```

A weight comparison is authorized when $`|x'|\gt|y'|`$. To allow direct easy cases we also permit shortcuts giving any forward index except a designated coordinate 0. To use 0 the rule must get a forward answer from the supplied protocol or qualify for the weight comparison. An output of an internal weight routine may be any original forward difference after the weight test. We do not require agreement with any particular bisection. These restrictions on obtaining 0 are imposed on executions from the root. A source answer there requires running the supplied strategy from its own root on a permitted virtual pair. The genuine-edit condition applies also to words used for the weight test even when no further replay occurs. The all-pairs validity of moves and answers remains mandatory everywhere.

**Local reconstruction requirement.** At the first crossing of the weights on a successful route, some node must make the two virtual words available, one to each player. This may be the step of the final edit. The node and its local communication transcript determine functions of the original local inputs producing the two words. The transcript includes membership, any extra selection and any communication to recover the words. No incoming private history is available for free. One can mark these openings inside nodes by local tree outputs. Count the number $M$ of possible node names there and the maximum tree depth $t$ including their local tests. At most $`M2^t`$ rectangles are then available, because each bit at a fixed transcript restricts just its sender. Other nodes still have to satisfy [all-pairs closure](restart.md#accounting-convention). Only the reconstruction at this one stage will be used for the lower bound. If Alice starts heavier, the original words already provide the opening. This case can always be recorded by exchanging both weight offsets at the root. For the public masks one can repeat the comparison on entry to each state, using the masked Bob weight. This costs at most logarithmic local depth, and the stronger guard for every forward position holds whether or not the comparison is used to exit.

The weakest version imposes genuine edits only on the actual route. A stronger version requires every virtual forward difference to be genuine throughout each opening rectangle. This latter condition is appropriate for a comparison that may use **any** virtual forward answer. We will [quantify the distinction](trade.md). Neither condition follows just from solving the monotone game. A protocol can discard the supplied strategy or make useful comparisons without ever reconstructing the changed words.

## A polynomial threshold for the rule

Consider all total monotone targets which accept whenever $`|x\cap R|\gt l`$, for $`0\le l\le N/2`$. Supply ordinary DAG protocols with a fixed polynomial number of inner nodes and logarithmic local cost, with reverse outputs confined to $R$ on all relevant consistent moves as in [the mask construction](restart.md#a-polynomial-case-at-the-center). Then a polynomial number of nodes and logarithmic local cost suffice universally under this rule **if and only if**

```math
r\log(l+1)=O(\log N). \qquad (5)
```

The sufficient construction even satisfies the stronger opening condition. The obstruction permits the weaker one. Quantification on the negative side is over a single family of supplied protocols, independent of the proposed polynomial degree. Without (5) the bound fails at least on a subsequence. For $`l=N/2`$ the saturation condition is vacuous.

### Sufficiency

Sharpen (4) by letting Alice select a dictionary at the start. A dictionary of $`B=O((l+1)\log(2N))`$ independent masks with the same inclusion probability covers **all** indices outside a particular forbidden set of size at most $l$ with probability at least $1/2$, by a union bound over the indices. Use the one-mask dictionary for $l=0$. Among $N+1$ independent dictionaries there is a fixed portfolio working for all forbidden sets, by a second union bound. Alice can check coverage alone, announce an index and recheck it for each local guard. She chooses after seeing her word. All dictionaries and tests are fixed before either input is supplied. There is no runtime randomness.

The factor $N+1$ costs one polynomial. The number of states per dictionary is at most $`(B+1)^r`$. The width assumption implies $`r\log\log(2N)=O(\log N)`$, as is seen by splitting at $`r=\sqrt{\log(2N)}`$. This proves the claimed cost by (1) and (3). When Alice has more than $l$ ones in $R$, return an index there by the weight routine. The designated coordinate is chosen outside $R$. The actual restarts erase only known reverse positions, and the guard at every weight comparison rules out spurious answers.

### Necessity, including protocols that edit both words

Take the target and fixed supplied protocol

```math
f(x)=x_0\ \lor\ [\,|x\cap R|\ge l+1\,],\qquad 0\notin R.
```

Compare counts in $R$. If they differ return a difference there in the direction of the larger count by the weight routine, reversing players if necessary. If equal return 0. This works on the total domain because Bob has at most $l$ ones in $R$ and his bit 0 is zero. The root checks counts and the recursive nodes check their local strict inequalities on arbitrary pairs, using $O(N)$ nodes and $`O(\log N)`$ local bits. Reverse exits are only in $R$. The function has a trivial polynomial monotone circuit. The restriction to this particular supplied strategy matters.

For the obstruction assume $`l\ge 2r`$. Put $`L=\min(l,\lfloor N/4\rfloor)`$, $`k=L-r`$ and $`m=2k+1`$. Use $m$ live coordinates inside $R$, taking $N$ large so $`L\ge 2r`$. Alice's bit 0 is one. Bob's is zero. On the live coordinates take

```math
X\subset Y,\qquad |X|=k,\quad |Y|=k+r,\qquad D=Y\setminus X.
```

Set other pool coordinates to zero and use $`a-1-k`$ common ones among the $a-1$ remaining positions. These are legitimate positive and negative words of weights $a$ and $a+r-1$. The only genuine forward index is 0. While fewer than $r$ edits remain in force the supplied protocol returns a reverse difference and the weight comparison cannot start. Thus at the first crossing **all** $r$ positions in $D$ are edited. This holds even with adaptive batching and forgetting.

On each opening transcript write $`A_X,B_Y`$ for the local sets of edits, suppressing the fixed extra bits. Assign each incidence pair to one transcript used by its actual route. On assigned pairs

```math
D=A_X\ \dot\cup\ B_Y,\qquad Z=X\cup A_X=Y\setminus B_Y. \qquad (6)
```

The original words and one local transcript suffice to define the respective maps. We use (6) only for pairs assigned to the transcript.

For fixed $X$, $D$ is a uniform $r$-subset of an $m-k$ element set when incidence pairs are sampled uniformly. A fixed list of $u$ positions is contained with probability at most $`(r/(m-k))^u`$, by multiplying the successive conditional fractions. For fixed $Y$ the analogous bound is $`(r/(k+r))^u`$. At least one local list on an assigned pair has size at least $`u=\lceil r/2\rceil`$. Taking a union bound over the two sides gives

```math
M2^t\ \ge\ \frac12\left(\frac{k+1}{r}\right)^{\lceil r/2\rceil}. \qquad (7)
```

If only Bob edits, fixing $Y$ immediately gives $`M2^t\ge {k+r\choose r}`$. The players can know the entire source and the hard family in advance. The count still applies if the local summaries are chosen by an arbitrary computation on the pair outside the opening node.

If (5) fails, pass to lengths with the ratio to $`\log N`$ tending to infinity. Then $`l/r`$ tends to infinity by the width assumption and $`k+1=\Theta(l)`$. Taking logarithms in (7) absorbs the $`O(r\log(2r))`$ loss and excludes polynomial $M$ with logarithmic $t$. This proves (5). The loss cannot simply be dropped for arbitrarily large $r$.

### If the last comparison has no materialized state

The basic obstruction is not tied to a named final node. At any reached call where at least $j$ genuine edits remain in force, the same two fiber counts work with $`u=\lceil j/2\rceil`$ using containment of the edit lists in $D$. If every hard pair reaches such a locally reconstructed call, replace the exponent in (7) by this $u$. Thus a single reverse edit per restart still loses a growing exponent at the last ordinary call with $j=r-1$, even if the final comparison avoids reconstruction entirely. This version requires growing progress at a reconstructible call. A direct jump to an unrelated comparison is outside the conclusion.
