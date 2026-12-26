# Choosing a lift after seeing the branches

The [common lift obstruction](barrier.md) survives a menu chosen using the source description. This section measures how many distinct choices are needed. It also permits pointwise randomized recovery. The argument uses the [port interpolation lemma](ports.md) with small order error.

## The claim

Let $H$ be nonconstant increasing on $d$ bits, with a polynomial positive DAG. Use its guard (4) on $`N=4d^9`$ bits and adjoin $d$ independent address bits ignored by the guard. Use the [same access rules](barrier.md#model) with the following allowances.

* Before seeing the data a random seed supplies a menu of at most $R$ templates. For the fixed guard, size cap and length, the law of the menu is independent of the particular source and input. Each template specifies an encoder, a formula for the single NOT and the two frozen computations. A template may call either supplied branch positively and adaptively.
* With the seed and **entire source description** in hand one may select any entry, before seeing the data. All selection cost is free. Every selected lift must be increasing on all port words. After substitution require only probability at least $`2/3`$ of the correct answer at each original input. An exact deterministic menu is a special case.
* On every draw allow up to $p$ ports, at most $T$ leaves in the lifted positive guard formula, and at most $`Q\le(3/2)^{d/3}`$ branch calls in each of the three computations. Take $`R,p,T\ge1`$. Give all other positive processing away for the lower bound.

There is a polynomial source cap for which any such menu covering all legal sources satisfies, with an absolute constant in the exponent,

```math
\mathrm{Formula}_+(H)\le (2dRpT)^{O(1)} .
\qquad (14)
```

It suffices to cover the explicit sources below. In particular with polynomial ports and guard size, connectivity requires $`R\ge d^{\Omega(\log d)}`$. [Generation](#generation-gives-a-power-lower-bound-on-the-selection-bits) requires $`\log_2 R\ge d^{\Omega(1)}`$. Randomness, computation on the description, and advice naming an entry are distinct resources here.

## A family on one output

Set $`K=\lceil128\log_2(2dRpT)\rceil`$. If $`K\gt d/4000`$, the trivial DNF of at most $`d2^d`$ leaves already proves (14). So suppose $`K\le d/4000`$, with $d$ large. Use the first $K$ addresses. Independently for each choose a pair $`X_i\subseteq Y_i`$ by the ordered law of [the interpolation lemma](ports.md#sampling-and-statement) on all $M$ cells.

Use one sign string $`s\in\{+,-\}^K`$ per source. For data $w$ and address vector $z$ use

```math
\begin{aligned}
f_i^+(w)&=G(w)\lor[X_i\subseteq w],\\[0pt]
f_i^-(w)&=G(w)\land[w\not\subseteq Y_i],\\[0pt]
f_s(w,z)&=\bigvee_{i=1}^K(z_i\land f_i^{s_i}(w)),\\[0pt]
A_s&=G\land f_s,\qquad B_s=G\lor f_s .
\end{aligned}
\qquad (15)
```

These two roles and the corresponding branch pair already occur in [BAND's menu test, (15)](../neg-band-readonce/menus.md#a-general-bound) at `a21397785651eaa9907c38ac3f40d869965dd6b7`. There the target is a positive simulator. Here an entire formula guard can still be negated at the independent ports, and we allow the choice to depend on the random seed. To handle these changes we interpolate between the two encodings before comparing the frozen computations.

All addresses are legal, including words with several positions on. The one-NOT source computes $`f_s`$ everywhere. Use one shared copy of $G$, the indicated positive tests and address gates costing $`O(d(N+1))`$, two gates for the branches, the NOT and two combining gates. This common cap can be chosen before $K$. The description of each source can be fixed from the selected tests alone. The $i$-th anchor has address the singleton $i$ and data $`X_i`$ for sign plus or $`Y_i`$ for sign minus. Its answer is one or zero respectively.

For any two sign strings, changing minus to plus gives pointwise ordered tests on ordered data because $`f_i^-\le G\le f_i^+`$. Only changes from plus below to minus above can cause a drop. This is why (15) includes $G$ in the tests themselves.

## Finding a shared choice

For a fixed tuple of pairs and a fixed seed, look at all sign strings and their chosen entries. Call a collision two strings using the same entry with opposite signs at some address **and both answers correct at that address's respective anchors**.

Without a collision, each entry can be labeled by a single prediction string, agreeing with every correct anchor answer among the sources choosing it. At positions with no correct answer pick either label. Under a uniform sign string, the expected fraction of correctly answered anchors is then at most

```math
\tfrac12+\sqrt{\frac{\ln R}{2K}}\le \tfrac9{16}.
```

Indeed the centered agreement count against a fixed prediction has exponential moment at most $`\exp(Ku^2/8)`$ at $`u\gt0`$, by $`\cosh(u/2)\le\exp(u^2/8)`$. For the maximum use the sum of $R$ such moments and optimize $`(\ln R)/u+Ku/8`$. This includes $`R=1`$ by taking the limit. The prediction strings can depend on the tuple and seed.

The unconditional average is at least $`2/3`$. Thus the collision probability exceeds $`1/10`$. Fix a seed with this much probability over tuples. There are at most $`R\,2^{2K}K`$ choices of entry, ordered pair of strings and marked address. Fix a choice working on a set of tuples of probability at least $`2^{-3K}`$, orienting the strings so the marked position is plus below and minus above. Let $J$ be all such forward positions. Fix the tuples outside $J$ preserving at least this probability. Denote the remaining event by $`\mathcal D`$ and its probability by $`\delta\ge2^{-3K}`$.

## Comparing the two computations

For now use **unconditioned** independent pairs on $J$. Regard the $`M'=M|J|\le d^4`$ cells as a single collection, with the same owner for corresponding cells in different addresses. For the lower string the varying parts of its branch description use only lower letters in $J$. For the upper string they use only upper letters. Evaluate each encoding on its marked anchor. Even off $`\mathcal D`$, evaluate the fixed entry with these branch oracles, regardless of which template would have been selected. Off the event its correctness and lifted monotonicity are not assumed.

At an ordered query drop on $A$, the lower data word must be high and fit inside some $`Y_i`$, $`i\in J`$. Indeed some addressed term accepted below and failed above. The address stayed present, so the term changed from plus to minus, and the upper data are high as well. Dually, at a drop on $B$ the upper data must be low and contain some $`X_i`$, $`i\in J`$. The necessary data comparisons are those of [the single-address proof](barrier.md#what-an-ordered-comparison-costs) with a union over $J$. In particular the order error in the encodings is at most

```math
\gamma=2|J|Q\theta^d,\qquad \theta=q/(2(q-1)).
```

For each outer input $t$ sample a seed of letter pairs, then resample the active lower and inactive upper letters as in [the lemma](ports.md). Write $P$ for the formulas computed from this seed. Suppose the resampled tuple belongs to $`\mathcal D`$. Then both anchors are answered correctly and the two lifted outputs are increasing everywhere. A wrong $`W(P(t))`$ again implies interpolation failure or a drop in [one of the two endpoint comparisons](barrier.md#turning-the-lifted-formula-into-a-formula-for-the-outer-function). The same conditioning works. For example when $`H(t)=1`$ and $`W(P(t))=0`$, the upper query can know the seed and all resampled upper letters. If low, it has a false active array. In every forward position that array has independent hidden lower letters. Sum over positions. The reverse comparison uses a true inactive array.

Consequently for each fixed $t$, in the unconditioned experiment,

```math
\Pr[W(P(t))\ne H(t),\ \text{resampled tuple in }\mathcal D]
\le\gamma+\gamma/\lambda+p(2M'/q)^w+2pVq^w\lambda
\le2^{-15K}.
\qquad (16)
```

Use $`\lambda=\theta^{d/2}`$, $`w=\lceil10K/\log_2 d\rceil`$, $`V\le(M'+1)^w`$. Indeed $`p\le 2^K`$, $`2M'/q\le1/(2d^2)`$, $`V\le 2^{55K}`$, $`q^w\le 2^{88K}`$. The order term divided by $`\lambda`$ is at most $`2K(2/3)^{d/6}`$, and $`d\ge4000K`$. These estimates give the last inequality for large $d$.

## Conditioning without input-dependent formulas

The seed and resampled tuple have a common part for fixed $t$, namely all inactive lower letters and active upper letters. Given that part $C$ they are **independent, identically distributed completions**. For this fixed input let $B$ denote a wrong formula answer, a function of the seed only. Set

```math
r(C)=\Pr[\mathcal D\mid C],\qquad
e(C)=\Pr[B\mid C],\qquad
u(C)=\Pr[B\land(\text{seed in }\mathcal D)\mid C].
```

We have $`u(C)\le\min(e(C),r(C))`$. Squaring and applying conditional independence gives

```math
\Pr[B\land(\text{seed in }\mathcal D)]^2
\le \mathbb E[u(C)^2]\le \mathbb E[e(C)r(C)]
= \Pr[B\land(\text{resampled tuple in }\mathcal D)] .
```

Choose the seed from its original law conditioned on $`\mathcal D`$. This law is the same for every $t$. By (16),

```math
\Pr[B\mid \text{seed in }\mathcal D]
\le 2^{-15K/2}/\delta \le 2^{-9K/2}.
\qquad (17)
```

[Condition.lean](Condition.lean) verifies the counting inequality for equal-size fibers. All fibers here have $`(q-1)^{M'}`$ seeds. Simply conditioning the individual guessing bounds on a correct choice could reveal the letters they need to hide. Equation (16) prices the joint event first. Equation (17) is the step that produces one distribution of formulas working on all inputs.

There are $`O(T(1+wV))=2^{O(K)}`$ leaves per draw. Amplify as in [the proof of (8)](barrier.md#turning-the-lifted-formula-into-a-formula-for-the-outer-function) at polynomial cost in $d$, obtaining (14).

## Generation gives a power lower bound on the selection bits

Use the classical generation function on $l$ elements, with $`d=l^3`$ independent bits for triples. Start with element one. A present triple adds its third element if both of its first two elements are available. Ask whether element $l$ is eventually available. Unroll $l$ parallel rounds as a shared positive DAG with $`O(l^4)`$ gates. This is a total increasing Boolean function.

[Raz and McKenzie, FOCS 1997, §3.1 and Corollary 3.5](https://courses.cs.washington.edu/courses/cse599i/24sp/papers/RazMcKenzie_1999_focs.pdf#page=5) give a monotone binary circuit depth lower bound $`\Omega(l^\epsilon)`$ for some absolute $`\epsilon\gt0`$. A positive formula of $L$ leaves can be balanced to depth $`O(\log(L+1))`$ by splitting off a subtree between one and two thirds of the leaves and using the two constant cofactors of its positive context. Thus the positive formula size is at least $`2^{d^{\Omega(1)}}`$.

For this choice of $H$, (14) gives $`\log_2(RpT)\ge d^{\Omega(1)}`$. With polynomial ports and lifted formula size, naming a choice in a fixed-length binary representation requires a positive power of the original length $`N+d`$ in the worst case. This also covers a bounded binary decision tree inspecting the source to choose among fixed templates. There is no charge for the seed itself. The conclusion does not exclude a transformation using the full circuit descriptions to build new wiring. The sources (15) themselves have small positive DAGs, so this theorem is solely a barrier to lifting with limited branch access.

## The selection cost on the tests themselves

One can vary the number $m$ of address bits from one through $d$, using all $m$ positions in (15) with arbitrary ordered pairs. This gives a comparison in both directions. Write $`L=\mathrm{Formula}_+(H)`$.

* Every menu for this test family with the call cap above satisfies $`\min(2^m,L)\le(2dRpT)^{O(1)}`$.
* There is such an exact deterministic menu with $`RpT\le d^{O(1)}\min(2^m,L)`$.

Indeed use the same $K$ as before. If $`m\lt K`$, the lower bound already holds by its first alternative. Otherwise run the argument on $K$ addresses, fixing all other signs and letter pairs identically in every string. Terms at those other addresses cannot cause a drop on ordered words. This gives the bound by the second alternative, including the earlier trivial large-$K$ case.

For the upper bound, using the formula for $H$ in (4) gives one template with the identity encoding. Alternatively select by the $m$ signs alone. For address $i$ feed the original data and the constant singleton address to the supplied pair. Keep the $B$ answer at plus and the $A$ answer at minus. This recovers exactly the corresponding term function since the plus test dominates $G$ and the minus test lies below $G$. Conjoin each with its actual address bit and take their OR. The result $f$ is valid even with multiple addresses selected. One redundant NOT on a fresh port $y$ suffices for the required syntax, using $`f\lor(f\land\neg y)`$ and fixing $y$ to zero upon return. This costs $m$ branch calls and $`O(m)`$ additional gates. Copying the charged sources for these calls is polynomial. The cap allows $m$ calls for large $d$.

Consequently for polynomial $p,T$, the selection bits have order $m$ whenever $`m/\log d\to\infty`$ and $`m=O(\log L)`$. This concerns (15) alone. No corresponding upper bound is asserted for all sources at that guard.
