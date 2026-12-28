# Two hidden changes and the cost of restoring the core

**PREFIX · [update](../../../../../../OBLIGATIONS.md) · candidate obstruction.** The unrestricted two-core savings question remains open. There is a quantitative obstruction to each saving and a sharp limit to proving that obstruction by cheaply restoring the original from a single complete modified core. Even two distinct cores that meet the distance and hiding conditions, with a clean scratch setting at every live address, can escape **every** such repair costing fewer than $2t$ gates. The construction establishes no gate savings.

## The required test

Use [the intact setting, (18)](../tape2-prefix-intact/slices.md#a-simultaneous-test-on-the-unmasked-core) at `f686193b90852f9fd9f14168ce74eeaa9a299947`. The common negative keeps the first half intact and has a nonfield change isolated in its spare coordinates. All proposed references keep the original adjustments, use the actual prescribed suffix and give the same observations through $J=2$. The original cap on earlier moves stays in force on the tested machine.

In the [guarded dimensions](rigidity.md), $`N=2^n`$, $`S=\lfloor N^\mu\rfloor`$, $`0\lt\mu\lt1/8`$, $`L=\lfloor\log_2 S\rfloor`$, $B=SL$, $`t=2\lfloor L/16\rfloor`$, $`K=2^{t/2}`$, $`R=32K^4`$, $D=N/R$ in the tape accounting and $`C(G)=c=S-t-3`$. The parent fixes a distance coefficient $b\gt0$. The fully visible isolated change forces every spare to be essential in a matching YES. Specialization at any unmasked setting would leave a core costing at most $c-t$. Averaging over the $R/8$ settings and using the limit of $K/2$ columns per different hidden function requires two distinct such cores at **one common setting**, with distances to $G$ adding to at most $16bB$. This is necessary even if the actual YES circuits are unrelated.

The earlier [protected restriction](../tape2-prefix-intact/restriction.md) still applies. One can choose the same intact seed batch for both cores. Together with the protected adjustments and literal payload this provides a common partial function with minimum completion cost at least $`c-O_\mu(n^{\log_2 3})`$. The error in this lower bound exceeds the saving under test. The present comparison uses exact gate prices around one circuit, or across a joint realization.

## What is excluded

* **Clean scratch choices.** At live field data address $v$ let a choice return any of the four scratch settings on which the modified core $H$ still gives the correct bit. Let $a_H$ be the minimum two-output circuit price, infinite if no such choice exists. Let $p_H$ be the minimum gate price of restoring $G$ using one call to $H$ with no access to that call's internal wires. Equations (2) and (3) of [the price test](savings.md) give

```math
 c-C(H)\le p_H,\qquad \min(2t,a_H)\le p_H\le a_H+10 .
```

The upper bound and the first inequality hold for every seed. The lower bound on $p_H$ holds except on seed mass $`2^{-\Omega(B/2^{4t})}`$, uniformly over payloads and choices of both cores. In particular each saving needs $`a_H\ge t-10`$. If every altered live address has a clean setting, fewer than $`1+(t-10)/7`$ altered live addresses are insufficient. The example below shows why existence of clean settings alone gives no sufficiently small upper bound on $`a_H`$.

* **Internal signals.** Even if internal wires can be read, a realization costing at most $c-t$ cannot supply the correct original live prediction in fewer than $t-6$ extra gates. Computing the exact error indicator has a separate gate test in [equations (6) and (7)](savings.md#testing-the-actual-wires-of-a-proposed-saved-circuit).
* **Simultaneous savings.** If a bit separates the two error supports, any joint realization needs at least $c-4$ gates. With two cones of size at most $c-t$ each, at least $t-4$ gates have to lie outside each cone. A single implementation with an extra control bit choosing either core costs at least $c-1$ in that case. Independent implementations need not give cheap joint computation.

The [one-copy theorem](rigidity.md#one-copy-theorem) is the reason scratch selection is decisive for this method. After fixing the primary inputs entering the added gates, the call takes coordinates or constants and the output is unary in the answer. On typical seeds every successful cell preserves the original live address except for scratch. A collision of high inputs would destroy a necessary dependence on many disjoint pairs. A nonidentity projection of the remaining coordinates would impose too many consistent equalities or inequalities on independent seed bits. The proof allows errors in both input and target cores, arbitrary postprocessing within the gate allowance, and arbitrary fan-out.

## A test outside the earlier affine class

The [explicit patterns](patterns.md) use complementary root sets on the two halves of the columns. Each modifies only $`O(KL^2)=o(B)`$ bits of its whole core. They occupy different indexed ranges and have a common choice of fresh setting. A center row forces scratch $00$ at one fixed low address. Each of $h$ single-bit neighbors forces $01$ there. At every address a clean choice exists.

* The exact scratch choice price is $h-1$. Restoring $G$ takes at most $h+4$ further gates. Taking $h+4\lt t$ gives hidden data on which the desired savings are **impossible**.
* Taking $h=2t+1$ defeats all single-call repairs below $2t$ on typical seeds. It even defeats such reductions between the two modified cores. In the full-word embedding each has a changed field and therefore escapes [the parent's affine class](../tape2-prefix-intact/affine.md) on typical seeds. This includes singular affine substitutions of whole guarded tables. Both the clean choice obstruction and its limitation hold within the required radius. The joint circuit condition still applies.

The embedding repeats the changes in the first half and keeps the same isolated nonfield change in all three prefixes. The exact machine has the [parent's permanent read and packet tests](../tape2-prefix-donors/packets.md), with fixed packing for any prescribed positive linear earlier move coefficient. It has one initially blank work tape, one head, an increasing pausable input and one final verdict. There is no header advice or support bit. These words cost $O(N)$ earlier steps and $O(DB/K)$ later steps through the stated messages. Their earlier records may differ. The initial comparison skips the modified range on each assigned column. The level evaluations, structural checks, nonfield messages and literal data agree. These facts establish observation matching only. Exact verification from the permanent record is still charged through halt.

The common word is genuinely NO. The two comparison words in this embedding are also NO since a live second-half copy of $G$ survives. Neither this observation nor failure of cheap repair prices their modified first-half cores from above. The missing implication is an actual realization of **both** modified functions at cost at most $c-t$, or a lower bound excluding even independent realizations of every eligible pair. The necessary test does not imply a construction of whole positive references or a fast rejection procedure.

[Checks, sources and reproduction](checks.md) distinguish the gate and probability arguments from the finite formal results.
