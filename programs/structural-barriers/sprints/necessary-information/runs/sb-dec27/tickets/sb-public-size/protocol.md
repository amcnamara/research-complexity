# Short chains for nonlinear colors by fixing the other slots

**Chain obligation, restricted result.** In the [pair task](https://github.com/amcnamara/research-complexity/blob/9d20bcc38cae2f78083b45fe3da375358b599753/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-short-input/proof.md), say that a group of slots is good if fixing all the other slots makes the color affine jointly in that group, for every fixing. Let $`\rho`$ be the minimum total weight of a fractional cover of the slots by good groups. If $`\rho=o(N)`$, the task has a chain whose larger message has length $`o(N)`$, even for nonlinear colors involving every slot. A cover by a constant number of good groups gives optimum $`\Theta(\log_2 N)`$ for every nonconstant such color. This is an obstruction to one family of proposed polynomial replacements. The general polynomial-circuit question stays open.

## Model and public size

Use large powers of two $N$, $`s=N/4096`$, $`k=N^2`$, $`J=[N]^2`$, $`F=\mathbb F_2^{10N}`$. All sums of bits and vectors below are binary. Write $`E(S)`$ for the ordered pairs of distinct members of $S$. Fix a nonconstant public color $`c:F^k\to\{0,1\}`$.

* The supplier has $`x=(S,R)`$, with $S$ an $s$-set in $`[N]`$ and $`R:\mathbb F_2^{[k]\times J}\to F^J`$ linear. Write $`e_v(z)`$ for the vector placing $`z\in\mathbb F_2^J`$ in slot $v$, and $`e_j`$ for a label unit vector. For each $j$ the tuple $`D_j=(R(e_v(e_j))_j)_{v\in[k]}`$ must satisfy $`c(D_j)=[j\in E(S)]`$.
* The observer has $`y=(u,G,W,V)`$ with $`u\in[k]`$, $`G\subseteq[N]`$, $`V\in\{0,1\}^N`$, and any linear map $`W:H\to F^J`$. Write $`d(z)=\sum_{l\notin E(G)}z_l`$. The hyperplane $H$ consists of the arrays whose slot $u$ has $d$ equal to zero.
* For the reader $`i\in[N]`$ use $`P(x,i)=[i\in S]`$ and $`Q(y,i)=[i\in G]`$. On this exact domain output $`V_i`$ when $`W=R|_H`$ and $`|S\cap G|=1`$, otherwise zero.

For $`j\in E(G)`$ all $`e_v(e_j)`$ are in $H$. The observer tests that the proposed diagonal colors at these labels are all zero. On a true restriction this is equivalent to at most one common position, hence exactly one on legal inputs. Proposed maps have no validity promise. The full family of $`2^N`$ observer sets remains.

Only the observer sees the supplier message of $p$ bits. Only the reader sees the $q$-bit report. All lengths include control and padding. Coins are public after the fixed legal triple. The chain may use arbitrary work and descriptions. Error at most $1/3$ is required on every legal triple.

With the natural input encoding every polynomial-size color circuit meets the **public requirements** for this family. The [pinned lengths and weight calculation](https://github.com/amcnamara/research-complexity/blob/9d20bcc38cae2f78083b45fe3da375358b599753/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-short-input/proof.md#weight-and-private-description-lengths) apply since both colors occur, so every $S$ has a compatible array. In particular $w=N$ and each length is at most $`N^8`$ eventually. For the supplier test, count the members of $S$ and run the color circuit in parallel on all $`N^2`$ diagonals. For the observer use a basis of $H$ obtained by eliminating the coordinate in slot $u$ for $`(1,1)`$, whose coefficient is always one. Its other coordinate unit vectors are corrected at that pivot by their normal bit. Represent $W$ by the outputs on the basis. Every such string with a valid slot, set and table is allowed. The reader range and the predicates are direct bit tests. Multiplying by a binary matrix and comparing the two maps on a basis takes polynomial size. Counting common positions and selecting an entry also take polynomial size. These operations give circuits for the answer and the exact one-bit sender with both inputs, using zero on a failed test or an empty intersection. Its reader returns the bit.

For one probe draw a uniform ambient vector and an independent uniform binary linear functional on the output. Send the functional on the true output. Reject on disagreement with the proposed output when the vector belongs to $H$. On true restrictions no test rejects. On false restrictions rejection has probability at least $1/8$ since the probe lies in the hyperplane with probability $1/2$, the difference there is nonzero on at least half its vectors and the functional detects a nonzero output with probability $1/2$. Nine independent probes followed by the proposed diagonal test and local table lookup give the first separate code at error at most $`(7/8)^9\lt1/3`$. They use $`9(N^4+10N^3)`$ fair public bits and polynomial-size circuits. No efficiency premise is needed for the chains compared below.

## Charging for a cover

For a good group $T$, let $`\mathrm{mix}_T(a,z)`$ use $a$ outside $T$ and $z$ on $T$. Put

```math
b_T(a)=c(\mathrm{mix}_T(a,0)),\qquad
L_{T,a}(z)=c(\mathrm{mix}_T(a,z))+b_T(a).
```

Thus $`L_{T,a}`$ is linear in $z$, and its coefficients and the intercept may depend arbitrarily on $`a_{-T}`$. A fractional cover gives nonnegative weights to good groups so the weight through each slot is at least one. Take the minimum sum $`\rho`$, infinite if infeasible.

Use either a fixed cover of $h$ good groups or $`h=\lceil 8\rho\rceil`$ independent public draws when $`\rho`$ is finite. For the latter, normalize the minimum weights to a distribution and round to dyadic probabilities keeping at least half of each. Indeed, round down at a common precision finer than half the least positive mass and distribute the remaining ticks to a positive entry. Each slot is then covered per draw with probability at least $`1/(2\rho)`$. The probability that any **fixed** slot $u$ is missed by all draws is at most $`e^{-4}`$. There is no need to cover all slots on a given tape.

For any power of two $`q\ge1`$ and integer $`\ell\ge0`$ with $`2^\ell q\ge16N`$, the lengths are

```math
p=38+h\ell,\qquad q\ \text{report bits}.
```

We use the anchor, row probes and cells of the [supervisor's affine protocol](https://github.com/amcnamara/research-complexity/blob/b09b84c8be46e12e757c62553aca23a3da6c6156/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/affine_pairs.md). The new calculation below lets the parties use **input-dependent** linear parts unknown in advance. It relies on the single-slot normal of this task.

* The supplier sends 24 independent restriction probes and a 14-bit index into $`2^{14}`$ independent public uniform positions. Use the first one in $S$, denoted $r$, defaulting to the first draw. The probability of missing $S$ is at most $`e^{-4}`$. Transmit one more bit per group per name coordinate as defined below. The supplier needs neither $u$ nor $G$.
* The observer sends $q$ zero bits on a failed restriction test, a failed proposed diagonal test or a missed slot. A false restriction passes with probability at most $`(7/8)^{24}\lt 1/16`$. A true restriction with multiple hits always leads to a zero report.
* Consider a true restriction with unique hit $I$, successful anchor and covered slot. If $`r\in G`$ or $`|G|=1`$ the observer knows $I$ and fills all cells with $`V_I`$. Otherwise $`r\in S\setminus G`$ and $`|G|\ge2`$. Take the first group $T$ covering $u$. Apply these same rules whenever both tests pass and the slot is covered, even if the proposal or anchor is wrong. Any undefined case uses zeros of the prescribed length.

## Recovering one name coordinate

For each coordinate use fresh public fair independent bits $`A_{il}`$ for $`i\ne l`$, common to all the groups. For $`i\ne r`$ put

```math
j_i=(r,i),\qquad a_i=D_{j_i},\qquad
z_i=\sum_{l\ne i} A_{il}(e_{(i,l)}+e_{(i,i)}),\qquad
t_i=d(z_i)=\sum_{l\ne i} A_{il}[(i,l)\in E(G)].
```

The repeated label in each summand of $`z_i`$ has normal bit one. Thus $`t_i`$ vanishes outside $G$. For $`i\in G`$ these are independent fair bits since each row uses its own nonempty set of coefficients. The observer can compute these selectors locally.

Define $`Y_i(v)=R(e_v(z_i))_{j_i}`$. The supplier transmits for group $T$ the single bit

```math
C_T=\sum_{i\ne r} L_{T,a_i}(Y_i).
```

Because $`u\in T`$, the observer reads $`a_i`$ **outside** $T$ from $W$ and fills the remaining slots arbitrarily to get $`a'_i`$. This gives the same linear part and intercept. Since $`r\notin G`$ gives $`d(e_{j_i})=1`$, the following evaluations are legal at every slot $v$ in $T$.

```math
Y'_i(v)=W(e_v(z_i+t_i e_{j_i}))_{j_i}=Y_i(v)+t_i a_i(v).
```

Fill other entries of $`Y'_i`$ arbitrarily. The observer can now calculate

```math
\begin{aligned}
 C_T+\sum_{i\ne r}\left(L_{T,a'_i}(Y'_i)+t_i b_T(a'_i)\right)
 &=\sum_{i\ne r}t_i\left(L_{T,a_i}(a_i)+b_T(a_i)\right)\\[0pt]
 &=\sum_{i\ne r}t_i c(D_{j_i})\\[0pt]
 &=\sum_{i\ne r}t_i[i\in S]=t_I.
\end{aligned}
```

The first equality uses only linearity inside $T$ with the same outside values. The last line uses the successful anchor and singleton intersection. This works for every compatible array, with arbitrary off-diagonal blocks. [Freeze.lean](Freeze.lean) proves the completion and aggregate identities, with subtraction equivalent to addition over the binary field.

Concatenate the $`\ell`$ selectors of each $`i\in G`$ into its name. The observer has recovered the name of $I$. Independently give every position $i$ a public uniform cell $`B_i\in[q]`$. Report in each cell the table bit of the least member of $G$ with the recovered name in that cell, default zero. The reader just takes cell $`B_I`$. Conditional on the previous successes, each other member collides with $I$ in both name and cell with probability $`2^{-\ell}/q`$. Thus even adding all failure allowances gives at most

```math
(7/8)^{24}+2e^{-4}+N/(2^\ell q)\lt 1/4.
```

For $`h=o(N)`$, take the least power of two $`q\ge h`$ and $`\ell=\lceil\log_2(16N/q)\rceil`$. The larger length is $`O(h(1+\log_2(N/h)))=o(N)`$. This includes overlapping fractional covers of weight $`o(N)`$.

## A lower bound and examples

The [common-view argument](https://github.com/amcnamara/research-complexity/blob/b09b84c8be46e12e757c62553aca23a3da6c6156/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/affine_pairs.md#a-common-observer-view-forces-the-tradeoff) needs just one pair of differently colored tuples agreeing off a single slot $u$. Any nonconstant color has such a pair $`x^0,x^1`$ by changing one slot at a time along a path between the two colors. Start every diagonal of $`R_0`$ at $`x^0`$. Fix $`|G|=N/2`$ and an $`(s-1)`$-set outside $G$. Adjoin each $`i\in G`$ in turn to form $`S_i`$. In every output row $`j\in E(S_i)`$ add

```math
(x^0_u+x^1_u)d(z_u)
```

to $`R_0(z)_j`$ on an ambient array $z$. This vanishes on $H$ and changes the diagonal to $`x^1`$ because $`j\notin E(G)`$. Thus the same observer restriction serves all targets.

At a fixed public tape the concatenation of reports for all supplier messages serves each target bit. Its decoder can compute the corresponding supplier message given the target and tape, since the supplier input here is independent of the table. For independent fair table bits, conditional on the concatenation and the tape, the entropy of each target bit is at most $`H_2(1/3)`$ by encoding its prediction error and averaging over the tape. Independence before the report and subadditivity after give

```math
2^p q\ge(1-H_2(1/3))N/2,
```

where $`H_2`$ is binary entropy. This forces the larger message to have length $`\Omega(\log N)`$ even with arbitrary public coins.

**Growing degree.** Partition the slots into $h$ nonempty parts $`T_1,\ldots,T_h`$, with $`2\le h=o(N)`$. Use two bits per block and set

```math
c(x)=\bigoplus_{v=1}^k x_{v,1}
 \ \oplus\ \prod_{g=1}^h\left(\bigoplus_{v\in T_g}x_{v,2}\right).
```

This has a linear-size circuit, is balanced, depends on every slot and has degree $h$. Every part is good. In fact $`\rho=h`$. A group containing slots in two distinct parts cannot be good. Set the second-bit parities of the other parts to one, and fix all but the chosen two second bits so their product survives. Hence every good group lies in one part and any fractional cover spends at least one unit per part. In particular $h=2$ gives a genuinely nonlinear optimum of order $`\log N`$. For growing $h$ this gives an upper bound, with no claim that its dependence on $h$ is sharp.

More generally a group is good exactly when each monomial in the unique multilinear polynomial contains at most one variable from its slots. Indeed, a nonzero coefficient polynomial outside the group of a term of degree at least two inside survives some fixing. If each monomial takes at most one bit per slot, join two slots whenever some monomial uses both. Good groups are the independent sets of this graph and $`\rho`$ is its fractional chromatic number.

**Boundary.** For the equally small balanced color

```math
c(x)=\bigoplus_v (x_{v,1}\oplus x_{v,2}x_{v,3})
```

no nonempty group is good. The [two-message control](barrier.md#nonlinear-colors-and-two-messages) still gives gap $1/2$ while every fixed-message marginal agrees. Thus even among small nonlinear circuits, failure of the comparison can occur outside the scope of the protocol. No linear chain lower bound follows for this example. Both results leave open the existence of any task with polynomial public circuits and linear cost.
