# A fractional certificate for the Boolean output

The [challenge test](challenge.md) considers negative leaves of chosen proofs. Here the quantity is the success probability of the **entire** signed circuit at partially suppressed inputs. There is no requirement to choose a proof before seeing the suppressions. One example below has constant fractional certificate cost and requires linearly many fully read groups in **every** proof.

## Test

Keep [the fixed filling and gap](reserve.md). For each old weight $a$ and nonempty adversarial subfamily $U$ take one polynomial signed entry with the same exact rejection at $q$. Fix a polynomial menu of pairs $`c,J`$ as in [the guarded copy (24)](product.md#the-test-for-a-given-erasure), allowing a sublist, with total count $P$. The entry and the menu are fixed before either the old word or the lift is drawn. A polynomial list of entries works too by including its index in each guess, paying for the choices. The standing premise is polynomial ordinary HC size. The implication from the following test itself does not use this premise.

For each true $`x\in U`$ and each subset $T$ of the $r$ old indices, put

```math
 F_x(T)=\Pr[\text{a copy of (24) accepts }x\text{ with erased set }T].
 \qquad (40)
```

Draw a uniform pair and the copy's independent positions and marks. Supply both genuine signs outside $T$ and suppress the live negative in $T$ exactly as in (24). Fixed groups and marks are treated as there. Incompatible guesses fail the guards at weight $a$. Crucially (40) uses ordinary Boolean OR at every choice of proof. By coupling positions across sets, $`F_x`$ is decreasing under inclusion.

Let $`m=\lceil(1+\eta)g\rceil`$, $`L=\log_2 r`$, $`W=2^{A\sqrt L}`$, and $`\delta\ge N^{-C}`$, all exponents and $`\eta\gt0`$ fixed. Call $E$ bad for $x$ if $`F_x(E)\lt\delta`$. For **every** challenge $`|I|\le m`$ require nonnegative weights on fresh indices, possibly different for each $x,I$, satisfying

```math
 \sum_{i\notin I} w_i(I)\le W,\qquad
 \sum_{i\in E\setminus I}w_i(I)\ge1
       \quad\text{for every bad }E .
 \qquad (41)
```

This includes $`F_x(I)\ge\delta`$ since the empty set cannot receive unit weight. Equivalently impose that probability bound and require fractional certificate complexity at most $W$ at $I$ for the Boolean function $`[F_x(T)\ge\delta]`$. Indeed bad extensions of $I$ suffice in (41), by replacing $E$ by $`E\cup I`$. Every change to a bad input must add such a set of fresh indices, since restoring indices can only help. This is the usual [fractional hitting definition, Section 2.4](https://drops.dagstuhl.de/storage/00lipics/lipics-vol067-itcs2017/LIPIcs.ITCS.2017.28/LIPIcs.ITCS.2017.28.pdf#page=5). No description size of the weights is required. They are used only to bound a failure probability.

**Conclusion.** A polynomial positive circuit covers **every** $x$ satisfying (41) for this entry and menu. Its reverse lift has zero negative price, at the original $q$ and outside. Thus an inverse-polynomial eligible mass in each $U$, with common polynomial degrees, suffices.

## Proof and gate price

For each eligible $x$ fix the weights before randomly assigning indices to the $B$ blocks of (34). At a node with previous labels $I$ branch on all fresh labels with weights $`w_i(I)`$. Equation (41) is precisely the unit lower bound on branches lying in a bad set, whenever the prefix is in that set. Use [the tree estimate (36)–(37)](challenge.md#a-tree-for-the-analysis-only), or `total` and `inside` of [Tree.lean](Tree.lean) with zero weights beyond depth $m$. The probability that some union of at most $g$ blocks is bad is at most

```math
 Q(gW/B)^{m+1}=o(1),\qquad Q=(B+1)^g .
 \qquad (42)
```

Since this is eventually below one quarter, there are $`r+1`$ partitions such that each eligible old word has one partition without any bad erasure. Use the union bound over at most $`2^r`$ words. A single partition suffices to retain at least half the eligible mass for any given old law.

For each fixed partition and erasure OR together $`K=\lceil(r+1+\ln Q)/\delta\rceil`$ independent copies. The chance of missing even one required word and erasure in this partition is at most $`2^r Q e^{-K\delta}\lt1`$. Fix a successful choice per partition. Regardless of the draws, every copy rejects on a false word through the tested weights when the signs outside the erasure are honest, by (24). Combine the erasures as in [the positive construction (14)–(16)](blocks.md#proof-and-price). One honest erasure suffices for each feasible label on a false input, and the successful low word passes every erasure in its good partition. OR across partitions. For size $S$ per signed entry the total old gate price is

```math
 O\left((r+1)\left[r^3 M_1+M_1 Q K(S+r^2+1)\right]\right),
 \qquad M_1=1+(g+1)Q^2 .
 \qquad (43)
```

The larger physical order is polynomial in $v$. Pay the [reverse lift](reserve.md#in-the-other-direction) and decoder as well. The final circuit evaluates neither (40) nor (41). Every actual copy including the guards is charged. Proofs can change at a shared OR according to the supplied values, with no extra output or choice advice.

## How the earlier tests imply this one

Fix $x$. For **each** $`|I|\le m`$ and each genuine low lift choose a compatible response as in (33), or abstain. Make choices before the marks and live positions are revealed, separately for each $I$. For a response use the fractions $`u_i`$ in (33) and let

```math
 s=\frac{\binom{d-1-z_c}{g}}{\binom{d-1}g}\prod_{i\in I}(1-u_i),
 \qquad p_I=\mathbb E[s\mid x].
 \qquad (44)
```

Use zero for $s$ and the fractions on abstention. All expectations here are over lifts given $x$. Assume for all such $I$ that

```math
 p_I\ge 2P\delta,\qquad
 \mathbb E\left[s\sum_{i\notin I}u_i\right]\le W p_I/2 .
 \qquad (45)
```

For any $E$ we have

```math
 P F_x(E)\ge P F_x(E\cup I)
 \ge\mathbb E\left[s\prod_{i\in E\setminus I}(1-u_i)\right]
 \ge p_I-\sum_{i\in E\setminus I}\mathbb E[s u_i].
 \qquad (46)
```

The second inequality sums the conditional survival of the assigned proof for each compatible guess, as in (25). For each fixed guess the lift marginal is the original one, so assigning it some lifts is legitimate. Additional successful proofs can only increase the left side. For the last inequality use the product bound of [Tree.lean](Tree.lean). On any bad set the loss exceeds half of $`p_I`$, hence

```math
 w_i(I)=2\mathbb E[s u_i]/p_I \quad(i\notin I)
 \qquad (47)
```

works in (41). [Cover.lean](Cover.lean) verifies the two finite weighted inequalities before normalizing.

In (33), old words on which the successful event has conditional probability at least $`\rho/2`$ have mass at least $`\rho/2`$. On each such word take $`\delta=\rho N^{-2C}/(4P)`$ and double the previous $W$, increasing $A$ if needed. Equations (44)–(45) follow. In fact (45) allows **different lift events for each challenge** on the same old word. Neither a common event on lifts nor a single proof with bounded cost outside every challenge is needed.

### Which choices precede additions

The [alignment candidate at 509cf9b04, (1)–(3)](https://github.com/amcnamara/research-complexity/blob/509cf9b04df36de287eb736d5304d68072f01f50/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/reports/2026-12-26-162218-alignment.md) concerns one selected proof per successful low lift, fixed before the distinct outside fillers, marks and coupled choices of which missing edges to restore. Its conditional mean counts distinct data negatives of that proof. At the allowance $`hd`$ it compares success masses up to a constant for a specified list length. In that report $h$ counts unraised host edges, whereas in [the earlier (8)](ambiguity.md#compare-with-actual-negative-price-conditional-on-success) it counts raised ones.

Here (44) can change both the selected lifts and the proof with $I$. Its mean in (45) is weighted by the survival on $I$ and at the chosen high group. Applying a common-proof count to these changing selections would exchange quantifiers. For the special comparison [in (27)](product.md#compatibility-with-the-witness-obstruction), the challenge there can be the whole missing matching determined by the low word alone. That response is fixed before the subsequent restorations. No such selection is used for the **Boolean** premise (40)–(41). Neither supervisor comparison is an independent verdict here.

## Two strict distinctions for a supplied circuit

Both controls use the [anchor law of (28)](pairs.md#test-and-adverse-law) with $`l=k-1`$ independent pairs of anchor links. Start with the sound positive test requiring all fixed cross links and at least one anchor link from each pair. In a pair require an absence by an OR of the two tests for at least $d$ physical negatives in a group. On a genuine low lift exactly one test can pass, and it needs every negative in that group. Use the positive count decoder if desired. It does not change the available negative rails. The additional tests are ANDed into the positive decision, so upper rejection always holds. These are controls on the supplied implementations. The extra gates can be removed on redesign.

### Different events on the lifts

Create $`m+1`$ modes, each using $m$ bins of $`H=2^t`$ choice pairs apiece. Each bin has $t$ further choice pairs as address bits, all bins and addresses disjoint. Take the largest $t$ with $`m(m+1)(2^t+t)\le l`$, so $`H=\Theta(l/m^2)`$. The old word selects one pair per bin by its address. The address guards use only the indicated high anchor link per bit. For each bin OR over its $H$ addresses, requiring the corresponding guard and an absence on the selected pair. A mode requires this in all its bins.

Use one physical position in each of $`m+1`$ distinct fixed high cross groups as markers. Require exactly the marker of the selected mode high and all others low. OR over modes. This costs polynomial size, for example $`O(rD^2+r^3)`$ extra gates including all group thresholds, address conjunctions and marker tests. Choose a separate fixed high group $c$ and $`J=\varnothing`$ for the copy. At fixed $x$ a particular mode is active with probability

```math
 \frac{d+1}{2d}\left(\frac{d-1}{2d}\right)^m\ge 4^{-(m+1)}
 \qquad (48)
```

for $`d\ge2`$. A challenge of at most $m$ labels misses the paid zeros of at least one mode. Choose this mode's event in (44). On it the survival is one, the normalized total on zero groups is $m$, and every other negative is in an unmarked high group. Thus (45) holds on every old word with $`W\ge2m`$ and $`\delta=4^{-(m+1)}/2`$.

On a single successful lift the active mode is unique. Every proof has to use all $m$ selected low links' full negative sets. Challenge exactly those $m$ labels. To meet (33) one compatible $J$ has to contain them all. For fixed $J$ in any polynomial menu, in a bin let $j$ be the number of its links in $J$. Two links of one pair give incompatibility. Otherwise the probability that these links are all absent and the address chooses one of their pairs is

```math
 (j/H)2^{-j}\le 1/(2H).
```

Ignore any further compatibility requirements on the addresses. The bin experiments are independent on the old law. Union over all modes and the menu gives at most $`(m+1)\mathrm{poly}(N)(2H)^{-m}`$ mass, smaller than every inverse polynomial. Thus even changing the fixed menu cannot make (33) hold on inverse-polynomial mass for this DAG.

### Boolean survival with expensive proofs

Instead of using modes, require absence in at least $`h_0=\lceil l/2\rceil`$ pairs by a single prefix threshold. This also costs only $`O(rD^2+r^2)`$ additional gates. Use the same single high guess away from the pairs and no zero guesses. For each $x$ let $Z$ be the set of the $l$ low links. Suppressing a live negative kills an absence test exactly on those low links touched. Therefore

```math
 F_x(E)=[|E\cap Z|\lt R],\qquad R=l-h_0+1.
 \qquad (49)
```

For $`j=|I\cap Z|\le m`$, give weight $`1/(R-j)`$ to each fresh member of $Z$. At $`\delta=1`$ the cost in (41) is

```math
 \frac{l-j}{R-j}\le3
 \qquad (50)
```

eventually, since $`m=o(l)`$. This is exact as a fractional optimum by averaging over all $`(R-j)`$-subsets of the remaining $`l-j`$ links. An integral cover needs $`l-R+1=h_0`$ labels, already at the empty challenge.

Every proof of this DAG has normalized zero cost at least $`h_0`$ before guessing. For any polynomial menu the probability that some compatible $J$ contains at least $`h_0/2`$ low links is at most $`\mathrm{poly}(N)2^{-h_0/2}`$, since each guessed link specifies an independent orientation or causes incompatibility. On all remaining old words every response pays at least $`h_0/2`$ on unguessed zeros. Even at $`I=\varnothing`$, no weighting with positive total can give (45) for $`W=2^{O(\sqrt L)}`$. This shows the extra freedom in (41).

Finally the [example (39)](challenge.md#why-the-excess-over-the-gap-appears) still shows the issue with testing just $g$ indices. With its empty zero guess and one untouched high group, a challenge of size at most $g$ misses one option. The indicator of that option is an integral cover of every bad extension, of cost at most $`g^3`$. Every permitted partition nevertheless has an erasure that hits all options, hence acceptance probability zero. The caveat about redesign applies throughout.

[Finite checks of the two separations and of (46)](cover.py)
