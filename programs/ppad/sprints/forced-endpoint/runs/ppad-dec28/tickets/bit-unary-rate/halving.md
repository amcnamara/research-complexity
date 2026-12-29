# Counting active slices at several scales

**Intermediate bound.** Suppose $f$ is a Boolean function of $n$ bits with a list of $s$ products of arbitrary literals modulo two and an optional free bit. The same list must work at every setting. Suppose $f$ or its complement has the form

```math
 C\land \neg D,
```

where $C$ and $D$ are conjunctions of clauses with at most $h$ distinct literals per clause and $L$ clauses in total. Constants are allowed. Discard tautologies and repetitions. Take $`h,L\ge1`$ as upper bounds. Write

```math
 k=\lceil\log_2(8(n+1))\rceil,\qquad
 B=h+\lceil\log_2(8kL)\rceil,\qquad
 h_0=h,\qquad
 h_i=\min(h,\lceil B/i\rceil)\quad(1\le i\lt k).
```

For the [mixed differences](faces.md) we have

```math
 \begin{aligned}
 V(f)&\le(s+1)^{2h},\\[0pt]
 \max_T |A_f(T)|&\le(8k)^k(s+1)^{2\sum_{i=0}^{k-1}h_i},\\[0pt]
 M_{\mathbb Z}(f)&\le\left((8k)^k(s+1)^{2h+2\sum_{i=0}^{k-1}h_i}\right)^2 .
 \end{aligned}
```

The conclusion prices a newly chosen exact flat signed list on the same coordinates. In particular if $`n,L\le(s+2)^{O(1)}`$ and $`h=O(\log(s+2))`$, then $`\log_2(1+M)=O(\log^2(s+2)\log\log(s+3))`$ since $`\sum_i h_i\le h+k+B(1+\ln k)`$. This argument leaves a harmonic factor in the exponent.

## A maximal monomial hits every clause of the first conjunction

Work on a face with fixed bits already substituted. Suppose the alternating sum over the remaining bits is nonzero and some bits remain. The residual Boolean function is nonconstant. Complementing it negates this sum, so work with the orientation $`C\land\neg D`$.

Take any inclusion-maximal monomial on a set $H$ of variables in its unique multilinear polynomial modulo two. Such a monomial is nonconstant. Summing the function over the $H$ bits modulo two gives one for **every** setting of the others. Indeed the sum kills each monomial missing a bit of $H$, and no proper superset occurs. Consequently $H$ meets every remaining clause of $C$. Otherwise falsifying that clause would make an entire such sum zero. Also $H$ lies inside the variables of a surviving original product, since the monomial had to arise in the expansion of at least one product. This holds with complemented bits and the free constant.

Pin all of $H$ in a way that retains a nonzero alternating sum on the other variables. Such a slice exists by summing with signs. Every clause left in $C$ shortens by at least one. If free variables remain, the residual cannot be constant, so $C$ cannot have become false. After at most $h$ steps either no variables remain or $C$ is identically true. In the latter case apply the same argument to $D$ after complementing, for at most $h$ more steps. This gives a sequence of at most $`2h`$ original products, each compatible with all the **initial** pins and whose variable sets together cover every initially free coordinate. Only $h$ steps are needed for one conjunction or its complement.

Pad with the empty product to length $`2h`$. A fixed sequence accounts for at most $`2^n`$ tests. On each coordinate named somewhere, a pin must agree with its first specified literal, leaving at most that pin and the difference. A coordinate never named must be pinned. Equivalently, prioritize the first literal per coordinate to cover these tests with the active tests of one cube. This is a bound on where the alternating sum can be nonzero, with no assertion that the covering cube gives its value. There are at most $`(s+1)^{2h}`$ sequences, proving the first estimate. A face with no free bits needs only the empty sequence.

## The size of a nonzero sum

Start separately from any test $T$, with initial pins imposed and free set $`Y_0`$. Generate nested sets $`Y_{i+1}\subseteq Y_i`$ by independently retaining each remaining coordinate with probability one half at each of the $k$ stages. Put $`X_i=Y_i\setminus Y_{i+1}`$. There is a choice with all the following properties.

1. The last set $`Y_k`$ is empty. The probability of failure is at most $`n2^{-k}\le1/8`$.
2. For all $i$, each original clause contains at most $`h_i`$ coordinates of $`Y_i`$. For $`i\ge1`$ and $`h_i\lt h`$, a failure requires a particular subset of size $`h_i`$ to survive $i$ stages. The union bound over clauses and subsets gives at most $`L2^h2^{-i h_i}\le1/(8k)`$ for each stage.
3. At each stage, **simultaneously for every fixing outside** $`Y_i`$, at most $`8k(s+1)^{2h_i}`$ assignments on $`X_i`$ leave a nonzero alternating sum over $`Y_{i+1}`$, provided property 2 holds.

For the third assertion, condition on $`Y_i`$. For each padded sequence of $`2h_i`$ original products, let $J$ be the coordinates of $`Y_i`$ omitted by their union. If the sequence witnesses a nonzero child by the preceding argument, $`J\subseteq X_i`$. The probability of this containment is $`2^{-|J|}`$. When it holds, at most $`2^{|J|}`$ assignments on $`X_i`$ can be compatible with the sequence. Every other bit of $`X_i`$ is specified. This count ignores compatibility with the earlier pins, so it holds uniformly over the parent assignments. The expected sum of the bounds over the sequences is at most $`(s+1)^{2h_i}`$. Markov's inequality gives failure probability at most $`1/(8k)`$. The estimates use the original products even after pinning, which is essential to avoid a union bound over parents. The total failure probability of the three properties is below one.

For the resulting fixed nested sets, a parental alternating sum is a signed sum of its children's alternating sums. Apply the triangle inequality, dropping zero children. There are at most the stated number of nonzero children per parent, and terminal values are at most one in absolute value. Multiplication gives the second estimate. Now $`W(f)\le V(f)\max_T |A_f(T)|`$ and [the signed reconstruction](faces.md) gives the third. No randomness remains in the representation.

## Application to entire unary literal images

Use the [previous pricing convention](https://github.com/amcnamara/research-complexity/blob/70a970954605cd709d623240c8d68e8a15cdf309/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-total-unary/result.md#what-is-priced). A vertex has $m$ bits and an output record has $`w=\lceil\log_2(m+1)\rceil+3`$ bits. All raw settings of the literal print are promised. Each visible raw bit has a representative cell up to negation, and substitution of any printed product gives a cube or zero. Hence both optima on the whole print image equal their respective raw optima and $`n\le2mw`$.

With $`u=S(0),v=S(u),t=S(v)`$, branch first on the records needed for the first bits $`a=u_1,b=v_1`$. This costs at most $`3w`$ adaptive raw pins on a path. The two equalities

```math
 E=[P(v)=u],\qquad F=[P(t)=v]
```

are conjunctions of clauses. Per coordinate, the equality in $E$ can be tested in at most $`4w`$ raw queries and that in $F$ in at most $`6w`$. Read each record backwards along the composition, with the name determining the next record. Exclude each failing path by one clause. Thus $`h=6w`$ and $`L=2m2^{6w}+1`$ suffice, including a constant if needed.

By [the endpoint calculation](https://github.com/amcnamara/research-complexity/blob/70a970954605cd709d623240c8d68e8a15cdf309/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-total-unary/result.md#from-unary-records-to-a-short-constant-face), the colour is $a$ on failure of $E$, then $b$ on failure of $F$, and otherwise $`a\oplus b`$. The last case uses the extra source $`u\oplus v`$. Thus the four branches have the following answers.

| $`(a,b)`$ | Common colour |
|---|---|
| $`(0,0)`$ | $0$ |
| $`(0,1)`$ | $E$ |
| $`(1,0)`$ | $`\neg(E\land\neg F)`$ |
| $`(1,1)`$ | $`\neg(E\land F)`$ |

Each fits the stated form. Use one original parity list restricted to each branch. Multiply its new signed representation by the branch mask, adding over at most $`2^{3w}`$ branches. This proves the same asymptotic estimate when $m$ is polynomial in $s$. A restriction can enter a mixed setting if the original image has a promise only on some assignments. In that case the endpoint table need not agree with the partial target on the **full** raw cube and the argument cannot use the partial parity optimum.

## Small checks

Run `python3 -B face_check.py` in this directory. [The script](face_check.py) checks the integer reconstruction bounds on all 65,814 Boolean functions through four variables. Through three variables it checks the active-face cover for 2,122 expansions over all uniform choices of polarity per bit, and 21,116 arbitrary lists of up to four distinct cubes, including nonminimal lists. These give 332,168 active tests with multiplicity. For all 184,517 parent sets with multiplicity it checks the average bound over half-splits on the union of admissible assignments across all prior pins. It also tests the maximal monomial hitting argument and full-face cover on 27,832 ordered pairs of functions each having clauses of width at most two. These are finite checks.
