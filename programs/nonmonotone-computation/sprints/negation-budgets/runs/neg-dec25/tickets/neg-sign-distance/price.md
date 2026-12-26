# Disagreement height, thresholds and free inputs

**SIGN · reuse.** Use binary AND and OR with unrestricted fan-out, free constants, input positions and wires, and one charged NOT on an increasing signal $G$. The total output $F$ must be increasing on all $n$ independent inputs. Size $s$ includes all gates. Freeze the NOT at zero and at one, each time at all its uses. This gives positive DAGs $`A\le B`$ with at most $`s-1`$ gates each and

```math
F=A\lor(B\land\neg G).
```

For an increasing $H$, let $`u(H)`$ count minimal ones, $`v(H)`$ maximal zeros and $`b(H)=\min(u(H),v(H))`$. Let $`t(G,H)`$ be the larger height of $`G^{-1}(1)\cap H^{-1}(0)`$ and $`G^{-1}(0)\cap H^{-1}(1)`$. Height counts words in a strictly increasing chain, with the empty set of height zero. Two opposite disagreements cannot be comparable, and between comparable disagreements every intermediate word has the same disagreement. Use

```math
V_n(t)=\sum_{i=0}^{\min(t,n)}\binom ni,\qquad
P_n(G)=\min_{H\ \mathrm{increasing}}(1+b(H))V_n(t(G,H)).
\qquad (1)
```

The minimum has no description-size restriction. A constant has $`b=0`$. We explicitly index the length since it matters even at fixed truth function on the original bits.

## What the price buys

An exact positive circuit of size $`O((s+1)P_n(G))`$ suffices. In particular polynomial price is sufficient for all polynomial sources. This is an upper bound allowing inspection of the source and the choice of a different circuit at every length.

Apply [BAND's height transfer, (10)](../neg-band-guard/height.md#two-directed-approximations) at `58cd61a82e92c7b8fd6cdb6340984c971c6802fe` on the full cube with a minimizing $H$. Here no layer thresholds or clipping circuits are needed. We recall the argument to specify the linear dependence on $s$ and avoid charging a circuit for $H$ inside its own boundary enumeration.

Set $`G^*(z)=\neg G(\neg z)`$ by exchanging AND and OR and both constants. This is a positive DAG with at most $s$ gates. A deletion state indexed by a set $S$ uses $`w=x\setminus S`$. Its depth-zero value is $`B(w)`$, and its update is $`B(w)\land G^*(z)`$, where $`z_i`$ is one for $`i\in S`$ and the child for $`S\cup\{i\}`$ otherwise. Insertion uses $`w=x\cup S`$, starts at $`A(w)`$ and updates by $`A(w)\lor G^*(z)`$ with zero for $`i\in S`$ and the insertion children elsewhere. Give each root budget $`t=t(G,H)`$, consuming one per newly selected position. At a state with no positions left and budget remaining the update uses only the indicated constants for $z$. Denote the results by $D,E$ respectively.

* At a true low word ($`G=0`$), deletion passes. For every absent position the update sees one by convention or induction at the same word, giving $`z\ge\neg w`$. At a false high word insertion fails by the dual argument.
* At a false high word with $`H=0`$, any sequence of genuine deletions preserves falsity and $`H=0`$ and can visit at most $t$ high words. A low word fails $B$. Working back, every present position then has a failing child, giving $`z\le\neg w`$ and a failing dual test on the high word. Thus $D$ fails. Dually $E$ passes at a true low word with $`H=1`$ by genuine insertions.

It follows that $`L=A\lor(B\land E)\le F\le B\land(A\lor D)=U`$, with equality on the left at $`H=1`$ and on the right at $`H=0`$. Each of $L,U$ costs at most $`O((s+1)V_n(t))`$ by sharing each subset state within its evaluation. All changes to words are wirings to constants. Use the cheaper of the two [boundary identities](../neg-share-eliminate/masks.md#two-exact-ways-to-combine-restrictions) at `cff622e60b41ac41628b751006e6e8e565b87f5c`.

```math
F(x)=L(x)\lor\bigvee_{Y\text{ maximal zero of }H}U(x\cap Y)
=U(x)\land\bigwedge_{X\text{ minimal one of }H}L(x\cup X).
```

For the first identity each restricted answer is at a low word of $H$ and hence sound by monotonicity. When $H$ is low, one restriction is the identity there. The other formula is dual. Thus at most $`1+b(H)`$ evaluations and $`b(H)`$ combining gates suffice. The sets of the chosen boundary are nonuniform wiring instructions. No test of $H$ is left in the final circuit.

An immediate exact observation is

```math
b(G)\le n\quad\Longrightarrow\quad P_n(G)=1+b(G).
\qquad (2)
```

Indeed every different guard costs at least $`V_n(1)=n+1`$.

## Thresholds on the entire cube

Let $`T_{n,k}=[|x|\ge k]`$ with $`1\le k\le n`$, and $`d=\min(k,n-k+1)`$. Write $`C(n,p,r)`$ for the minimum number of $p$-subsets of an $n$-set that contain every $r$-subset between them, including $`C(n,p,0)=1`$. The exact price is the minimum of $`V_n(d)`$ and all the following numbers for $`0\le t\lt d`$.

```math
V_n(t)\big(1+\min\{C(n,n-k+t,n-k-t),\, C(n,k-1+t,k-1-t)\}\big).
\qquad (3)
```

For such $t$, height at most $t$ is equivalent to rejecting all weights below $`k-t`$ and accepting all weights at least $`k+t`$. An earlier acceptance or later rejection propagates through $`t+1`$ comparable words. In the permitted band each direction can occur on at most $t$ weights. Consequently every term of a monotone DNF must have size at least $`k-t`$, and terms must cover all $`(k+t)`$-sets. Shrinking each term to $`k-t`$ preserves feasibility. Complementing these terms gives the first covering number. Conversely a covering gives such a DNF. The dual threshold has parameter $`n-k+1`$, giving the second number. Minimizing the cheaper of the two counts commutes with minimizing over representatives. Using a height upper bound instead of the attained height does not affect the final minimum since the attained height is also tried. The cheaper constant representative realizes $`V_n(d)`$, so larger heights are unnecessary.

### Entropy rate and the optimal height

Use base-two logarithms and binary entropy $`H_2`$, with $`0\log 0=0`$. For $`a=k/n`$ put

```math
\begin{aligned}
f(a,x)&=H_2(x)+2x\log(2x)
 -(a+x)\log(a+x)-(1-a+x)\log(1-a+x),\\[0pt]
x_*(a)&=\frac{3-\sqrt{9-20a(1-a)}}{10}.
\end{aligned}
```

Then uniformly in $k$,

```math
\log P_n(T_{n,k})=n f(a,x_*(a))+O(\log(n+1)).
\qquad (4)
```

The covering numbers satisfy

```math
D=\frac{\binom n r}{\binom p r}\le C(n,p,r)\le \lceil(n+1)D\rceil .
```

Count covered sets for the lower bound. For the upper bound use independent uniform blocks. The chance of missing a fixed subset is at most $`e^{-(n+1)}`$, enough for all subsets together. This is the usual density argument for covering designs. Compare [Gordon, Kuperberg and Patashnik, §1](https://arxiv.org/pdf/math/9502238#page=2). No fixed-block asymptotic is required.

For the first count of (3) the ratio is

```math
D=\frac{n!\,(2t)!}{(k+t)!\,(n-k+t)!}.
```

The other ratio replaces $k$ by $`k-1`$ in this expression and differs by at most a polynomial factor. Use the factorial entropy estimate, and bound $`V_n(t)`$ between $`\binom n t`$ and $`(n+1)\binom n t`$ for $`t\le n/2`$. The log of (3) is $`nf(a,t/n)+O(\log(n+1))`$. The constant choice has rate $`H_2(\min(a,1-a))`$ up to the same log error in total, equal to $f$ at that endpoint. A one-unit change in an integer argument costs only $`O(\log(n+1))`$ in these estimates.

Inside $`0\lt x\lt\min(a,1-a)`$ the derivative with respect to $x$ is

```math
\log\frac{4x(1-x)}{(a+x)(1-a+x)}.
```

The sign is that of $`3x-5x^2-a(1-a)`$. The smaller root is $`x_*`$, and the larger is at least $`1/2`$. At $`x=\min(a,1-a)`$ the quadratic equals $`2x(1-2x)\ge0`$, so the smaller root is in range. At $`a=1`$ take the zero endpoint directly. Rounding a minimizer to an available grid point proves (4).

For $`k=n/2`$, $`x_*=1/10`$ and $`f(1/2,1/10)=\log(50/27)`$. Thus majority has price $`(50/27)^n`$ up to polynomial factors. Every optimizing height is $`n/10+o(n)`$ by uniqueness of the continuous minimum. This prices the best representative, including nonsymmetric ones. It does not assert a matching lower bound on circuit cost.

## Two ways to pad a guard

Let $Q$ be nonconstant on $m$ bits. Put $`N=m+L`$ with $`L\ge 2m+4`$, adding a disjoint block $z$. If the new guard simply ignores $z$, then

```math
P_N(Q(x))=1+\min\{u(Q),v(Q)\}.
\qquad (5)
```

If it tests the disjunction of those bits as well, then

```math
P_N\left(Q(x)\land\bigvee_{i=1}^L z_i\right)
=1+\min\{L u(Q),v(Q)+1\}.
\qquad (6)
```

In both cases the best price is attained without any disagreement. The counts at height zero follow by listing extremal words. For (6) a minimal one requires a minimal one of $Q$ and a singleton in the new block. Maximal zeros either have a maximal zero of $Q$ with all new bits one, or have all core bits one and every new bit zero.

For either guard let $H$ have disagreement height $`1\le t\le(L-1)/2`$. Fix a new-block word of weight $`t+1`$. Every core word at this section lies between a chain of $`t+1`$ words below it and one of $`t+1`$ above it, both including the section. All these words have the same guard value $`Q(x)`$ since the new block stays nonempty. If $H$ were one where $Q$ is zero it would disagree throughout the upper chain. A missing one would disagree throughout the lower chain. Hence the restriction of $H$ is exactly $Q$.

Each minimal one of $Q$ now extends to a true input of $H$. Select a minimal one below that input. Its core projection is the given minimal one, since restoring the section preserves its truth. Distinct core words therefore have distinct witnesses. Dually each maximal zero comes from a distinct maximal zero of $H$. [Section.lean](Section.lean) verifies the agreement and projection statements. In particular this height costs at least

```math
(N+1)(1+\min\{u(Q),v(Q)\}),
```

which dominates both right sides. At $`t\gt(L-1)/2`$ the factor $`V_N(t)`$ alone is at least $`2^{\lfloor L/2\rfloor}`$ by using subsets of a fixed set of that size. This exceeds $`2^m+2`$. This proves (5) and (6). The dual statements follow by interchanging zeros and ones and reversing the cube.

Thus moving a weight threshold onto **all** the padded inputs and keeping the threshold on its **original** block inside a larger guard can have very different prices even when restriction recovers the same hard function. [The comparisons](matched.md) use (6) so that no input is ignored by the guard or by the output.
