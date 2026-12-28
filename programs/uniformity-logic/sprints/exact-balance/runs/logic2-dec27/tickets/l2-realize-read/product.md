# A product estimate at several scales

Use the bracket (5) and the factor bound (6) of [the interval calculation](interval.md). We need decay at the appropriate scale, with control at smaller arguments even if **each factor independently** takes its worst endpoint.

## One scale

Fix integers $`M\ge2,\ B=M^2,\ N=8M`$. Put
```math
 \eta=1/(4N^3),\qquad
 r_j=B\sin^2(\pi j/N),\quad 1\le j\lt N,\qquad
 P(x)=\prod_{j=1}^{N-1}(1-x/r_j).
```
Write $`G(y,x)`$ for the product of the maxima of the absolute values of the individual factors at $y$ and $x$, where $`0\le y\le x`$.

1. For $`x\le1/8`$, $`G(y,x)\le1-y/B`$. Indeed $`r_j\ge4B/N^2=1/16`$ by the chord bound for sine. Every factor is bounded by one, and the root $`r_{N/2}=B`$ gives the stated bound.
2. If $`0\lt x\le B`$ and $`y\ge(1-\eta)x`$, then
```math
 G(y,x)\le \frac{1}{16x}.
 \qquad (8)
```
In particular on $`1/8\le x\le1`$ this is at most one half.
3. If $`x\ge B`$ then
```math
 G(y,x)\le (16x/B)^{N-1}.
 \qquad (9)
```

Use $`T_N(\cos t)=\cos Nt`$ and the polynomial identity
```math
 P(z)=\frac{1-T_N(1-2z/B)}{2N^2z/B}.
 \qquad (10)
```
At zero the value is one by the sine ratio limit. With $`z=B\sin^2(t/2)`$ the expression is $`(\sin(Nt/2)/(N\sin(t/2)))^2`$, a normalized Fejér kernel. The interior roots for $`0\lt t\lt\pi`$ are double and the endpoint at $`t=\pi`$ is simple as a function of $z$. This accounts for all $`N-1`$ roots with their displayed multiplicities. The leading coefficient of $`T_N`$ is $`2^{N-1}`$ by the cosine recurrence. Taking the leading term of (10) gives $`\prod r_j^{-1}=(4/B)^{N-1}/N^2`$. This gives (9) with room to spare, since each factor has modulus at most $`x/r_j`$ at either endpoint in that range.

For (8) take $`z=x+\mathrm i N\eta x`$. For each root the triangle and Cauchy inequalities give
```math
 \max(|r_j-x|,|r_j-y|)\le |r_j-x|+\eta x
 \le (1+N^{-2})^{1/2}|r_j-z|.
```
The accumulated multiplier is at most $`\exp(1/(2N))\le2`$. Thus $`G(y,x)\le2|P(z)|`$.

For completeness take real $`u\in[-1,1]`$, complex $w$, and $`|w|\le1/(2N^2)`$. Then $`|T_N(u+w)|\le2`$. To verify this let $`H=\max_{0\le j\le N}|T_j(u+w)|`$, so $`H\ge1`$. Write $`U_l(\cos t)=\sin((l+1)t)/\sin t`$ with endpoint limits. Its absolute value on the interval is at most $`l+1`$ by the geometric sum. The difference of the two Chebyshev recurrences gives for $`1\le j\le N`$
```math
 T_j(u+w)-T_j(u)
 =w U_{j-1}(u)+2w\sum_{l=1}^{j-1} U_{j-1-l}(u)T_l(u+w).
```
This follows by substitution at $`j=1,2`$ and induction. The right hand side has modulus at most $`j^2 |w|H`$, hence $`H\le 1+H/2`$. In (10) take $`u=1-2x/B`$ and $`w=-2\mathrm iN\eta x/B`$, of modulus at most $`2N\eta=1/(2N^2)`$. Now
```math
 2|P(z)|\le 3B/(N^2 x)=3/(64x)\le 1/(16x).
```

## Several scales

Use an integer $`A\ge1`$, a number of scales $`h\ge1`$, and a repetition parameter $`q\ge1`$. Define
```math
 c_*=64N,\quad T=AB^h,\qquad
 P_*(z)=\prod_{i=0}^{h-1}P\big(z/(AB^i)\big)^{q c_*^i},\qquad
 m=(N-1)q\sum_{i=0}^{h-1} c_*^i .
```
Write $`G_*(J,U)`$ for the corresponding product of endpoint maxima. Suppose $`0\le J\le U`$, with $`J\ge(1-\eta)U`$ whenever $`U\ge A/8`$.

* Below $`A/8`$, all individual factors have modulus at most one. The root $`AB`$ gives $`G_*(J,U)\le1-J/(AB)`$.
* From $`A/8`$ to $A$ we have $`G_*(J,U)\le2^{-q}`$ by (8) at the first scale and the two small-argument bounds at the others.
* From $A$ through $T$, take $`0\le i\lt h`$ with $`x=U/(AB^i)\in[1,B]`$. At this scale the bound is $`(16x)^{-q c_*^i}`$. At later scales the scaled upper argument is at most one. At the earlier scale $`i-r`$, (9) costs at most
```math
 (16x B^{r-1})^{(N-1)q c_*^{i-r}} .
```
The base-two logarithm of the product of all earlier costs, divided by $`q c_*^i`$, is at most
```math
 (N-1)\left(\frac{\log_2(16x)}{c_*-1}
              +\frac{\log_2 B}{(c_*-1)^2}\right)
 \le \tfrac12\log_2(16x).
```
The two geometric series sum $`c_*^{-r}`$ and $`(r-1)c_*^{-r}`$ over positive $r$, and $`\log_2 B\le N`$. Hence $`G_*(J,U)\le 2^{-q}`$ also in this range.
* Above $T$, apply (9) at each scale. After extracting $`(16U/T)^m`$, the remaining factor is $B$ to the power
```math
 (N-1)q\sum_{i=0}^{h-1}(h-1-i)c_*^i\le m/(c_*-1).
```
The mean of $r$ with weights $`c_*^{-r}`$ on $`0,\ldots,h-1`$ is at most that on all nonnegative integers. Since $`\log_2 B\le c_*-1`$, this proves
```math
 G_*(J,U)\le(32U/T)^m .
 \qquad (11)
```

These bounds hold for the worst independent selections at all roots including the repetitions.
