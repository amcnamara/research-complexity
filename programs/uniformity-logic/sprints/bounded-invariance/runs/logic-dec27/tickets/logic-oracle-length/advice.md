# How many output bits can the inspector compute at this clock?

Here is a quantitative choice in [the construction](length.md) which makes both the positive and the negative guarantees stronger. Put
```math
\ell(k)=\lceil\log_2(k+2)\rceil,\qquad
a(k)=(k+1)\ell(k),\qquad
v(k)=\left\lfloor\frac{k+1}{\ell(k)}\right\rfloor .
```
Use $w=v$ for the quadratic scale and use the [short raw fields](short.md) with $`\gamma=\ell`$. The symbol $`\ell`$ on this page denotes a bit length. All lengths, including zero, have $`v(k)\ge1`$.

**At one recursive oracle**, keep the unary decisions, the short unambiguous tests, the unary separation and all the first-word lower bounds. Add the following.

* For every fixed constant integer $c\ge1$, every unary deterministic oracle space $`2^{O((h+1)^2)}`$ computation can have the first $`c v(h)`$ bits of its result, or the result if shorter, returned in deterministic time $`2^{O((h+1)^2)}`$. This holds simultaneously for all such constants and machines.
* For **every** binary $`\mathrm{NE}^A`$ language, the whole first word or absence can therefore be recovered at the quadratic exponent with at most $`\max(0,h-cv(h))`$ bits of advice at length $h$.
* For the one binary language $L$ in the construction, no quadratic-exponent algorithm with at most $`h-g(h)`$ bits of advice can do this if $`0\le g(h)\le h`$ is integral and $`g(h)/v(h)\to\infty`$. The same $L$ works for every such savings function, even if it is noncomputable. Failures occur at arbitrarily large occupied lengths. Ignoring the flag gives the same lower bound for a language with exactly one word per length.

Thus one can save any fixed multiple of the order $`h/\log(h+2)`$, but cannot save a multiple tending to infinity. This comparison leaves oscillating savings with an unbounded upper limit and bounded lower limit unclassified.

## Retrieval

The width $v$ satisfies the [lower-limit assumption](summaries.md) since $`v(k)=o(k)`$. For each of $c$ chunks use a fixed space machine that obtains the original output and retains the corresponding chunk of length at most $v(h)$. The width is easy to compute on unary inputs. Apply the prefix simulation to each and concatenate. Time constants can depend on all $c$ machines.

For the advice upper bound use $c+1$ chunks on the result consisting of a presence bit followed by the word, or all zeros for absence. This string can be computed in deterministic linear-exponent space by enumeration. The first bit and at least $`\min(h,cv(h))`$ word bits are now computed. Supply the remaining suffix as advice. No advice is needed where these chunks cover the whole result.

## The count at this width

In the notation of [the summary bound](summaries.md#counting-all-the-shorter-bits-together),
```math
F(x)=O(x/\log_2 x),\qquad H(R)=O(R/\log_2 R)
```
as their arguments grow. In the sum of widths through $`k+1\le\sqrt x`$, the terms with $`k+1\lt x^{1/4}`$ contribute at most $`\sqrt x`$. For the rest use $`v(k)\le 4(k+1)/\log_2 x`$. For the other scale there are at most $`\sqrt x`$ indices with $`k+1\le\sqrt x`$, and beyond those $`a(k)\le x`$ requires $`k+1\le2x/\log_2 x`$. This proves the first estimate. In the geometric sum over machine indices, use this estimate for $`2^e\le\sqrt R`$, where $`\log_2(R/2^e)\ge(\log_2 R)/2`$. The remaining terms cost $`O(\sqrt R)`$ by $`F(x)\le2x`$. This proves the second.

## A single family of stages against all larger savings

In addition to the original tasks, repeat each quadratic-exponent transducer and clock constant $D$ infinitely often with the following advice rule. As before put $`R=D(2n+1)^2`$ and use all unary inputs at $`n\le h\le2n`$. Compute
```math
J_n=\sum_{h=n}^{2n}v(h),\qquad
q_n=1+\left\lfloor\frac{H(R)+n+1}{J_n}\right\rfloor .
```
The exact address count is computable. Since $`J_n=\Theta(n^2/\log(n+2))`$ and $`H(R)=O_D(n^2/\log(n+2))`$, the positive integers $q_n$ are bounded at each fixed $D$. No program for that bound is needed.

Allow every advice length up to $`h-q_n v(h)`$ at each input. Choose $n$ sufficiently large that all these numbers are nonnegative, which holds eventually, and enforce the usual freshness and length conditions. The advice-list exponent is now
```math
B=S+(n+1)-q_nJ_n,\qquad
S=\sum_{h=n}^{2n} h .
```
We have $`H(R)+B\lt S`$ by construction, including the cost of variable lengths. The [short-address estimate](short.md#change-just-the-raw-field-length) therefore applies unchanged. Choose the missing vector and the unseen addresses and freeze the answers exactly as in [the trial argument](length.md#defeat-the-actual-assignment-among-all-trials).

Any fixed proposed time bound is covered by some $D$. Once $`g(h)/v(h)`$ exceeds the bound on $q_n$ for this $D$, all its allowed advice is included in all sufficiently late trials for this pair. This proves the lower bound without enumerating savings functions or waiting for any of their values.
