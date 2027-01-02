# How many tied words can share a small second-moment bound?

ADVERSARY · [transfer](../../../../../../OBLIGATIONS.md) · author argument on the [registered grid](../../../../MODEL.md). The starting point is the [single-center bound](https://github.com/amcnamara/research-complexity/blob/60b6b17981fd40c7e2126f7d24a3fea628649d0e/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-price-flags/centers.md#why-the-degree-can-be-reset) and its [marked example](https://github.com/amcnamara/research-complexity/blob/60b6b17981fd40c7e2126f7d24a3fea628649d0e/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-price-flags/cap.md) on a forbidden input.

A proposed improvement could keep several matrices per branch, using whichever gives a small hit bound on a given mask. **On a genuine input this fails for covers that retain the tied words below.** With a specified genuine law, even quasipolynomially many branches and matrices per branch cannot give a polylogarithmic bound on a fixed positive fraction of the mass on every branch. For an arbitrary replacement law there is a weaker tradeoff. A four-edge change makes every one of those words a strict violation. This forces retention for certain local tests and gives a control on how branches can be merged.

## A tie on a product of words

Take integers $`g,m\ge2`$, $`2gm\le r`$, $k=3r$. Use $r$ anchors, $2r-2gm$ neutral labels, and $g$ groups of $m$ pairs of data labels, marked zero and one. Sample an $r$-set by the following law.

* With probability $1-1/g$, pick a uniform group and independently pick a fair bit at each of its $m$ positions. Take the corresponding $m$ labels, one fixed anchor and $r-m-1$ fixed neutrals.
* With probability $1/(2g)$ each, use $`U_1`$ or $`U_2`$, where $`U_j`$ is uniform over sets with $j$ anchors and $r-j$ neutrals.

Let $`z^0`$ be the pair means. The family $`\mathcal X`$ consists of $`m^g`$ cut words selecting all anchors, no neutrals, and one label marked one in each group, at a freely chosen position there. Every mask sampled above hits each word once or twice. Thus every word ties in mode $01$. Write $`v_x=(1,x)`$ and $`a_A=(-3/2,\mathbf1_A)`$ for its evaluation vector and a mask direction.

**Both sides on the same grid.** Take different anchors $a,c$ and different neutrals $f,h$. Let $e$ indicate one undirected edge and put

```math
 \Delta=e_{ac}+e_{fh}-e_{ah}-e_{cf},\qquad
 L=2g^2 2^m |\mathrm{supp}(U_1)|\,|\mathrm{supp}(U_2)|,\quad
 Y^\pm=2^bLz^0\pm\Delta,\quad Y^0=2^bLz^0 .
```

Here $L$ clears the atom probabilities. Use any $`b\ge2`$ for which $`2^bL+3`$ fits in $dJ$ bits. This allows depths through $dJ-O(r)$ since each support has at most $`2^{3r}`$ members. The mass $`2^bL`$ and all singleton frequencies stay fixed. Every cut in $`\mathcal X`$ now reads exactly $`\pm1/(2^bL)`$. All entries remain nonnegative, since the four edges occur in the background layers. For explicit encodings use fields $`(Y^0_e+2,2)`$ and increment the first or second by one for each change. Only four low bits change from the tie. The unsigned fields can also have any matching extra offset that fits.

Fix $r-2$ other neutrals and append either $a$ or $f$ and either $c$ or $h$. Denote anchor choices by one. The trade adding outcomes $00,11$ and removing $01,10$ realizes $`\Delta`$. The latter three outcomes $11,01,10$ each start with at least four units, so $`Y^+`$ is genuine. Although $`Y^-`$ is forbidden, it passes the covariance test. For any affine form on masks write $`p_{ij}`$ for its four values. Then

```math
 p_{00}=p_{10}+p_{01}-p_{11},\qquad
 p_{00}^2+p_{11}^2\le4(p_{10}^2+p_{01}^2+p_{11}^2).
```

Thus the signed representation for the minus direction is nonnegative on affine squares. This includes centering at its mean.

## The branch tradeoff

Cover $`\mathcal X`$ by $R$ nonempty subfamilies. For each branch choose up to $M$ arbitrary real symmetric matrices $B$ satisfying

```math
 B\succeq v_xv_x^\top\quad\text{for every word in that branch}.
```

Allow overlaps and different choices of $B$ on different branches. A mask is counted once on that branch if **some** chosen $B$ gives $`a_A^\top B a_A\le T`$, with $`T\ge0`$. This is the particular bound used to get a count cap from a retained matrix. Assume every branch counts mass at least $`\alpha`$. For any $`1\le s\lt m`$,

```math
 \begin{aligned}
 \log R &\ge g\log(m/s)\left(\alpha-1/g-4MT/s\right)
             &&\text{for any realizing law,}\\[0pt]
 \log R &\ge g\log(m/s)\left(\alpha-1/g-M\exp(-s/16)\right)
             &&\text{for the displayed law if } 1024T\le s .
 \end{aligned}                                                     \qquad (1)
```

In the first line even the realizing law may vary by branch. In the second, take $`g=m=\lfloor\sqrt{r/2}\rfloor`$ and $s=m/2$. With fixed $`\alpha\gt0`$, $`R,M=\exp(o(\sqrt r))`$ force $`T=\Omega(\sqrt r)`$, a radius of order at least $`r^{1/4}`$. Taking $g$ just above a given polylogarithmic bound on $`\log R`$ and $`m=\lfloor r/(2g)\rfloor`$ instead forces $`T=\Omega(r/g)`$ when $`\log M=o(m)`$ and $`\log R=o(g)`$. A proof meant to work for every hidden law must work for the displayed one. A proof using one favorable sparse decomposition only faces the first line.

### What the pair data force

The number $`D_j`$ of data labels from group $j$ satisfies $`0\le D_j\le m`$ almost surely under **every** law realizing $`z^0`$. Indeed each pair of alternatives has zero co-occurrence. Different groups never co-occur either. The first two moments give $`\mathbb E D_j(m-D_j)=0`$. Hence a mask using the group takes all $m$ positions. The probability of that event is $(1-1/g)/g$. Conditional on the group, its orientation signs have mean zero and pairwise products of mean zero at distinct positions, by the given singletons and pairs. Also, every positive-weight mask has hit count one or two on every word in $`\mathcal X`$, by zero expected loss and nonnegative individual losses.

On a fixed branch let the selected position in group $j$ range over $p$ distinct values. Pick one representative word $`x_i`$ per such position. Conditional on masks using this group, put $`\sigma_i=2a_A^\top v_{x_i}`$. These are signs. If both orientations occur among the $p$ positions then the mask must use one anchor, so the signs equal the orientation signs. If all orientations coincide, both sign vectors are constant. In either case their outer products agree. Thus $`\mathbb E\sigma\sigma^\top=I_p`$. Under the displayed law the signs are fully independent.

### A matrix can cover little mass in a varying group

Write $`v_{x_i}=B^{1/2}u_i`$ with $`\|u_i\|\le1`$. Indeed domination forces the vector into the range, and testing on its inverse image under $B$ on that range gives the squared norm bound. Let $U$ have columns $`u_i`$ and $`G=U^\top U`$. Then $`\mathrm{tr}(G)\le p`$ and

```math
 \sigma=2U^\top B^{1/2}a_A,\qquad
 p^2\le4(a_A^\top B a_A)\,\sigma^\top G\sigma .
```

The inequality follows by taking the inner product with $`\sigma`$ and squaring. Since $`\mathbb E\sigma^\top G\sigma=\mathrm{tr}(G)`$, the conditional fraction counted by this matrix is at most $4T/p$.

For independent signs, let $P$ project onto the eigenspaces of $G$ above $64$. The rank is at most $p/64$. If this matrix counts the mask and $`1024T\le p`$, then

```math
 \|(I-P)\sigma\|^2\le 4\cdot64 T\le p/4 .
```

Therefore $`\|P\sigma\|\ge\sqrt{3p/4}`$. A half-net of the unit sphere of this subspace has at most $`5^{p/64}`$ points by packing disjoint balls of radius $1/4$ in the ball of radius $5/4$. In dimension zero the event is empty. Otherwise some net point $u$ has $`u\cdot\sigma\ge\sqrt p/2`$, by approximating the normalized projection. Its probability is at most $`\exp(-p/8)`$ by $`\mathbb E\exp(tu\cdot\sigma)=\prod_i\cosh(tu_i)\le\exp(t^2/2)`$ with $`t=\sqrt p/2`$. A union bound gives at most $`\exp(-p/16)`$.

Take a branch of size at least $`m^g/R`$. If $q$ groups vary on fewer than $s$ positions, its size is at most $`m^g(s/m)^q`$. Charge the background and these groups in full, paying at most $1/g+q/g$. In every other group union bound over the $M$ matrices. This proves (1).

## When retention follows and where it can fail

* On $`Y^-`$ all these words violate. Any cover promising a surviving branch **per violation** must retain them. No cap on forbidden inputs is assumed in the sprint.
* On $`Y^0`$, a necessary filter reading arbitrary bits of the other edge fields, all degrees and total mass, while omitting the four changed fields, must retain every displayed word if it retains all violations. This holds for any such quadruple, which may differ by filter. The same argument works for a union of branches produced from one such view. Intersecting necessary filters retains the family. A final cover of it still faces (1), even if its matrices see the whole input.
* In particular a view of stars at at most $r-2$ labels always leaves two anchors and two neutrals unseen. There is no assumption of continuity at a tie. For one common omitted trade the entire transcript agrees across $`Y^0,Y^-`$, so a decision depending just on that transcript must err on one. When omissions differ, the intersection argument is about **word retention**, not equality of transcripts.
* The historical full-input test imposes $`L(F)\le-\delta+b'`$ using the exact pairs. On $`Y^-`$ the word evaluations here satisfy it with zero allowance, since $`1/(2^b L)`$ exceeds the registered $`\delta`$. The old common domination step therefore keeps them. On $`Y^0`$ those evaluations no longer pass at zero allowance. This example finds no lost violation there. It rules out charging small bounds just by local covers that still retain these ties. A global test can discard ties, use another kind of inequality, prove a joint count bound without a small individual quadratic reading, or preserve only one violation.
* **Branch count is not physical size.** On this product alone there is a short shared description. For group $j$ and position $i$ take $`v_0`$ with the constant, anchors and that marked label. Use $`2v_0v_0^\top`$ plus $2(g-1)$ times the diagonal projector onto marked labels in the other groups. It dominates every matching word by Cauchy–Schwarz. For any mask using group $j$ its reading is $1/2$. Each word can select the corresponding matrix for each group from $gm$ possibilities, giving $`m^g`$ combinations. A lower bound that charges these combinations as separate inequalities would already fail this control. The missing step is preserving a consistent choice through later tests at a proved shared cost.

## Verification and comparison

[Caps.lean](Caps.lean) checks the affine-square estimate, isotropic trace identity and weighted mass inequality given the pointwise Gram bound. All three declarations use only `propext`, `Classical.choice` and `Quot.sound`. [ties.py](ties.py) checks 108 signed losses, the four-bit changes at four depths and the group second moments and sizes on all 511 nonempty branches for $r=12,g=2,m=3$. The geometry, projection and asymptotics are hand proofs. Run `python3 -B ties.py` here. For Lean from the repository root use

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-adversary
export LEAN_PATH=$(python3 -B -c 'from pathlib import Path; print(":".join(str(d.resolve()) for d in Path("../math/.lake/packages").glob("*/.lake/build/lib/lean")))')
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Caps.lean")
```

The Gram step uses classical ellipsoid geometry. Compare [Matoušek, Nikolov and Talwar, Section 1, p. 3](https://arxiv.org/pdf/1408.1376v2#page=3) on $`\gamma_2`$. The [earlier cap obstruction](https://github.com/amcnamara/research-complexity/blob/60b6b17981fd40c7e2126f7d24a3fea628649d0e/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-price-flags/cap.md) prices one matrix on a forbidden reading. Here the masks have a specified genuine law, with the first estimate persisting for all equivalent laws, and the matrices and branches can be chosen jointly. The [parallel layer test](https://github.com/amcnamara/research-complexity/blob/0699625cb955a7fa55f1f9856599dc6629bf23a3/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-moment/layer.md) treats actual hit bounds in rectangles on forbidden inputs. Here even the largest hit is only two, but the quadratic bound can still be expensive on the tie. This remains a method restriction on the registered cuts. Priority and independent review are open.
