# One product per slack forces large local spaces of relations

**Author obstruction for [faces](../../../../../../OBLIGATIONS.md).** Use the [mixed-face experiment](../../../../SPRINT.md) with $`p=m\ge16`$ and put $`d=m^2`$, $`T=m^{3/2}`$. The unrestricted lower bound is $`\Omega(pT)`$ by the [sampling argument](../mf-intersect/sampling.md) at `cdd3c3f6353e5db272c9edadddfe1bf158bccc1b` and the [independent check](../mf-check-sharp/review.md) at `6dd708330572f4ef982f24e467cb1251dfa4b244`. I obtain a new necessary condition at this scale. Whether cubic width persists for **all** one-product sections remains open.

## 1. Result and cost of the extra product

Fix a real lift of width $b$ preserving the entire prescribed faces, including mixtures. Equations and affine output are free and fibers may be unbounded. Fix one section on all one-selector atoms before all tests. At each label each actual nonnegative inequality slack is assumed to have the form

```math
       F_i(x,y)=a_i(x)^\top(1,y)+(1,x)^\top c_i(y)+u_i(x)v_i(y).        \qquad (1)
```

All functions may vary with the slot and label. In particular no simultaneous small list of signals is given. The same statements apply to pure products. Coefficients used to read the mixed entries may change together at every test.

For each test take the slots vanishing at the chosen preimages of **every** winner. These are called available. At a label let $`\alpha_i,\beta_i`$ be the two projection densities of the nonzero support of an available slack, measured on the full uniform bank cubes. Put

```math
               h_i=\alpha_i+\beta_i,\qquad s=\sum_i h_i .
```

Our test of the product factors works as follows at any test and label with $`s\lt d/32`$.

1. Keep just $`0\lt h_i\le 16s/d`$. Every remaining slack is a **pure product** $`f_i(x)g_i(y)`$ by §2. Choose any basis of these functions from the list. This discards duplicates and even arbitrary linear redundancy among the products.
2. For a subset $J$ of the basis consider a uniform word $x$. Take the list of $`g_i`$ for which $`i\in J`$ and $`f_i(x)\ne0`$. Its nullity **modulo affine functions** is its length minus its rank in the space of all right-bank functions modulo $`\mathrm{Aff}(y)`$. Write $`\nu_X(J)`$ for the mean of this number. Define $`\nu_Y(J)`$ in the other direction. Rescaling the factors of any nonzero product does not affect either number.
3. One can further delete whole sets of slots by the rule in §3. In particular one may make **no** further deletions, or keep deleting as long as possible. For every resulting list $J$, each of $`\nu=\nu_X(J),\nu_Y(J)`$ is positive and satisfies

```math
                 s\nu\ln(e+T/\nu)\ \ge\ m^3/256 .                      \qquad (2)
```

The two opposite-factor lists must have large rank as well. Except for a fraction $`2^{-3m/4}`$ of $x$, the **ordinary** rank of its active $`g_i`$ in $J$ is at least

```math
              \frac{m}{2\phi(16s/d)},\qquad
              \phi(a)=a\log_2(2e/a).                                   \qquad (3)
```

The transpose has the same bound. The distinction is between many independent products on all pairs and many exact dependencies of their individual factors when one word is fixed. Neither number in (2) counts the rank of a generic reassignment on a mask.

### Consequences for width

Choose a uniform test and a uniform label. At a given physical inequality let $`H=\sum_j h_{ij}`$ use its projection densities **before** testing. A choice at label $j$ hits that inequality with probability $`h_{ij}/2`$. Independence bounds its expected available contribution over all labels by $`H\exp(-H/2)\le2/e`$. Thus

```math
                           \mathbb E s\le 2b/(ep).                      \qquad (4)
```

* At $`b\le CpT`$, $`C\ge1`$ fixed and $m$ large, more than half the test-label pairs have $`s\le2CT`$. On **each** of them, for every permitted basis and deletion sequence, both mean nullities are $`\Theta_C(T)`$ by (2) and $`\nu\le s`$. Indeed $`z\ln(e+1/z)`$ increases from zero. The ordinary ranks in (3) are $`\Omega_C(T/\ln m)`$. Passing to ordinary nullity costs at most $m+1$ dimensions per word.
* Suppose on a fixed positive fraction of pairs either $`s\ge d/32`$ or there exists a permitted list with either mean nullity at most $`K m`$ for fixed $`K\ge1`$. Equations (2) and (4) give $`b=\Omega_K(pm^2/\ln m)`$ with dependence also on the fraction. A zero nullity in one direction precludes the case $`s\lt d/32`$ altogether.
* More generally if on that fraction either $`s\ge d/32`$ or one such $`\nu\le\epsilon s`$ for $`0\lt\epsilon\le1`$, the bound is

```math
 b=\Omega\!\left(p\min\left\{m^2,\,
      \frac{T}{\sqrt{\epsilon\ln(e+8/\epsilon)}}\right\}\right).         \qquad (5)
```

Indeed §4 gives $`s\ge T/8`$. Substitute $`\epsilon s`$ for $`\nu`$ by monotonicity in (2) and use this lower bound inside the logarithm. This gives a diverging improvement over the sampling order if the fraction of local dependencies tends to zero. There is no assumption here that an arbitrary one-product section has low nullity.

## 2. Product-only test and the reduction from (1)

First suppose all slacks are products. Each nonzero slack factors as $`f_i(x)g_i(y)`$ with nonnegative factors, unique up to reciprocal scaling, and its support is exactly a rectangle. At a fixed label write the common mixed decoder on all pairs as

```math
        M(x,y)=\sum_{i\ \mathrm{available}} F_i(x,y)W_i,\qquad
 M(x,y)=
 \begin{cases}
 (x-q)y^\top &\text{if the left bank is prescribed},\\[0pt]
 x(y-q)^\top &\text{if the right bank is prescribed}.
 \end{cases}                                                         \qquad (6)
```

Here $q$ is the prescribed word. The same matrices $`W_i`$ work across labels on that test. Indeed the displayed mixed product minus the sum over labels of the prescribed bit times the opposite selector-bank coordinate vanishes on the whole face. At the mean of the chosen winner preimages, every direction satisfying the equations and killing the available differentials permits both signs of a small step. Both steps are optimal and hence annihilated by the linear part of that reading. This puts the reading in the span of the available slacks modulo equations, with its constant fixed by the mean. This argument also gives (6) under (1). Subsequent local projections and basis changes only weaken this common requirement.

The first product-only observation is that for every signed combination of left words the right-hand side of (6) is affine in $y$. The scalars $`f_i`$ evaluated at that combination can change, but each $`g_i`$ remains exactly the same function. This will allow a rank charge on arbitrary sets of active factors in §3.

Now take any slack in (1) with $`0\lt h_i\lt 1/2`$. Its identically zero rows have density greater than half. They determine every affine function, since a nonconstant affine function vanishes on at most half the words by toggling a bit of nonzero coefficient. Choose $m+1$ affinely independent such rows. Let $P$ interpolate onto affine functions from these rows, and let $Q$ be the corresponding interpolation from zero columns. Acting in their respective variables, $`PF_i=QF_i=0`$. Consequently

```math
       F_i=(I-P)(I-Q)F_i
          =\big((I-P)u_i\big)\big((I-Q)v_i\big).                         \qquad (7)
```

This proves exact rank one even with signed cancellations in (1). Take nonnegative factors by choosing the sign at a nonzero entry. Without the last term of (1) the same calculation gives zero, recovering the obstruction in [the two-orientation argument](../mf-shared-digits/sharing.md) at `7dea004bd238359770962210aa54e295094fad47`. Each slot now gets its own product, with no restriction on the combined dimension of all its bank functions.

## 3. Deleting sets using the actual factors

The matrices $`M(x,y)`$ span dimension $d$, since each factor spans its corresponding bank space. Thus $`s\gt0`$. Suppose $`s\lt d/32`$. Discarding the slots with $`h_i\gt16s/d`$ costs at most $d/16$ dimensions by quotienting the output by the span of their $`W_i`$. All other nonzero terms have form (7). Compress to any basis as in §1, absorbing coefficients into new output vectors.

Throughout the following operations we have in an output quotient by a subspace $H$ the identity

```math
                    M(x,y)\bmod H=\sum_{i\in J} f_i(x)g_i(y)w_i .       \qquad (8)
```

For any real linear functional $`\xi`$ on left-word functions take

```math
                  S=\{i\in J:\xi(f_i)\ne0\},\qquad
         n_Y(S)=|S|-\dim\mathrm{span}\{g_i\bmod\mathrm{Aff}(y):i\in S\}.
```

Apply $`\xi`$ and reduce the right functions modulo affine functions. This gives $`\sum_{i\in S}\xi(f_i)w_i\otimes[g_i]=0`$. Hence

```math
                       \dim\mathrm{span}\{w_i:i\in S\}\le n_Y(S).      \qquad (9)
```

Indeed each output coordinate gives a relation among the projected factors. The diagonal multipliers are invertible on $S$. When $`\xi`$ kills the affine functions one may even take ordinary factor nullity, since (8) then has zero left side after applying $`\xi`$. All these statements transpose.

**Deletion rule.** In either direction remove any nonempty such $S$ for which

```math
                        n_Y(S)\le \frac{d}{16s}\sum_{i\in S}h_i,        \qquad (10)
```

using the transposed nullity as appropriate. Increase $H$ by the indicated span in (9). One may use the smaller ordinary nullity in (10) when justified above. Costs add over disjoint deletions. Even after any sequence $`\dim H\le d/8`$. Therefore the process cannot empty the list, and a terminal list violates (10) strictly for **every** nonempty set obtained by such a functional on either side. This includes all single words as well as signed combinations chosen after previous deletions. Testing any proposed set requires only checking that its complementary factors span none of the proposed nonzero factors. This is sufficient since finitely many proper hyperplanes do not cover a real vector space. For the strengthened rule include the affine functions in the complementary span.

For (3) fix $x$ in (8) and view the projected left side as an affine map of $y$. Its linear part has rank at least $m/2$ except at a fraction at most $`2^{-3m/4}`$ of $x$. Indeed each bad left vector $`x-q`$ or $x$ has more than $m/2$ of its $m$ tensor directions killed, and independent nonzero left vectors charge independent directions in $H$. Thus all bad vectors span dimension at most $m/4$. At most $`2^{m/4}`$ words lie in the corresponding affine space by pivot coordinates.

On each remaining $x$, take a basis of the active right factors, of size $r$. They are each supported on a fraction at most $`a=16s/d`$. Use [the sparse cube image count, (17)](../mf-relations/fibers.md) at `312c26196cfc328a4e949d5b01f1c120347a36c2`. Briefly, the entropy in bits of the active subset of this basis on a fresh uniform $y$ is at most $`rH_2(a)`$, with $`H_2`$ binary entropy. Conditional on any such subset $B$, the affine image lies in a space of dimension at most $`|B|`$, allowing at most $`2^{m-m/2+|B|}`$ words. Thus $`m/2\le r(H_2(a)+a)\le r\phi(a)`$. This proves (3).

## 4. From local nullity to support cost

Fix any list reached in §3. For any set $P$ of linearly independent output vectors in (8), use (9) at evaluation on $x$. The active members of $P$ are independent, so

```math
             \sum_{i\in P}\alpha_i\le \mathbb E_x n_Y(S_x)=\nu_X(J),
          \qquad S_x=\{i\in J:f_i(x)\ne0\}.                            \qquad (11)
```

Here sets of vectors are indexed by their slots. In particular $`\nu=\nu_X(J)\gt0`$ since (8) has positive rank. Put $`t=8\nu/d`$. A basis among the vectors with $`\alpha_i\ge t`$ has size at most $d/8$ by (11). Add its span to $H$, giving dimension at most $d/4$ overall. Keep just the slots with $`\alpha_i\lt t`$. We use their exact pair frequencies $`z_i=\alpha_i\beta_i`$.

Here is the needed sampling estimate, with details to make the loss from the threshold explicit. For a uniform word pair the unprojected reading in (6) is an invertible signed change of the ordinary binary outer product with uniform inputs. For any space of dimension $r$ the probability of membership is at most $`2^{1-m/2+r/(2m)}`$ as in [sampling, (3)](../mf-intersect/sampling.md) at the opening revision. For a direct proof, choose an integer $l$ between zero and $m$. Left vectors with at least $l$ tensor directions in the space span dimension at most $`\lfloor r/l\rfloor`$ when $`l\gt0`$. Other left vectors allow at most $`2^{l-1}`$ right words. Taking $`l=\lfloor\sqrt r\rfloor+1`$ for $`r\lt d`$ gives the bound $`2^{1-m+\sqrt r}`$, then use $`2\sqrt r\le m+r/m`$. For $`r\ge d`$ the displayed bound is trivial.

Take an independent random sublist $R$ of the remaining slots with respective inclusion probabilities $`\pi_i=\min(1,mz_i)`$. The probability that it contains all active slots of a fresh pair is at least $`\exp(\sum_i z_i\ln\pi_i)`$ by conditioning on the pair and Jensen's inequality. Given $R$, success puts the unprojected reading in a space of dimension at most $`d/4+|R|`$. By the preceding calculation and independence,

```math
 \exp\left(\sum_i z_i\ln\pi_i\right)
   \le 2^{1-3m/8}\prod_i\left(1+\pi_i(2^{1/(2m)}-1)\right)
   \le 2^{1-3m/8}\exp\left(\sum_i\pi_i/m\right).
```

This yields

```math
 m/8\le (3m/8-1)\ln 2\le\sum_i F(z_i),\qquad
 F(z)=\begin{cases}
 z\ln(e/(mz))& mz\le1,\\[0pt]
 1/m& mz\gt1 .
 \end{cases}                                                         \qquad (12)
```

We have $`F(z)\le2\sqrt{z/m}`$ by $`1+\ln(1/w)\le 2/\sqrt w`$ for $`0\lt w\le1`$. Thus $`s\ge T/8`$ as used in §1. For $`z=\alpha\beta`$ with $`\alpha\le t`$, use $`\ln_+ a=\max(0,\ln a)`$ and

```math
 \begin{aligned}
 F(z)&\le z(1+\ln_+(1/(mt^2))+\ln_+(t/\alpha)+\ln_+(t/\beta))\\[0pt]
     &\le t(\alpha+\beta)(1+1/e+\ln_+(1/(mt^2)))\\[0pt]
     &\le 4t(\alpha+\beta)\ln(e+T/\nu).
 \end{aligned}
```

The middle inequality uses $`a\ln_+(t/a)\le t/e`$ for each factor. The last uses $`1/(mt^2)=(T/(8\nu))^2`$. Substitute in (12) and use $`t=8\nu/d`$ to get (2). The transposed argument uses a separate final projection for $`\nu_Y`$ on exactly the same list.

## 5. A quantitative test left open

At width $`Cpm^{3/2}`$ try to produce even **one** label with $`s\le2CT`$ meeting (8) in codimension at most $d/8$, using linearly independent nonnegative products, both projections at most $`32C/\sqrt m`$ and no deletion (10) on either side. On **every** nonempty set selected by a signed functional of one factor, the other factors must then have nullity strictly greater than $`(\sqrt m/(32C))\sum_{i\in S} h_i`$. They must also meet (2) and (3). Ruling out these lists for each fixed $C$ at large $m$ would prove a diverging gain. A list passing these local tests would still have to give a common decoder on all labels for every test and force the whole lifted face.

The obstruction concerns the actual functions, including repeated factors with different partners. The [large global rank and null-space comparison](../mf-relations/spaces.md) at `84e057132c5856f859043de145f8d74d741caf71` is for the slack and decoder matrices over all labels and tests. Here we need many dependencies **inside the opposite factors selected by each bank**, surviving basis reduction and successive deletions. This uses the one-product restriction. I have no upper bound on those nullities that would settle the general case. No change of the unconditional positive or signed bounds follows.
