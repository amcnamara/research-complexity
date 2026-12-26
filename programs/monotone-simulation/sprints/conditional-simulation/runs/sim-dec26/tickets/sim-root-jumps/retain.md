# A rank on the retained word

For the [seed and interval model](envelope.md#one-step-on-the-seed) let $S$ bound ordinary size, $k$ bound the size of the smallest witness in every true input, and $`1\le r\le m`$. The following implication includes the single-child model of [ROOT at adc9e4a50](https://github.com/amcnamara/research-complexity/blob/adc9e4a5005e57bb8727e6e6ff69c016edaac90d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-addressed/fixed.md#exact-hypothesis) with increments up to two. It also covers simultaneous replies under a common condition on what the children retain.

## Supplier model

Take a positive head $`P(x,u,b)`$, with a positive circuit supplying $M$ pairs of retained words and unary addresses on the same inputs. For $`1\le j\le M`$ set

```math
b_j(x,u)=B_{s_j}(Z_j(x,u),a_j(x,u)),\qquad
Z_j(x,u)\subseteq x,\quad
0\le s_j\lt r,\quad 0\le a_j(x,u)\le m+s_j .
```

Here $`B_s`$ is the clipped comparator in [the unchanged-data calculation](envelope.md). Require

```math
\begin{aligned}
 h(x)=1&\ \Longrightarrow\ P(x,u,b(x,u))=1 &&(u=m-|x|),\\[0pt]
 h(x)=0&\ \Longrightarrow\ P(x,v,b(x,v))=0 &&(v=m+r-|x|).
\end{aligned}
\qquad (1)
```

Allow ideal child answers in these premises. Consistency of purported negative literals in the head is unnecessary. Each physical scalar output has one binding on an input, even if used more than once.

Assume two further positive maps on the original data alone. A bit $A$ with $`A\le h`$ records any direct acceptance. A deletion $`R(x)\subseteq x`$ obeys the following.

* For each inclusion-minimal true word $W$ with $`A(W)=0`$, $`R(W)=W`$.
* On every **false fixed point** $`y=R(y)`$ of weight $w$ at the upper address $`v=m+r-w`$, require

```math
 w-|Z_j(y,v)|\le \ell_j,\qquad
 s_*=\max_j(s_j+\ell_j)\lt r .
 \qquad (2)
```

Each $`\ell_j`$ is a nonnegative integer. It is enough to test (2) on fixed points of weight at least $`k+s_*+1`$. The maps $A,R$ count in the price. The single-child case below obtains them from the stipulated supplier.

**Claim.** Suppose $`k+s_*\lt m`$. One rank of width at most

```math
k+s_*+\left\lceil\frac{m-k-s_*}{D+1}\right\rceil
\qquad (3)
```

works with $D=r$ for arbitrary positive addresses and heads. If the head ignores $u$ except through the children and the addresses have increments at most two, take $`D=2r-s_*-1`$. All cuts of twice the rank plus $h$ are computed by one positive DAG of total size

```math
O\big(m(T+S+M)+m^3\big).
\qquad (4)
```

Here $T$ charges the head, suppliers, $A$ and $R$ jointly. The circuit in (4) uses **zero** calls to any $`B_{s_j}`$. A literal implementation of (1) would additionally pay for the children. With dedicated copies of sizes $`C_j`$ it costs at most $`T+\sum_j C_j+O(m^2)`$ after the exterior clips, by monotonicity in the parent address. Actual shared gates may be counted once. Both accounts charge the entire simultaneous computation. Neither uses a maximum along a selected path.

## Proof

Iterate $R$ for $m$ steps to obtain $`y=Q(x)`$. A strict step loses at least one coordinate. Equality is permanent, so $y$ is fixed. The map $Q$ is positive and $`Q(x)\subseteq x`$. Moreover

```math
 h(x)= A(x)\lor h(Q(x)).
 \qquad (5)
```

Indeed, for any true $x$ with $`A(x)=0`$, take a minimal true subset $W$. Positivity gives $`A(W)=0`$. Thus $W$ stays below every iterate by positivity of $R$. The other direction follows from deletion and $`A\le h`$.

On an arbitrary word $z$, for $`u=m-t`$, form

```math
E_t(z)=P\left(z,u,([a_j(z,u)\ge u])_{j=1}^{M}\right).
\qquad (6)
```

On a true word of weight $t$, **every** child giving one must have sum at least $m$, hence address at least $u$. This includes a one due to overflow on false retained data. Positivity and (1) give $`E_t(z)=1`$. Thus on **any** true word of weight at least $t$ with $`t\ge k`$, the test passes by extending a short witness to size $t$ inside it. The subset need not be a fixed point. Restricting the low tests to just fixed points would lose this step.

On a false fixed point $y$ of weight $`t+s_*\lt w\le t+D`$, take $`v=m+r-w`$. If $`w\le t+r`$, then $`u\le v`$ and each one supplied in (6) forces

```math
 |Z_j(y,v)|+a_j(y,v)\ge w-\ell_j+u\gt m+s_j.
```

Thus all those children are one at the actual upper test. The head also sees at least as large a unary argument there. For $`w\gt t+r`$ use the stronger case in (3). The head itself is independent of the address, and a one in (6) now forces

```math
 |Z_j(y,v)|+a_j(y,v)\ge w-\ell_j+u-2(u-v)
 =m+2r-(w-t)-\ell_j\gt m+s_j .
```

Only the retained word at $v$ was used in either bound. By (1) the head rejects in (6). The argument compares the whole vector at once and allows arbitrary fan-out and proof choices.

Partition the **weight of $y$** as in [the prefix construction (6)–(8)](envelope.md#one-step-on-the-seed), with $`s_*`$ in place of $s$. Write $`\rho(x)`$ for the zero-based block of $`|Q(x)|`$. On singleton blocks use the positive simulation of the ordinary source at the indicated weight. For a large block starting at $p$ use $`\bigwedge_{t=k}^{p}E_t(y)`$. It agrees with $`h(y)`$ on that block because $y$ is fixed and $`t=\max(k,w-D)`$ catches a negative. Write $`L_i`$ for these local tests. Even cuts are block thresholds on $`|Q(x)|`$. Odd cut $`2i+1`$ is

```math
 [\rho(x)\gt i]\lor
 \big([\rho(x)\ge i]\land(A(x)\lor L_i(y))\big).
 \qquad (7)
```

Use (5) only in the equal block. All components are positive. Pay at most $m$ copies for the iteration and $m+1$ copies of the head and suppliers for the fixed starts. Each copy receives one simultaneous vector, with the $M$ thresholds available by wiring. Include prefix ANDs, thresholds, singleton simulations and (7), proving (4). A family with an empty dense range can always use $m+1$ singleton blocks.

## When the extra condition is automatic

For **one child**, let the retained word $Z(x)$ and positive head $`P(x,b)`$ be independent of $u$. Take $`A(x)=P(x,0)`$ and $R=Z$. We have $`A\le h`$ from the upper test. At a minimal true $W$ with $`A(W)=0`$, the head must use a one. Require this low reply to retain a true witness. Minimality forces $`Z(W)=W`$. Thus (2) holds with loss zero. There is no need to impose witness retention on a larger yes separately. In particular a single polynomial step from $r$ to $r-1$ for $`r=\Theta(\log n)`$ already buys a seed rank of width $`O(m/\log n)`$ under eventual ordinary K3 size $`n^{A_0}`$ for fixed $`A_0`$. This is a cost implication for the supplier. A construction for that supplier remains missing.

Several data-only maps $`Z_j`$ retaining a true witness at **every** such $W$ give $`R=\bigcap_j Z_j`$ with loss zero, costing at most $mM$ additional gates. More generally take any reference words $`R_j(x)\subseteq x`$ positively supplied on the data alone that fix these witnesses. At fixed points of their intersection each $`R_j(y)=y`$. Equation (2) then allows bounded loss from the reference even for address-dependent deletions. For one child with no early acceptance and low witness retention one can use the reference $`R_1(x)=Z_1(x,m)`$, since it dominates the deletion at every low address. The bound on loss in (2) is still a separate test. With reference maps shared in the supplier, one may iterate their intersection at cost $`O(m(T+mM))`$.

## The strict loss threshold matters

Take $`h=x_1`$, one child of span $r-1$, and read the child directly. Keep every coordinate except position two. Keep that position as well if $`x_1=1`$ or $`u=m+r`$. Set

```math
 a(x,u)=\min(m+r-1,\max(0,u-1+[x_1\lor x_2])).
```

The address is positive with increments at most one. At a low yes all data are kept and the address stays put. At an upper no of positive weight, either position two was removed or the address decreased by one. At zero the cap suffices. The full clipped computation is correct. Yet for the reference $`R(x)=Z(x,m+r)=x`$ every no containing position two has loss one at its upper test. For weight $`w\ge r+1`$ **all** the thresholds (6) at $`1\le t\le w-r`$ accept this no. Replacing strict inequality in (2) by equality breaks the inference to (6). This example has an easy alternative reference and an easy positive answer. It demonstrates the failure of that inference only.

## Checks

Run `python3 -B retain.py` in this directory. [The replay](retain.py) builds 72 positive DAGs, up to 2,395 binary gates each, with a deletion chain and two child signals. The second deletion varies with the address. In the compiled ranks the replies are replaced by signs. It checks 220,032 steps, 298,112 individual cuts and 324,864 pairs of original replies, including 792 extra losses at negative fixed points. The boundary example checks 29,688 rows with 321 wrong signs. [Retain.lean](Retain.lean) verifies contraction, positivity, persistence of witnesses, stabilization, the two sign comparisons and the odd cutoff formula under their displayed local premises. The instantiation with arbitrary circuits, the weight partition and asymptotics remain hand proofs.
