# Independent review of the two ranks with signed payment errors

**Both implications are confirmed.** I checked [the simultaneous assertion](https://github.com/amcnamara/research-complexity/blob/2282202bcc14c6fff6413fa75bedc67059e17af1/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-payment-scale/stability.md#L59-L67) at `2282202bcc14c6fff6413fa75bedc67059e17af1`. All eight files in the complete pin, including the [result record](https://github.com/amcnamara/research-complexity/blob/2282202bcc14c6fff6413fa75bedc67059e17af1/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/results/cv-payment-scale.json), matched their recorded hashes. I treated the restrictions of the target slack as hypotheses.

For $`D=n(n+1)/2`$ and sufficiently large $n$, the following bounds apply simultaneously to every remaining pair of labels. Logs are binary.

| Positive row budget | Rank on $G$ | Rank on $W$ | Fraction of order arrays discarded, at most | Fraction of subset labels discarded, at most |
|---|---|---|---|---|
| $`b\le n^p`$, fixed $`p\gt2`$ | $`\Omega_p(D)`$ | $`\Omega_p(n/\log n)`$ | $`2^{-\Omega_p(D\log D)}`$ | $`2^{-\Omega_p(n)}`$ |
| $`b\le K D\log D`$, fixed $`K\gt0`$ | $`\Omega_K(D\log D)`$ | $`\Omega_K(n/\log n)`$ | $`2^{-\Omega_K(D\log D)}`$ | $`2^{-\Omega_K(n)}`$ |

Fix one exact $`R=C_n+Q`$ for all signed prices and ties. Charge both real affine lifts, with free equations and possibly unbounded fibers. Fix a positive lift preimage for every pair in $`X\times V`$ of displayed moment columns and negative vertices, including nonwinners. Even equal sums may have different representatives. The exclusions can be made at this stage, before the price, certificate and signed replacements. For every retained pair, the ranks hold for every price normalized to the displayed slack, every supporting certificate and all allowed arrays. The assertion applies afresh after redesign.

The freeze discloses eight prior reviews, including the exact ranks for these slack families. I used only the current pin as evidence. This review gives no verdict on existence of the prescribed prices, other words, other results, priority or subsequent changes.

## Frozen test for loss of rank

Write $`Y_i=\lambda_i s_i`$ for the original nonnegative payments. The permitted error is

```math
\sum_{i=1}^b\|P_i-Y_i\|_{\infty,X\times V}
\le\varepsilon=\frac{1}{1024 b^2 n^2}.
```

I first checked whether exact rank alone controls the perturbed rank. On a two-by-two rectangle take a tight and a deficit-two word, with column deficits zero and $C$ for arbitrary $`C\gt0`$. Put $`0\lt\tau=\varepsilon/4`$ and use the matrices

```math
B=\begin{pmatrix}0&C/2\\[0pt]1&1+C/2\end{pmatrix},
\qquad Y_\pm=B\pm\tau E_{22}.
```

Here $`E_{22}`$ is the bottom-right matrix unit. Both payments are nonnegative and the sum is the prescribed additive table on these cells. Their mixed contrasts are $`\pm\tau`$. Replace them by $`B-\tau\mathbf1`$ and $B$, with $`\mathbf1`$ the all-ones matrix. The summed sup error is $`3\tau`$, a tight entry is now negative, and the mixed rank on the rectangle falls from one to zero. Scaling either slack up and its positive multiplier down leaves this test unchanged. Also, the arbitrary column offset survives if one looks only at vanishing mixed contrasts. This tests the inference from exact rank, without asserting a counterexample on the full family.

## Active rows and the selected payment

Let $`I=\{i:\lambda_i\gt0\}`$ for the given certificate. [The exact aggregate](https://github.com/amcnamara/research-complexity/blob/2282202bcc14c6fff6413fa75bedc67059e17af1/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-payment-scale/stability.md#L30-L57) is

```math
A_u(z,q)=\sum_{i\in I}Y_i(z,q)=H(z)+h_Q(u)-u\cdot q .
```

Free equation terms vanish on each feasible preimage. This identity only uses the supplied certificate and the exact sum. Ordinary finite-dimensional LP duality also applies since the compact positive image attains its finite support with a feasible preimage. In particular, $I$ is nonempty because the display includes deficit-two cells.

On the formal pair space let $W$ span the four-corner differences $`e_{zq}-e_{z'q}-e_{zv}+e_{z'v}`$. Form $G$ by adjoining the combinations $`\sum_z c_z e_{zq_0}`$ with $`\sum_z c_z=0`$ and $`\sum_z c_z z=0`$. For either space $`U'`$, measure $`r_{U'}=\dim\mathrm{span}\{P_i|_{U'}:i\in I\}`$. The aggregate vanishes on all mixed differences by additivity and on all target affine dependencies in the reference column because $`H(z)=h_{C_n}(u)-u\cdot z`$ is affine in the moment coordinates. Moving a dependency from $`q_0`$ to another column changes it by a sum of mixed differences. Indeed subtract the same column difference at one reference word from each term, using the zero coefficient sum. No identification at repeated sums is needed.

**Restoring the sum.** [Work on the original active set alone](https://github.com/amcnamara/research-complexity/blob/2282202bcc14c6fff6413fa75bedc67059e17af1/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-payment-scale/stability.md#L69-L90). Discard all inactive readings before any replacement. For one $`j\in I`$ put $`Z_j=A_u-\sum_{i\in I\setminus\{j\}}P_i`$ and leave $`Z_i=P_i`$ on the other active indices. The new restriction at $j$ is minus the sum of the others, so its inclusion cannot increase the original active rank $`r_{U'}`$. Its error is at most the sum of the other row errors. Consequently $`e_i=\|Z_i-Y_i\|_\infty`$ satisfies $`\sum_{i\in I}e_i\le2\varepsilon`$. The supplied $`P_i`$ can have either sign and need not sum to the aggregate.

**Support size and relative error.** The ones vector on $I$ is now a nonnegative relation among $`Z_i|_{U'}`$. Within the current support choose a nonzero nonnegative relation $w$ minimal by support inclusion. On its support $J$ the relation space has dimension one. Otherwise an independent relation $v$ there would give a smaller nonzero nonnegative relation by subtracting $`(\min_{i\in J}v_i/w_i)w`$ from $v$. Hence $`|J|\le r_{U'}+1`$. Subtract the largest multiple of $w$ allowed by the current remainder. This exhausts at least one coordinate and leaves a nonnegative relation. The ones vector thus splits into at most $`|I|\le b`$ terms, each coordinate between zero and one.

For each actual summand $w$ put

```math
F=\sum_i w_iY_i,\qquad L=\sum_i w_i Z_i,\qquad
\eta=\sum_i w_i e_i.
```

Here $`0\le F\le A_u`$, $`L|_{U'}=0`$ and $`\|F-L\|_\infty\le\eta`$. Across summands the functions $F$ sum to $`A_u`$ and the errors $`\eta`$ sum to at most $`2\varepsilon`$.

At any winning vertex $`q_*\in V`$ and any $`z_*`$ with $`H(z_*)=2`$ the component masses $`M=F(z_*,q_*)`$ sum to two. Masses below $`1/b`$ sum to less than one. For the rest the mass-weighted average of $`\eta/M`$ is at most $`2\varepsilon`$. Hence [one term](https://github.com/amcnamara/research-complexity/blob/2282202bcc14c6fff6413fa75bedc67059e17af1/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-payment-scale/stability.md#L92-L98) has $`1/b\le M\le2`$ and $`\eta\le2\varepsilon M`$. This includes exact readings and avoids any inverse bound on a row basis.

## A comparison column fixed before the price

Let $`z_0`$ be the empty prefix in the first ordinary mode, tight for every label. [For each eligible nonempty support](https://github.com/amcnamara/research-complexity/blob/2282202bcc14c6fff6413fa75bedc67059e17af1/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-payment-scale/stability.md#L100-L112) $J$, fix once from the original slack table a vertex $`q_J`$ where $`s_i(z_0,q_J)=0`$ for all $`i\in J`$. For a selected support this choice exists because $`q_*`$ qualifies by nonnegativity, the zero aggregate there and strict positivity of every active multiplier.

The true values $`F(z_0,q_J)`$ and $`F(z_0,q_*)`$ vanish. The mixed contrast of $L$ based at these columns and this word is zero, even for the $W$ test. Taking four absolute errors gives

```math
|F(z,q_J)-F(z,q_*)|\le4\eta .
```

Thus $`F(z,q_J)\le H(z)+4\eta`$, with $`F(z,q_J)/M\le8\varepsilon`$ at every tight word and $`F(z_*,q_J)\ge M/2`$. The choice $`q_J`$ can lose by an arbitrary amount. Only the selected component has been transferred, and it uses the common empty prefix even when the word being tested is in the second part.

## Quantitative rigidity on $G$

I checked [the prefix argument](https://github.com/amcnamara/research-complexity/blob/2282202bcc14c6fff6413fa75bedc67059e17af1/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-payment-scale/stability.md#L114-L157) with $`m=t=\lfloor n/16\rfloor`$ and $`k=3\lfloor n/12\rfloor`$. The allowed matrix has at most $`7m`$ entries, so $`t+8m+k+2\le n`$ eventually. In each ordinary or auxiliary mode the displayed slack is twice the inversion count $h$ of unselected positions before selected ones. In fact for selected positions $`d_1\lt\cdots\lt d_j`$ it equals $`2\sum_{\ell=1}^j(d_\ell-\ell)`$. Use the singleton in position two in the first ordinary mode for $`z_*`$.

For $`U'=G`$ the signed function $`g(z)=L(z,q_*)`$ is exactly affine in the displayed moments. Interpolating on an affine basis suffices since each remaining point gives a dependency annihilated on that column. No approximate values are extrapolated. In any prefix mode $v$, on a payload set $S$ it has the form

```math
g_v(S)=a(v)+\sum_{i\in S}l_i(v)+\sum_{\{i,j\}\subseteq S}c_{ij}.
```

The single coefficients are affine in the mode bits and the pair coefficients are constant across modes. This follows by expanding any affine reading of the singles and pairs. At every prefix $`|g_v|\le\eta`$ since $F$ vanishes there. The increment at item $i$ therefore satisfies

```math
\left|\Delta_i(v)\right|
=\left|l_i(v)+\sum_{j\prec_v i}c_{ij}\right|\le2\eta .
```

Every triple $`i,j,l`$ can be placed first in all six orders. When the remaining labels are placed in increasing order, the position of a remaining label $r$ is three plus $r$ minus the number of triple labels at most $r$, hence permitted. The alternating sum cancels every position indicator and constant in $`l_i(v)`$, since fixing any one of the three initial positions leaves two orders of opposite signs. The predecessor terms leave $`-c_{ij}+(c_{ij}+c_{il})+c_{il}-(c_{ij}+c_{il})=c_{il}-c_{ij}`$. This gives $`12\eta`$ for incident differences and $`|c_{ij}-c|\le24\eta`$ with $`c=c_{12}`$ by an intermediate edge.

To test the smallest separation, swap two consecutive items in an ordinary order. The old prefix ending at the earlier item has one inversion in the new order, even for an arbitrarily long prefix. Bounding all increment errors separately would lose the uniform constant in this comparison. For any nonprefix the sum of increments over $S$ equals $`g_v(S)-a(v)`$ plus the $h$ inversion coefficients. Each internal pair occurs once. The selected positions comprise at most $`h+1`$ runs because each run after the first starts after a distinct missing position. Each run telescopes between two prefix values. Thus

```math
|g_v(S)+ch|\le\eta+2(h+1)\eta+24h\eta\le29h\eta
\qquad(h\ge1).
```

At $`z_*`$ we get $`|M+c|\le30\eta`$. Combining the error from $g$ to $F$ with the column transfer gives, at every nonprefix,

```math
F(z,q_J)\ge h(M-59\eta)-5\eta\ge h(M-64\eta)\ge M/2 ,
```

since $`\eta\le 2\varepsilon M\le M/512`$. This argument does not need any restriction on untested words.

## Threshold and exceptional sets

**A fixed family of subsets of the table.** For [the threshold](https://github.com/amcnamara/research-complexity/blob/2282202bcc14c6fff6413fa75bedc67059e17af1/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-payment-scale/stability.md#L159-L187), at each $`q_J`$ put $`d_i=\max_{z\in X}s_i(z,q_J)`$ and let $`p_i=s_i(\cdot,q_J)/d_i`$, taking the zero function if $`d_i=0`$. For every $`T\subseteq J`$ record

```math
E(J,T)=\left\{z:\sum_{i\in T}p_i(z)\ge\frac1{16bn^2}\right\}.
```

All these sets depend only on the original table and the fixed choices of comparison columns. For the selected term $`F(\cdot,q_J)/M=\sum_{i\in J}\mu_i p_i`$ with $`\mu_i=w_i\lambda_i d_i/M`$. The display gives $`0\le H\le2n^2`$ on both parts by the inversion formula and by the second-part count lying between zero and $`k/3+2`$. For a nonzero profile evaluate at a point where it is one. Nonnegativity of every true contribution yields

```math
0\le\mu_i\le(2n^2+4\eta)/M\le2bn^2+8\varepsilon\le4bn^2.
```

No individual multiplier or slack scale needs a lower bound. Choose $`T=\{i:\mu_i\ge1/(4b)\}`$ once for this term. At most $b$ terms are omitted, each contributing at most $`1/(4b)`$ anywhere.

* At a tight word the retained unweighted sum is at most $`4bF(z,q_J)/M\le32b\varepsilon\le1/(32bn^2)`$. The word is excluded even at the full error radius.
* At any word with $`F(z,q_J)\ge M/2`$, the retained weighted sum is at least a quarter. The unweighted sum is at least $`1/(16bn^2)`$, so equality at the threshold is included.

**Counting failures on $G$.** If $`r_{U'}\lt r`$, the selected support has size at most $r$. Over all prices, active sets, certificates and perturbations, the [fixed family](https://github.com/amcnamara/research-complexity/blob/2282202bcc14c6fff6413fa75bedc67059e17af1/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-payment-scale/stability.md#L189-L207) then has at most

```math
N_b(r)=\sum_{j=1}^r2^j\binom bj
```

choices. The factor $`2^j`$ allows the subset $T$ to vary even on the same support. A failure on $G$ produces a set that contains every nonprefix and omits every prefix in every ordinary mode. The unique omitted word of each payload size in each ordinary mode determines the full order array by consecutive differences. At most $`N_b(r)`$ arrays admit even one failure, irrespective of the subset label.

**Counting failures on $W$.** Let $`z_B`$ be the second-part word with $`x_1=0,x_2=1,v=\mathbf1_B`$. Here $`H=(|A\cap B|-1)(|A\cap B|-2)`$. Exchanging one element of $A$ already changes the singleton of the removed element from tight to deficit two. One cannot assume a single set encodes the whole subset label. For every failure $`r_W\lt\ell`$ and every disjoint $B$, repeat selection at $`z_*=z_B`$. Some set $E$ on the list contains that word and omits all one-hit and two-hit words for $A$.

Use one rectangle for each $E$. Its columns are the $B$ with $`z_B\in E`$. Its rows are all $A$ of size $`k/3`$ for which all one-hit and two-hit words are outside $E$. It avoids singleton intersections, including at crossed entries.

The [cited Kaibel–Weltge estimate](https://github.com/amcnamara/research-complexity/blob/2282202bcc14c6fff6413fa75bedc67059e17af1/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-payment-scale/stability.md#L199-L205) enters only as a bound of $`2^k`$ disjoint entries per such rectangle. I checked that case by deleting the last bit. Let $`D_{00},D_{10},D_{01}`$ be the projected disjoint pairs by last row and column bits. The latter two sets cannot overlap since crossing those lifts would give a singleton intersection. The unions $`D_{00}\cup D_{10}`$ and $`D_{00}\cup D_{01}`$ are the disjoint pairs of two smaller rectangles still avoiding singleton intersections, obtained by fixing the other bit to zero before projection. Their sizes sum to at least the original count because the two overlaps with $`D_{00}`$ are disjoint. Induct from one pair on the empty ground set.

Each failing row has **all** $`2^{2k/3}`$ disjoint columns covered. Counting at most $`2^k N_b(\ell)`$ covered disjoint entries gives at most $`2^{k/3}N_b(\ell)`$ failing rows. This count includes every possible winning column and certificate.

**Rates and order of choices.** For [the rates](https://github.com/amcnamara/research-complexity/blob/2282202bcc14c6fff6413fa75bedc67059e17af1/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-payment-scale/stability.md#L207-L216), the largest half of the factors in $`m!`$ give $`\log N\ge c_0D\log D`$ for $`N=(m!)^t`$ and some $`c_0\gt0`$ eventually.

* At $`b\le n^p`$ take $`r=\lfloor\alpha D\rfloor`$. Padding sorted supports with zeros gives $`N_b(r)\le(2(b+1))^r`$. Its log is at most $`\alpha(p+1)D\log n`$ eventually.
* At $`b\le K D\log D`$ put $`B_0=\lceil K D\log D\rceil`$ and $`r=\lfloor\alpha D\log D\rfloor`$ with $`0\lt\alpha\lt K`$. Evaluating the binomial expansion at $`r/B_0`$ gives $`N_b(r)\le(2\mathrm e B_0/r)^r`$. Its log divided by $`D\log D`$ is at most $`\alpha\log(2\mathrm e K/\alpha)+o(1)`$.

In either case a sufficiently small fixed $`\alpha`$ gives $`N_b(r)\le\sqrt N`$. The bad fraction of order arrays is at most $`1/\sqrt N`$.

For subset labels the modal probability of the binomial law of parameter $`1/3`$ gives $`\binom{k}{k/3}\ge3^k2^{-2k/3}/(k+1)`$. Thus the bad fraction is at most $`(k+1)(2/3)^k N_b(\ell)`$. Take $`\ell=\lfloor\beta k/\log n\rfloor`$ with $`0\lt\beta(p+1)\lt\log(3/2)`$. The same padded count gives $`\log N_b(\ell)\le\beta(p+1)k`$, and $`k=\Theta(n)`$. The tighter cap permits $`p=3`$ for large $n$ depending on $K$.

Discard the two sets of labels admitting any respective failure. Their complements form a product, so the bounds hold simultaneously without a common decomposition, comparison column or perturbation across the two rank tests.

## What was replayed

I ran the pinned [finite scalar checks](https://github.com/amcnamara/research-complexity/blob/2282202bcc14c6fff6413fa75bedc67059e17af1/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-payment-scale/controls.py). They passed 4,096 six-order sign tests, 174,720 run and payload tests and 24 signed payment cases. Of 65,536 threshold tuples, the check included 6,811 tight cases and 16,317 paid cases.

[Payment.lean](https://github.com/amcnamara/research-complexity/blob/2282202bcc14c6fff6413fa75bedc67059e17af1/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-payment-scale/Payment.lean) passed Lean 4.19.0 with warnings as errors and trust zero. The nine axiom reports used only `propext`, `Classical.choice` and `Quot.sound`. These cover the repair inequalities and span, comparison between columns, six orders, run bound given the run data, propagation and threshold inequalities. [Selection.lean](https://github.com/amcnamara/research-complexity/blob/2282202bcc14c6fff6413fa75bedc67059e17af1/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-payment-scale/Selection.lean) imports `Active` from outside the pin. I checked selection by the hand argument above and did not replay that import. The rank application, mode and run combinatorics, uniform counts and final rates were also checked by hand. I did not open external papers or other tickets for this review.

From the checkout root the scoped replay is

```sh
set -eo pipefail
rev=2282202bcc14c6fff6413fa75bedc67059e17af1
dir=programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-payment-scale
git show "${rev}:${dir}/controls.py" | python3 -B -
cd lean
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
"$HOME/.elan/bin/lean" --version
git show "${rev}:${dir}/Payment.lean" | "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --stdin
```
