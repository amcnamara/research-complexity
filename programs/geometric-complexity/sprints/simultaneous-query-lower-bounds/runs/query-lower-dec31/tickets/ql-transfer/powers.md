# Reducing the loss in the grid converse

Use the [digit criterion](digits.md), in particular $`K=2^b`$, $`q=\max\{2,r,j,\lceil L/e\rceil\}`$ and $`f=\max\{1,(\log_2 q)/b\}`$. Here $e$ counts the independent first rows after imposing the dyadic multiples in $r$ blocks, with the original $L$ fixed readings and uniform sign mean $s$. The elementary criterion gives exponent one. This note gives

```math
 \boxed{\quad T(u)=\Omega(u^{3/2})
   \quad\Longleftrightarrow\quad
    e=O_\gamma\!\left(s\sqrt q\, f^\gamma\right)
    \text{ uniformly, for a fixed }\gamma\gt3/4 .\quad} \qquad (8)
```

More precisely the equivalence holds separately for every fixed $`\gamma\gt3/4`$, under the input below for the forward implication. The reverse implication needs no external result. In particular on **arbitrary** rectangular spaces, without any special rows, the grid milestone implies

```math
 d=O_\gamma\left(s\sqrt{\max\{2,m,j,\lceil L/d\rceil\}}
       \left(\log_2\max\{2,m,j,\lceil L/d\rceil\}\right)^\gamma\right)
```

by taking $`b=1`$. This consequence alone is weaker than the full family (8). The argument does not remove the logarithm or settle either lower target.

## External input and transfer rule

**AVZ, EXTERNAL-PREPRINT.** [Amanov, van den Berg and Zuiddam, v1, 21 October 2026, Theorem 1.1 and preceding definition, p. 2](https://arxiv.org/pdf/2610.30054v1#page=2) give $`\omega_{\mathbb F}\le9/4`$ over every field, defined using the asymptotic growth exponent of the exact tensor rank of square matrix multiplication. They credit the complex bound to OpenAI. I use only the upper bound over $`\mathbb Q`$, without an independent audit of the preprint. No lower bound for multiplication is used.

Choose $`9/4\lt \tau\lt\min\{5/2,3/2+\gamma\}`$. The only required premise is a **single fixed** side $`B\ge2`$ with a rational rank decomposition of length $`R\le B^\tau`$. AVZ implies this by using an exponent strictly between $`9/4`$ and $`\tau`$ and absorbing the constant at large $B$. More generally any such finite identity suffices whenever $`\gamma\gt\tau-3/2`$ and $`\tau\lt3`$. Fix it independently of all measurement parameters. Clear denominators in each digit factor, compensating on another factor. Let $`M\ge1`$ bound the sums of absolute coefficients in those **integer** factors.

For $`n=128q`$ choose $`H=B^a`$ the least such power at least $`16 f`$ and put $`U=nH`$. Then $`H\lt16 Bf`$, and for all sufficiently large $q$,

```math
 bH\ge16\log_2 q\ge4\log_2 U,\qquad
 K^H\ge U^4 .
```

Indeed $`H=O_B(\log(2q))`$ uniformly in $b$. Take the $a$-fold tensor power of the **fixed** identity. Grouping row, output and digit indices into words gives $`N=R^a\le H^\tau`$ terms. On a digit matrix $X$ of size $`H\times H`$, the integer linear forms $`h_l(X)`$ have coefficient sums in absolute value at most $`M^a`$ by multiplication. A rank bound with unrelated coefficients at growing sides would not give this estimate.

Writing $i,j'$ for the outer row and column, there are fixed factors $`D_l(i,j')`$ and $`v_l(c)`$ such that

```math
 \sum_l D_l(i,j')h_l(X)v_l(c)
        = \mathbf1_{\{j'=c\}}\sum_{t=0}^{H-1} X(i,t)K^t . \qquad (9)
```

To see the indices, contract the rank decomposition for the product $`A^\top X`$ against the output test with row $c$ equal to the place values and other rows zero. Evaluate $A$ on its $`(i,j')`$ unit. The place values enter only $v_l$, after bounding the integer factors.

## One bank per outer term, shared by all its digits

Take arbitrary real square data of side $U$ split into $`n\times n`$ blocks $`W_{ij'}`$ indexed by $`0\le i,j'\lt H`$. Store the [full digit bank from (7)](digits.md) on each

```math
                   Z_l=\sum_{i,j'}D_l(i,j')W_{ij'} .
```

These are fixed linear preprocessings. For an integer grid request $z$ of length $U$, index its entries by outer row $i$ and inner row $p$. Put the $H$ digits in base $K$ of $`z_{ip}`$ in row $i$ of $`X_p`$. We need the answer on $`Z_l`$ at $`y_l(p)=h_l(X_p)`$. Each entry has magnitude strictly less than $`KM^a`$. Separate positive and negative parts. Each part fits in $`1+\lceil a\log_K M\rceil`$ digits. Thus at most $`2(1+\lceil a\log_K M\rceil)`$ calls to the **same** bank suffice. The common list is the union of their lists. Combining their answers with signed place values returns $`Z_l^\top y_l`$ exactly.

Now return $`\sum_l v_l(c)Z_l^\top y_l`$ for each outer column $c$. For each inner row $p$, (9) gives the correct coefficient $`z_{ip}\mathbf1_{\{j'=c\}}`$ on every entry of every block in the corresponding inner output. All lists depend only on $z$ and the fixed design, before observing any readings. Counting all repetitions across terms and calls,

```math
 \begin{aligned}
 \text{storage}&\le N n^3\le U^3,\\[0pt]
 T(U)&\le 12288 (1+\lceil a\log_K M\rceil) N n^2 s/e .
 \end{aligned}
```

Consequently the grid milestone gives

```math
 e=O\big(s\sqrt q\,H^{\tau-3/2}(1+\log H)\big)
      =O_\gamma(s\sqrt q\, f^\gamma).
```

The strict exponent slack absorbs the last logarithm. Bounded $q$ causes no uniformity problem, since $`e\le q^2`$ and $`s\ge1/2`$. For the latter fix a nonzero data column and condition on all but a sign with nonzero coefficient. At least one of its two values gives a nonzero output. This completes the AVZ-dependent implication. The other implication is the tied square in [both implications](digits.md#both-implications).

## A limit of counting whole answers

The following is a limit on one proof method. Allow $P$ fixed linear maps from arbitrary square data of side $U$ into square banks of side $n$, $`2\le n\le U`$. Per bank allow one whole answer for digits in base $K$, with arbitrary linear recombination across banks. Preprocessing and query choices obey the measurement timing. Charge the upper estimate of one full worst-case call per bank. Repeated maps can be counted again. The original grid must be served everywhere.

* All bank inputs together must determine the data since the original grid contains unit requests. Hence $`Pn^2\ge U^2`$.
* There are at most $`K^{nP}`$ tuples of inner words. A tuple returns at most $nP$ scalars, so the grid requests it can answer span at most $`nP/U`$ dimensions by the independent-output argument. Pivot projection therefore gives $`4U\log_2 U\le bnP+(4nP/U)\log_2 U`$.

Set $`h=U/n`$. Since $`4\log_2 U\le4U`$ and $`b\ge1`$, these imply

```math
 \frac P{h^{3/2}}\ \ge\space
 \max\!\left\{\sqrt h,\frac{4\log_2 U}{5 b\sqrt h}\right\}
 \ \ge\ \sqrt{\frac{4\log_2 U}{5b}} .
```

At the milestone the loss from using $P$ times the whole-call price is precisely $`P/h^{3/2}`$. Even allowing side changes, a loss of order at least $`\sqrt{\log U/b}`$ is intrinsic to this accounting. Fewer distinct scalar readings, skipped calls or arbitrary reuse of intermediate forms could escape it. This is no lower bound for unrestricted $T$. It does not decide the exponents between one half and three quarters in this accounting.

## Comparison

The [earlier Strassen tiles](https://github.com/amcnamara/research-complexity/blob/bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-tensor/proof.md) already use small integer digit factors and output contractions. [CONSTRUCT's binary amplification (2)–(3)](https://github.com/amcnamara/research-complexity/blob/bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-union/binary.md) already passes signed integer addresses to smaller banks and combines their whole answers. Here the input is any fixed rational rank identity meeting the exponent condition. Taking its powers keeps digit growth under control at a side increase proportional to $f$. This quantitative trade uses (7), independently of any model of physical computation. It is a hand argument with the stated input and no priority claim.
