# Total queries with a public tape

**Confirmed for the assigned statement.** The separate costs are at most $t$ bits and one bit. Both equal one at $t=1$. Exact second-cut cost is $n+1$. Every admissible chain satisfies

```math
q\ge \frac{h\,2^{-3p/t}}{54\ln 2},
\qquad
t=1\ \Longrightarrow\ q\ge \frac{h\,2^{-p}}{18\ln 2}.
```

The minimum of $`\max(p,q)`$ has order $`\Theta(n)`$ at $t=1$ and $`\Theta(n^2)`$ at $t=n$. The key test permits the first message to tell the observer much more about some rows than others. Indeed, in a small exhaustive check an unequal split beats every balanced split.

**Scope.** I reviewed the seven files in the default pin for `sb-random-cover` at `189b86e5dfcbbd1bf0571d997693b8305ea1e90b` using `git show`. The claim concerns the [total example and its chain bounds](https://github.com/amcnamara/research-complexity/blob/189b86e5dfcbbd1bf0571d997693b8305ea1e90b/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-random-cover/proof.md#L61-L135). The verdict applies only to that example under `chain`. The other claims, including the fractional cover arguments, remain outside review.

**Prior exposure.** This was a reused CHECK session. I had reviewed the deterministic opening, the partial public-coin table example, the fractional example, allocation and weighted chains. I had also seen program and sprint records, related searches and a short search excerpt about the parent's cover question. At freeze I did not recall a proof of this total statement. The earlier partial table proof is close. My first calculation before opening the pinned proof also used two exponential moments. The parent cites an earlier lemma I had formalized. To test the dependence on the first message separately, I carried out the change of measure proposed at freeze and formalized it from scratch.

## Separate transmissions

Let $`n,t\ge1`$, $`h=2^n`$ and $`[k]=\{1,\ldots,k\}`$. Every input is legal. A single protocol must answer

```math
f(x,(u,V),i)=[x_u=i]V_i,\qquad
(x,u,V,i)\in[h]^t\times[t]\times\{0,1\}^h\times[h]
```

with probability at least $2/3$ for each input fixed before the public tape. Conditional on that tape all maps are deterministic. Work, the public coins and descriptions are free. Fixed binary lengths include every control bit. No other channel or stored information is available.

At the first cut send one color bit for each symbol in $x$. The receiver uses the bit at $u$ for an equality test against $i$, returning zero whenever $`V_i=0`$. At the second cut the sender knows $`x,u,V`$ and forms the label $`x_u`$ if $`V_{x_u}=1`$, or a blank otherwise. Testing the label against $i$ now gives exactly the desired predicate.

Here is a finite fair version of the one-bit test. Inject the symbols and blank into the binary vectors of dimension $n+1$. Choose a uniform vector $r$ and send the inner product modulo two with $r$. Accept a matching bit only if $`r\ne0`$ and an independent public gate opens. Write $`c=1/(2h)`$ and choose its probability to be

```math
\theta=\frac{\lfloor 8h\,a\rfloor+1}{8h},
\qquad a=\frac{2}{3(1-c)}.
```

Equal inputs pass with probability $`\theta(1-c)\gt2/3`$. On distinct inputs exactly half the vectors match, including zero, by pairing vectors differing at a coordinate where the inputs differ. The pass probability is $`\theta(1/2-c)\lt1/3`$. Indeed $`0\lt c\le1/4`$, so $`1-a\ge1/9`$ and

```math
\frac{1}{3(1/2-c)}-a
=\frac{2c}{3(1-2c)(1-c)}
\ge\frac{2c}{3}\gt\frac{1}{8h}.
```

Thus the gate is feasible. The parent's independent coloring test has the same two pass probabilities with $c$ equal to the probability of a constant coloring. The same open interval works for any such $`0\lt c\le1/4`$.

With zero transmitted bits, hold $u,V,i$ fixed with $`V_i=1`$ and vary $`x_u`$ between $i$ and a different symbol. Either receiver has the same output law on two opposite answers. The two success probabilities sum to one, ruling out zero on each cut. For the exact second cut there are precisely $h+1$ answer vectors, the zero vector and every singleton. Finitely many inputs allow one to fix a tape correct on all inputs simultaneously by intersecting probability-one events. A message can then represent only one answer vector. Sending the label attains $`\lceil\log_2(h+1)\rceil=n+1`$ bits.

## A chain with uneven information across rows

The observer alone receives $`A(x)`$ and the reader receives only $`B(A(x),u,V)`$ along with its own input $i$. Write $`M=2^p`$ and $`W=2^q`$ for the two alphabet sizes, including unused strings. Sample $`X,U,V`$ independently uniformly and set $`i=X_U`$ **before** drawing the coins. The correct bit is then $`V_i`$. Averaging fixes a deterministic strategy with mean signed agreement at least $1/3$ on this test. Even an arbitrary tape induces a finite law on the tuples of maps since all inputs and outputs are finite.

For this strategy let $D$ denote the reader and put

```math
g_{mu}(i)=\mathbb E_V\big[2[D(B(m,u,V),i)=V_i]-1\big],
\qquad
\mathbb E_X\sum_u g_{A(X),u}(X_u)\ge t/3.
\qquad (1)
```

A useful elementary inequality applies to any $K$ nonnegative functions $`w_k(Z)`$ each of mean at most one. For any choice $`k(Z)`$ with positive chosen weight, concavity of the logarithm gives

```math
\mathbb E\ln w_{k(Z)}(Z)
\le\ln\mathbb E w_{k(Z)}(Z)
\le\ln\sum_k\mathbb E w_k(Z)\le\ln K.
\qquad (2)
```

### What the reader can predict

Fix $`m,u`$ and abbreviate $`g_i=g_{mu}(i)`$. For each **fixed** second message $b$, let $`\sigma_i(b,V)`$ be the sign of agreement between $`D(b,i)`$ and $`V_i`$. These are independent fair signs. Thus the weights

```math
w_b(V)=\prod_i \exp\big(g_i\sigma_i(b,V)-g_i^2/2\big)
```

have mean at most one since $`\cosh z\le e^{z^2/2}`$ by comparing series. On the actual report $`b=B(m,u,V)`$ the mean log weight is $`\sum_i g_i^2/2`$. Applying (2) permits the report to depend on all the bits at once and yields

```math
\sum_i g_{mu}(i)^2\le2\ln W.
\qquad (3)
```

For one row identify the supplier word with its symbol. By (1), Cauchy–Schwarz and (3),

```math
h/9\le\sum_i g_{A(i),1}(i)^2
\le\sum_{m,i}g_{m1}(i)^2\le2M\ln W.
```

This proves the second bound even if the first-message cells have very different sizes.

### What the observer can learn about the queried index

On a nonempty cell define $`T_{mu}(i)=h\Pr[X_u=i\mid A(X)=m]`$ and set it to zero on empty cells. At a fresh uniform index its mean is one or zero. For fixed $m$ the product $`\prod_u T_{mu}(X_u)`$ has mean at most one by independence of the original coordinates. The actual product at $`m=A(X)`$ is positive. Apply (2) to obtain

```math
\mathbb E_X\sum_u\ln T_{A(X),u}(X_u)\le\ln M.
\qquad (4)
```

Inside a cell the coordinates can have arbitrary dependence. Only the individual marginal densities are used to change the index law.

To combine (3) and (4) without losing the factor $1/3$ from (1), use the following inequality for $`L,T\ge0`$ and $`g\le1`$, taking $`0\ln0=0`$.

```math
T(Lg+1-\ln3-\ln T)\le\frac{1+e^L g^2}{2}.
\qquad (5)
```

The exponential tangent gives $`T(1+z-\ln T)\le e^z`$. For $`g\le0`$ take $`z=-\ln2`$. For $`0\lt g\le1`$ use the tangent at $`z=L+\ln g-\ln2`$ with weight $g$ and at $`z=-\ln2`$ with weight $1-g$. The sum on the right is $`(1-g+e^L g^2)/2`$. The loss on the left is at most $`\ln2-g\ln g\le\ln2+1/e\le\ln3`$ inside the factor $T$. Here $`-g\ln g\le1/e`$ follows from the same tangent, and $`1/e\le2/5\le\ln(3/2)`$ follows from $`e\ge(9/8)^8\gt5/2`$ and $`\ln y\ge2(y-1)/(y+1)`$ for $`y\ge1`$ by differentiation. This proves (5).

Apply (5) at $`T=T_{mu}(i)`$ and $`g=g_{mu}(i)`$. Average over a fresh uniform $i$ and then over $m$ with its actual cell probabilities. Multiplication by $T$ on the left changes the uniform index to the conditional law of $`X_u`$. Sum over rows and use (1), (3) and (4) to get

```math
L t/3+t(1-\ln3)-\ln M
\le\frac{t}{2}\left(1+e^L\frac{2\ln W}{h}\right).
```

Choose $`L=3((\ln M)/t+\ln3)`$. The left side equals $t$, hence $`h\le54\,e^{3(\ln M)/t}\ln W`$. Substituting the bit lengths proves the general bound without dividing by $p$ or $q$.

**Check against the pinned proof.** Its exponential moment for the first message uses $`e^{Lv}\le(3/2)(1+e^L v^2)`$ for $`-1\le v\le1`$. For positive $v$ the Taylor tail from degree two is bounded by $`e^L v^2`$ and $`Lv\le(1+e^L v^2)/2`$ since $`Le^{-L/2}\le2/e`$. For nonpositive $v$ the left side is at most one. Summing over first messages before factoring the uniform coordinate averages is valid. The resulting inequality is

```math
M3^t=e^{Lt/3}\le M\left[\frac32\left(1+e^L\frac{2\ln W}{h}\right)\right]^t.
```

It gives the same constant. In particular neither proof assumes the observer has decoded a true symbol from a noisy header.

### Growth

An exact chain sends the whole word in $nt$ bits and the label in $n+1$ bits. At $t=1$ either $`p\ge n/2`$ or $`q\ge2^{n/2}/(18\ln2)`$. At $t=n$ either $`p\ge n^2/6`$ or $`q\ge2^{n/2}/(54\ln2)`$. Exponential growth dominates both polynomial thresholds. These alternatives establish the two claimed orders.

## Adverse tests and verification

[The finite audit](audit.py) uses integers and rational probabilities.

* **Uneven cells.** At $`h=4,t=2,p=q=1`$ it checks all $`2^{16}`$ first maps and $`2^8`$ ordered decoder pairs. For each cell, row and table the observer takes the better report. Translating every table by the first decoder string groups the pairs into 16 equivalent classes indexed by the bitwise difference. The same pair serves all cells and rows. The maximum uniform **matched** success is $49/64$, achieved by exactly 512 pairs of first map and decoder. A winning partition isolates the union of one row and one column of the supplier grid, with sizes seven and nine. The two decoder strings are complementary. Every balanced split has success at most $3/4$. A direct count on a winner reproduces the maximum. This tests the distribution in (1) only.
* **Concentration under public coins.** At $`h=4,t=3`$ choose one uniform active row, a common independent fair coloring and a fair fallback bit. Send the full active symbol and the two other colors in row order, costing four bits. The observer sends the queried color and either the true table bit at the active symbol or the fallback bit on an inactive query. The reader outputs that bit on a color match and zero otherwise. All 12,288 triples were tested against all 96 equally weighted seeds. Worst success is exactly $2/3$ separately on matched and unmatched triples. On a match the active row is exact and the others guess. On a mismatch a false positive needs a collision and a positive bit, giving probability at most $`(1/2)(1/3+1/3)=1/3`$.
* **Separate cuts.** At $`h=2,4,8`$ the parity test checks all labels and queries, with minima $`45/64,175/256,345/512`$ respectively. The pinned `replay.py` functions `colors` at those sizes and `diagonal(16)` also ran from `git show`. Their respective minima are $`45/64,43/64,10923/16384`$ for the parent's coloring, with one-row matched optimum $2643/4096$ for the last test at $p=q=1$.

[Density.lean](Density.lean) imports only Mathlib modules. `bits_many` and `bits_one` start from pointwise success of a finite distribution of strategies for the total predicate and end with the displayed inequalities in bits. `#print axioms` reported only `propext`, `Classical.choice` and `Quot.sound`. I checked all nine package revisions against the local manifest, including Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, and used Lean 4.19.0. The reduction of an arbitrary tape to a finite law, the separate costs and the asymptotic comparisons are hand proofs. The pinned `verify.sh` retrieves `Choice.lean` outside the source set. I inspected the parent files and omitted that retrieval and dependent build. The standalone proof provides the formal check here.

Replay from the repository root with the corresponding built Mathlib packages.

```sh
here=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-total
python3 -B "$here/audit.py"
pkgs="$HOME/Workspace/math/.lake/packages"
export LEAN_PATH="$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
"$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" --trust=0 -j 2 -DwarningAsError=true "$here/Density.lean"
```

## Context and remaining decision

The following comparisons concern priority only. [Nayak, Theorem 2.3](https://arxiv.org/pdf/quant-ph/9904093v3#page=2) gives the random access entropy bound. For one row the reports for all possible first messages together permit access to any table bit, with the public coins available to both parties. The classical entropy argument can condition on these coins. [Miltersen, Nisan, Safra and Wigderson, Section 3.2, Theorem 7](https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/MILTERSEN/JOURNAL/final.pdf#page=8) gives the unrestricted membership scale $`h/2^{O(p+1)}`$. On one matched row the index holder can send the header and later output the answer after receiving the report. [Du, Mitzenmacher, Woodruff and Yang, Theorem 5.7](https://theoryofcomputing.org/articles/v019a010/v019a010.pdf#page=15) assumes a product input distribution for the distributional comparison. Here the domain is full but $`i=X_U`$ is correlated with the other inputs.

I checked the semantic index and academic graph for random access coding, membership and chained indexing. Coverage included the December 25 arXiv snapshot, November 10 S2AG computer science data with citing years from 2020, and July Crossref links in 2026. The DOI vectors were stale. In S2AG, `quant-ph/9904093` and `10.1109/SFFCS.1999.814608` each yielded 70 citing records and no references. For `1905.07135` and `10.4230/LIPIcs.ICALP.2019.97` each lookup yielded two citing records and no references. The journal DOI `10.4086/toc.2023.v019a010` had no linked results and `10.1006/jcss.1998.1577` was unresolved locally. These gaps leave priority open.

**Handback.** Accept the total example under the stated communication rules. Recheck on any change to the pinned evidence, the reader's information or the error quantifiers. The two growth regimes do not characterize the optimal tradeoff for every first length. A separate decision would be needed to investigate that tradeoff or use this result in a broader conversion claim.
