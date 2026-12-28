# A visible change can force every unmasked copy to change

Here is a pointwise obstruction that uses only values in the proposed prefix and costs of actual suppliers. It allows **every** circuit implementation and changes in either half. There are no exceptional seeds or payloads. It applies at $J=2$ and at the [growing levels](../tape2-prefix-donors/levels.md#nested-tests).

Write $v$ for the original prefix and $V$ for a proposed common negative in [the intact model](restriction.md#model-and-source). Call $z$, the selected $t$ bits, and the $t+2$ **spares** (unselected bits and $D_1,D_2$) the fresh inputs. A slice fixes these, leaving $`w=(Z,y,r_1,r_2,p)`$ free. Every original matching word has

```math
 M_0'=2^{2t+2}=R/8
 \quad\text{unmasked slices at }z=0,\qquad
 M_1'=2^{t+2}=4K^2
 \quad\text{live slices at }z=1
```

where live means all selected bits high. Each of these slices gives exactly $G$, even on the suffix. The remaining slices can depend on the column. The following tests concern the $`M_0'+M_1'`$ copies.

## Price on every slice of a supplier

Let $Y$ be any allowed YES reference on its required suffix. Let $f$ count its essential spares, over the entire word. All $t$ selected inputs and $z$ are essential by the intact adjustment on $r_1=1$. For **each** of the indicated settings $a'$ of the fresh inputs, the resulting function $`Y[a']`$ satisfies

```math
 C(Y[a'])+f\le c+2,\qquad c=C(G)=S-t-3.
 \qquad (17)
```

Indeed fixing those inputs loses at least $t+1+f$ gates by the [constant pin count](restriction.md#the-loss-bound-on-one-circuit). Each specialization is nonconstant. There are many intact adjustment ones and more than the entire edit budget of originally zero entries on $y=1$ in even one such slice. This last assertion follows from $`2^{d+a}=D/2\gg RB`$. Thus $f\ge3$ implies that **every** one of these copies differs from $G$ and is individually cheaper. No need to assume a shared implementation of their changes.

## How much spare dependence one changed bit forces

Fix a prefix position $`a_*`$ where $V$ differs from $v$. Hold all coordinates there fixed except for the spares. Let $`m_*`$ count the spare settings at which this bit is changed. Count a position in the payload suffix as unchanged. The count is independent of the column. A change cannot be in the last query block. Let $`d_*`$ be the largest dimension of a coordinate subcube through the given spare setting consisting entirely of changes. Thus $`2^{d_*}\le m_*`$. Put $`f_*=t+2-d_*`$.

**Claim.** On at least $K-r$ specified columns, **every** allowed YES matching $V$ must have $`f\ge f_*`$. If the position is nonfield, this holds on all $K$ columns. A single changed bit with $`m_*\lt K^2`$ therefore forces $f\ge3$ and at least $`R/8+4K^2`$ reference edits on each of the specified columns. Each such reference changes all the unmasked and live copies, even if the candidate only changed one of them. A change isolated in its spare coordinates gives $f=t+2$, forcing cost at most $c-t$ per slice.

For nonfield positions all copies are fixed by the literal determinations and the given suffix. If a supplier ignores some spares, the change must repeat across the subcube varying all its ignored spares. The original bit is constant across those settings. This proves the claim there.

For field positions use the [normalized units](recovery.md#reading-the-difference-from-a-local-measurement), also partitioning the fully exposed field data in thought. This last step adds no observations. The initial literal region through the dyadic endpoint and the subsequent four-frame reserves end at multiples of $`QK\ell`$, as do all remaining pieces. In detail the initial region ends at $`2^{\lfloor3n/4\rfloor}`$, much larger than the power of two $`QK\ell`$, and the subsequent piece lengths are divisible by it. The $p$ words are multiples of that size too. Thus no unit meets both a literal and a regular region. The column-independent normalization at fixed $x$ uses the same permutation on every spare copy, even if the frame types differ. It depends on $Z$, the batch and field parameters. The mask ignores the spares.

At the chosen copy the unit difference polynomial is nonzero. At each of the at least $K-r$ indices with nonzero evaluation, the supplier must give the same raw unit by full disclosure or (8). On varying its ignored spares the supplier must repeat the **whole** unit and has the same nonzero evaluation there. Even if that other copy is in a regular frame, it is now disclosed by (7) on the supplier's run. Matching obliges $V$ to give the same unit there. This proves the subcube assertion. Equality of evaluations alone would not imply this conclusion.

Consequently if each proposed supplier keeps even one unmasked or live slice intact, every change in $V$ has a full subcube of dimension at least $t$ through it. In particular no common negative of distance less than $K^2$ qualifies under this extra condition. Without it one obtains an unconditional tradeoff. For example a candidate with a single spare-isolated change and otherwise unmodified unmasked half requires at least $R/8$ additional hidden unmasked changes per indicated supplier. This concerns the Hamming distances of **separate words**, never a sum of motion on counterfactual continuations.

## A simultaneous test on the unmasked core

Suppose now $V$ leaves the first half intact and on a set $I$ of indices the preceding test forces $f\ge F\ge3$ for some integer $F$. For each fixed unmasked setting $a'$, the functions $`H_i=Y_i[a']`$, $i\in I$, are such that

* $`C(H_i)\le c+2-F\lt c`$ and $`H_i\ne G`$.
* They agree exactly with $G$ on all nonfield addresses. They agree on literal field addresses at that setting too. On each field unit the error relative to $G$ has zero evaluation at $`\alpha_i`$. Otherwise an exposed packet would contradict the intact candidate there.
* A given function can occur for at most $r$ of the indices, by applying the root count to any one nonzero error unit at this fixed setting. For a nonzero point an invisible error must even involve at least two nonzero coefficients in that unit. In particular any such supplier at a nonzero point has at least $`2M_0'`$ hidden changes in the first half.

Choose one common setting averaging over the unmasked copies. By the radius,

```math
 \sum_{i\in I}\mathrm{dist}(H_i,G)\le |I|\,bRB/M_0'=8bB|I| .
 \qquad (18)
```

For example, when every column sees the change and $I$ is full, there must be at least $J$ distinct cheaper functions at this same setting. The **sum** of distances of the $J$ nearest distinct ones is at most $8bBJ$. Indeed, among multiplicities at most $r$ adding to $Jr$, the minimum weighted sum assigns $r$ copies to each of the $J$ smallest distances. At $J=2$ this requires two different complete cores cheaper by at least $F-2$, with distance at most $16bB$ in total. Each must preserve the literal payload and the entire adjustment. They cannot be supplied by the original circuit with two choices of mask.

More generally, if there is just one position with $`m_*\lt K^2`$, the field estimate gives $`|I|\ge K-r`$. Thus at least $J-1$ distinct cheaper cores are required, even when only those columns are considered and $V$ has the original first half. On each of these cores the same clean-batch argument as [the common projection](restriction.md#a-projection-with-no-new-gates) gives the lower bound $`s_e`$ for a common choice of $e$. A clean batch in the first half here uses that fixed fresh setting and $r_1=r_2=1$. The proof of (2) is unchanged. This confines the required savings on $G$ to a definite interval from $F-2$ to $`\Delta_e`$.

One further consequence holds in the other direction. If all the proposed suppliers themselves keep the **entire** first half intact, no essential spare is possible. This uses [the no-spares argument](../tape2-scale-guarded/spares.md#why-even-one-spare-cannot-survive) at `5b4e906bb830ada9bc929f925a77de702f2cfeea`. Its pure-wire count and case split require $G$ at every $z=0$ setting and one marker with fresh dependence $`\neg z\lor X_A`$. Here the intact $r_1=1$ adjustment supplies exactly that marker even if the original designated marker changed. The parent payload argument is unnecessary. The subcube result then forces **every** changed bit to repeat over all $4K^2$ spare settings in $V$. The current assignment allows first-half edits, so this final conclusion is conditional.

The test retains the prescribed $O(RB)$ radius. It can force a large change in the unobserved data, or exclude suppliers with a clean slice. That radius is still wide enough to allow $`\Omega(R)`$ hidden changes. No claim is made that all these cheaper functions exist, or that separate cheap slices could be combined into one positive circuit.
