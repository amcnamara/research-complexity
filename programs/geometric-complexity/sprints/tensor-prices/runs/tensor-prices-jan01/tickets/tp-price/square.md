# The optimized numerical price loses an unbounded factor on squaring

**PRICE · author candidate on [slack](../../../../../../OBLIGATIONS.md).** There are strictly positive rational matrices $X$ with

```math
 c(X)^2/c(X^{\otimes 2})\longrightarrow\infty .
```

Thus no constant-factor product lower bound holds, even if a fresh law may be chosen on the entire square. This also rules out multiplicativity for the full family of weighted numerical prices by specializing to two sites. It says nothing against the support version.

## Which optimization is being tested?

Use [Sections 2 and 4](../../../../TRANSFER.md) at `4529bbda0f9b89ce95cd552baaf13095d3828b3b`. On one cut let $c$ be the least total weight of a cover by rank-at-most-one nonnegative atoms individually dominated by the matrix. Excess after summation is allowed. This equals the optimized $F$. Indeed a cover of cost $C$ divided by $C$ witnesses loss at most $`\log_2 C`$ for every law. For the reverse, on positive cells divide each atom by the corresponding table values. By compactness and convexity the largest minimum coordinate in the convex hull of these shares is $`1/c`$. A separating hyperplane against the open orthant strictly above this level has nonnegative normal, normalized to a probability law. Every convex combination has mean share at most $`1/c`$ there, so Jensen gives loss at least $`\log_2 c`$.

The first small test was the symmetric two-by-two matrix with diagonal one and off-diagonal $`t\in(0,1)`$. Here $`c=2/(1+t^2)`$. Two diagonal shares $x,y$ obey $`x+y\le 1+xy\le 1+t^2`$, and the outer squares of $`(1,t)`$ and $`(t,1)`$ with weights $`1/(1+t^2)`$ cover. Even the square gives equality. Write $`q=t^2`$. On its four diagonals let $a$ be the largest share, $b,c'$ its two neighbors and $d$ its opposite. Opposite products are at most $`q^2`$, neighbor products at most $q$. If $`a\le q`$, the total is at most $`4q\le(1+q)^2`$. Otherwise $`a+d\le a+q^2/a`$. Putting $`u=\min(a,q/a)`$ gives $`b+c'\le u+q^2/u`$ by expanding $`(u-b)(u-c')\ge0`$. On $`[q,t]`$ the combined bound is $`2(a+q^2/a)`$, and on $`[t,1]`$ it is $`(1+q)(a+q/a)`$. By convexity each is bounded by the larger endpoint value, at most $`(1+q)^2`$. Summing the cover constraints on the four diagonals and using the product upper bound proves the assertion.

## A full-table certificate

Take $`m=5^d`$ words in $`(\mathbb Z/5\mathbb Z)^d`$, $`d\ge1`$. Call distinct words short if their **first** unequal digits differ by $`\pm1`$ and long otherwise. Make $N$ replicas of each word on each axis. For $`0<\delta<1`$ put

```math
 X_{(x,i),(y,j)}=\begin{cases}1 & (x,i)=(y,j),\\[0pt]
 \delta^{-1} & x,y\text{ long},\\[0pt]
 \delta & \text{otherwise}.\end{cases}
```

A dominated atom's diagonal values strictly above $`\delta`$ cannot repeat a word or occupy a short pair. Their product would exceed the product of the two crossed entries. At most two first digits occur since three residues include neighbors on the pentagon. Repeating within each prefix allows at most $`2^d`$ large values. The uniform diagonal law and Jensen, or just summing diagonal demands, give

```math
 c(X)\ge \frac{mN}{2^d+mN\delta}.
```

In the square use, for every pair of replica indices $i,j$ and every shift word $s$, the indicator of the square on

```math
 \{((x,i),(2x+s,j)):x\in(\mathbb Z/5\mathbb Z)^d\}.
```

All entries there equal one. For distinct words the first difference is preserved in position and interchanges short and long. The $`mN^2`$ squares partition the diagonal demand where both component entries are diagonal.

**Pay for all remaining cells.** A constant $`\delta`$ atom plus one rectangle of height $`1/\delta`$ from each row word to all its long column words cover every off-diagonal entry. Each includes all replicas. Cross these $`m+1`$ atoms with the $`mN`$ individual full rows of $X$ (zero elsewhere), in both orders. These product atoms are dominated. With all weights one,

```math
 c(X^{\otimes 2})\le mN^2+2(m+1)mN.
```

In particular $`d=1`$, $`N=64`$, $`\delta=1/32768`$ give $`c(X)\ge163840/1029`$ and $`c(X^{\otimes 2})\le24320<(163840/1029)^2`$. For $`N=m^2`$ and $`\delta=(mN)^{-2}`$ the ratio is at least

```math
 \frac{m}{(2^d+1/(mN))^2(1+2(m+1)/N)}\sim (5/4)^d .
```

Replication is doing real work. The diagonal cost grows with $N$, while the extra rectangles needed per copy to pay for the large entries depend only on $m$. The five unreplicated lines of Section 4 by themselves compare losses at one fixed law. Here the full cover caps every law. The regularized price $`\inf_{p\ge1} c(X^{\otimes p})^{1/p}`$ can therefore be arbitrarily smaller than $`c(X)`$ too.

## Scope, comparisons and checks

The pentagon construction is classical. See [Lovász, 1979, Section I](https://doi.org/10.1109/TIT.1979.1055985) on Shannon capacity. The diagonal obstruction and lines at one law were in the sprint brief. The two-cross rule already appears in the [cycle test](../../../../../price-of-reuse/runs/reuse-dec31/tickets/pr-cycle/cycles.md) at `fb22f9049a358b676da1bd8c88b88b99e9ec7176`. The extension here pays for every cell and amplifies the gap. [Fawzi and Parrilo, v1, Theorem 1, equations (8)–(9) and Lemma 2](https://arxiv.org/pdf/1404.3240v1) have an equality constraint in their exact gauge. Their two-by-two semidefinite value coincides numerically with the first test after scaling. We make no inference about products for either gauge or for exact nonnegative rank. [Chee, Le and Ta, v3, Lemma 4.6](https://arxiv.org/pdf/2308.07187v3) treat the support cover, which is one here.

[Exact replay](square.py) checks both numerical instances, all pentagon subsets, long rectangles and every line and cross modulo replica symmetry. Run `python3 -B square.py` here. The general proof is by hand. No external conjecture, independent verdict or priority claim. This is a matrix obstruction. No arbitrary redesign of the slack table is excluded.
