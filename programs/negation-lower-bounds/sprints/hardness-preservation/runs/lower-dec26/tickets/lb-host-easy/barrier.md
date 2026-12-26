# The cost of shortening a band by materializing cofactors

**Claim.** On the fixed Harnik–Raz seed, the simultaneous recursion specified below needs rank width

```math
u=\Omega\!\left(\frac{m\log L}{L}\right),
\qquad L=\log_2 n,\quad m=\Theta(L^2(\log L)^3),
\qquad (1)
```

at any fixed polynomial price in the **ambient** length $n$. The constant may depend on the degree. Conversely this order suffices given ordinary polynomial size at that length. Summing the widths translates this to an integer NOT count for both constant roots. This is a method bound. It neither assumes nor proves that arbitrary small positive circuits for bands have such a recursion.

The starting point is [NATIVE's simultaneous cofactor argument for HALF-CLIQUE](https://github.com/amcnamara/research-complexity/blob/0ae8955d5f5a5e9553b4fc487a036189a67af819/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-orbits/orbits.md#a-simultaneous-recursion-pays-for-nearly-every-matching). Its separate graph witnesses and matching count do not apply to polynomial images. Here one wire **may** serve many different sets and need only forget a fixed fraction of each path. We bound that multiplicity by using a clipped boundary. An independent [layer test](layer.md) handles local shortcuts.

## Which constructions the claim covers

Use the fixed $`h,k,c,\Delta`$ of [the layer argument](layer.md), with all logs binary. A width $u$ supplies one nondecreasing integer rank $r$ in $`[0,u]`$. All even cuts $`[r\ge i]`$ and odd cuts

```math
F_i=[r\gt i]\lor([r=i]\land h)
```

must have positive binary circuits at the common price. Only a single odd cut will be used. All auxiliary costs below and the number of actual gates are individually bounded by a parameter $`P\ge 1`$. Allow any DAG, depth and sharing.

**Order.** On some face fixing a set $E$ of $`o(k)`$ coordinates to zero, require $`r(X)\le r(Y)`$ whenever $`|X|+g\le |Y|`$, with an integer $`1\le g=O(L/\log L)`$. Inside that tolerance the order of incomparable words can be completely asymmetric. A rank depending only on weight has $`g=1`$. Only the face is used below. Positions and weights refer to its free bits. Fix $`0\lt\theta\le1`$ independent of length.

**Required signals.** Whenever $`r=i`$ throughout weights $v$ through $`v+d`$ in $`[m/4,m/3]`$, for $`1\le d\le\lfloor k/\sqrt{\log m}\rfloor`$, apply the following test to the cut $`F=F_i`$. Use actual signals of a common DAG on that face with at most $P$ gates. Different tests can even use different DAGs. Unfold just the required calls into a tree for counting. At the root take $F$. A path marking distinct free coordinates has set $S$ and a signal $G$ satisfying

```math
F(X\setminus S)\le G(X)\le F(X\cup S)
\quad\text{for every }X. \qquad (2)
```

Require $G$ to ignore at least $`\lceil\theta |S|\rceil`$ of the marked coordinates, on the entire face. Ignoring a coordinate means it can be changed alone at every word without changing the signal. The ignored positions can depend on the path. The same gate can recur anywhere it qualifies. At depth $d$ there is no other requirement.

At smaller depths allow either of these steps.

1. **Local exit.** On $X$ disjoint from $S$ of weight exactly $v$, the signal is an OR or an AND of at most $P$ of the tests in [the layer argument](layer.md), with its constants. No construction cost is required for that certificate of termination.
2. **Signed source.** Choose afresh a positive DAG on both signs of the remaining inputs, of size at most $P$. It need only accept $X$ of weight below $`m/4`$ with $`h(X)=1`$, and reject $X$ of weight at least $`m/4`$ with $`h(X\cup S)=0`$. Here $X$ avoids $`E\cup S`$. For at least half the distinct positions used negatively take a child marked by that position, with its own signal as in (2). Full residual circuits with any settings on $S$ meet the source test. The source need not be part of the final positive circuit.

These are **necessary features of the method being tested**, relaxed to make the lower bound stronger. We do not claim that satisfying them alone suffices to implement the cut. For example the usual [Kardeş recursion, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10), has $`E=\varnothing`$ and $`\theta=1`$. At each node compute the full restricted seed in signed form and replace every remaining negative literal by a child wire between the two cofactors of the clipped parent. Each step clears a fresh input and shortens the upper endpoint by one. The wire ignores all cleared positions and iterating the two inequalities gives (2). A band containing $`v,\ldots,v+d`$ permits the first $d$ steps. Reuse by cleared set, arbitrary changes of internal sharing and new full sources are allowed. A child generated only as a response at a variable address need not supply all the signals on the **same** input. That change can evade the hypothesis.

## Why many children remain

Fix a sufficiently small constant $`\xi\gt0`$. Suppose $`P\le2^{\xi c}`$. We use the [pinned separation and CKR error estimates](https://github.com/amcnamara/research-complexity/blob/a9d9396ec32f6161ac736b03d9070f8dd0169a2f/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual/seed.md) with the same fixed degree and tie convention.

* No local exit works. In (2), on the specified layer disjoint from $`E\cup S`$, the two endpoint ranks are $i$. Hence $`h(X)\le G(X)\le h(X\cup E\cup S)`$, with $`|E\cup S|=o(k)`$. Apply [the two layer counts](layer.md).
* Every eligible signed source needs $`\Omega(m/\log m)`$ **different** negative positions. Otherwise fix them to zero as well. More precisely, take the zero set $Z$ consisting of them and $`E\cup S`$. If $`|Z|\le\alpha m/\log m`$ for the small constant in the pinned separation, the remaining circuit is positive. A random polynomial image $Y$ conditioned on avoiding $Z$ is a required positive with probability $`1-o(1)`$. For a uniform random word $N$ on the full cube, $`N\setminus Z`$ has weight at least $`m/4`$ with probability $`1-o(1)`$, and

```math
\Pr[h((N\setminus Z)\cup S)=1]\le m^c 2^{-k/2+|S|}=o(1).
```

This last inequality accommodates the **different** settings of $S$ on the two laws. Now use (1)–(3) of the pinned proof on the positive circuit ignoring $Z$. Its approximator must accept almost all conditioned images and reject almost all uniform words. Any approximator there other than constant one accepts at most $`1/3+o(1)`$ of the conditioned images and the constant one fails on the uniform words. The cited estimates are uniform for $`P\le 2^{\xi c}`$ with sufficiently small $`\xi`$. This proves the negative-position claim since $`|E|+d=o(m/\log m)`$.

Thin each branching list to exactly $`R=\lfloor\epsilon m/\log m\rfloor`$ distinct fresh coordinates, for one sufficiently small fixed $`\epsilon\gt0`$. The choices can still depend on the entire history.

## A clipped boundary limits what one wire can forget

Take a maximal chain adding one free bit at a time. Let $`[l,h']`$ be the full interval of weights at which its rank is $i$. We use the argument below whenever $`[l+g,h'-g]`$ contains the chosen $`[v,v+d]`$. Throughout this inner interval every word has rank $i$. At weights at most $`l-g-1`$ the cut is zero and at weights at least $`h'+g+1`$ it is one, by comparison with the chain just outside $`[l,h']`$. Empty exterior ranges impose no condition.

Let $I$ be the entire set of free coordinates ignored by a signal $G$ serving a path $S$ at depth $d$. Put $`C=2g+d+1`$. Choose a constant $`p_0\gt1/2`$ so close to $`1/2`$ that $`m^c (p_0+o(1))^{k/2-o(k)}=2^{-\Omega(k)}`$. This uses $`\Delta=\Omega(k)`$. We claim

```math
|I|\le B=2d+2g. \qquad (3)
```

If it fails, take $C$ elements $`W\subseteq I\setminus S`$.

**Lower boundary available.** If $`l+g\ge k+C`$, choose a qualifying polynomial image avoiding $`E\cup S`$. Such an image exists by the first-moment and collision estimates in [the layer proof](layer.md). Add all of $W$ and pad to weight $`l+g`$ still avoiding $`E\cup S`$. This word $X$ is positive, so (2) forces $`G(X)=1`$. But $`(X\setminus W)\cup S`$ has weight at most $`l-g-1`$. Hence $`G(X\setminus W)=0`$, contradicting blindness to $W$.

**Upper boundary available.** If $`h'+g\le p_0m`$, choose a negative word $Y$ of weight $`h'-g`$ containing $S$ and avoiding $`E\cup W`$. To see existence, sample the remaining ones uniformly on the remaining positions. For each qualifying support at least $`k/2-d`$ prescribed positions must be hit, with sampling fraction at most $`p_0+o(1)`$. The union bound defining $`p_0`$ applies. At $`X=Y\setminus S`$ the upper inequality in (2) forces zero. Adding $W$ gives weight $`h'+g+1`$ without any position of $S$, forcing one by the lower inequality. This again contradicts blindness.

**Neither boundary available.** In this case even the positive cut $F$ itself is too expensive. Pick a uniform set $A$ of $`k+C`$ free coordinates. For every such $A$ the positive circuit

```math
J_A(X)=F((X\setminus E)\cup A)
```

accepts almost all unconditioned polynomial images, since they avoid $E$ and qualify with probability $`1-o(1)`$ and the new weight is at least $`l+g`$. On uniform $N$ the weight after installing $A$ is at most $`h'-g`$ with probability $`1-o(1)`$ since $`h'-g\gt p_0m-2g`$. Up through this weight the cut can accept only if the seed accepts. For a support $T$ disjoint from $E$, average over $A$ to bound its chance of inclusion by

```math
2^{-|T|}\mathbb E_A 2^{|T\cap A|}
\le 2^{-|T|}\left(1+\frac{k+C}{m-|E|}\right)^{|T|}
\le 2^{-|T|}\exp(O(1)).
```

Expand the expectation over subsets of $T$ to get the first inequality. Here $`|T|\le k`$, $`C=o(k)`$ and $`k^2/m=O(1)`$. Other supports are impossible. Sum over at most $`m^c`$ supports and choose a fixed $A$ with uniform acceptance $`o(1)`$. This contradicts the same CKR approximator argument with **no** conditioning. This case is important when a single large cell spans both hard distributions.

## Adaptive paths and actual signals

Use only the $H$ distinct functions represented by terminal signals in the thinned tree. By (3) each ignores at most $B$ free coordinates. For a fixed such function, score a path by multiplying by $R$ for each ignored coordinate and $B$ for each other one. Start all $H$ scores at one. At each node, the sum of a given score over the $R$ children is at most $2BR$ times that score because at most $B$ child labels hit its ignored set. Some child therefore increases the **sum over functions** by a factor at most $2B$. Follow this rule for $d$ steps.

At the end one function ignores at least $`z=\lceil\theta d\rceil`$ of those coordinates. Since $`R\ge B`$ eventually, its score costs at least $`R^z B^{d-z}`$. Consequently

```math
R^z B^{d-z}\le (2B)^d H,\qquad
P+m+2\ge H\ge 2^{-d}(R/B)^z. \qquad (4)
```

The charge is for distinct outputs in one common DAG. In fact (3) rules out constants and single input wires, so $`P\ge H`$. We did not count paths as gates. [Cover.lean](Cover.lean) proves the potential bound for arbitrary adaptive lists, the terminal score guarantee and the resulting capacity inequality. The leaf functions, ignored sets and branching estimates are provided by the hand argument above.

## Consequences

There are $`\Theta(m)`$ consecutive central weights along the chain and at most $`u+1`$ runs. A longest run inside that range has at least $`\Theta(m)/(u+1)`$ weights. Discard at most $g$ weights from each end. If at least $`d+1`$ remain, we have the required $v$ and an inner interval as above.

* At price $`P\le n^A`$, take $`d=\lceil K L/\log L\rceil`$ for a sufficiently large constant $K$. This fits the depth cap and $`n^A\le 2^{\xi c}`$ eventually since $`c=\Theta(L\sqrt{\log L})`$. Then $`\log(R/B)=(1+o(1))\log L`$. Equation (4) would imply $`P\ge n^{\theta K-o(1)}`$. Taking $`\theta K\gt A`$ forces the central run to have fewer than $`d+1+2g`$ weights, giving (1).
* If $`u=O(m/L)`$, a central run has length $`\Omega(L)`$. Take $`d=\lfloor L/\sqrt{\log L}\rfloor`$. Equation (4) or the failure of $`P\le2^{\xi c}`$ gives $`P\ge2^{\Omega(c)}`$. This is an unconditional lower bound on the **method price**, including the allowed auxiliary sources and exits.
* For an exact weight band with $`\lambda L/\log L+O(1)`$ central weights, $`\lambda\gt0`$ fixed, take $`g=1`$, full erasure $`\theta=1`$ and all but three of those weights as $d$. At polynomial price (4) forces $`n^{\lambda-o(1)}`$ distinct gates for the cut. The [cleared-set upper estimate](https://github.com/amcnamara/research-complexity/blob/e2cb00848c107b77aa7779027dfb5d8b8e990921/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/result.md#proof-of-the-transfer) matches this exponent **for a band of this total length** if the ordinary seed price is $`n^{o(1)}`$. This last premise is stronger than ambient polynomial size. If $t$ copies actually provide these local signals as functions of their own disjoint inputs simultaneously, their nonconstant signals differ across copies, multiplying the charge by $t$. Restricting a selectable global comparator to different faces does not justify that multiplication.

A method can evade the test by having no such ordered face, by using only band-specific sources that fail the two sparse and dense promises, or by giving corrections without the simultaneous partly erased signals. No implication from small unrestricted circuits to these extra properties is proved.

## Verification

[Finite replay](stress.py) checks the two opposing boundary pairs in 564,480 cases, including ranks giving double weight to selected coordinates. On a small threshold control the exact feasibility test for ignoring a set checks 4,480 cases, including 210 in which a one-coordinate cofactor can also ignore another position. Thus simply insisting on distinct wires for distinct deletion histories would need its own proof. The script checks (4) on 66,148 adaptive paths with varying erasure fractions. These are arithmetic and semantic controls. They do not instantiate the asymptotic seed or give a hardness measurement.

From this directory use `python3 -B stress.py`. From the repository root use the following command.

```sh
p=programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-easy
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$p/Cover.lean")
```

Lean 4.19.0 reports `propext` and `Quot.sound` for both `leafCost` and `capacity`. The separation, boundary construction, circuit interpretation and asymptotics remain hand arguments. No independent review is claimed.
