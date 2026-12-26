# Sharp joint charge for nearly identifying pasts

**VALUE · cr-histories · 26 December 2026 UTC.** Use [cr-rate, equation (2)](../cr-rate/history.md#two-independent-words-and-two-pasts) and [the same entropy support](../cr-rate/single.md) at `e9d53bb62467ffa3ac6dfe97e66d7781abe9e3e9`. The coefficient of the one-site score in the local inequality can be chosen sharply over all pasts leaving at most $`.42138`$ nats of uncertainty about a triple. The sharp value is

```math
.672318430\lt \lambda_* \lt .672318432 .
```

This coefficient is dimensionless. It is used in a local entropy proof, separately from the rate in bits of a global list.

## Retain the conditional table

Pin the first signs of the four-spin blocks and use triples of relative signs. In two independent draws of this same law let $`X,X'`$ be the current triples, $`Z,Z'`$ the entire respective pasts in the same order, $M$ the whole word of difference masks and $`m=X\oplus X'`$ the local mask. XOR means sign multiplication. The variable $B$ reports $m$ and at two flips also the unordered pair of local letters. Write

```math
\begin{aligned}
q&=\mathcal L(X),\quad h=H(X\mid Z),\quad I=I(X;Z),\quad D=-q^\top w,\quad F=H(q)-D,\\[0pt]
J&=I((X,X');M,Z,Z'\mid m),\\[0pt]
J_B&=I(B;M,Z,Z'\mid m)+2I-I(B;Z,Z').
\end{aligned}
```

Here $D$ is a mean cost. All entropy units in this note are nats. For every $`h\le .42138`$,

```math
J/2\ \ge\ J_B/2\ \ge\ \lambda_* F+(1-\lambda_*) I . \qquad (1)
```

The coefficient is the least uniform one for either inequality comparing $`J/2`$ or $`J_B/2`$ with the affine expression. It remains sharp on every smaller nonnegative interval starting at zero, even restricted to visible quadratic laws in closure. Its upper guarantee holds for **any** law of a word.

For the proof first apply the chain rule, using that $B$ determines $m$ and is determined by the pair. Keeping only the pasts after conditioning on $B$ proves $`J\ge J_B`$. More precisely,

```math
\begin{aligned}
J_B &= 2I-I(m;Z,Z')+I(B;M\mid m,Z,Z'),\\[0pt]
J   &= 2I-I(m;Z,Z')+I((X,X');M\mid m,Z,Z').
\end{aligned} \qquad (2)
```

Thus the information the pasts supply about the table cancels the same part of the joint leakage. Only mask information and a nonnegative gain from the additional masks remain. All terms refer to a single law. At the last position both gains vanish, so these are exact even if the conditional table carries substantial information. In particular for a last letter with $`D\gt h`$ the required coefficient is at least

```math
\frac{H(q*q)-H(m\mid Z,Z')}{2(D-h)} . \qquad (3)
```

Here $`*`$ is convolution on the three-dimensional binary cube. At $`h=0`$ this ratio becomes $`R(q)=H(q*q)/(2D)`$, and (2) is exact with zero gain at every position.

## From exact identification to a fixed neighborhood

Define $`\lambda_*=\max_q R(q)`$ over the full simplex. Existence follows from continuity and $`-w_i\gt1`$. We give the numerical and attainability proofs below. Since $`I-F=D-h`$, it suffices by (2) to show

```math
H(q*q)\le 2\lambda_* D,\qquad H(m\mid Z,Z')\ge 2\lambda_* h . \qquad (4)
```

The first is the definition. For the second use [Jog and Anantharam v1, Theorem 4.1 and Corollary 4.1](https://arxiv.org/pdf/1207.6355v1#page=12) and [Theorem 5.1](https://arxiv.org/pdf/1207.6355v1#page=18). The minimum output entropy of the sum of independent elements in this group at specified input entropies is convex separately in each entropy. For inputs with entropies at most $`\ln2`$ their formula reduces to the binary one. Conditional on $`Z,Z'`$ the letters are independent. Average the bound first over $Z$, then over $`Z'`$, using independence of the pasts and separate convexity on the **whole** entropy range. For $`0\le h\le\ln 2`$ we obtain

```math
H(m\mid Z,Z')\ge G(h)=H_2(2p(1-p)),\qquad H_2(p)=h,\quad 0\le p\le1/2 ,
```

where $`H_2`$ is binary entropy in nats. With $`v=1-2p`$, differentiation gives $`G'(h)=2v\,\mathrm{atanh}(v^2)/\mathrm{atanh}(v)`$. The ratio of the inverse hyperbolic tangents increases with $v$ because both vanish at zero and the ratio of their derivatives $`2v/(1+v^2)`$ increases. Thus $G$ is concave with $`G(0)=0`$. At $`p=.14924`$, $`H_2(p)\gt.42138`$ and $`G(H_2(p))\gt 2\cdot.672318432\,H_2(p)`$ by [the interval check](cutoff.py). Concavity proves (4). This is a sufficient neighborhood. No maximality of its endpoint is claimed.

More specifically, one may use $`R(q)`$ itself for a given marginal throughout this range. At a last letter with $`h=0`$ that is necessary too. Under the full hypothesis of (1), exact identification is the worst case at fixed marginal among arbitrary histories including deterministic ones.

## Certifying the maximum

Use exactly the alphabet order and natural-log potential $w$ of [the one-block calculation](../cr-rate/single.md#an-exact-mixture-and-its-dual). Let

```math
v=(a,0,0,0,b,c,b,c),\quad a=.315007822063393,\quad
b=.147380003699342,\quad c=(1-a-2b)/2,\quad \ell=R(v).
```

For any reference $u$ with $`u*u`$ positive put $`K(u)_{ij}=-\ln (u*u)_{i\oplus j}`$. The cross-entropy bound gives $`H(q*q)\le q^\top K(u)q`$, with equality at $`q=u`$. For $`z=q-v`$ and $`g=K(v)v+\ell w`$ we have

```math
H(q*q)+2\ell q^\top w\le 2z^\top g+z^\top K(v)z
\le 2\cdot10^{-9}-.12\|z\|_2^2 . \qquad (5)
```

Indeed the largest entry of $g$ is within $`10^{-9}`$ of its smallest entry on the support of $v$. The seven nonconstant characters diagonalize the restriction to the zero-sum space, with eigenvalues the unnormalized character sums of $`-\ln(v*v)`$. All are below $`-.12`$. The [certificate](cutoff.py) checks both strict comparisons with rounding outwards. Since $`D\gt1`$,

```math
.672318430\lt\ell\le\lambda_*\le\ell+10^{-9}\lt.672318432 .
```

Every maximizer $u$ is within $`.0002`$ in Euclidean distance of $v$ by (5). On this box the certificate checks positivity of the convolution, nonconstant eigenvalues below $`-.08`$ and strict separation in $`K(u)u+\lambda_* w`$. Each entry at indices $`1,2,3`$ is smaller than every entry on the support of $v$. For the objective $`H(q*q)+2\lambda_* q^\top w`$ the gradient at $u$ modulo constants is twice that vector. Moving mass from any of the three excluded indices to the support would therefore increase the objective. All maximizers have exactly the displayed five-point support. Moreover the first derivative on simplex directions at a maximizer is nonpositive. Applying the tangent bound there and retaining the negative quadratic remainder as in (5) proves uniqueness. Its one-letter score $F$ exceeds $`.04`$.

## A visible quadratic extremizer

One previous triple suffices. Use bits $`x,y,z`$ for the negative signs in the current triple, and $`r,s,t`$ for the three previous visible bits. Set $`k=x+y+z`$ and impose the penalty

```math
(k-3t)(k-3t-1)+(r-x-z+t)^2+(s-y-z+t)^2 . \qquad (6)
```

This is a nonnegative quadratic on the binary cube. Its zero set is exactly the following graph.

| Current | Previous |
|---|---|
| 000 | 000 |
| 100 | 100 |
| 010 | 010 |
| 001 | 110 |
| 111 | 111 |

The current support is precisely indices $`0,4,5,6,7`$. The previous triple identifies the current one. Any positive weights on the five states are realized by an affine log weight in $`1,x,y,z,t`$ on the graph, since these five evaluations are linearly independent. Take the weights of the maximizer, subtract a growing multiple of (6) and pin the two first signs to plus using fields. This is a limit of positive laws on the **eight visible spins** with no unobserved variable. At the last position (3) now requires $`\lambda\ge\lambda_*`$. Any strictly smaller coefficient also fails along positive finite approximations with arbitrarily small positive $h$. The rational center $v$ already forces a coefficient above $`.672318430`$.

The score of the full four-spin word in [the operational criterion](../cr-rate/dilution.md) is strictly negative. The entropy on the graph is at most $`\ln5`$ and each block contributes at most $`-1-\ln2`$ in potential. The positive marginal score supplies no operational saving. A single uniform coefficient for **all** history strengths must at least reach $`\lambda_*`$. Whether such a coefficient can handle the opposite end of the range is a separate issue.

## Verification

Run `python3 -B cutoff.py` next to the sibling `cr-rate` directory, using [its interval arithmetic](../cr-rate/single.md#certificate-details). [Cutoff.lean](Cutoff.lean) verifies the finite gradient bound in (5), the charge from (2) and (4) given their premises, and the finite encoding constraint. Lean 4.19.0, mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero and warnings as errors, printed axioms `propext`, `Classical.choice` and `Quot.sound`. The entropy and optimization arguments, including the application of the published sum-entropy inequality, are hand derivations.
