# One comparison for many conflicting signs

**RESTRICT · [signed](../../../../../../OBLIGATIONS.md) · author conditional deletion and unconditional alternative**
[Opening minority test](../ir-restrict/disagreement.md) at `3016b1d64cdf9fea2d0de844fb994892b43bacc4` · [First combination rule](merge.md) at `1c3677813b4e08debdf76a850a1a26a08059a333`

## Decision

The same comparison can be positive at one center, negative at another and tied at others. Neither repeated ownership nor opposite signs alone require replay. Allow a signed rescaling of the maximum and a linear term at a multiply selected slot. The price of a gate then depends on how many times it is selected, with an additional correction for differences of its **actual inputs**.

In every homogeneous graph for the full target, a sublist of $`O(m)`$ weighted restrictions makes $`\Omega(m^2/\log m)`$ physical maxima linear in this construction **before repairs**. At any failed near-cubic record, corrections to this one graph must cost at least that potential saving minus $`o(m^2/\log m)`$, even if it is enough to correct the scalar after signed propagation. Section 4 gives a constructive sufficient condition for smaller repair cost. The remaining obligation is about actual changes of functions, including their joint correction price. No unrestricted lower bound above baseline follows yet.

## 1. The proposed graph and all exceptions

Use the common executions of [merge (1)](merge.md#1-the-witness), with $`P=M`$ and $`H(v)=[v]_+`$. The raw child input $u$ consists of all retained singles and pairs. Let $`g^0=Bu+Ax^0,\ x^0=H(g^0)`$ be the all-tied execution, so $`bu+cx^0=h_{m-k}(u)`$. Here $A$ is strictly lower triangular and all paths between maxima are summed in these linear maps. For each probe $j$ put

```math
 g^j=Bu+Ax^j,\qquad
 x_i^j=(1-t_{ij})H(g_i^j)+s_{ij}g_i^j .
```

At a tie both indicators are zero. At a strict comparison $`t_{ij}=1`$ and $`s_{ij}`$ is the chosen bit. Choose the orientation before sampling. In particular take the majority slot to be zero, by reversing individual gaps and using $`H(v)=v+H(-v)`$. Now $`s_{ij}=1`$ records a genuine strict minority, with ties in frequencies resolved in advance.

Fix one sublist $J$. Use weight one on its members and weight $`1-|J|`$ on the base, writing the weights as $`\lambda_j`$ including the base. Use bars for the resulting affine combinations. For each label put

```math
 t_i=\sum_{j\in J} t_{ij},\qquad s_i=\sum_{j\in J}s_{ij},\qquad
 \phi_i(v)=(1-t_i)H(v)+s_i v .
```

Use this same $`\phi_i`$ throughout the physical graph. Even $`1-t_i\lt0`$ is permitted. At $`t_i=1`$ the substitution is linear. Every other label costs just one maximum. In particular **two opposite strict slots** give $`v-H(v)`$, with no bit to guess or later charge twice. Write $`Q(J)=\#\{i:t_i=1\}`$.

We need $`\bar x_i=\phi_i(\bar g_i)+e_i`$ with the following exact error, using $`V_a(v)=H(v)-av`$ for bit $a$.

```math
 \begin{aligned}
 e_i={}&\sum_{j\in J\cup\{0\}}\lambda_j H(g_i^j)-H(\bar g_i)\\[0pt]
 &+\sum_{j\in J:\ t_{ij}=1}
       \big(V_{s_{ij}}(\bar g_i)-V_{s_{ij}}(g_i^j)\big).
                                                        \qquad (1)
 \end{aligned}
```

This follows by subtracting the positive cost of every forced slot from an ordinary hinge. In the majority orientation the second line compares **positive** parts for strict agreements and **negative** parts for strict disagreements. Neither is omitted. The inputs $`g_i^j`$ include all changes upstream in that probe, with its own signs.

**Constructive repair.** Exhibit one shared auxiliary graph of $r$ maxima on $u$. If each $e_i$ is a linear combination of its outputs, $u$, the earlier $`\bar x_l`$ and, where $`t_i\ne1`$, the already paid value $`H(\bar g_i)`$, implement it on those wires. Induction gives exactly $`\bar x_i`$ because $`\bar g=Bu+A\bar x`$. Hence the output is $`h_{m-k}`$ for all prices with

```math
 M'\le M-Q(J)+r .                                           \qquad (2)
```

The proof also permits auxiliary comparisons interleaved with this execution if generated from earlier available signals, with each charged once. In particular any **joint** linear relation reducing the needed errors may be used. It is unnecessary to reproduce all probe outputs or a decoder of parent prices.

## 2. Only the scalar has to match

There is a weaker test for the same count. Run the proposed graph with any fixed partial corrections $`d_i(u)`$ available in that computation, including the empty set of corrections. Let $`\hat g=Bu+A\hat x`$ and $`\hat x_i=\phi_i(\hat g_i)+d_i(u)`$. For $`\bar g_i\ne\hat g_i`$ set

```math
 \eta_i=\frac{H(\bar g_i)-H(\hat g_i)}{\bar g_i-\hat g_i},
 \qquad l_i=s_i+(1-t_i)\eta_i.
```

At equality set $`\eta_i=0`$ and use the same definition of $`l_i`$. Subtraction gives

```math
 h_{m-k}(u)-(bu+c\hat x)
    = c(I-\mathrm{diag}(l)A)^{-1}(e-d).                       \qquad (3)
```

Indeed the input discrepancy is $`A(\bar x-\hat x)`$ and the output discrepancy at each gate is its input discrepancy times $`l_i`$ plus $`e_i-d_i`$. The inverse is a finite sum over paths with the **same secant per physical label**. It is valid with negative coefficients and persistent ties. The slope is used for proof only. Divisions depending on the child price are never introduced into the graph.

It suffices to represent the right side of (3) on the whole domain by a fixed linear combination of available signals, paying for every additional maximum needed to generate them. Then add it at the scalar. Equation (2) holds with $r$ the combined cost. Testing (3) by itself need not be easier than checking the proposed graph. The following sufficient rule avoids assuming an inexpensive realization of that scalar.

## 3. Finding a large deletion budget in the adverse family

With $N$ alternatives let $U$ be the number of physical gates strict at least once. Bin positive multiplicities in intervals $`[a,2a)`$ with $a$ a power of two. Some bin has

```math
 L\ge U/(1+\lfloor\log_2 N\rfloor)
```

gates. Include each proposal independently with probability $`p_*=1/(4a)`$. For a gate in this bin, with multiplicity $d$, the probability of exactly one hit is at least $`dp_*(1-dp_*)\ge1/8`$ by the union bound conditional on a selected owner. Thus $`\mathbb E Q(J)\ge L/8`$. This uses no disjointness of strict sets and no distributional condition on the final graph.

Here $U$ can be taken large using just the input identity in [weighted (4)](../ir-restrict/weighted.md#3-from-one-physical-graph-to-a-matrix). Take $`k=\lceil 2\log_2(m+1)\rceil`$, $`p=\lfloor(m-k)/2\rfloor`$ and any $`N=p+1`$ affinely spanning weights for the register on the first $p$ labels $x$. The other $p$ labels are $y$. At a generic probe for $a$, all prices $`\Phi_a v=(a\cdot x-U_{\rm reg})(v\cdot y)`$ are in the normal span. Their images under the parent's injective raw gap map lie in the span of the two signed columns per strict label there, by that identity on the local piece. Taking differences of weights accounts for all $`p^2`$ mixed coordinates. So $`2U\ge p^2`$. This uses only coverage from the opening work. The saving in (2) comes from changing the graph, and the coverage counts no gate as deleted.

At putative near-cubic records all these alternatives can be drawn from the adverse set of the [opening decision](../ir-restrict/disagreement.md#2-cost-at-one-record), retaining its **original** majority reference. A set of density tending to one contains such a choice since a proper affine hyperplane contains at most a $`1/(m+1)`$ fraction of the grid, by solving for a coordinate. Alternatively just use zero and the unit vectors when the adverse condition is not needed.

Consequently one sublist has $`Q(J)=\Omega(m^2/\log m)`$. The strict count on a **single** original probe can be much smaller. The combined graph still owes the corrections above.

## 4. Charge only changes that interact

For each label $i$ let $`O_i`$ be all probes strict there and put

```math
 D_i=\{j:g_i^j-g_i^0\ \text{is not identically zero on the child}\}.
```

Test equality after summing signed changes. A sufficient set of conflict pairs at $i$ consists of all distinct $`\{j,l\}`$ with $`j\in D_i`$ and $`l\in D_i\cup O_i`$. If no such pair is selected then $`e_i=0`$. Indeed either the gap never changes among selected probes, or there is just one selected member of $`D_i\cup O_i`$. In the second case the aggregate reads that member exactly. Multiple strict choices on an unchanged gap, even opposite ones, never produce a pair of their own.

Partition the physical labels into blocks $C$. Let $`P_C`$ be the **set** of these pairs over the block, without multiplicity. Give a bound $`r_C`$ on the cost of supplying the required correction signals on the block for any selected sublist. For an unconditional, possibly expensive bound, take the union of the computations in the base and alternatives leading to the $`x_i^j`$ of that block. Pay every comparison left after strict substitution in each distinct copy. Compute those values directly, hence $`\bar x_i`$ and use them in place of the proposed values in the block. The estimate below still counts all its originally budgeted gates. A common computation for several blocks can be charged by grouping them together. A cheaper bound must specify a valid shared computation, for example the linear identities of Section 1.

Buy the block computation only if a pair in $`P_C`$ is contained. A constructive guarantee for one child is then

```math
 M-M'\ \ge\ L/8-\sum_C r_C\min(1,|P_C|/(16a^2)).                \qquad (4)
```

For each sublist, an unbought block has zero errors. A bought block supplies the desired values or corrections, so by induction the scalar is correct. Bound expected total cost by the pair union bound, and fix one realization whose net saving meets the estimate. This pays whole repairs even if another block was already bought. A simpler sufficient condition for loss at least $`L/16`$ is

```math
 \sum_C r_C |P_C|\le a^2 L .                                \qquad (5)
```

The argument can also use smaller lists of forbidden sets with proof that every nonzero error includes one. Then use $`p_*^{|E|}`$ per set in the union bound. Higher-order effects as in [the interaction example](interaction.md) are accounted for because the conservative pair test flags **potential** interaction, without assuming that some pair already fails. A single helper can be much cheaper there than paying for all marked pairs. Formula (3) remains available even when (4) is weak.

## 5. What failure at minima would require

Take a minimum graph of size $`M=G(m)`$ at a putative strict record low tending to zero for $`f(m)=m^3/\log_2^2(2m)`$. The [brief](../../../../SPRINT.md#the-test-at-a-hard-length) forces for **every** sublist and exact correction by (2) or (3)

```math
 r\gt Q(J)-M(1-f(m-k)/f(m))
    \ \ge\ Q(J)-3kM/m .                                     \qquad (6)
```

The last subtrahend is $`o(m^2/\log m)`$. In particular some sublist has the following property. It would save $`\Omega(m^2/\log m)`$ without exceptions, and **any** repair returning the correct scalar with the stated charge must cost at least $`(1-o(1))Q(J)`$. This says nothing about the magnitude of an individual coefficient. In the sampling experiment any valid family of repairs has expected cost at least $`L/8-o(L)`$. Consequently every block decomposition with explicit upper bounds as above violates (5) at these records. This is a necessary nonlinear interaction cost under the record hypothesis. No lower bound for every uncorrected architecture is inferred.

For the converse it suffices to prove (5), or find actual mean correction cost at most $`L/16`$, for **one** spanning list, bin of the guaranteed size and minimum at each such record. This would prove the near-cubic rate. A bin with $`L=\Omega(m^2)`$ under the same cost bound would suffice for $`\Omega(m^3/\log m)`$. Cubic at logarithmic $k$ would follow with $`L=\Omega(m^2\log m)`$. The opening coverage alone does not give either larger bin.

For every fixed integer $`A\ge4`$ use the same construction at records for $`m^A`$. If a polynomial-size list touches a fixed positive fraction of $M$ and the same mean repair bound holds in a largest bin, the resulting $`\Omega(M/\log m)`$ loss beats $`AkM/m`$ eventually, with constants allowed to depend on $A$. This implication only needs $`k=O(\log m)`$. A single bin of size $`\Omega(M)`$ and the same mean bound at **every** large minimum, without a polynomial promise, would give a fixed fractional deletion. All cases pay for one graph, independent of the child price.

**First gap.** Neither actual drift nor the cost after the signed cancellations in (3) is bounded on minima here. In particular a few probes can affect many earlier functions in common. Full nonlinear replay may then consume the entire saving. Conversely the [near-minimum example](guard.md) gives very large minority effects removable by one local identity, so charging those effects directly does not prove that this obstruction occurs. The degree and fractional tests also need sufficient exposure of the physical graph. The unrestricted rate stays **Open**, separately for $G$ and $V$. The signed scalar recombination supplies no free combination of two unrelated lift fibers.

## Verification

[Mixture.lean](Mixture.lean) proves the error identity, the one-change case, the probability constant from the two-term union estimate and the gate-level secant subtraction. Lean 4.19.0 reports `propext`, `Classical.choice` and `Quot.sound`. [mixture.py](mixture.py) checks 136 multiplicity cases, 5,460 common-input status lists and 1,500 small signed graphs, including 5,491 instances of clashing strict signs. It compares the scalar discrepancy with the actual backward signed sum using rational secants. It also verifies which labels can be left uncorrected by the pair rule in these tests. The artificial graphs test arithmetic, without a target correctness assumption. Coverage, graph-level induction, auxiliary pricing and asymptotic implications are by hand.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-minority
python3 -B "$d/mixture.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Mixture.lean")
node graph/github_math.cjs "$d/mixture.md"
```
