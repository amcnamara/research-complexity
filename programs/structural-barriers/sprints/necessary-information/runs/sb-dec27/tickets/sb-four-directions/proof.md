# Four directions require more than half a table

**Candidate theorem.** Let $D$ tend to infinity through primes, $`h=D^3`$, and write rows as $`(v,z)=(x,y,z)\in\mathbb F_D^3`$. Allow all singletons and all lines in directions $`(1,j,0)`$ for $`j=1,2,3`$ and $`(0,0,1)`$. Work in the [pinned model](https://github.com/amcnamara/research-complexity/blob/f2f612c3af72fff15f9cf1fd9c37e7fedfd6df87/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-transverse/proof.md#model-and-geometry). A supplier sends $h$ private bits about any word $`X\in[h]^h`$ before demand. The observer has these bits, the request and any binary table on the $h$ letters. The reader gets the request, addressed letters and a fixed report of $q$ bits including control. Maps and local work are free, and independent public coins follow fixed inputs. On each word, table and request, the probability of getting all addressed bits correct except for at most $`b=o(D)`$ wrong rows on a line or none on a singleton must be at least $2/3$.

Every protocol sequence, allowing joint redesign, satisfies

```math
\liminf\frac qh\ \ge\ R_0\gt 0.50063,
\qquad
\ln(2R_0)=\frac{2}{459}(1-\sqrt{R_0}).
\qquad (1)
```

Here $`R_0`$ is the unique root in $`[1/2,1]`$. An explicit protocol with $b=0$ attains limiting upper rate $`2^{-6/7}=0.5520447\ldots`$. The optimum within this interval is open.

Every choice of two horizontal slopes together with the vertical direction has [optimal rate one half](https://github.com/amcnamara/research-complexity/blob/f2f612c3af72fff15f9cf1fd9c37e7fedfd6df87/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-transverse/result.md#why-testing-only-two-horizontal-slopes-cannot-settle-half). The extra cost comes from requiring three such comparisons to hold on the **same permutation**. The relevant loss in a single column can be bounded without assuming joint independence of three offsets.

## Three products on one space

All norms in this section are probability $`L^2`$ norms. Suppose $`u_1,u_2,u_3`$ are pairwise independent nonnegative functions with $`\|u_j\|_2=1`$. Let $`0\le g\le\sqrt2`$ be arbitrary on the same space. Put $`\delta_{jk}=\|g-u_j u_k\|_2`$. Then

```math
\|g-1\|_2^2\le 51\big(\delta_{12}^2+\delta_{13}^2+\delta_{23}^2\big).
\qquad (2)
```

Write $`\mu_j=\mathbb E u_j`$ and $`\sigma_j^2=1-\mu_j^2`$. Each product of a distinct pair has norm one and mean $`\mu_j\mu_k`$. Relabel so that $`\mu_3`$ is the largest mean.

If $`\mu_3\le4/5`$, every pair has

```math
\delta_{jk}\ge\mathbb E[(u_j u_k-g)u_j u_k]
\ge1-\sqrt2\,(4/5)^2\ge1/12.
```

The first step is Cauchy–Schwarz. As $`|g-1|\le1`$, even a factor of $48$ suffices.

Otherwise $`\sigma_3\le3/5`$. The useful cancellation is

```math
T=\mathbb E[(u_3-\mu_3)u_1u_2]
=\mathbb E[(u_3-\mu_3)(u_1-\mu_1)(u_2-\mu_2)] .
```

Only pairwise independence was used. Cauchy–Schwarz, independence of the first two functions and the unit lengths of the vectors $`(\mu_j,\sigma_j)`$ give

```math
|T|\le\sigma_3\sigma_1\sigma_2\le\sigma_3(1-\mu_1\mu_2).
```

Set $`t=\|u_1-u_2\|_2=\|1-u_1u_2\|_2`$, both squares being $`2(1-\mu_1\mu_2)`$. Expanding the square and using pairwise independence on the two diagonal terms gives

```math
\mathbb E[u_3(u_1-u_2)^2]
=\mu_3 t^2-2T
\ge(\mu_3-\sigma_3)t^2\ge t^2/5 .
```

Cauchy–Schwarz bounds the left side by $`t\|u_3(u_1-u_2)\|_2`$. Thus $`t\le5(\delta_{13}+\delta_{23})`$, also when $t=0$. Now

```math
\|g-1\|_2\le\delta_{12}+5\delta_{13}+5\delta_{23}.
```

Squaring and applying Cauchy–Schwarz proves (2).

The cap matters. For independent fair bits $A,B$ take the three functions to be $`\sqrt2`$ times the indicators that $A$, $B$ and $`A\oplus B`$ respectively vanish. They are pairwise independent with unit norm. All three pair products equal $`2\mathbf1\{A=B=0\}`$. Allowing $g$ to take that value would make every deficit zero with $g$ nonconstant.

## One record for all four directions

It suffices to consider a subsequence with $`q/h\le R`$ for fixed $`1/2\le R\lt1`$. Use a uniform permutation assigning letters to the rows and an independent uniform table. Let $`P_1,P_2,P_3,P_V`$ denote success averaged over these inputs, coins and a uniform line within the indicated direction. We will show

```math
\left(\frac{P_1+P_2+P_3}{3}+\frac{P_V}{2}\right)\ln(1/R)
+\frac{P_V(1-\sqrt R)}{153}\le\ln2+o(1).
\qquad (3)
```

Apply [the pinned list extraction](https://github.com/amcnamara/research-complexity/blob/f2f612c3af72fff15f9cf1fd9c37e7fedfd6df87/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-transverse/proof.md#extract-lists-with-a-short-record) to all $`4D^2`$ lines. To check the quantifiers, put

```math
K=\lfloor\sqrt{D/(b+1)}\rfloor,\qquad k=Kb,\qquad
r=\lceil Rh+8h/K\rceil,\qquad d=r/h.
```

Then $`K\to\infty`$, $`k=o(D)`$ and eventually $`1/2\le d\lt1`$. Fix the original tape, supplier message and request. Draw a report class by its mass under uniform tables. Discard classes smaller than $`2^{h-q-4h/K}`$, losing mass at most $`2^{-4h/K}`$. Draw $K$ independent tables within the chosen retained class. If the given addressed tuple succeeds on a fraction at least $`1/K`$ of tables, convexity gives joint success on the draw with probability at least $`(2K)^{-K}`$ including the discard rule, eventually. For each retained class the chance of $r$ or more constant columns is at most

```math
\binom hr 2^r 2^{K(q-r)+4h}\le2^{-2h}.
```

Indeed one can choose those columns, their values and all other bits, then divide by the class size to the power $K$. With fewer constant columns, pad them deterministically to an $r$-list. On joint success at most $k$ rows miss this list, since the reader sees the same report and tuple on every test. Each addressed nonconstant column costs at least one wrong answer at its row.

Use an independent auxiliary tape to pre-generate $`M=(2K)^{2K}`$ trials for every possible message and line. For each permutation choose the first generated list with at most $k$ misses, or declare that line inactive. With success fraction at least $`1/K`$, inactivity has probability at most $`\exp(-(2K)^K/2)`$ eventually. Smaller fractions cost at most $`1/K`$ in the expectation comparison. For each direction $j$ the active fraction $`f_j`$ therefore has $`\mathbb E f_j\ge P_j-o(1)`$, including $j=V$.

For fixed enlarged tape the record $A$ consists of the private message and every trial index or default, with the missed rows marked. Counting all descriptions costs at most

```math
h+4D^2\left\lceil\log_2\left(1+M\sum_{a=0}^k\binom Da\right)\right\rceil
=h+o(h)
\qquad (4)
```

bits because $`K\log K=o(D)`$ and $`k/D\to0`$. This count is auxiliary to the converse. In particular, no lists or extra messages are imposed on the protocol.

## Price three pairs with one vertical function

Fix the enlarged tape and a realized record. For a letter $i$, each active line has weight $`1/d`$ if its list contains $i$ and zero otherwise. Each inactive line has weight one. Write $`A_j(v,z;i)`$ for this weight on the horizontal line of slope $j$ through $`(v,z)`$ and $`V(v;i)`$ for the transverse weight. Every line weight has mean one over letters. A tilde replaces the weight by one at a marked row for that particular line, for every letter.

For each unordered pair of horizontal slopes $`j,l`$, form the matrix

```math
W^{jl}_{(v,z),i}
=\sqrt{\widetilde A_j(v,z;i)\,\widetilde A_l(v,z;i)\,\widetilde V(v,z;i)}.
```

Its entries are in $`[0,C]`$, with $`C=d^{-3/2}`$. Every permutation giving this record contributes to its permanent a term at least

```math
d^{-h(f_j+f_l+f_V-3k/D)/2}.
\qquad (5)
```

Indeed each of the three directions partitions the rows, and at most $`hk/D`$ marked rows per direction lose a charge. Write $`Z_{jl,i}`$ for the column mean **before** the marked-row corrections. The corrections increase a column mean by at most $`3Ck/D`$. Thus

```math
\frac{\mathrm{per}(W^{jl})}{h!}\le\prod_i(Z_{jl,i}+\eta),
\qquad
\eta=C\left(\frac{3k}D+\frac{2(1+\ln h)}h\right)=o(1).
\qquad (6)
```

This is the [bounded-entry permanent estimate](https://github.com/amcnamara/research-complexity/blob/f2f612c3af72fff15f9cf1fd9c37e7fedfd6df87/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-transverse/proof.md#a-permanent-bound) with exactly its stated hypotheses. For clarity, round entries divided by $C$ to independent bits with those means. The expected permanent is the original divided by $`C^h`$. For binary column sums $`J_i`$, Brégman's inequality divided by $`h!`$ gives a product of factors $`(J_i!)^{1/J_i}/(h!)^{1/h}`$, with zero for empty columns. The integral bounds on log factorial give factors at most $`(J_i+2(1+\ln h))/h`$. Independence of the auxiliary binary columns factors the expectation. The protocol's lists may be arbitrarily dependent.

### Keep the loss in the triangle inequality of Finner

Fix $i$ and suppress it for now. Let $`\tau=\sqrt\eta`$. With uniform $v$ in the base plane and independent uniform $z$ define

```math
B_j(v)=\mathbb E_z A_j(v,z),\quad
a_j=\mathbb E_v B_j,\quad
g(v)=\sqrt{V(v)},\quad c=\mathbb E_v g^2,\quad
u_j(v)=\sqrt{\frac{B_j(v)+\tau}{a_j+\tau}}.
```

These functions are shared across the three comparisons. Each $`B_j`$ depends only on the offset $`y-jx`$. For distinct slopes $`j,l`$, the two offsets are independent uniform field elements since the linear map has nonzero determinant. This also checks the product-space requirement of the triangle case of Finner's inequality, with independent coordinates given by those two offsets and height. There is no such assertion of independence for all three offsets. The $`u_j`$ are pairwise independent with unit norm, even if some $`a_j`$ vanish, and $`0\le g\le d^{-1/2}\le\sqrt2`$.

Cauchy–Schwarz in $z$ alone yields

```math
Z_{jl,i}\le\mathbb E_v g\sqrt{B_j B_l}
\le\sqrt{(a_j+\tau)(a_l+\tau)}\,\mathbb E_v g u_j u_l .
```

In the remaining Cauchy–Schwarz comparison retain the exact squared distance $`\delta_{jl}^2=\|g-u_j u_l\|_2^2`$. Since $`\|u_j u_l\|_2=1`$, we have $`2\mathbb E_v g u_j u_l=c+1-\delta_{jl}^2`$. The prefactor above is at least $`\tau`$. Using $`\ln x\le x-1`$ on each of three positive factors gives

```math
\begin{aligned}
\ln(Z_{jl,i}+\eta)
&\le \tfrac12\ln(a_j+\tau)+\tfrac12\ln(a_l+\tau)
+\ln\big(\mathbb E_v g u_j u_l+\eta/\tau\big)\\[0pt]
&\le \tfrac12(a_j+a_l+c-3)+2\tau-\tfrac12\delta_{jl}^2.
\end{aligned}
\qquad (7)
```

The mean over $i$ of each of $`a_j,a_l,c`$ is one. Moreover,

```math
\mathbb E_i\|g-1\|_2^2=2f_V(1-\sqrt d)
```

since every active vertical list contains a fraction $d$ of letters. Combining (2), (6) and (7), averaging the log bounds over the three pairs, gives

```math
\frac1{3h}\sum_{j\lt l}\ln\frac{\mathrm{per}(W^{jl})}{h!}
\le 2\tau-\frac{f_V(1-\sqrt d)}{153}.
\qquad (8)
```

### Entropy of the common record

For the fixed tape a uniform permutation produces this record with some probability $p$. By (5), for every pair we have

```math
p\,d^{-h(f_j+f_l+f_V-3k/D)/2}\le\frac{\mathrm{per}(W^{jl})}{h!}.
```

It is the same $p$ in all three inequalities. Taking logs, averaging and using (8) gives

```math
-\frac{\ln p}h\ge
\left(\frac{f_1+f_2+f_3}{3}+\frac{f_V}{2}-\frac{3k}{2D}\right)\ln(1/d)
+\frac{f_V(1-\sqrt d)}{153}-2\tau.
```

The expectation of the left side is at most $`\ln 2+o(1)`$ by (4). The activity bounds and $`d\to R`$ prove (3). The four required probabilities give

```math
\ln(2R)\ge\frac{2}{459}(1-\sqrt R)
```

in the limit. The left side increases strictly and the right side decreases. At $R=0.50063$ the left side is at most $0.00126$, while $`\sqrt R\lt0.708`$ puts the right side above $0.00126$. A subsequence below the asserted limit inferior would admit a fixed $`R\in[1/2,R_0)`$ bounding its rates, which proves (1).

## Upper bound by two types of planes

An initial attempt chooses either all horizontal layers or all parallel planes spanned by the vertical direction and a single horizontal direction. With probability $p$ on layers and a uniform choice of the other slope, a horizontal request is covered with probability $`p+(1-p)/3`$ and a vertical request with probability $`1-p`$. Achieving $2/3$ by these coverage events would require both $`p\ge1/2`$ and $`p\le1/3`$. This is only a test of that format.

Instead choose a uniform slope $`j\in\{1,2,3\}`$ and use both horizontal layers and mixed planes $`y-jx=\text{constant}`$. Write $`m=\lceil D/6\rceil`$, $`\rho=m/D`$. Before the request draw one of these two public choices.

* With probability $2/5$ use all layers and $m$ uniformly chosen distinct mixed planes.
* With probability $3/5$ use all mixed planes and $m$ uniformly chosen distinct layers.

Every singleton belongs to a selected plane. A vertical line lies in one mixed plane, giving coverage probability $`3/5+(2/5)\rho\ge2/3`$. A horizontal line is covered in the first case. In the second case it is covered when its slope is $j$ or its layer is selected. Thus its probability is at least

```math
\frac25+\frac35\left(\frac13+\frac23\rho\right)\ge\frac23.
```

Both cases charge exactly $`n=(D+m)D^2`$ row occurrences, counting an overlap twice. The [common covering argument](https://github.com/amcnamara/research-complexity/blob/f2f612c3af72fff15f9cf1fd9c37e7fedfd6df87/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-transverse/proof.md#achievability) applies with blocks of size $`D^2`$. For completeness put

```math
p_* =2^{-(h-\log_2(1+h\ln h))/n},\qquad
\ell=\min(h,\lceil hp_*\rceil+D^2).
```

For each public choice generate a candidate tuple of independent uniform $`\ell`$-lists, one per selected plane. On any fixed word, if a plane needs $a$ distinct letters, the chance of including those letters is at least $`p_*^a`$ by sampling without replacement and $`a\le D^2`$. Repeated letters within a plane help, and cross-plane repetitions are covered by the independent choices. One tuple therefore works with probability at least $`p_*^n`$. The probability that some word lacks a covering tuple among $`2^h`$ independent candidates is at most $`h^h\exp(-2^hp_*^n)=e^{-1}`$. Fix such a cover for each public choice. The supplier sends one covering name in $h$ private bits.

The observer chooses the first selected plane containing the whole demand if one exists. It sends a name for a table agreeing with the true table on that plane's list. For a single fixed array of $`2^q`$ binary tables take

```math
q=\ell+\lceil\log_2(1+h\ln 3)\rceil.
```

Uniform random tables give failure probability at most $`3^h\exp(-2^{q-\ell})\lt1`$ for covering all partial assignments of size at most $`\ell`$. Fix a successful array. The observer uses a fixed name from the same array on uncovered requests. The reader looks up every addressed letter in the named table. No plane identity, private name or separate flag is sent. All covered demands succeed jointly with no wrong rows for every fixed input. Since $`n/h\to7/6`$, the claimed upper rate follows.
