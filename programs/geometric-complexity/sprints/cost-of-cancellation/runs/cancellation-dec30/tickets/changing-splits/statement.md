# Statements for separate verification

## Common conventions

Let $`C_n`$ be the convex hull of binary word displays $p$ with all singles and unordered pair products, $`D=n(n+1)/2`$. Let $`C_n+Q=R`$ with arbitrary nonempty real polytopes. Write $`F_Q(a)`$ for the whole maximizing face. A real positive lift of cost $b$ counts inequalities, with equations free, affine output and possibly unbounded fibers. Equivalently take one exact nonnegative table $`h_R(w)-w\cdot S=f_w Z(S)`$ for every real price $w$ and one column per **distinct** sum $S=p+v$, $`v\in Q`$. Write $`P_w(S)=\mathrm{diag}(f_w)Z(S)`$.

For each outside label set $B$, let $`J_B`$ be the singles and pairs inside $B$. Let $`d_B`$ assign consecutive powers of two starting at one to its singles in any order. A sum is separated for this split if some decomposition has $`v\in F_Q(a)`$ with $a$ supported on $`J_B`$ and $`\mathrm{dist}(d_B(p),d_B(F_{C_n}(a)))\ge1`$. Join any two such sums with equal $`J_B`$ totals. The exact payment rule on edges asks that for every finite real signed mixture of oriented edge differences within a split, at any $w$, with total display change $`\delta`$ and total payment change $u$,

```math
                        \|u\|_1=\sum_c |w_c|\,|\delta_c|.
```

After a common addition use the new faces, sums and table. Each added formulation cost applies on both sides if both costs are supplied.

## 1. All splits of one size

Take all splits of size $`2\le s\le n-3`$. Form the connected components $K$ of the union of their edges including singleton components, with connectivity by finite paths. Let $`P_K`$ be the closed coordinate box of each component. Let $r$ be the least nonnegative factor width of the table $`h_R(w)-h_{P_K}(w)`$ on all rows and components, infinite if impossible. The claimed least positive width satisfying the rule lies between $`\max(2D,r)`$ and $r+2D$. Every such table satisfies the same rule on signed mixtures across the splits.

## 2. A fixed growing family

Start instead at $`C_n+Q_0=R_0`$ with supplied positive cost $b$. Take $`M\ge n^2`$ with $`M\ge 2^{10n}n\,\mathrm{diam}_1 R_0`$. Define

```math
 A_i(u)=-nu_i+\sum_{j\gt i}u_{ij}-\sum_{j\lt i}u_{ji},\qquad
 w_Y\cdot u=\sum_{i\in Y}A_i(u).
```

Add on both sides the body $H$ with $`0\le u_i\le M`$, $`|u_{ij}|\le M`$, $`\sum_i[A_i(u)]_+\le M`$. Take a pool $P$ of $`24\le m\le s\lt n`$ labels, and a disjoint core $C$ of size $s-m+1$ with $`h\in C`$. Test the splits $`B_i=C\cup(P\setminus\{i\})`$. Put $`k=\lfloor m/8\rfloor`$. Take the all-ones word $p$ and fix any $`v\in F_{Q_0}(-e_h)`$. For each subset $`X\subseteq P`$ of size $k$ put $`S_X^i=p+v+u_X^i`$ for $`i\in X\cup\{0\}`$ with

```math
  u_{X,j}^i=\frac{M(k-2)}n [j\in X],\qquad
  u_{X,lr}^i=M[l,r\in X]\,([l=i]-[r=i])\quad(l\lt r).
```

Labels start at one. Test the pair $`S_X^0,S_X^i`$ on $`B_i`$ for $`i\in X`$.

* These are separated edges and all the boxes of the groups indexed by $X$ are contained in the new positive body. Any one split admits the exact rule on its listed edges in an all-price table of width at most $b+4D+2n+1$ on that same body.
* In any exact table of width $B$ on the new body, draw $X$ uniformly then $Y$ uniformly among all subsets of $`P\setminus X`$. Let $`s_Y`$ be the common payment mass at $`w_Y`$, divided by $M$. For $`Y\ne\varnothing`$ it belongs to $`[1,1+2^{-10n}]`$. Except on an event of probability at most $`B(2/7)^t+2^{-(m-k)}`$, for any given $`1\le t\le k`$,

```math
  \frac1k\sum_{i\in X}\frac{\|P_{w_Y}(S_X^i)-P_{w_Y}(S_X^0)\|_1}{2Ms_Y}
   \ \ge\ 1-\frac{t-1}k-\frac{B\,2^{-3n}}{s_Y}.
```

  On the same good event, when $`t\ge2`$ and $`Bk2^{-3n}\lt1`$, the payment differences span dimension at least $`k/(t-1)-1`$.
* If all the displayed payment differences vanish on all such disjoint tests, then $`B\ge(1-2^{-(m-k)})\binom mk/2^k`$.

## 3. Cost of a further addition on that list

Add any $A$ on both sides after Section 2 and fix any $`z\in F_A(-e_h)`$. Translate the listed columns by $z$. Take $k$ disjoint ordered pairs of pool labels and an extra pool label outside them. For binary words $`x,y`$ of length $k$, form $X$ by choosing the first label of pair $j$ if $`x_j=1`$, the second otherwise, and form $Y$ from the extra label and all first labels with $`y_j=1`$. Put

```math
 \lambda_y=\frac{h_{R_0}(w_Y)-w_Y\cdot(p+v)+h_A(w_Y)-w_Y\cdot z}{M}.
```

Independently in each position draw $`00,10,01`$ with probabilities $`1/2,1/4,1/4`$. Let $`d_j`$ be the payment distance between the translated center and the translated endpoint of the label chosen at position $j$, divided by $`2M(1+\lambda_y)`$. In every exact table of width $B$ on the final body and for every $`1\le t\le k`$,

```math
           \mathbb E\frac{|y|}{k(1+\lambda_y)}
            \le \frac{4\ln(B+1)}t+t\,\mathbb E\frac1k\sum_j d_j .
```

There exists one further $A$ of cost $`O(D)`$ with $`\lambda_y=O(n/\log n)`$ on all these rows and a common all-price table of width $`b+O(D)`$ satisfying the exact rule on all the listed translated changes simultaneously over all choices of core, pool, anchor label and old winner. No requirement on unlisted edges is part of this assertion.

## 4. One-coordinate witnesses

Starting at any original identity, restrict the witnessing prices to single-coordinate support, either sign, allowing both singles and pairs. Test every split with all its resulting edges. A single addition costing at most $4D+1$ per side permits the exact signed rule simultaneously even across the splits in a full table of width $b+4D+1$. There is no restriction on the prices at which the table itself is read.
