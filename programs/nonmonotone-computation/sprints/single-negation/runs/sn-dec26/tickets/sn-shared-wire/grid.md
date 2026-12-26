# A shared complement on the grid

Use the [order reversal test](pivots.md) on the [specified square grid](https://github.com/amcnamara/research-complexity/blob/fc6cb3d241e44843ce4e99409f71c15058569e6d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-082058-hour-04.md#a-cheap-paid-guard-can-defeat-every-regrouping). The grid itself is a retrospective control. Adding independent triples distinguishes the cost of constant choices from that of a single input wire per choice.

## Two uses that rejoin

Let the side be $`m\ge2`$, with $`v=m^2`$ vertices and $`e=2m(m-1)`$ edges. Each vertex has two ports $`x_{i0},x_{i1}`$. Let $D$ require every vertex occupied, $C$ detect a double occupancy, and $K$ detect an edge with both one-ports present. Use one common $`z=\neg K`$ and either of the following continuations at a fixed vertex $a$.

```math
\begin{aligned}
H(x,z)&=D\land(C\lor M(z)),\\[0pt]
M_{\lor}(z)&=(z\land x_{a0})\lor(z\land x_{a1}),\\[0pt]
M_{\land}(z)&=(z\lor x_{a0})\land(z\lor x_{a1}).
\end{aligned}
\qquad (10)
```

The cofactors are $`D\land C,D`$ in both cases. On the pivotal words exactly one port is present at each vertex. The two orientations with no one-ports or just the one-port at $a$ each make a different consumer necessary, holding the other use at its legal value. Every single-coordinate change leaves the pivotal set. Therefore (1) supplies the opposite port using only a wire per position, for either constant choice. The dual guard gives

```math
Q=\bigwedge_{ij\ \mathrm{edge}}(x_{i0}\lor x_{j0}).
```

It agrees on the pivotal words. Leaving both uses intact gives the exact output throughout the cube and proves it increasing. The shared replacement costs $`2e-1`$ gates. The two occupancy tests cost $`2v-1`$ each, and the merge and continuation add five gates. Totals are $`4v+2e+2`$ binary gates on either side and one extra NOT at the source. One can also fold the merge. As the cited report proves, a balanced cut of any regrouping of the occupancy product exposes disjointness on at least $`m/120`$ pairs for its orientation proofs, forcing exponentially many prime rows and columns in $m$. The construction here never changes or stores such proofs.

## Moving beyond majority closure

Add $k$ independent triples, giving $`n=2v+3k`$. Write $E$ for every triple nonempty, $F$ for some triple full. Replace $D,C$ in (10) by $`D\land E,C\lor F`$ and use the positive guard

```math
G=F\lor(E\land K).
\qquad (11)
```

Thus $W$ consists of the same orientations together with words of weight one or two on each triple. A triple's three singletons have majority zero. Even a single triple violates majority closure. Comparable pivotal words keep the same orientations, so $G$ stays constant.

On a triple, use $`T_i=x_{i+1}`$ with indices taken cyclically, leaving the grid rule unchanged. On $W$, if the other two bits are one, the insertion is impossible and the next bit is one. If both are zero, the deletion is impossible and the next bit is zero. Otherwise both replies allow the tie to decide. Hence $`s_i=x_{i+1}`$ on $W$. Complementing a rotated triple interchanges weights one and two. Consequently $`R(W)\subseteq W`$ by wires alone. This works for **any compatible guard**, even one sharing gates across different triples. For (11), the dual guard can reuse the original $E,F$ gates and returns $`E\land(F\lor Q)`$. For $`k\ge1`$ the shared count is

```math
(4v-2)+(6k-2)+2+5+(2e-1)+2=4v+6k+2e+4 .
```

Each triple test uses two binary gates per triple and $`k-1`$ combining gates. Count both tests once, two gates to incorporate them into (10), and two in (11) or its dual. Again only the source has the additional NOT.

## Exact cost of a list of attempts

A restricted test of how far (1) can be simplified is to allow a list of $J$ signals. In each attempt choose up to $r$ triples, $`0\le r\le k`$, whose tie bits may be arbitrary positive functions. On the other triples require constant ties. The chosen positions may vary between attempts. Count the attempts and charge auxiliary computation separately. Combine the signals positively. To distinguish this interface from unrestricted redesign, here are **two** precise observation rules for the lower bound.

* For the fixed guard (11), allow also all triple inputs, all grid one-ports, both ports at $a$, constants and all **binary gate outputs** of the displayed guard and both frozen continuations. Use the unmodified occupancy gates first and then combine their outputs. Do not supply the other raw zero-ports directly to this combiner. They remain available inside (1).
* Alternatively allow **every** raw bit and all the displayed positive signals, but require a common combiner for (11) with $K$ replaced by either constant. The choice of constant may be given to the combiner as an additional positive input. Use a common list of fixed positions and constant ties. This tests uniformity over guards at the same two cofactors. For a single known constant a trivial answer suffices.

Let $`d=k-r`$. A box in $`\{0,1,2\}^k`$ allows two letters in each of $d$ specified positions and all three elsewhere. Let $`N(k,d)`$ be the least number covering the cube, allowing the positions to vary. **Under either rule the least number of attempts is exactly** $`N(k,d)`$. This remains true if the unrestricted ties on selected triples can read earlier attempts through charged positive gates.

**Lower bound.** For each ternary word, in the left experiment put a singleton at the indicated letter $i$ in each triple. On the right use a doubleton missing $`i+1`$ modulo three. These are ordered. For (11) choose the all-zero-port orientation on the left, and on the right switch just the vertices of a fixed edge avoiding $a$ to their one-ports. In the second rule keep both orientations identical and use constants zero and one respectively. The combined replacement must give one and zero on these two words. Every directly accessible signal of the combiner is ordered, including each occupied and double-occupancy gate. Thus some attempt must drop.

On every triple the left image contains its singleton and the right image lies inside its doubleton by (2). The grid image is fixed on orientations. At a drop, (11) therefore requires **no full triple on the left and no empty triple on the right**. For constant ties write $b$ for the set of positions with zero tie. The two images are

```math
\{i\}\cup b,\qquad
(\{0,1,2\}\setminus\{i+1\})\cap b .
\qquad (12)
```

An empty or full $b$ fails for every letter. A singleton fails when its sole position is missing on the right. A doubleton fails when its omitted position is the left singleton. Hence the possible drops of each attempt are contained in one box, enlarging to exactly $d$ restrictions if necessary. All boxes together must cover. This argument uses only the constant positions and remains valid for adaptive choices on the other positions.

**Upper bound.** In each box use the cyclic rule on the free triples. If its excluded letter on a restricted triple is $j$, choose $`b=\{j+1\}`$. Take the AND of all answers. On a pivotal word no image contains a full triple. A singleton input always retains its original bit. A doubleton stays nonempty if its missing position differs from the mark. When $K$ is low all answers are one. When $K$ is high, specify the letter one step before each doubleton's missing position and arbitrary letters at singletons. A box covering these letters makes every image triple nonempty, so its answer is zero. This proves the assertion. The same upper construction works for every positive $K$ on the grid ports with its own dual supplied.

For $L$ attempts of this construction, the generic binary cost for the replacement is at most $`2nh+L(g+2n)+L-1`$, using the [notation of (5)](pivots.md). Compute the insertion and deletion tests once per coordinate across the list. All ties are constants or raw wires. Add $h$ for the final substitution. A lower bound on attempts concerns this interface only. For instance giving the fixed-guard combiner the other zero-ports lets it just compute $Q$.

## Rate and external comparison

Volume gives $`N(k,d)\ge (3/2)^d`$. Restricting the same $d$ positions in every box gives an upper bound from covering the ternary $d$-cube by binary subcubes. Independently one can choose $`\lceil(1+d\ln 3)(3/2)^d\rceil`$ uniform independent excluded strings. Each word is missed with probability at most $`\exp(-1-d\ln 3)`$ and a union bound suffices. Thus the number of attempts is polynomial in $n$ precisely for $`d=O(\log(n+2))`$. For $`r=k`$ a single attempt works.

**Optional external refinement KW.** Kuang and Wang, [arXiv:2608.13252v1, Theorem 1.2, p. 2](https://arxiv.org/pdf/2608.13252v1#page=2), 13 August 2026, EXTERNAL-PREPRINT, no independent audit here, give the bound $`2(3/2)^d-1`$ for the fixed-position covering number. This gives the same upper bound on $`N(k,d)`$ for all $k$. Their exact covering problem is the case $`k=d`$. Only this factor-two refinement uses KW. The extra cost in (12) comes from preventing choices that depend on the input. The unrestricted replacement above uses no binary gates for those choices.
