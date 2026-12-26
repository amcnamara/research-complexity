# How many shared child outputs have to be used together?

A fixed positive parent can request a different subset of its children on every minimal yes input. The following result bounds the probability that **one specified subset suffices**, even though the data entering the children can change with the input. It uses only one level of an interval transfer. There is no list of deletion sets in the hypothesis.

## Statement

Use the [same seed and parameters](cap.md#the-claim). Put $`\rho=\lambda^{1/8}`$, where $`\lambda=\log m`$, $`\tau=\log\lambda`$. Use the [unary comparison](slots.md#unary-address-and-shared-wiring) at any span $`1\le r\le k`$. A parent receives the data $x$ and $M$ scalar child outputs. Write the positive head as $P(x,b)$ with $`b\in\{0,1\}^M`$. It may use a child many times, with different positive guards. Each physical output has one value per input. In this test each has one fixed pair of data and address functions across all occurrences. Treating an output as a different residual according to the path would need a separate justification. The head has no other access to the unary address $u$ in the interval. For each $j$ let

```math
b_j(x,u)=B_{r_j}(Z_j(x),a_j(x,u)),\qquad
0\le r_j\lt r .
```

Allow even ideal values at the children. The retained words $`Z_j(x)\subseteq x`$ are positive and independent of $u$. The addresses $`0\le a_j(x,u)\le m+r_j`$ are positive on $x$ and unary $u$. Count $M$, the head and all supplier gates, with arbitrary fan-out. Require the upper diagonal

```math
h(x)=0\quad\Longrightarrow\quad P(x,b(x,m+r-|x|))=0 .
\qquad (1)
```

This is the upper no endpoint as the start varies. As in [the one-child result](fixed.md), require that, whenever $`Z_j(y)=y`$, the bit

```math
[a_j(y,u)\ge u]
\qquad (2)
```

is nonincreasing as a function of $u$. It suffices that the address increases by at most one per unit increase in the parent address. For example a shifted unary address with positive data-dependent offset and clipping works. No assumption about negative signs being consistent at the head is made.

For an inclusion-minimal true set $S$, call $`J\subseteq[M]`$ sufficient if

```math
P(S,{\bf1}_J)=1,\qquad
Z_j(S)=S,\quad a_j(S,m-|S|)\ge m-|S|
\quad(j\in J).
\qquad (3)
```

Thus every member of $J$ supplies an actual one on the low diagonal. If an accepting proof uses only children retaining some witness, (3) holds for the **distinct** child outputs it uses. Indeed a deletion retaining a witness on $S$ keeps $S$ itself. The other children can erase the whole input. Allow $`J=\varnothing`$ for a proof using only data. This test does not cover reliance on a false child overflowing its upper clip at a minimal true input. It does not require a predetermined choice of proof.

**Theorem.** For total price at most $`2^{\xi c/\rho^3}`$, where $`\xi\gt0`$ is sufficiently small, every fixed $J$ satisfies

```math
\Pr_Y[\text{some minimal true }S\subseteq Y
                   \text{ has }J\text{ sufficient}]\lt
\rho^{-c/4}=2^{-c\tau/32}.
\qquad (4)
```

Here $Y$ is the unconditioned random polynomial image. Since $`c/\rho^3=\Theta(L\lambda^{1/8})`$, all fixed ambient polynomial prices are covered. In particular the following hold if every minimal true set has a sufficient subset.

* Any family of subsets serving them all has size at least $`(1-o(1))2^{c\tau/32}`$. Hence $`M\ge c\tau/32-o(1)`$, even with unrestricted simultaneous use.
* If at most $l$ distinct outputs per proof suffice at each minimal true set, there are at most $`(M+1)^l`$ possibilities by padding with a dummy. Thus $`l\log(M+1)\ge c\tau/32-o(1)`$. At $`M\le n^C`$ for fixed $C$, some minimal true input needs $`\Omega_C(\sqrt\lambda\,\tau)`$ **different child outputs on that same input**, even for its best qualifying proof.

These follow by a union bound, since $Y$ qualifies with probability $`1-o(1)`$. The exponential count is a count of possible subsets. It is not an exponential gate lower bound. Only the distinct physical outputs and their actual suppliers are charged.

## Proof

### Condition on a frequently served group

Suppose (4) fails and let $E$ be the event there. On $E$ choose any one such $S$ deterministically. For any $`|T|\le c`$ we have

```math
\Pr[E,\ T\subseteq S]\le(k/m)^{|T|}
```

by containment in the original image and interpolation. Choose a set $D$ of at most $c$ positions maximizing

```math
\left(\frac{m}{\rho k}\right)^{|D|}\Pr[E,\ D\subseteq S].
```

The empty candidate has score at least $`\rho^{-c/4}`$, while the score at $D$ is at most $`\rho^{-|D|}`$. Hence $`|D|\le c/4`$. On conditioning on $`E,\ D\subseteq S`$, for any $T$ outside $D$ with $`|T|\le3c/4`$, comparison with $`D\cup T`$ gives

```math
\Pr[T\subseteq S\setminus D\mid E,\ D\subseteq S]\le(\rho k/m)^{|T|}.
\qquad (5)
```

We use this conditional law of $S$ throughout the proof below. This maximization step follows the [HOST use of a maximizing core](https://github.com/amcnamara/research-complexity/blob/dafbf0f12043ee3afeb38b347f52648feae4f5a7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-scalar/batches.md) and [lower SYNTH's selected-term calculation preceding (10)](https://github.com/amcnamara/research-complexity/blob/c305b395bef9c458c608c8da580b0b0aee6db063/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-ranks/sparse.md#charge-length-to-mask-acceptance). Here we condition on a group of simultaneous child outputs covering a minimal seed witness. We use (5) only through a finite cutoff.

### Retain many coordinates after conditioning

On a uniform word $N$ put $`N_D=N\cup D`$. It is a no with probability $`1-2^{-\Omega(k)}`$ since the forced ones cost at most $`2^{|D|}`$ in the [seed union bound](fixed.md#a-positive-map-retaining-witnesses-must-keep-many-bits-on-uniform-data). For every positive circuit $G$ of size at most $`2^{2\xi c/\rho^3}`$,

```math
\Pr[G(S)=1]\ge 1/(1000\rho^2)
\quad\Longrightarrow\quad
\Pr[G(N_D)=1]\ge 1-2^{-\Omega(k/\rho^3)} .
\qquad (6)
```

To see this, hardwire $D$ to one and run [Cavalar, Kumar and Rossman v2, Section 2](https://arxiv.org/pdf/2012.03883v2#page=8) on the remaining coordinates as in [the one-child calculation (4)](fixed.md#a-positive-map-retaining-witnesses-must-keep-many-bits-on-uniform-data). Use an even cutoff $`u_0=\Theta(c/\rho^3)`$ with a sufficiently small constant. Now the factor per minterm position, after the closed gate count and (5), is at most

```math
C u_0\lambda \rho k/m\le 1/(5000\rho^2).
```

The total positive loss is at most the gate count times the sum of these powers from $`u_0/2`$ through $`u_0`$, which is $`o(1/\rho^2)`$ for small $`\xi`$. Without an empty minterm the approximant accepts with probability below $`1/(2000\rho^2)`$ on $S$. Therefore it is constant one. The uniform error is bounded by the gate count times $`(m-|D|)^{-u_0}`$, proving (6). Full independence of the conditional positive word is never needed.

Form the positive contraction

```math
Z(x)=x\cap\bigcap_{j\in J} Z_j(x),\qquad Q(x)=Z^m(x),
```

where the power denotes iteration. Each selected $S$ is fixed. The output $y=Q(x)$ satisfies $`Z_j(y)=y`$ for each $`j\in J`$, since equality with the intersection and containment in $y$ give both inclusions. For the empty subset take $Z$ to be the identity. The auxiliary circuits use at most polynomially many extra gates in $m$ times the total supplier price, including one intersection per step. Thus (6) applies after reducing $`\xi`$.

In $`S\setminus D`$ there are always at least $k/3$ positions. Each has marginal probability at most $`\rho k/m`$. Hence at least $`m/(6\rho)`$ positions outside $D$ have marginal at least $`k/(6m)`$. Group those positions in disjoint sets of size $`b=\lfloor m/(80\rho^2 k)\rfloor`$, discarding leftovers. There are more than $2k$ groups eventually. For each group the OR of the corresponding bits of $Q(S)=S$ has probability at least

```math
b\frac{k}{6m}-\binom b2(\rho k/m)^2\gt\frac{1}{1000\rho^2}
```

by (5), since eventually $`bk/m\ge1/(100\rho^2)`$ and $`bk/m\le1/(80\rho^2)`$. By (6) and a union bound, $`|Q(N_D)|\ge2k`$ with probability $`1-o(1)`$.

### One head test separates both laws

On $y=Q(x)$ supply the head with the following positive bits, taking a **single common constant** address,

```math
t_j(y)={\bf1}[j\in J]\land [a_j(y,m-k)\ge m-k],
\qquad G(x)=P(y,t(y)).
\qquad (7)
```

On $x=S$, $y=S$. Every minimal true support has at most $k$ elements. Since $`m-k\le m-|S|`$, (2) and (3) imply $`t(S)={\bf1}_J`$. Thus $G$ accepts every word in the conditional positive law.

On $`x=N_D`$ we instead have, with probability $`1-o(1)`$, $h(y)=0$ by deletion and $`|y|\ge2k\ge k+r`$. Set $`v=m+r-|y|\le m-k`$. For any fired bit in (7), $`Z_j(y)=y`$ and (2) gives $`a_j(y,v)\ge v`$. Its child sum reaches $`m+r\gt m+r_j`$, so the child gives one on the actual upper diagonal at $y$. Thus $`t(y)\le b(y,v)`$ coordinatewise. By (1) and positivity, $G$ rejects. This contradicts (6), proving (4).

The proof even permits arbitrary full behavior at unselected children and tests the monotonicity of (2) only on the common fixed points for the chosen $J$. Failure of (3) can also occur if the claimed continuation is supported only by inconsistent signs. No step converts an arbitrary positive cut into this representation.

## Verification

Run from the repository root.

```sh
p=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-addressed
python3 -B "$p/branches.py"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$p/Branches.lean")
```

[Branches.lean](Branches.lean) checks both fixed-point inclusions and the sign comparison with the entire head on both sides of (7). The five Lean 4.19.0 reports use at most `propext` and `Quot.sound`. The projection to a common fixed point, probability estimates and asymptotic costs are hand proofs.

[The exact replay](branches.py) varies the event selecting minimal supports inside polynomial images on small fields, using a finite test multiplier two in place of $`\rho`$. It checks 757 events, 685 nonempty cores below cutoff, five events meeting the mass threshold and 5,026 conditional inequalities. For every increasing function on one through four bits the second check takes one single-coordinate deletion per port and the [signed head (4)](slots.md#control-with-one-evaluation-at-each-depth). It checks 11,286 diagonal evaluations, 1,926 minimal rows and 29,876 fixed-point cases. This example can use different groups on different minimal supports. The replay tests the local claims, with no extrapolation of the asymptotic hardness from small fields.
