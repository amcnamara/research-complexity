# A count recurrence with a small terminal discrepancy

**Candidate for the simulation obligation.** There is a family of CNFs on $`N=\Theta(n^4)`$ variables of width at most eight with a degree-eight integer refutation of polynomial binary size. Every integer refutation, at **any** degree, has mass at least $`(4/3)^{\lfloor n/32\rfloor}`$. The argument here is self-contained. A second arm included in the construction will be useful for the stronger rational premise of the diagonal question.

Use the [program ledger](../../../../../../STRATEGY.md). A column is the indicator of a violated clause with any additional literal conditions, including both polarities. An identity is a weighted sum of such indicators equal to one pointwise. Drop contradictions and zeros, collapse repeated literals, and merge identical cubes, keeping one eligible source. Charge the full width, the number of distinct cubes $S$, and the sum $L$ of absolute coefficients separately. No auxiliary proof variables. All our cut bits are input variables.

Fix $`n\ge128`$, $`T=n^2`$ and $`q=\lfloor n/32\rfloor`$. The actual tradeoff on the final formula $`\widehat A`$ holds over the reals.

```math
S\ge(4/3)^q\qquad\text{or}\qquad L\ge 2^{n^2/2}. \qquad (1)
```

For integer coefficients $`L\ge S`$. The same conclusion holds if repeated unit terms are charged separately.

## A link between two lists of ports

Each port $p$ is active according to a bit $`X_p`$ or the constant one. Several ports may use the same bit. Give each port its own cut, with one slot for every port on the opposite side, in a fixed order. If there are $b$ opposite ports, take private bits $`y_1,\ldots,y_{b-1}`$ with endpoints $`y_0=X_p`$ and $`y_b=0`$. At the slot $j$ of opposite port $v$ write

```math
L_{pv}=y_{j-1}(1-y_j),\qquad U_{pv}=(1-y_{j-1})y_j .
```

The CNF forbids the following cubes. Simplify constants, drop inconsistent patterns and retain each remaining pattern as a clause by negating it.

* Forbid each ascent $`U_{pv}`$.
* For each left-right pair $p,v$, forbid every assignment of the two adjacent entries at both ends that gives $`L_{pv}\ne L_{vp}`$. Specify **all** these entries, even when fewer would imply the mismatch.

The sum of left activities minus the sum of right activities has a signed unit realization using these violations. Indeed $`\sum_v(L_{pv}-U_{pv})=X_p`$ for every cut, even a nonmonotone one. For each pair the difference $`L_{pv}-L_{vp}`$ is the sum of the mismatch patterns weighted by their difference in $`\{1,-1\}`$. Add the ascents with sign minus on the left and plus on the right. This uses at most a constant number of width-at-most-four terms per pair.

## Two chains and their identities

Write $`C_i`$ for the sum of $2n$ fresh activity bits at each layer $`1\le i\le T`$, and $`D_i`$ for another such sum at each layer $`1\le i\le n`$. Set $`C_0=D_0=n+1`$ using only constant-one ports. In a list, a number denotes that many constant-one ports, addition concatenates lists and doubling makes two ports per entry sharing its activity. Every link uses fresh cuts. Let $A$ be the conjunction of the links in this table.

| Link | Left list | Right list |
|---|---|---|
| Shrink at $`1\le i\le T`$ | $`C_{i-1}+n`$ | $`2C_i`$ |
| Terminal | $`C_T`$ | $n$ |
| Grow at $`1\le i\le n`$ | $`2D_{i-1}`$ | $`D_i+n`$ |

Each list has at most $4n$ ports. Summing the signed realizations gives two pointwise identities by telescoping the excess over $n$.

```math
\begin{aligned}
1 &= \sum_{i=1}^T 2^{i-1}(C_{i-1}+n-2C_i)+2^T(C_T-n),\\[0pt]
1 &= \sum_{i=1}^n 2^{-i}(2D_{i-1}-D_i-n)+2^{-n}(D_n-n).
\end{aligned}\qquad (2)
```

Every summand in the first line uses violations. In the second line only the sum does. Its mass is $`O(n^2)`$ and the last term is a residual requiring a separate realization. The first line uses $`O(n^4)`$ unmerged cubes with at most $T+O(1)$ bits per coefficient. Merging can add $`O(\log n)`$ bits. The shrinking chain and terminal link alone suffice for (1) and the binary upper bound.

## Signed law on activity and edge bits

We first bound $L$ on $A$ at width at most $q$. All expectations below are linear functionals of total weight one. Negative weights are essential. For a finite set of bits we may prescribe arbitrary inclusion moments $m(S)$ for the event that all bits of $S$ are one, with $`m(\varnothing)=1`$. The atom of exact one-set $R$ has weight

```math
\sum_{S\supseteq R}(-1)^{|S|-|R|}m(S).
```

Summing over supersets of a given one-set recovers its inclusion moment by cancellation. Write $`(z)_{\underline r}=\prod_{j=0}^{r-1}(z-j)`$.

**Activities.** Take independent signed laws across layers with prescribed counts

```math
c_i=n+2^{-i},\qquad d_i=n+2^i.
```

In a layer of $2n$ bits with prescribed count $z$, give each $r$-set moment $`m_r=(z)_{\underline r}/(2n)_{\underline r}`$ for $`0\le r\le2n`$. Even when $`z\gt 2n`$, for $`r\lt2n`$ we have

```math
r m_r+(2n-r)m_{r+1}=z m_r. \qquad (3)
```

Thus multiplying an activity monomial by the sum of a layer that it touches in fewer than $2n$ bits multiplies its expectation by the prescribed count. This uses Boolean idempotence and requires no division by $`m_r`$. It applies linearly to lists with two copies of a whole layer and to lists with constant ports.

**Edges.** Given an arbitrary activity assignment, use an independent signed law for each link. Denote the formal total of its left list by $H$, evaluating layer sums at their prescribed counts. This equals the formal right total except at the terminal link, where $`H=n+2^{-T}`$ and the other total is $n$. In all cases $`H\ge n`$.

Use one latent bit $`e_{pv}=e_{vp}`$ per pair of opposite ports. For a set of $`s\le q+1`$ distinct edges that form a matching on active ports prescribe inclusion moment $`1/(H)_{\underline s}`$. Give all other nonempty sets moment zero. The inversion above yields a signed law supported on actual partial matchings on active ports, since every superset of a forbidden edge set is forbidden. In particular conflicts vanish pointwise and $`X_p e_{pv}=e_{pv}`$. No sign or feasibility condition on a perfect matching is needed.

Map this law to the raw CNF bits. Set each internal $`y_k`$ to the sum of edge bits from this port to slots strictly past $k$, keeping the original endpoints. This is Boolean and nonincreasing along the cut. Write

```math
R_p=X_p-\sum_v e_{pv},\qquad
L_{pv}=e_{pv}+[v\text{ is first for }p]\,R_p . \qquad (4)
```

Indeed an unmatched active port descends at its first slot. Denote the resulting joint expectation by $`\mu`$, retaining the latent bits when convenient.

## The defect against an arbitrary test

Let $M$ be any monomial of at most $q$ activity and edge factors from anywhere, with repeated bits collapsed. Fix a port $p$. If its own link has incompatible required edges, or if $M$ requires an edge incident to $p$, then $`M R_p=0`$. Otherwise write $s$ for the number of edges required in this link and $K$ for the formal total **opposite** $p$. Then

```math
\mu[M R_p]=\frac{H-K}{H-s}\,\mu[M X_p]. \qquad (5)
```

To check this, condition on the activity assignment $X$ using the specified kernels. The conditional moment $F(X)$ of $M$ is zero for conflicts, and otherwise the product of required activities including edge endpoints divided by the product of the link falling factorials. It has degree at most $2q$. For each unused opposite port $v$, appending its edge to $p$ gives the conditional moment $`X_pX_v F(X)/(H-s)`$. Edges to used ports give zero. There are exactly $s$ used opposite ports, each forced active wherever $F(X)$ is nonzero. This counts **ports** even when they share an activity bit. Hence

```math
\mathbb E\left[M\sum_v e_{pv}\,\middle|\,X\right]
=\frac{X_p F(X)}{H-s}\left(\sum_v X_v-s\right).
```

Since $`X_p F(X)`$ uses at most $`2q+1\lt 2n`$ bits per layer, (3) replaces the opposite sum by $K$ under expectation. Subtraction proves (5). On the terminal link only a left port has nonzero numerator, equal to $`2^{-T}`$. This also explains why neither perfect matchings nor valid integral layer sizes can be imposed on individual atoms.

Every factor from an edge denominator has reciprocal at most one. Each of the at most $2q+1$ distinct activity factors in $`X_p F(X)`$ incurs at most $`2^{n+2}`$ in absolute moment, by the falling factorial formula including the growing layers. Thus

```math
|\mu[M R_p]|\le 2^{-T+(n+2)(2q+1)} .
```

Let $W$ be **any** cube of width at most $q$ extending a raw violation. Ascents vanish on the support. For a mismatch we have $`W=\pm W(L_{pv}-L_{vp})`$ with a fixed sign because the source fixes both descents. By (4) the edge terms cancel. After replacing each internal bit by its edge sum, $W$ itself expands into monomials $M$ as above with sum of absolute coefficients at most $`(4n+1)^q`$, including negated literals. Consequently

```math
|\mu[W]|\le 2(4n+1)^q 2^{-T+(n+2)(2q+1)}\le 2^{-n^2/2}. \qquad (6)
```

For the last step use $`4n+1\le 2^n`$, $`q\le n/32`$ and $`1+nq+(n+2)(2q+1)\le n^2/2`$ for $`n\ge128`$. Applying $`\mu`$ to the identity gives the claimed low-degree mass lower bound because $`\mu[1]=1`$.

## All degrees by replacing each bit by a parity

Use two private bits per raw bit and substitute their XOR. In $`\widehat A`$ list all $`2^r`$ lifted assignments per raw violation of width $r$. A raw cube has exactly the same expansion, so each realization above through width four lifts at a factor at most 16 in list length and mass, with degree at most eight. The formula has $`\Theta(n^4)`$ cut variables and $`O(n^4)`$ clauses, using $`O(n^4\log n)`$ indexed bits. Both the formula and binary list can be streamed in polynomial time, with $`O(n^6)`$ bits sufficient including source indices, literal names and signed coefficients. Each coefficient can be printed by writing a sign and a power of two.

Now fix a real proof of **arbitrary degree** on $`\widehat A`$. Independently in each pair choose one uniformly random bit to leave free and fix its partner to a fair bit. Relabel the free bit by the raw bit or its complement so the parity equals the raw bit. A cube specifying one bit of a pair survives with probability $3/4$, and one specifying both with probability $`1/2\le (3/4)^2`$. A surviving lifted source still specifies its full raw violation. Every term becomes zero or a single cube, with no increase of mass, width or support.

If $`S\lt(4/3)^q`$, a union bound leaves a choice killing every term of width greater than $q$. The remaining identity on $A$ obeys (6), proving (1). This is an existence argument for a restriction chosen **after** the alleged proof is given.

For formal twin variables every Boolean or complement side term vanishes on evaluation, at every degree, so the lower bound is unchanged. For the binary upper bound expand each barred literal via the complement equation, saving a multiple of that equation at each branch. On a cube with distinct variables the resulting ordinary polynomial is multilinear. Its summed identity is formal by uniqueness on the Boolean cube. Counting the original term and all saved side terms costs at most $`2^8`$ copies per input term, with degree at most eight. This upper-bound charge never applies to the putative high-degree proof.

## Checks and closest sources

Run `python3 -B moments.py` here. [The exact controls](moments.py) test the raw link identity on 512 assignments and both chain identities at small lengths. Direct enumeration uses 200,807 nonzero signed atoms with doubled ports, then 4,051 with a prescribed count of six on five bits. Every individual mismatch pattern sums to zero in both controls. A third control gives net discrepancy $1/8$. Another 65,232 monomial and port tests use three adjacent links, including a prescribed count of four on three bits. These are finite checks. Equations (1)–(6) and the construction are hand proofs.

* [Göös et al., v3, §2.5(3) and §3](https://arxiv.org/pdf/2205.02168v3) give the simulation question and a degree-restricted coefficient argument followed by XOR for Sherali–Adams. Here signed equality allows both signs on **every** refined violation and requires an absolute estimate.
* [Braulov, Filmus and Smal, v1, Definition 2.4, Lemmas 2.5 and 5.5 and §5](https://arxiv.org/pdf/2612.37676v1) give XOR and prefix matching comparisons. We need the restriction with a mass budget because a low-degree proof exists. Their Theorem 4.1 already reports the qualitative Signed versus Weighted Hitting separation, attributed to Cavalar, Göös, Riazanov, Sofronova and Sokolov. No proof from that communication is assumed. Priority and overlap of constructions remain unresolved.
* [Lee, Prakash, de Wolf and Yuen, Appendix C, equation (30)](https://arxiv.org/pdf/1601.02311) give the symmetric knapsack functional comparison. The present argument needs only (3), including parameters outside the physical range, with a separate conditional edge law and one small terminal discrepancy.
