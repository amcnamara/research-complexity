# Full first half, unique payload and no spare inputs

**SCALE · candidate.** At the first cut of [the guarded experiment](https://github.com/amcnamara/research-complexity/blob/5c7b66a1619ec5eb7a5687129f8af64e00191fdf/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-prefix-guards/guards.md#parameters-and-exact-core) every full-domain YES ending has the correct payload. Its remaining block is independent of **every unselected item bit and both corner bits**, even if it is outside the displayed family. These conclusions are pointwise. There is no seed or payload exception.

## Experiment and notation

Use increasing binary addresses $`(z,Z,y,X,D_1,D_2,r_1,r_2,p)`$. All logarithms are binary. Fix rational $`0\lt\mu\lt1/8`$ and fixed $`0\lt\epsilon\lt1/2`$. Write

```math
\begin{aligned}
N&=2^n,\quad S=\lfloor N^\mu\rfloor,\quad L=\lfloor\log S\rfloor,\quad B=SL,\\[0pt]
k&=\lfloor L/16\rfloor,\quad t=2k,\quad R=2^{4k+5},\quad c=S-t-3,\\[0pt]
m&=\lfloor(1-\epsilon)B\rfloor,\quad a=\lceil\log m\rceil,\quad d=n-a-4k-6,\\[0pt]
b_2&=(R/2)2^a,\qquad b_1=m+b_2 .
\end{aligned}
```

Here $Z$ has $d$ bits, $X$ has $4k$ and $p$ has $a$. The other fields are single bits. The claims concern sufficiently large lengths, so $`t\ge 2`$. Use binary AND and OR and unary NOT, free inputs, sharing and output choice. Constants can be free or cost one since every nonconstant circuit can be simplified to use no constant.

Use the public experiment $`\beta`$ fixed or mixed fairly as in the parent. Draw $U$ with $`q^2`$ independent fair bits, $`q=2^{\lfloor(\log(\epsilon B/8))/2\rfloor}`$, and an independent uniform $m$-bit payload $u$. Use exactly the parent's core $`G(Z,y,r_1,r_2,p)`$. In particular keep its low-first coefficient convention, lexicographic subset search with restarts, increasing individual points and high-to-low literal order. It takes the predecessor of the first strict crossing on the first path that crosses. The start is below $c$, a hard endpoint exists, and every substitution, including each part of a negative literal, raises cost by at most one. The restarts make no upward jump since they return to the cheap start. Thus $`C(G)=c`$. These facts and the values below are the only inputs from [the saturation proof](https://github.com/amcnamara/research-complexity/blob/5c7b66a1619ec5eb7a5687129f8af64e00191fdf/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-prefix-guards/guards.md#parameters-and-exact-core). The argument works even if the first crossing occurs at an intermediate literal.

Write $`w=(Z,y,r_1,r_2,p)`$ for the core address. The terminal slice $T$ means final $Z$ and $y=1$. There $`G=E_\beta(p)`$, one except for value $`\beta`$ at final $p$. All other $y=1$ entries vanish. The marker $`w_*`$ with $y=0$ and $Z$ beginning with $110$ has $`G(w_*)=1`$. At final $Z$ and $y=0$, $G$ reads the padded payload independently of both $r$ inputs.

Independently choose one two-bit bundle from each pair by fair coins. Denote the selected bits by $`x_1,\ldots,x_t`$, their conjunction by $A(x)$, and the $t$ unselected bits together with $`D_1,D_2`$ by the **spares**. The word observed before the cut is the first $`N-b_1`$ entries of

```math
 G(w)\land(\neg z\lor A(x)).
```

An arbitrary ending supplies $m$ bits $v$ at $z=1$, final $Z$, $y=0$, all $X,D_1,D_2,r_1,r_2$ high, and the last $m$ addresses of $p$, followed by **any** block at $z=1$ on $T$. In particular $z=0$ always gives the entire $G$. At $`w_*`$ the output as a function of the fresh inputs is

```math
 \neg z\lor A(x). \qquad (1)
```

Every selected bit and $z$ is essential. The spares can matter only through the ending.

## What an arbitrary circuit can spend

Take a minimum circuit for a YES word. Trim to the output, removing constants and inputs on which the function does not depend by specializing those inputs. Let $e$ be the number of essential spare bits. Call $z$, the $t$ selected bits and these $e$ spares fresh. There are $`m_f=t+1+e`$ fresh inputs. A wire is **pure** if all its input ancestors are fresh. An **entry** gate combines one pure wire with one nonpure wire, so it is binary. A remaining nonpure gate is called ordinary. These are syntactic definitions. They impose no layering on the circuit. The output cannot be pure since $G$ is nonconstant.

Let $b$ and $\nu$ count binary and unary pure gates, $l$ count entries and $r$ count extra uses of pure wires, summing fan-out minus one over the fresh inputs and pure gates. Count pins, including repeated uses. Every such wire is used. Counting all the pins fed by pure wires gives

```math
 2b+\nu+l=m_f+b+\nu+r,\qquad b+l=m_f+r .
```

At $z=0$ with arbitrary fixed fresh values the pure gates disappear and all entries either pass their nonpure argument or give a constant. The result computes $G$, so the number of ordinary gates is $`c+p`$ with $`p\ge0`$. The budget is therefore

```math
 e+\nu+r+p\le 2 . \qquad (2)
```

**Immediate payload consequence.** If $`v\ne u`$, fix any disagreement. All spares high give the changed bit. Flipping any one of them gives an intact copy of that bit of $u$ in the observed prefix. This witness avoids the arbitrary final block. It would force $`e=t+2\gt2`$. Thus $`v=u`$ even if the whole final block is blank. The first and second full YES sets are now identical after prepending $u$.

### Constant pins and exits

Follow the nonpure argument backwards from any entry until an ordinary gate or a core input. This gives a chain. A pure control is **absorbing** if it sets the entry output to a constant, zero for AND or one for OR. A chain with any absorbing control propagates a constant to its end, even if later gates change its value. An **exit** is an entry whose output feeds an ordinary gate or the output designation. It is counted once however often it is read there. Call it bad if its chain can absorb for some setting with $z=0$, good otherwise. A bad exit cannot be the output designation since $G$ is nonconstant.

For each fixed setting with $z=0$, at most $p$ ordinary **gates** can receive a pin forced by an absorbing chain. Each such gate disappears by propagation and the remaining circuit still computes $G$. The unconditional bound on the number of such pins is $2p$, counting even a gate with two forced inputs. We need the sharper bound for $p=1$. If even one pin is forced at an ordinary gate, that gate must pass its other argument for this setting. Indeed, if it becomes constant, follow any path to the output. Through entries its value remains constant, until either it reaches a second ordinary gate, causing a second loss, or it makes the output constant. Both are impossible. Thus for $p=1$ there is at most one forced ordinary pin, and its forced value is necessarily neutral at its receiving gate.

## Why even one spare cannot survive

A pure gate computing a constant function of the fresh variables can be removed. Likewise a control constant over all fresh settings would permit bypass or absorption of its entry. Every good exit therefore has a last control depending on $z$, since the control is neutral on the entire $z=0$ half. Following paths from $z$ through pure wires reaches at most $`1+r`$ distinct entry pins. A branch into $j$ uses costs $`j-1`$ extra, and reconvergence cannot increase the number reached. In particular there are at most $`1+r`$ good exits.

**Case $p=0$.** Every entry lies on a chain to an exit and all exits are good. Every entry's own control must then be neutral at every $z=0$ setting. Hence there are at most $`1+r`$ entries. If $`r=0`$, all fresh information reaches the rest through just one Boolean control. Equation (1) is nonconstant on the fresh inputs and ignores all spares, so that control must be (1) or its complement. No spare can matter anywhere. This includes the only possibility with $e=2$.

If $`e\ge1`$ and $`r\ge1`$, (2) forces $`e=r=1`$ and $`\nu=0`$. The two possible controls are monotone. A single control again cannot carry a spare. With two, each must be zero on $z=0$ since it is constant there and nonconstant overall. At all fresh inputs high the control pair is $11$. Both $00$ and $11$ give marker value one. At $z=1$ with a missing selected bit the pair must be $10$ or $01$. The least such assignment has every selected and spare bit low. By monotonicity its pair persists whenever a selected bit is missing. At all selected bits high the pair must increase to $11$ regardless of the spare. Thus no spare can matter.

**Case $p=1$ with a spare.** Necessarily $`e=1`$ and $`\nu=r=0`$. The pure controls are monotone read-once formulas on disjoint, nonempty input sets. The control containing $z$ cannot contain a selected bit. At the marker with all other selected bits high and the spare fixed, the required function $`\neg z\lor x_i`$ has mixed polarities and cannot be a function of a single monotone bit. The spare cannot share a control with $z$ either. With a selected bit low the control would have to determine $`\neg z`$ independently of the spare, making that spare globally irrelevant. Likewise if the spare shares a control with selected bits, put $z=1$ and all selected bits outside that control high. The control must then be exactly the conjunction on its selected bits or its complement regardless of the spare. Consequently $z$ and the spare each have their own control. Every other control is a conjunction on a nonempty group of selected bits by the same marker test and monotonicity.

All controls other than $z$ can simultaneously be set absorbing, and can individually be made neutral or absorbing at will. Every exit downstream of one of them along an entry chain must therefore reach the **same one** ordinary pin by the $p=1$ bound. If there is no other exit at all, the entire fresh dependence reaches the outside through a single signal monotone in the fresh inputs at the marker. To see this, the ordinary source at the head of its chain cannot depend on the sole exit by acyclicity. This contradicts the mixed polarities of (1).

There must therefore be another exit. Its chain consists just of the entry controlled by $z$. This entry must be neutral at $z=0$, since otherwise it could force a second pin simultaneously or make the output constant. Every other control enters along the one chain to the forced pin. Set each such control individually to its absorbing value with all others neutral and $z=0$. The same pin must receive the same neutral value at its ordinary gate each time. Thus all the entries controlled by these other controls are ANDs, or all are ORs. On this chain the $z$ entry, if present, is upstream of them all because it also serves the other exit. The only information from the selected bits and spare is therefore a single AND or OR of their controls. At the marker with $z=1$ it must determine $A(x)$ independently of the spare, which is impossible since the spare control is a separate argument. This eliminates the last case.

This proves $e=0$ under both constant conventions. The two $r$ bits belong to the original core, so their possible influence on the terminal answer is retained.
