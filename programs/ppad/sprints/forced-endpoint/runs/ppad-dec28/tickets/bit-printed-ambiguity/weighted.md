# A stronger adaptive bound near the last print bit

Let $a$ be the dimension of one role in [the compact family](compact.md) or [the common-parity family](colour.md). Write $`H=a-\log_2 L`$, $`d=\lceil H\rceil`$, $`p=\lfloor r/\ell\rfloor`$ and take $`1\le L\lt2^a`$, with the [same observation rules](tradeoff.md). For

```math
\varphi=\frac{1+\sqrt5}{2},\qquad b=\log_2\varphi,\qquad c=2b
```

I obtain the further necessary condition

```math
p\lt d\quad\Longrightarrow\quad
2H\le p+cq+(1+b)\sqrt{3q}.
```

In particular for $`r=\ell d-1`$ the call cost is at least $`d/c-O(\sqrt d)`$ as $d$ grows. Indeed $\lceil H\rceil=d$ gives $H\gt d-1$, and it suffices to consider $q\le d$ since larger $q$ already satisfies the asymptotic claim. Here $`1/c\gt0.7202`$. This improves the asymptotic constant near the jump. Keep the two elementary bounds as well, especially the first when there are few print reads.

The idea is to preserve two witnesses per reply while limiting how fast *any two* pools shrink together. Pay for a restriction to a fraction $u$ of a pool by its loss $`-\log_2 u`$. An untouched pool pays zero. Each new label may be treated as an arbitrary Boolean function on each role separately.

## The weighted choice for one label

Give the roles weights $`w_i\in[0,1]`$ with sum two. There is a bit and a pair of roles in which to retain just that bit, leaving the third pool unchanged, such that

* both retained parts are nonempty,
* the weighted sum of the three losses is at most $c$, and
* the unweighted loss of any two roles together is at most $`1+3b`$.

This value of $c$ is sharp for the weighted one-step statement as a supremum. Take weights $`(1,1,0)`$, the first two roles with proportion $`\varphi^{-1}`$ of ones and the third constantly zero. Answering one costs $2b$. Answering zero requires at least one heavy role to retain a fraction $`\varphi^{-2}`$. Finite pools can approximate these fractions arbitrarily closely. This example refutes the tempting estimate $`4/3`$ from splitting all pools evenly. It gives no sharpness claim for an entire strategy.

**Proof.** Choose a majority bit of each pool, breaking ties arbitrarily. If all agree, take the two lightest roles. Their total weight is at most $`4/3\lt c`$ and each loss is at most one. Otherwise call the two agreeing roles the majority pair. Let their weights be $u,v$, and let the third weight be $t$. Try the majority pair first. If its weighted cost is at most $c$, the claim follows. Hence suppose its cost is larger. Then $`u+v\gt c`$. Each of its two individual losses must exceed $`c-1`$ since the other contributes at most one. Consequently the opposite fraction in each exceeds

```math
1-2^{1-c}=1-2\varphi^{-2}=\varphi^{-3}.
```

Pairing either with the dissenter on the opposite bit therefore costs less than $`3b+1`$ unweighted. It remains to show at least one of these two choices meets the weighted bound.

Suppose both fail. Set $`A=2-c`$ and $`x=c-t`$, so $`u+v=A+x`$, $`0\le t\lt A`$ and $`c-A\lt x\le c`$. For either majority role of weight $w$ its opposite fraction is below $`2^{-x/w}`$, since the dissenter's contribution is at most $t$. Both weights are positive. Thus its weighted majority cost is at most

```math
F(w,x)=\min\{w,J(w,x)\},\qquad
J(w,x)=w\,g(x/w),\qquad
g(z)=-\log_2(1-2^{-z})\quad(z\gt0).
```

We show $`F(u,x)+F(v,x)\le c`$, a contradiction. The function $g$ is decreasing and convex, since $`g'(z)=-1/(2^z-1)`$. Its perspective $J$ is jointly convex. Indeed, for a convex combination of two pairs, divide the new second argument by the new first argument and apply convexity of $g$ with the weights reweighted by the first arguments. Since $`g(1)=1`$, $F$ equals $J$ when $`w\le x`$ and $w$ otherwise. Use convexity on each piece separately.

The only numerical comparisons needed are

```math
11/8\lt c\lt2,\qquad A\lt5/8,\qquad
1+J(A,1)\lt11/8,\qquad g(c)=b .
```

Indeed $`\varphi^{16}=987\varphi+610\gt2^{11}`$. Also $`g(8/5)\lt3/5`$ since $`(3/2)^5\lt2^3`$, and $`1-\varphi^{-2}=\varphi^{-1}`$. In particular $`x\ge c-A\gt A`$ throughout the closed intervals used below.

1. For $`1\le x\le c`$ both terms are $J$. At fixed sum $`u+v=A+x`$, convexity bounds the sum by $`J(1,x)+J(A+x-1,x)`$, at the extremal allowed weights. This expression is convex in $x$. Its endpoint values are $`1+J(A,1)`$ and $`2g(c)=c`$.
2. For $`c-A\le x\le1`$, assume $`u\ge v`$, so $`v\le x`$. At fixed $x$ the sum is convex on each of the regions $`u\le x`$ and $`u\ge x`$. In the first region both weights are at most $x$, so the maximum is bounded by the value at the extremes $`(x,A)`$ by symmetry. In the second, $u$ ranges from $x$ to $1$, so the other extreme is $`(1,A+x-1)`$. The latter gives $`1+J(A+x-1,x)`$. Here $`A+x-1\le A`$ and $`x/(A+x-1)\ge1/A`$, so the value is at most $`1+J(A,1)`$. At $`(x,A)`$ the sum is $`x+J(A,x)`$, convex in $x$. At $x=1$ use the same numerical bound, and at $`x=c-A`$ use $`J(A,x)\le A`$.

This proves the weighted choice in all cases.

## Keeping every pair large enough

For each unordered pair $e$ of roles let $`S_e`$ be its cumulative loss **from labels alone**. After $k$ fresh labels let $`z_e=\max(0,S_e-ck)`$. Use probabilities $`\lambda_e`$ proportional to $`z_e`$, or uniform if all are zero. The role weights $`w_i=\sum_{e\ni i}\lambda_e`$ are at most one and sum to two. Apply the one-step result to the next fresh label, with losses $`s_e`$ summed within each pair. Thus

```math
\sum_e z_e(s_e-c)\le0,\qquad
|s_e-c|\le1+b.
```

The second inequality uses $`0\le s_e\le1+3b`$ and $`b\lt1`$. By squaring the positive parts, $`\sum_e z_e^2`$ increases by at most $`3(1+b)^2`$ at that step. Indeed each new positive part is at most $`\max(0,z_e+s_e-c)`$, whose square is bounded by $`(z_e+s_e-c)^2`$. Repeated functions use the recorded bit and do not enter $k$. Hence after at most $q$ calls,

```math
S_e\le cq+(1+b)\sqrt{3q}\qquad\text{for every pair }e.
```

As before, answer each exposed digit by retaining a majority in its role. Digit losses for any two roles sum to at most $p$, whatever the timing of the reads. If the displayed necessary condition failed, the total loss for **every** pair would be strictly below $2H$. Two pools of size at most $L$ are then impossible. Restore any one small pool to its whole digit fiber. Since $`p\lt d`$, this gives more than $L$ possibilities, with at least one witness remaining in another pool for every call. The [same negative-test argument](tradeoff.md#two-adversaries) completes an actual failing input.

The squared-distance argument follows the method of [Blackwell, 1956, Theorem 1, pp. 3–4](https://msp.org/pjm/1956/6-1/pjm-v6-n1-p01-p.pdf#page=4). Here the chosen half-space condition holds deterministically after seeing each question. The weighted choice and the estimate are hand proofs. [bounds.py](bounds.py) compares powers of the golden ratio using integer arithmetic and checks 37,268 one-step cases with ten words in each role and weights in sixths. The simpler majority strategy in [Witness.lean](Witness.lean) does not need the weighted inequality. The exact optimal leading constants remain open.
