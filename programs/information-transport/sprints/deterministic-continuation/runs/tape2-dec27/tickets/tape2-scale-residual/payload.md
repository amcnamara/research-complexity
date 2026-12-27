# What a wrong string costs at the first cut

Use the [addresses and parameters](masks.md#the-two-residuals) of [SOURCE (1)](https://github.com/amcnamara/research-complexity/blob/c84c83f65b2f928ee26f1b5ff192483c34b193fa/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source/late.md). Write $`G_0=G|_{y=0}`$. A first ending has the form $`v\Vert w`$, where $v$ has $m$ bits and $w$ is the **entire** final $y=1$ block. Call $w$ nonzero if at least one entry is one. The set $E$ comprises the $2k$ unselected $X$ coordinates and the two $D$ coordinates. Thus $`t=|E|=2k+2`$. Write $`X_A`$ for the conjunction on the other $2k$ coordinates. Both prices for constants give the same bounds.

**Conclusion for arbitrary cores.** If any wrong $`v\ne u`$ is accepted, then

```math
C(G_0)\le c-2k-2. \qquad (5)
```

If it is accepted with **any nonzero** $w$, then for $`k\ge2`$

```math
|Y_1|\ge |Y_2|\ge (k+3)^{k-1}. \qquad (6)
```

In particular at $`k=\lfloor L/16\rfloor`$ this one witness would defeat every fixed threshold power even after the matching string. This test works with the original point order, either public bit, any seed and any exact choice of core. It does not assume that such a witness exists.

**Conclusion for a choice of exact cores.** With [the cylinder saturation](masks.md#what-choice-is-made-at-saturation) and $`\beta=0`$, there are $`S^{\Omega(\log L)}`$ **different wrong strings for one and the same nonzero block**. The very same strings also work with the all-zero block. This holds on the explicit rare event below, for every allowed $k$. These are outside the displayed matrix.

## Restricting a single arbitrary completion

A restriction of an essential input saves at least one gate when the resulting function is nonconstant. A gate reading the input is bypassed or replaced by a constant. All other fan-out is allowed.

Fix the selected inputs to one. Each still matters at the earlier one marker with $y=0$ and all other selected inputs high. At a mismatch with $`r_1=r_2=1`$, putting all $E$ inputs high changes the true earlier value, and putting even one low restores it. Fix all but one of $E$ to one and the last to zero. All these coordinates were essential when fixed, regardless of what happens in $w$. Finally set $y=0$. At the marker changing $y$ changes the output. Earlier zeros and ones at $y=0$ keep the output nonconstant. The remaining circuit computes $`G_0`$. The expense was at least $`2k+t+1=4k+3`$ gates, proving (5) from $`S=c+2k+1`$.

### Retaining a positive entry while repairing the string

For (6) start again from the original circuit and **leave all selected inputs free**. In $w$ choose a one with as many of the $t$ spare bits high as possible. Call its spare vector $e$. Order the coordinates with ones first. Save $`t-1`$ gates by restricting the first $`t-1`$ bits to their values in $e$.

* While setting ones, the earlier mismatch at the joint high corner still witnesses essentiality. Set all other spare and selected inputs high there.
* While setting zeros, use the chosen entry of $w$. Flipping any such zero to one would increase the weight and must give output zero. The witness respects all assignments already made.

At every step a fixed marker with the selected inputs high and a fixed earlier zero remain. If the last spare bit is zero in $e$, tie it to zero. If $e$ is all ones, feed the raw input $y$ to that last pin everywhere. Both substitutions are free. In the resulting circuit $B'$ the spare inputs are absent. At $y=0$ the original error has vanished since at least one spare pin is now zero. At $y=1$ the chosen positive entry survives on **all** spare assignments with the other fields held fixed. Earlier $y=1$ entries remain zero. We have proved

```math
C(B')\le S-(t-1)=c.
```

Apply [the map construction](masks.md#a-sufficient-cost-gap-for-any-core) to the $t$ freed bits with $`s=k-1`$ row bits and $`t-s=k+3`$ column bits. That is, compute $`B'\land(\neg y\lor M_f(E))`$. The selected conjunction is already accounted for in $B'$. The additional price $`2s+3=2k+1`$ fits. At the surviving entry the same row and column probes read out all of $f$. This gives (6) without combining two different circuits for the original completion. For $k=1$ the count from this argument is only one.

### The exact exception for a zero block

For $`v\ne u`$, define $`J_v(Z,y,r_1,r_2,p,e)`$ with **one** new bit $e$. It is zero at $y=1$. At $y=0$ use $`G_0`$ except that when $`e=r_1=r_2=1`$ at final $Z$ the last $m$ values are replaced by $v$. Then

```math
v\Vert 0^{b_2}\in Y_1
\quad\Longleftrightarrow\quad C(J_v)\le c-2k . \qquad (7)
```

The word's function is exactly $`X_A\land J_v(Z,y,r_1,r_2,p,\bigwedge E)`$. It costs at most $`C(J_v)+2k+t-1`$. Conversely fix the selected bits and $`t-1`$ spare bits to one, as in (5), leaving the final spare free. The restricted function is $`J_v`$ and every step saved a gate. This proves equality of costs. The mismatch hypothesis is needed for the spare losses.

Hence if $`k\ge2`$ and $`|Y_2|\lt(k+3)^{k-1}`$, then exactly

```math
|Y_1|=|Y_2|+|\{v\ne u:C(J_v)\le c-2k\}| .
```

For $`k\log k=\omega(L)`$ the displayed strict premise follows eventually from any polynomial bound on the second residual. A proof using that bound at the first cut would still need to control (7). If instead $`C(G_0)\gt c-2k-2`$, equation (5) gives $`Y_1=u\Vert Y_2`$ for **every** $k$. These implications apply to the actual minimum costs. The inequalities inside them have not been presumed for an unspecified core.

## Many wrong strings even with a common final block

Take the [exceptional event and exact cores](masks.md#an-exact-source-with-a-large-gap) with $`h=\log_2 q\sim L/2`$. Additionally require at least one full $q$-entry payload block of ones. Its joint mass, keeping the seed multiplicities, is

```math
2^{1-q^2}\,(2^{\lfloor m/q\rfloor}-1)\,2^{-m}.
```

This choice is independent of $A$. Let $B$ be the cheaper core of (4). Its cost is at most $`c-h`$, it is $`G_0`$ at $y=0$, and it tests final $Z$ at $y=1$. Take

```math
s=\left\lfloor\frac{h-2k-12}{2}\right\rfloor .
```

Uniformly in $k$ we have $`s=\Theta(L)`$ and $`h-s=\Theta(L)`$. Build $`M_f`$ on the low $h$ bits of $p$ with $`s`$ row bits, for any map into the other $`h-s`$ bits. Let $z$ denote the conjunction of the leading three $Z$ bits and put

```math
D_f=(\neg y)\land z\land(\bigwedge E)\land r_1\land r_2\land M_f,\qquad
F_f=B\land X_A\land\neg D_f .
```

The key address test costs only three additional ANDs when appended to a running conjunction. In the source at $y=0$, every $Z$ starting with $111$ **except** final $Z$ is already zero. Therefore the deletion changes no earlier word entry. At final $Z$ it can change only the last $m$ bits of the $y=0$ block, since all $X,D,r$ must be one and the padding is zero. On the full payload block of ones the new data are exactly $`\neg M_f`$ with all low $h$-bit addresses available. They differ from $u$ and recover $f$ by the same probes. All these completions use the identical final block $`X_A`$, which is nonzero and disagrees with the public $`E_0`$ at final $p$ with $X$ high. Conjoining the output with $`\neg y`$ gives the blank ending as well.

Here is a price allowing **both** extra gates for that last option. The $`2k+7`$ attachments to the mask are the $t$ spare bits, two $r$ bits and three high bits. The next two pairs pay for $`\neg y`$ and its AND, then the negation of the deletion test and its AND.

```math
(c-h)+2k+2s+(2k+7)+2+2+2\ \le\ c+2k+1=S .
```

The count for each common block is at least $`(h-s)^s=S^{\Omega(\log L)}`$. In particular the equality condition from the displayed family fails on a large set of alternative strings once its final-block restriction is dropped. This is an existence statement at the indicated mass. The [qualification about the first point crossing](masks.md#what-choice-is-made-at-saturation) still applies.

## Checks

[Restore.lean](Restore.lean) uses the same shared circuit traces as [the mask proof](Masks.lean). The active spare bits have indices below a bound. Process the highest index first after ordering the ones above the zeros. `changing` shows essentiality from the mismatch and maximality witnesses. `restore` iterates the savings, `rewire` and `values` account for using $y$ or zero on the last pin. The last four declarations check the Boolean deletion rule and gate arithmetic. The availability of the ordered witnesses for the source, the lower bound in (7), interpretation of addresses and asymptotics are by hand. All ten added declarations use at most `propext`, `Classical.choice` and `Quot.sound` with warnings fatal and Lean 4.19.0 at trust zero.

[branches.py](branches.py) checks all 65,535 nonempty patterns over four spare bits at a fixed terminal position and 196,605 successive restrictions. It tests 840 one-selector compression equivalences by [exact shared-circuit enumeration](https://github.com/amcnamara/research-complexity/blob/c84c83f65b2f928ee26f1b5ff192483c34b193fa/programs/information-transport/sprints/deterministic-continuation/control.py). At a separate toy core with one $Z$ bit, a full payload of ones and $h=18$, collapse the conjunction on $p$ to a primary input $b$. The function $`\neg y\lor(Z\land\neg b)`$ has minimum four by enumeration. Expanding the conjunction costs $`h-1`$ and saves exactly that many by setting $`h-1`$ of its bits to one successively. Thus $c=21$ and $S=24$ at $k=1$. The test realizes 256 wrong strings per common ending by checking the mask bit vectors and all outer address combinations. This toy has a one-bit high test and is separate from the 16 checks of the asymptotic parameter margins.

```sh
q=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-scale-residual
python3 -B "$q/proofs.py"
python3 -B "$q/branches.py"
node graph/github_math.cjs "$q/payload.md"
```
