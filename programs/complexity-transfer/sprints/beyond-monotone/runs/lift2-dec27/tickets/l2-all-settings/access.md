# A common signal can require every nontrivial setting

**Candidate for reuse.** Yes. On the [explicit four-regular expander sequence](https://github.com/amcnamara/research-complexity/blob/61478e07282fb7dc92070bb7043cd3d68915282a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-rewire/many.md#an-explicit-sequence-and-its-exponent) there are correct circuits with one NOT, $`t=\Theta(P)`$ outgoing uses and the following property. Assigning distinct input wires repairs all uses for free. Any repair with even **one fewer** distinct signal costs superpolynomially many new gates. The free library here includes **every wire at every independent constant setting** of the uses.

Write $G$ for the host, $v$ for its order, $P=16v$ for the number of ports, and $L$ for its cubic first half. Write $`C_0`$ for monotone separator cost. Count binary AND and OR gates once, with free input wires, constants, fan-out and depth. The original circuit also pays for one unary NOT. After constructing the library, let $`E_j`$ be the least additional monotone gate count for a joint network supplying at most $j$ signals, with a fixed assignment of uses to signals. The rest of the circuit stays as supplied. Correctness is exact on both [full closures](../../../../CONTROL.md#the-promise-matters).

For each $`2\le t\le\lfloor v/16\rfloor`$ the construction gives

```math
\begin{aligned}
 E_t&=0,\\[0pt]
 E_1&\ge\min\{C_0(L),\,2^t-3\},\\[0pt]
 E_{t-1}&\ge\min\{C_0(L),\,2^{t-1}-1\},\\[0pt]
 E_1&\le\min\{C_0(G),\,2^{t+1}-4\}.
\end{aligned}
\qquad (1)
```

For a common signal costing less than $`C_0(L)`$, every nonempty proper subset of the uses must occur among the settings actually accessed. Even the best single inclusion chain fails this condition. For $t$ growing sufficiently slowly, the minimum number of different settings accessed below that cost is **exactly** $`2^t-2`$. This prices the inputs to the new computation even though accessing each individual input is free.

## Selecting the markers

Use [the masked circuit](https://github.com/amcnamara/research-complexity/blob/61478e07282fb7dc92070bb7043cd3d68915282a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-rewire/many.md#the-supplied-circuit-and-its-free-repair) with a particular choice of markers. Match two simple cubic graphs $L,B$ of order $n=v/2$ in construction order, with $B$ connected and the sole charge in $L$. The vertices of $B$ will be called exterior vertices. Take a sorted breadth-first tree of $B$, reserve its first leaf $w$ and extend the tree by all matching edges to a spanning tree $T$ of $G$.

There are $n/2+1$ edges of $B$ outside the tree. Each vertex meets at most two, so at least $n/2$ vertices other than $w$ meet one. Greedily choose the first eligible vertex and discard it and its neighbors, removing at most four candidates each time. Take the first $t$ chosen vertices. At each choose the first incident non-tree edge $`e_i`$ in $B$. The designated vertices are independent. In particular the $`e_i`$ are distinct and **no other selected edge touches the designated endpoint of $`e_i`$**. This last property permits simultaneous demands at any subset of the uses.

## Correctness on both closures

For clarity, a raw row picks an address bit per edge and has just that tuple present at each vertex. A raw column gives each edge a pair of bits. A tuple is present when the addressed bits at that vertex sum modulo two to its charge. The upward closure $U$ of the rows and the downward closure $V$ of the columns are disjoint by odd total charge. A separator on the cubic half uses eight ports at each vertex there.

At designated vertex $i$ let $`p_i`$ be the port with just the $`e_i`$ bit set, $`d_i`$ the port with the matching bit also set, $`q_i`$ the OR of all fifteen other ports besides $`p_i`$, and $`r_i=p_i\lor q_i`$. At both endpoints of every tree edge, test every pair of ports differing just in that address by an OR. Let $J$ be the AND of all tests. At $w$ use the four tuples with tree address inside $B$ zero, both non-tree addresses arbitrary, and matching bit equal to their conjunction. Let $Q$ be their OR.

Take any constant-free increasing separator $f$ of size $s$ on $G$. An explicit one is the OR of all $`2^{2v}`$ row conjunctions of length $v$. Build the following gates in the displayed order of operations. Share the $`s_i`$ and controls and use the one copy of $f$ only on the masked ports.

```math
\begin{aligned}
h&=Q\land\bigwedge_i q_i,&z&=\neg h,&s_i&=z_i\land r_i,\\[0pt]
A&=\bigwedge_i(q_i\lor s_i),&
H&=J\land\bigvee_i(d_i\land s_i),\\[0pt]
m_u&=(A\land u)\lor H,&F&=f((m_u)_u).
\end{aligned}
```

All $t$ uses $`z_i`$ initially read $z$. On positives each $`r_i=1`$. Each missing $`q_i`$ forces $z=1$, so $A=1$. Hence the masked word dominates the original positive.

For a negative with $J=1$, a dominating raw column must toggle across each tree edge. Indeed, a constant table there would force all ports at both ends to pass, since the raw pair agrees and must have a survivor. Fullness at a vertex forces every incident table constant. Propagation along the tree gives fullness everywhere, impossible by odd charge. Consequently the surviving bit of each pair is the unique raw pass. There can be no deletions, each $`d_i=1-p_i`$, and all $`q_i=1`$. The XOR of the four pass bits at $w$ equals the matching slope, which is one. This follows by summing the affine pass function over the four tuples. Thus $Q=1$ and $z=0$. In all cases on negatives $H=0$, so the masked word lies below the original negative.

Rewire $`z_i`$ to $`p_i`$ for every $i$. Now $`s_i=p_i`$. Still $A=1$ on positives. On negatives with $J=1$ each $`d_i\land p_i=0`$, again giving $H=0$ on all negatives. This proves both live and repaired correctness, with $`E_t=0`$.

## A separate product for each setting

Identify a vector of constants with the subset of uses assigned one. For each $`S\subseteq[t]`$ construct the following extensions of **all** cubic raw addresses $a$ and **all** cubic tables $b$, independently.

* $`X_S(a)`$ is the raw row with ones outside $L$ just on the edges $`e_i`$ for $`i\in S`$.
* $`Y_S(b)`$ is the raw column with tables $(0,1)$ on $T$ and on the $`e_i`$ for $`i\notin S`$. Give the other edges outside $L$ table $(0,0)$.

Every selected exterior tuple in $`X_S`$ passes on $`Y_S`$. All selected exterior values are zero and these vertices are uncharged. Inside $L$ the matching address is zero on the row and the matching table contributes zero at that address on the column. For any setting $c$ of the uses the controls are

| Word | Markers set | Other facts | $A$ | $H$ |
|---|---|---|---|---|
| $`X_S(a)`$ | exactly $S$ | $J=0$, each $`r_i=1`$, $`q_i=0`$ exactly on $S$ | $`[S\subseteq c]`$ | $0$ |
| $`Y_S(b)`$ | exactly $S$ | $J=1$, each $`q_i=1`$, $`d_i=1`$ exactly off $S$ | $1$ | $`[c\not\subseteq S]`$ |

Here brackets give the truth bit. For example the marker at $i$ on the row sees no other selected edge. On the column its tuple uses a zero cell precisely when $`i\in S`$. The actual free replacement vector is $S$ on both families.

Writing $`F_c`$ for the saved output, the table gives

```math
F_c(X_S(a))=[S\subseteq c],\qquad
F_c(Y_S(b))=[c\not\subseteq S].
\qquad (2)
```

These are evaluations of the actual circuit at every constant vector. Thus they apply pointwise to any vector of new signals. Correctness forces all uses in $S$ high on every $`X_S(a)`$ and all uses outside $S$ low on every $`Y_S(b)`$. If one group of uses receiving a common signal meets both sides of $S$, that signal must separate this entire product.

## Every wire except at one setting

Fix $S$. For a new gate program, a library input can be replaced by any cubic input or constant that is at least its old value on every $`X_S(a)`$ and at most its old value on every $`Y_S(b)`$. These two comparisons propagate through the unchanged binary program by monotonicity. The replacements below are fixed per slot, independent of $a,b$.

| Library signal | Permitted substitution |
|---|---|
| Free constants, prescribed use bits | The same constant |
| Exterior ports and all gates using just exterior ports and prescribed bits | Their value on the fixed exterior row |
| Cubic-half ports at matching address zero | The corresponding cubic input |
| Cubic-half ports at matching address one | Zero |
| Every pair OR and partial conjunction of $J$ | One |
| $H$ | Zero |
| $`A\land u`$ | The substitution for $u$ |
| $`m_u`$ and every gate of the body $f$, when $`S\not\subseteq c`$ | Zero |
| $`m_u`$ and every gate of the body $f$, when $`c\not\subseteq S`$ | One |

For the exterior line the row lies below the column there, independently of the cubic inputs. This includes all gates of $`Q,h,q_i,r_i,s_i,A`$ and the inner gates through the OR of the $`d_i\land s_i`$. The test $J$ passes throughout on the column and fails on the row. The intermediate mask conjunction admits the input substitution because $A=1$ on the column. In the final two lines all masked ports, hence all constant-free internal body gates, vanish together on the row or saturate together on the column by (2) and its control table. If both lines apply either choice suffices.

Thus **only a masked port or body gate at the exact setting $S$ can escape the table**. Even equal functions saved at different settings cause no difficulty. Choose one fixed origin for each leaf actually used. If it admits another origin that also admits a substitution, one can use that substitution as well.

Suppose a demanded output accesses no such exceptional leaf for $S$. Substitution gives the same program on cubic inputs, separating all raw cubic words and hence both closures by monotonicity. This costs at least $`C_0(L)`$ gates. Thus below this cost the readout must actually access setting $S$.

## Charging physical gates

A network of $g$ binary gates with $k$ specified output addresses can depend on at most $g+k$ different input slots. Trace demands backwards. Drop unused gates. When a gate is demanded several times remove every occurrence of its name and add its two operands only once. This increases the number of pending addresses by at most one. The surviving input list suffices to compare all specified output values. No gate is charged for each of its paths.

* A single signal must separate all $`2^t-2`$ nonempty proper patterns. Hence $`g+1\ge 2^t-2`$ whenever $`g\lt C_0(L)`$.
* With $t-1$ signals, choose any collision of two uses. The same readout separates every pattern containing exactly one of those uses. There are $`2^{t-1}`$ such patterns.
* More generally, for a partition into $k$ nonempty groups there are $`2^t-2^k`$ patterns splitting at least one group. Each demands a readout in the same joint network. Thus $`g+k\ge 2^t-2^k`$ whenever $`g\lt C_0(L)`$.

[Support.lean](Support.lean) checks this accounting for an arbitrary shared list of binary gates. `bill` bounds the list of initial slots. `demand` proves the comparison at all requested outputs using inequalities on that list alone. `access` and `extractOrPay` allow a different output per pattern. They give the accessed label or the separating projected program, and the corresponding count or extraction alternative. In this application label the last two lines of the table by their setting and all other slots by a dummy label. The input substitutions and graph hypotheses above are hand arguments. [lean_check.py](lean_check.py) checks the digest of the [earlier network definition](https://github.com/amcnamara/research-complexity/blob/61478e07282fb7dc92070bb7043cd3d68915282a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-rewire/Network.lean) and replays the declarations under Lean 4.19.0 with trust zero. The six new printed declarations depend at most on `propext`, `Classical.choice` and `Quot.sound`.

## Matching the settings exactly

Consider **any** supplied circuit of this type with successful replacement signals $`p_1,\ldots,p_t`$. On a fixed word let $a$ be the set of signals equal to one. The continuation $`c\mapsto F_c`$ on that word is increasing. Thus $`F_c\le F_a`$ whenever $`c\subseteq a`$. This holds even off the promise.

**One merged block.** To retain $`j\lt t`$ signals group $b=t-j+1$ uses and leave the other $j-1$ unchanged. If the block signals agree, use their common bit. Otherwise take $`F_a`$. On a split block this raises the vector when the original answer is one and lowers it when the answer is zero. Thus the answer stays $`F_a`$.

Compute the block signal by [monotone interpolation](https://github.com/amcnamara/research-complexity/blob/61478e07282fb7dc92070bb7043cd3d68915282a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-rewire/many.md#how-much-the-uniform-convention-matters), putting its $b$ bits first. At depth $b$ terminate each unanimous branch with its bit. Continue all other branches to depth $t$ with leaves $`F_c`$. The function on settings with those two subcubes clamped remains increasing. Combine low and high children $`l\le h'`$ at bit $`p_i`$ by $`l\lor(p_i\land h')`$, which selects the desired branch. This tree accesses $`2^t-2^j`$ settings and has two additional constant leaves. Each constant saves one gate at its parent, so the additional cost beyond the $`p_i`$ is at most $`2(2^t-2^j)`$. In the example each $`p_i`$ is free. Also, any whole monotone separator works as a common replacement since the extreme settings bound the live answer. This proves the upper bound in (1).

In fact, for **every** $`1\le j\lt t`$ put $`m_j=2^t-2^j`$. Our examples satisfy

```math
\min\{C_0(L),\,m_j-\min(j,t-j)\}\le E_j
\le\min\{C_0(G),\,2m_j\}.
\qquad (3)
```

In the lower bound trace only the outputs for nonsingleton groups. For $`k\le j`$ groups, at most $`\min(k,t-k)`$ are nonsingletons and $`2^k+\min(k,t-k)`$ increases in $k$. When $`2m_j\lt C_0(L)`$, among repairs using at most $j$ signals and fewer than $`C_0(L)`$ gates, the minimum number of distinct settings accessed is exactly $`m_j`$.

**Arbitrary prescribed groups.** For any partition let $`\mathcal D`$ consist of settings splitting at least one group. Beyond the original $`p_i`$ it suffices to access just these settings. Share one helper $R$ for all groups $D$.

```math
R=\bigvee_{c\in\mathcal D}\left(F_c\land\bigwedge_{i\in c}p_i\right),
\qquad r_D=R\lor\bigwedge_{i\in D}p_i .
```

If $`F_a=0`$ then $R=0$ and the vector only decreases. If $`F_a=1`$ and $a$ splits some group then $R=1$ by the term for $a$. Otherwise all block conjunctions already reproduce the vector. This proves correctness. A literal cost bound beyond the given network is $`(t+1)\lvert\mathcal D\rvert+t`$ gates, counting $R$ once, with empty disjunction zero. The example requires every one of these settings below the cubic cost. The preceding tree gives the sharper gate bound when the grouping is free.

**Best increasing sequences.** For a common replacement, every nonempty proper setting must be accessed below $`C_0(L)`$. A single increasing sequence misses even a singleton for $`t\ge2`$. More generally, the middle rank requires at least $`\binom{t}{\lfloor t/2\rfloor}`$ chains. This is tight when $`2(2^t-2)\lt C_0(L)`$. Use the classical symmetric chain decomposition of de Bruijn, Tengbergen and Kruyswijk, cited in [Srinivasan, §1](https://www.math.iitb.ac.in/~mks/papers/lbtk.pdf#page=3). Start with one empty set. When adding a coordinate, extend each chain by appending a copy of its top with the new bit set. The remaining copies with that bit set form another chain if nonempty. The chains still partition the cube, advance one rank at a time and have endpoint ranks summing to the new dimension. Each meets the middle rank exactly once. Their union supplies all necessary leaves. The lower bound allows every internal wire at every setting of each chain.

## Scaling and existing costs

The [pinned graph construction and transfer](https://github.com/amcnamara/research-complexity/blob/61478e07282fb7dc92070bb7043cd3d68915282a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-rewire/many.md#an-explicit-sequence-and-its-exponent) give the required cubic cost. Let $`N=8p^2`$ be the shear graph order, $m=3N/2$, $`M=N\lceil\log_2 N\rceil^2`$. Keep the cubic routing, padding to $`n=8q^2`$ and matching to the exterior shear graph, choosing the markers afresh. This retains edge expansion at least $1/80$ on $G$. With $`N/90\le w_0\le m`$ the Boolean search width, an absolute $`A_0`$ and binary logarithms,

```math
2C_0(L)+1\ge\left(\frac{M}{2A_0 w_0\log(Mm)}\right)^{w_0},
\qquad P=16v=32n=\Theta(N^4\log^6 N).
```

This uses [Hoory, Linial and Wigderson, Theorem 8.2](https://webusers.imj-prg.fr/~julien.marche/Ref_GL_GT/LinialHooryWigderson_expander_survey.pdf#page=65) for the spectrum and [de Rezende and Vinyals, CCC 2025, Theorem 11 (5)](https://drops.dagstuhl.de/storage/00lipics/lipics-vol339-ccc2025/LIPIcs.CCC.2025.36/LIPIcs.CCC.2025.36.pdf#page=6) on the full product at the source. The last step uses a rectangle per disagreement gate and input, with at most one more input than binary gates, and pulls back once per rectangle. Only the source uses the large alphabet. Both final graphs have two addresses per edge.

The base grows at least as a constant times $`\log N`$. Thus $`\log C_0(L)=\Omega(N\log\log N)`$. Taking $`t=\lfloor v/16\rfloor`$ proves the superpolynomial jump with a linear number of uses. In fact **every** $`t=\omega(\log P)`$ in range gives a superpolynomial jump, whereas $`t=O(\log P)`$ permits polynomial consolidation by interpolation. Taking $t=N$ gives $`E_j=\Theta(2^t)`$ simultaneously for all $`1\le j\lt t`$ and realizes the exact setting and chain counts. Under the [separate fixed-alphabet preprint inputs](https://github.com/amcnamara/research-complexity/blob/61478e07282fb7dc92070bb7043cd3d68915282a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-rewire/many.md#an-explicit-sequence-and-its-exponent), $`M=2^{32784}`$ gives $`\log C_0(L)=\Omega(P)`$ on a second sequence, hence $`\log E_{t-1}=\Omega(P)`$ for linear $t$. The published inputs suffice for the main result.

The [original cost](https://github.com/amcnamara/research-complexity/blob/61478e07282fb7dc92070bb7043cd3d68915282a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-rewire/many.md#pricing-the-two-existing-resources) is at most $s+64v+21t-30$, including the NOT. Let $`\Lambda`$ count the minimum number of binary monotone gates realizing **all** saved functions jointly on the full cube, with sharing. Then

```math
2^t C_0(L)\le\Lambda\le 32v+16t-30+2^t(s+32v+5t-1).
\qquad (4)
```

Share all gates of $`q_i,r_i,Q,h,J`$ for the upper bound and run the remaining binary gates once per setting.

For the lower bound fix $S$. Project a cubic word to the host with the sparse exterior of $`X_S`$, put zero at matching-one ports of $L$ and copy the cubic inputs to matching-zero ports. A cubic positive maps into $U$ and a cubic negative maps below a corresponding $`Y_S(b)`$, hence into $V$. At this projection $A=1,H=0$ for cut $S$, so the body computes a cubic separator. It needs at least $`C_0(L)`$ different restricted gate functions excluding constants and input functions. Otherwise substitute earlier equals, constants and inputs in topological order to get a smaller separator. This works even for equality on the cubic promise alone.

For $`S\not\subseteq c`$, on this **same projection** the entire masked body at cut $c$ is zero. Thus none of the counted functions at $S$ can coincide globally with one from $c$. Any two distinct settings can be ordered this way. Each counted function also needs a gate in a joint implementation, since an original input restricts to an input or constant. This proves (4) even if the library need only be correct on legal words.

The supplied circuit can take $`s=C_0(G)`$ or the explicit row disjunction with $`s=v2^{2v}-1`$. The library and the original separator are expensive. The conclusion obstructs consolidating the outputs of a repair for a fixed circuit. It gives no reason for a minimum one-NOT circuit to have this structure. The [traversal avoiding the NOT](https://github.com/amcnamara/research-complexity/blob/61478e07282fb7dc92070bb7043cd3d68915282a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-rewire/many.md#the-supplied-circuit-and-its-free-repair) remains available on every legal pair. The lower bound concerns actual wires used in new computation.

## Replay and comparison

[merge.py](merge.py) exhausts all monotone continuation truth tables, evaluation points and partitions for two through four uses. It checks both constructions, the counts for one merged block and the chain algorithm through dimension thirteen. The 41,168 partition tests treat each word independently. The graph instantiation, gate projections and asymptotics use the arguments above.

```sh
d=programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-all-settings
python3 -B -Werror "$d/lean_check.py"
python3 -B -Werror "$d/merge.py"
node graph/github_math.cjs "$d/access.md"
```

The antecedents are the [uniform construction and mixed-setting interpolation](https://github.com/amcnamara/research-complexity/blob/61478e07282fb7dc92070bb7043cd3d68915282a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-rewire/many.md#how-much-the-uniform-convention-matters) and the [marker extension](https://github.com/amcnamara/research-complexity/blob/d7ebf0285b6b69093e0469bcd0c667dcabd947bc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-entries/circuit.md#a-full-game-across-every-two-different-tags). Compare [Mishchenko et al., TRETS 2011, §2.2](https://people.eecs.berkeley.edu/~alanmi/publications/2011/trets11_mfs.pdf#page=3) on a node's freedom under surrounding logic and [Standardizing Boolean Transforms, §IV](https://people.eecs.berkeley.edu/~alanmi/publications/2024/tech24_resub.pdf#page=2) on resubstitution with existing signals. Here the many settings are all provided, but a low-cost binary program can use only a bounded number of them. The simultaneous marker products, forced accesses and accounting are the deductions here. Independent verification and priority are open.
