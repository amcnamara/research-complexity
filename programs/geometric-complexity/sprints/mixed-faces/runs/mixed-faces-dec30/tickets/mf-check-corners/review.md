# Nonnegative rank from a single changed bit

**Confirmed.** Both the full and partial tables in the [assignment](../../results/mf-check-corners.json) obey the proposed bound. At $p=m$ the complete retained rank $R$ is $`\Omega(m^3/\ln^2 m)`$. The minimum active inequality count $`B_*`$ satisfies $`R\le B_*\le R+8pm`$, including for $p=1$. I also recover the factor $`\ln\ln m`$ improvement in the [parent's sharing estimate](https://github.com/amcnamara/research-complexity/blob/1f87c28c1b4a13a482020e643a2d431b0f3a411f/programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-corner-table/sharing.md#1-condition-on-avoiding-winners).

This CHECK covers the finite rank claim and active lift comparison of [mf-corner-table](https://github.com/amcnamara/research-complexity/blob/1f87c28c1b4a13a482020e643a2d431b0f3a411f/programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-corner-table/corner.md), pinned at `1f87c28c1b4a13a482020e643a2d431b0f3a411f`. My test and prior exposure were frozen first. This session previously checked banks, stability, slots, paid cells, sharp sampling, motion, fibers and radius. I knew the brief, related search hits and filenames, rank and survival arguments, the separately affine result and the concern about all-ones columns. I recorded the sign-average and rounding derivation while the parent ticket was still active. Both arguments use the same basic mechanism. Here I separate independent sign probes using **one weight of free words**, use a single product of geometric weights to bound record probabilities, and price reuse without conditioning on survival.

## Required entries

For $`m\ge2,\ p\ge1`$ put $n=m-1$. A row is a test $T$ prescribing a side and binary word $`q_j`$ at every label, and one physical sign matrix $H$. A column is a label $j$ and two binary words $`u,v`$ of length $m$, neither all ones. Write $`(x,y,G)=(u,v,H)`$ when prescribing the first bank and $`(x,y,G)=(v,u,H^\top)`$ otherwise. The complete retained table has entries

```math
 S_{T,H}(j,u,v)=m\,d(x,q_j)+(x-q_j)^\top G y
              =\sum_{i=1}^B f_i(T,H)g_i(j,u,v).
```

Here $d$ is Hamming distance. Only the factorization on the right is assumed, with nonnegative real factors and a common list of column functions. The following **smaller set of identities suffices**.

* Every prescription uses the first bank and starts with zero. Allow all choices of the other bits independently.
* At label $j$ take $`x=q_j`$ or flip one of its last $n$ bits to obtain $`x=q_j^a`$. Index those bits by $`1\le a\le n`$.
* Use $`y=(0,z)`$ where $`z\in\{0,1\}^n`$ has exactly $`\lceil n/2\rceil`$ ones. Allow all signs on the last $n$ rows and columns of $H$, fixing its other entries arbitrarily.

All these entries are specified in the partial question. Winners have price zero and changed entries lie between one and $`2m`$, so $`B\ge1`$. I obtain

```math
               pn^2\le25600\,B\ln(64Bm)\log_2 m .                    \qquad (1)
```

No averaging below uses an equality at distance two or more.

## Squared lengths forced by a single line

Fix $T$ and let $U$ be the uniform sign matrix on the indicated $`n\times n`$ block. Suppress the other signs. Write $`\mu_i=\mathbb E f_i`$, omit zero means and set

```math
 V_i=\mathbb E(f_i U)/\mu_i,\qquad R_i=\max_U f_i/\mu_i .
```

Each entry of $`V_i`$ lies in $`[-1,1]`$. Its squared Frobenius norm is at most $`2\ln R_i`$. Indeed the law weighted by $`f_i/\mu_i`$ has sign means $`V_i`$. By convexity of the exponential and then independence under the original law,

```math
 \exp(\|V_i\|_F^2)
 \le\mathbb E[(f_i/\mu_i)\exp\langle V_i,U\rangle]
 \le R_i\exp(\|V_i\|_F^2/2).
```

The last step uses $`\cosh t\le\exp(t^2/2)`$ termwise in the power series. No independence is presumed after reweighting.

At a particular label and flip $`(j,a)`$ put $`\sigma=1-2(q_j)_{a+1}`$. Let $`v_i`$ be row $a$ of $`V_i`$ and $`w_i(z)=\mu_i g_i(j,q_j^a,(0,z))`$. The price is $`m+\sigma\sum_b U_{ab}z_b`$. Take its mean and its first moments against the signs on this row. This gives

```math
 \sum_i w_i(z)=m,\qquad \sum_i w_i(z)v_i=\sigma z .                  \qquad (2)
```

At the sign matrix maximizing $`f_i`$, nonnegativity gives $`R_iw_i(z)\le2m`$. Discard indices with $`R_i\gt64Bm`$. Their combined weight at **any** $z$ is at most $`1/32`$. Form one list $J$ of the remaining positive-mean indices with positive weight at some permitted $z$. Thus the list precedes the choice of a separating column.

### One middle-weight word separates any two probes

Draw $`g\in\{-1,1\}^n`$ uniformly and record the nearest integer to $`8\langle v_i,g\rangle`$ for each $`i\in J`$, breaking ties deterministically. Suppose two probes $`g,g'`$ with distance $d$ give identical records. Split their disagreements by the sign of $`g-g'`$. Interchange the probes if needed so the positive class is larger or tied. Take as many positive positions as possible up to $`\lceil n/2\rceil`$, filling from agreements if necessary. The negative class has size at most $`\lfloor n/2\rfloor`$, so this is possible. With the selected set as the ones of $z$ we have $`\langle z,g-g'\rangle\ge d`$.

Take the scalar product of (2) with this difference. Each listed score changes by at most $`1/8`$ and each discarded one by at most $`2d`$. Other indices carry no weight. Therefore

```math
 d\le m/8+2d/32,\qquad d\le 4n/15
```

using $`m\le2n`$. This includes $n=1$. Every record class lies in the ball of that radius around one of its members. For a uniform probe its inner product with that center would have to be at least $`7n/15`$. The same exponential estimate at parameter $`1/2`$ gives probability at most $`\exp(n/8-7n/30)\le\exp(-n/10)`$ per record.

### Cost of the record

Drop identically zero vectors from $J$. For a remaining coordinate put $`X=8\langle v_i,g\rangle`$, $`t=\mathbb E X^2=64\|v_i\|_2^2`$ and let $k$ be its recorded integer. On expanding the fourth power, only paired indices survive, so $`\mathbb E X^4\le3t^2`$. When $`k\ne0`$ we have $`|k|\le2|X|`$, hence always $`|k|\le16X^4`$. Assign that symbol the cost

```math
                C_i(k)=8t+|k|/(4t).
```

Its expected cost is at most $`20t`$. Moreover, summing even over all integers gives

```math
 \sum_k\exp(-C_i(k))
 =e^{-8t}\left(1+\frac{2}{e^{1/(4t)}-1}\right)
 \le e^{-8t}(1+8t)\le1 .
```

For a joint record let $C$ be the sum of these costs. The exponential weights multiply and sum to at most one over possible records. Each record has probability at most $`e^{-n/10}`$, so $`\exp(-\mathbb E C)\le\mathbb E e^{-C}\le e^{-n/10}`$. This does not require independent symbols. Each label and changed line thus needs

```math
           \sum_{i\in J}\|v_i\|_2^2\ge \frac{n}{12800}.               \qquad (3)
```

## Charging a factor across all labels

Now randomize the prescribed tails independently and uniformly. For one physical factor, call a label hit when its winner column function is positive for some permitted free word. Let $E$ be the event of no hit, $`u_j`$ the probability of a hit at label $j$, and $`s=\sum_j u_j`$. By the winner identities, a positive row mean implies $E$. Independence gives $`\Pr(E)\le e^{-s}`$.

Let $`K_a`$ count the labels hit after flipping position $a$ at each label. The before and after indicators $`I_j,D_j`$ have equal means $`u_j`$ since the flip permutes the prescription cube. They may be dependent. For any $`b\ge2`$,

```math
 \mathbb E[(1-I_j)b^{D_j}]
 \le 1-u_j+(b-1)u_j
 =1+(b-2)u_j .
```

Multiply over labels at fixed $a$. This gives $`\mathbb E[\mathbf1_E b^{K_a}]\le e^{(b-2)s}`$. To control even the best position after seeing all prescriptions, set

```math
 Y=\mathbf1_E\big((\ln b)\max_a K_a-(b-2)s\big).
```

Off $E$ its exponential equals one. On $E$ bound the maximum exponential by the sum, giving $`\mathbb E e^Y\le1+n=m`$. Convexity and $`s\Pr(E)\le se^{-s}\le1`$ yield

```math
 \mathbb E[\mathbf1_E\max_a K_a]\le\frac{\ln m+b-2}{\ln b}.          \qquad (4)
```

At fixed $T$ a kept factor can use a given row of $`V_i`$ at most $`K_a`$ times. Summed over all lists it contributes at most $`2\ln(64Bm)\mathbf1_E\max_a K_a`$, since its rows share **one** squared norm budget. Sum (3) over $pn$ lines and use (4) at $b=2$ to get (1). This is a single factorization argument. No independence of the physical sign matrix across labels is available or needed.

### Balanced growth

For the complete retained table $`R\le4pm^2`$. Use four indicators per label and cell for its two incident bits in physical order. At a specified bit match the coefficient is zero. At a mismatch the coefficient for the ordered cell is $`1+(x_a-q_{ja})G_{ab}y_b`$, a nonnegative number. Sum over all cells, transposing indices for the second bank. This even works on the missing columns.

At $p=m$ we have $`\ln(64Rm)\le12\ln m`$ and $`n\ge m/2`$. Thus (1) gives the requested $`R=\Omega(m^3/\ln^2 m)`$. Taking $`b=2+\ln m`$ in (4) replaces $`\log_2 m`$ in (1) by at most $`2\ln m/\ln(2+\ln m)`$. This recovers $`R=\Omega(m^3\ln\ln m/\ln^2 m)`$. The support example and the matched-layer bounds elsewhere in the parent are outside this verdict.

## From the complete retained table to the lift minimum

Use the full set of atoms, including the omitted words, with $`s=e_j`$, $`X_i=s_i u`$, $`Y_i=s_i v`$ and $`V=uv^\top`$. For each prescription let $L$ sum the chosen scaled bits for prescribed zeros and the weight minus the chosen bit for prescribed ones. With bank vectors written as columns set

```math
 A=V-\sum_{j:\mathrm{first}}q_jY_j^\top
     -\sum_{j:\mathrm{second}}X_jq_j^\top .
```

The affine functions $`mL+\langle H,A\rangle`$ evaluate on atoms to the prices above. Nonnegativity for every physical sign matrix is precisely $`\sum_{a,b}|A_{ab}|\le mL`$ by choosing each sign against its entry.

Let $`S^+`$ denote all prices on **all** atoms with the $`4pm`$ marginal slacks appended as rows. These are the lower and upper bounds $`0\le X_{ja},Y_{ja}\le s_j`$. I get

```math
               R\ \le\ B_*=r_+(S^+)\ \le\ R+8pm .                   \qquad (5)
```

**Any lift gives factors.** Fix a feasible preimage of each atom once. Every row is valid and attains zero on an atom. Even if a prescribed word is all ones, its winners exist in the full body. On the solution space of the free equations translate a zero-attaining preimage to the origin. The row's linear part is a nonnegative combination of the linear parts of the tight inequality slacks. Otherwise separation from their closed finitely generated cone gives a direction making every tight slack nondecreasing and the row strictly decreasing. A sufficiently small positive step is feasible, a contradiction. The constants agree at the origin. Evaluating the resulting identities on the fixed preimages gives a factorization with one term per lift inequality, without an extra constant. Unbounded fibers cause no issue.

**Factors give a lift.** Use one nonnegative variable per factor of $`S^+`$. Equate each affine output row by a free equation to the corresponding nonnegative combination of variables and impose $`\sum_j s_j=1`$. Column factors lift every atom. The marginal bounds force nonnegative weights. The projection is a polyhedron and bounded, since the marginals are bounded and even the all-zero prescriptions bound $V$ by the radius. At zero loss the chosen bits of every positive label are forced and $A=0$. At each such label independently realize the normalized opposite marginals by binary bits and mix with the label weights. This gives the exact output, including $V$, as a mixture of winners. All winner mixtures occur by containment. So the projection meets the full-face condition, with no requirement of a separately affine section.

**Restoring the columns.** Use the [endpoint partition, section 3](https://github.com/amcnamara/research-complexity/blob/b6f72de65714d470a8463deea3defb123b607ad8/programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-endpoint/isolation.md#3-removing-the-equality-columns-changes-width-by-at-most-quadratic-order-at-balance). Pad the retained factors by zero. For each label take first-bank all ones, then second-bank all ones excluding the overlap. On each part every price extends to a nonnegative affine function on the entire opposite cube, since one word is constant. Subtract the minimum of each two-value coordinate term and place the remaining nonnegative constant on the two literals of any one bit. Thus the same $`2m`$ literal column functions on a part suffice for all prices. Their extensions by zero cost $`4pm`$ in total. Each additional marginal row requires at most one further term. This proves (5). In particular $`B_*/R\to1`$ at balance. The reverse construction uses every price on the complete table. Agreement on just the partial entries has no such sufficiency claim here.

## Audit of the pinned proof and verification scope

The parent's scales give the stated constant as well. Rounding at scale 16 on sign vectors bounds inner products with the binary difference by $`1/32`$. The two subtracted readouts cost $`2m/32+2n/32\le n/4`$, giving record probability at most $`e^{-n/8}`$. For a rounded coordinate the nonzero flag costs at most twice the square root of its probability in nats. On nonzero integers the parent's weights $`2^{-|k|-1}`$ sum to one. Its fourth-moment estimate then gives a coefficient $`(2\sqrt3+2\ln 2)32^2\lt6000`$ per squared length. The resulting $`n/48000`$ charge, with both orientations costing at most twice the matrix energy, gives $`192000`$. Its local hit comparison is valid even for perfectly correlated hits. The logarithmic improvement here uses (4) in place of the parent's conditional injection.

The [original review record](../../results/mf-check-corners.json) pins the full parent. My verification covers the named questions. It leaves the other layers, optimality of the support count, optional pooled inequalities and transfer to moving optimizers outside scope. A remaining question is whether factors with high simultaneous reuse can actually supply all required first moments. A support example alone cannot settle that.

**Formal coverage.** The printed declarations below passed on Lean 4.19.0 at trust zero with warnings fatal and only `propext`, `Classical.choice` and `Quot.sound`.

* [Signs.lean](Signs.lean) verifies the finite product sign moment, the bound for arbitrary reweighted means and the mass bound given correlation with a center.
* [Middle.lean](Middle.lean) verifies the middle-weight separating subset and the diameter arithmetic given the weighted readings and discarded mass.
* [Code.lean](Code.lean) proves the product cost bound under a record mass cap and normalization, and the individual expected cost from nearest-integer rounding and a fourth-moment bound.
* [Reuse.lean](Reuse.lean) proves the product estimate from equal local hit probabilities, and the adaptive bound given the moments and survival probability.
* [Restore.lean](Restore.lean) verifies the sign budget equivalence and constructs the extended factorization given an affine nonnegative extension for each omitted part.
* The pinned `Corner.lean` and `Sharing.lean` passed, as did their two Python scripts. I ran the Python files together at paths checked byte-for-byte against the pin because `sharing.py` imports `corner.py`.

The factor moment identities, fourth-moment expansion, geometric-series estimate, assembly of the finite counts, asymptotics and polyhedral arguments are hand proofs. The formalization covers supporting lemmas.

**Exact controls.** [stress.py](stress.py) reconstructs all local prices for $`m=2,3`$, including both omitted banks, and checks 4,096 unequal-weight mixture and test pairs. It tests 9,840 differences against the required middle layers, 4,096 triples of support projections and 3,120 rounding examples. A split term has peak-to-mean ratio 65,536 at a threshold of 64,320. The residual check still passes for every allowed weight-two tail. These finite examples check the estimates and transfer, without computing the minimum rank.

Replay from the root with the sibling Mathlib build.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-check-corners
src=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-corner-table
rev=1f87c28c1b4a13a482020e643a2d431b0f3a411f
check_corner_lean() (
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "$@"
)
python3 -B "$d/stress.py"
for file in Signs Middle Code Reuse Restore
do
  check_corner_lean "../$d/$file.lean" || exit 1
done
for file in Corner Sharing
do
  git show "$rev:$src/$file.lean" | check_corner_lean --stdin || exit 1
done
for file in corner sharing
do
  git show "$rev:$src/$file.py" | cmp - "$src/$file.py" || exit 1
done
python3 -B "$src/corner.py"
python3 -B "$src/sharing.py"
```

## Comparison

[Rothvoss, Lemma 5 and Appendix C](https://arxiv.org/pdf/1104.4597#page=25) bounds the entropy of rounded sign sums in terms of scale and Euclidean length. The product cost calculation above needs only a fourth moment. The application uses nonnegative weights with a common total at every specified word and winner zeros across labels. [Braun, Fiorini, Pokutta and Steurer, v3, Theorem 1](https://arxiv.org/pdf/1204.0957v3#page=7) compare the extension complexity of a polyhedral pair with its slack matrix rank over the nonnegative reals. In this application all rows of the augmented table attain zero, and exact recovery of ties requires the separate mixture argument. Neither comparison is an external proof premise.

I searched the program and historical indexes for corner tables and nonnegative rank, and academic, semantic and external sources for entropy rounding, discrepancy, partial coloring and nonnegative factorizations. I sampled references and citations under arXiv `1104.4597` and `1204.0957` and publication DOIs `10.1137/1.9781611973099.32` and `10.1287/moor.2014.0694`. The local SODA DOI query had no match. Coverage included arXiv 316 through 29 December 2026, S2AG CS of 10 November with citing years from 2020, July Crossref links and selected 30 December updates. Some reference lists were empty. Edition differences and recent citations remain incompletely covered. **Priority is open.**
