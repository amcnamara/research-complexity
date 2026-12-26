# One common residual with an address shift of slope at most one

This obstruction uses **one** step from a positive interval circuit to a common child. There is no bound on address multiplicity, no need to name cumulative sets and no extra promise on a heavier layer. It concerns a specific uniformity of the step across interval starts. Even a conditional construction passing the same response to every consumer must address this case.

## Exact hypothesis

Use the [K3 seed](cap.md#the-claim) $h$ and the [clipped comparison](slots.md#unary-address-and-shared-wiring) $`B_r(x,u)`$, with $`1\le r\le k`$. Address $u$ ranges from zero through $m+r$ and is given in unary. Suppose we have small positive circuits for

* two bits $`A(x)\le B(x)`$ and a retained data word $`Z(x)\subseteq x`$, all independent of $u$,
* all unary thresholds of $`a(x,u)\in[0,m+r-1]`$.

There is no lower bound assumption on the cost of the child. Even an ideal child is allowed. At the two required diagonals suppose

```math
A(x)\lor\left(B(x)\land B_{r-1}(Z(x),a(x,u))\right)=h(x),
\qquad (1)
```

where $`u=m-|x|`$ for a yes and $`u=m+r-|x|`$ for a no. These are precisely the nontrivial low acceptance and upper rejection tests for **every** start in the unary interface, including the upper tests at small weights. Say $x$ is unresolved if $A(x)=0$ and $B(x)=1$. Require

```math
h(x)=1,\quad x\text{ unresolved}\quad\Longrightarrow\quad h(Z(x))=1.
\qquad (2)
```

The reverse implication follows from deletion. Condition (2) disallows relying solely on overflow of a false child at an unresolved yes. The retained word may use arbitrary positive circuitry and may keep every position. There is no condition on individual false negative substitutions. An arbitrary positive head on the data and one shared child bit $b$ has the form in (1), by evaluating the head at $b=0,1$ to obtain $A,B$. It may use $b$ in many places and tolerate contradictions. This reduction costs at most two copies of the head. The head, apart from the exterior clipping at the parent, must be data-only in this statement.

**Claim.** If the total supplier size is below $`2^{\epsilon c}`$ for small enough fixed $`\epsilon\gt0`$, the predicate

```math
[a(y,u)\ge u]
\qquad (3)
```

must change from zero to one as $u$ increases at some **unresolved fixed point** $`Z(y)=y`$. In particular it cannot be nonincreasing even just there. A unary address with increments at most one, including a shift by any amount depending on the data followed by saturation, fails. The claimed size is exponential in $`c=\Theta(L\sqrt{\log m})`$, so it exceeds any fixed ambient polynomial. This covers every span up to $k$, including $`r=\Theta(L)`$.

More precisely, fix any $`0\lt\eta\lt1/2`$ and take $`\epsilon`$ sufficiently small. Start at a random word and iterate $Z$ to its fixed point, recording all the head decisions. One of the following events has the stated probability. Both require that no head decided the answer, including at the fixed point $y$.

* On the random polynomial image $Y$, with probability at least $`1-\eta-o(1)`$ the input is a yes and (3) is zero at $m-k$ and one at $`m-|y|`$.
* On a uniform word $N$, with probability $`1-o(1)`$ the input is a no and (3) is zero at $`m+r-|y|`$ and one at $m-k$.

This is a disjunction. The proof uses exact output on the whole specified domain. The probabilistic conclusion describes where some necessary failure of a restricted address rule occurs.

## A positive map retaining witnesses must keep many bits on uniform data

We recall the [Cavalar, Kumar and Rossman v2, Section 2](https://arxiv.org/pdf/2012.03883v2#page=8) approximation estimates with the [fixed parameters used by RESIDUAL](https://github.com/amcnamara/research-complexity/blob/a9d9396ec32f6161ac736b03d9070f8dd0169a2f/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual/seed.md#the-external-approximation-input). For any fixed $`\delta\gt0`$, there are constants $`\xi,\gamma\gt0`$ such that every positive circuit $G$ of size at most $`2^{\xi c}`$ satisfies

```math
\Pr[G(Y)=1]\ge\delta\quad\Longrightarrow\quad
\Pr[G(N)=1]\ge 1-2^{-\gamma k}.
\qquad (4)
```

For clarity choose the analysis cutoff $`u_0=\Theta_\delta(c)`$ even and small relative to $c$. The approximant adds uniform error at most $`2^{\xi c}m^{-u_0}`$ and loses at most $`2^{\xi c}\sum_{\ell=u_0/2}^{u_0}(C u_0\lambda k/m)^\ell=o(1)`$ on $Y$. If it has no empty minterm, its acceptance on $Y$ is at most $`\sum_{\ell\ge1}(C u_0\lambda k/m)^\ell\lt\delta/2`$ using the closed gate minterm count before trimming. Take the cutoff ratio first and $`\xi`$ then small enough. The approximant must be identically one. This gives (4) since $`u_0\lambda=\Omega_\delta(k)`$. Constants and input gates also obey the implication. As before $Y$ qualifies with probability $`1-o(1)`$ and $`\Pr[h(N)=1]\le m^c2^{-k/2}=2^{-\Omega(k)}`$.

Here is the extra consequence needed for repeated use. Let a positive map $Q$ satisfy $`Q(x)\subseteq x`$, of size small enough for (4) also after ORing any subset of its outputs. If $`\mathbb E|Q(Y)|\ge k/3`$, then

```math
\Pr[|Q(N)|\ge 2k]=1-o(1).
\qquad (5)
```

Indeed every coordinate has inclusion probability at most $k/m$ on $Y$, so at least $m/6$ coordinates have probability at least $`k/(6m)`$ in $Q(Y)$. Divide good coordinates into disjoint groups of size $`b=\lfloor m/(40k)\rfloor`$, discarding leftovers. There are at least $2k$ groups. Each group's OR accepts the random image with probability at least

```math
b\frac{k}{6m}-\binom b2(k/m)^2\gt1/400
```

eventually, by the first two terms of inclusion-exclusion. Here the joint probability for distinct coordinates is bounded by that for $Y$, at most $`(k/m)^2`$ by interpolation. Apply (4) with $`\delta=1/400`$ and union bound over the groups on **one** uniform word. Each group hit contributes a different retained bit. This proves (5) without any independence assumption on the outputs of $Q$.

## Iterate the data map in the proof

Take $`x_0=x`$ and $`x_{i+1}=Z(x_i)`$ for $`0\le i\lt m`$. There can be at most $m$ strict deletions, and equality persists, so $`y=x_m`$ is fixed. For a bit $b$ put

```math
D_i(b)=A(x_i)\lor(B(x_i)\land b),\qquad
\Phi_x(b)=D_0(D_1(\cdots D_m(b)\cdots)).
```

A head is either the identity or a constant. At a constant its bit is correct by (1). Before the first constant each deletion preserves truth by (2) and monotonicity. Therefore the first constant decides $h(x)$ irrespective of the suffix. If there is no constant, $`\Phi_x`$ is the identity and $`h(y)=h(x)`$. All maps above, including $`x\mapsto\Phi_x(0)`$ and $`Q(x)=y`$, are positive and cost at most a linear number of supplier copies plus polynomial overhead. This iteration is an auxiliary circuit using the one-step hypothesis. It never calls the ideal child.

We have $`\Phi_x(0)\le h(x)`$. Its probability of accepting $Y$ is below $1/400$ by (4) since uniform acceptance is negligible. On the remaining valid images there is no constant and $`|Q(Y)|\ge k/2`$ since a witness survives. Thus $`\mathbb E|Q(Y)|\ge k/3`$, giving (5). Also $`|Q(Y)|\le k`$ always. The step that distinguishes the two input laws **after deletion** is essential. It would be unjustified to assume that a positive map cannot shrink a dense word.

## Detect a necessary jump at a fixed address

Consider the positive circuit

```math
G(x)=\Phi_x\big([a(y,m-k)\ge m-k]\big).
\qquad (6)
```

It has the same polynomial overhead. In (4) apply $`\delta=\min(1/400,\eta)`$ throughout and choose $`\epsilon`$ small compared with $`\xi`$ so all auxiliary circuits fit. If (6) accepts $Y$ with probability below $`\eta`$, then on at least $`1-\eta-o(1)`$ of all images it rejects a true input without any early decision. At this unresolved fixed point, (1) on the low diagonal forces

```math
a(y,m-|y|)\ge m-|y|,\qquad m-k\le m-|y| .
```

The sign in (6) is zero. This proves the first alternative.

Otherwise (4) makes (6) accept almost every uniform word. Almost all such words are no inputs with $`|y|\ge2k\ge k+r`$ by (5). On them there is no early decision. At the fixed point (1) on the upper diagonal forces

```math
a(y,m+r-|y|)\lt m+r-|y|,\qquad m+r-|y|\le m-k .
```

The strict inequality follows because a sum above $m+r-1$ unconditionally accepts at the child. This proves the second alternative. For either change of sign there is a consecutive pair $i,i+1$ with $`a(y,i)\lt i`$ and $`a(y,i+1)\ge i+1`$. The integer increment is at least two.

## A jump of two is a real boundary

At $r=1$ the following control works under eventual polynomial ordinary K3 size. Let $`A=0`$, $`B=1`$, $`Z(x)=x`$ and take

```math
a(x,u)=\min(m,\max(0,u-1+B_1(x,u))).
\qquad (7)
```

Here $`B_1`$ is the positive two-weight comparator itself. It has a polynomial implementation under the premise. For each fixed $u$ use [Kardeş v1, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10) on the interval intersected with $`[0,m]`$ with its exterior clips, treating empty intersections by constants. Combine all copies by ORing the value at each $j$ masked by $`[u\ge j]`$. Since the target increases in $u$, the largest enabled index suffices. For $`1\le i\le m`$ each unary bit of (7) is $`[u\ge i+1]\lor([u\ge i]\land B_1(x,u))`$.

At a low yes this keeps the address, and at an upper no it subtracts one. The zero-span child is queried exactly at sum $m$ on both diagonals. Increments are at most two. They attain two, for example at the entry into a yes interval whose low address is at least two. This control deliberately pays for the two-weight comparison. It establishes sharpness of the slope restriction for a single step, without giving a construction for growing $r$. In particular one cannot prohibit an arbitrary positive unary address by the fixed-point argument.

The [complete-pairs control](slots.md#control-with-one-evaluation-at-each-depth) has increments at most one. Its retained word can be very small on false inputs, and its predicate is already positive at low cost. It does not satisfy the seed hardness input (4). The obstruction here uses the fixed seed, in contrast to the purely syntactic error of feeding two unrelated queries from one gate.

## Verification

From the repository root run

```sh
p=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-addressed
python3 -B "$p/fixed.py"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$p/Fixed.lean")
```

[Fixed.lean](Fixed.lean) checks the implication from unit slope to the direction of (3), the common threshold at sparse and dense fixed points, and the effect of an earlier decision on the suffix. The four Lean 4.19.0 axiom reports use at most `propext`, `Classical.choice` and `Quot.sound`. The iteration, circuit interpretation, approximation and estimates (4)–(5) remain hand proofs.

[The finite replay](fixed.py) enumerates nondecreasing address lists through seven data bits with spans up to four. It checks 10,592,773 sparse and 585,791 dense implications, including 1,539,115 changes requiring an increment above one. Another 585,120 lists have larger increments without an upward change of (3). It checks (7) on 608 diagonal cases with 240 jumps of two in the full lists. A separate decreasing-data example tests 6,132 stopped and 2,044 undecided traces.
