# One deletion can make the signed list superpolynomial while the decision stays linear

**TRANSFER · [reuse](../../../../../../OBLIGATIONS.md) · candidate.** Fix any constant $`0\lt\epsilon\lt1`$. Two exposed bits suffice for a separation between one and zero NOTs **in the auxiliary circuit of the signed proof**. On the very same total increasing target the minimum Boolean gate count is identical at the two budgets. All signs, helper computations and wires can change. In particular a proof comparing the right quantities at adjacent budgets can still give the wrong conclusion about decision size.

Use the [model and two total bits](exact.md#model). [Checks and extensions](checks.md) include the variant that permits cancellation on false inputs and local gate tests. Every column must force the decision from its raw literals alone. Only the total sum on the graph of a common helper map must have pointwise error at most $`\epsilon`$. The coefficients are unrestricted reals. Count merged support $T$ and absolute mass $M$ separately. Upper bounds attain both simultaneously. The results apply to deterministic signed lists. The sampling below fixes one list before receiving the input.

## Tradeoff

For sufficiently large $d$, integer $`j\ge1`$ and binary logarithms write

```math
H=\log_2 d,\qquad W_j(d)=H\left(\frac{d}{H^2}\right)^{1/(2j)}.
```

Consider $`B_d`$, the OR of $d$ disjoint pairs of inputs, each pair tested by AND. Let $g$ denote the number of helper bits and $r$ the number of NOTs available in their joint DAG. Take $`C=T`$ or $`C=M`$.

* **Lower bound.** With $`L=(g+1)2^r`$, every list satisfies $`\log_2(1+C)=\Omega_\epsilon(W_L(d))`$, even with unbounded helper gate count. This also holds for the independent-arc bit $`U_n`$ at $`d=\lfloor n/3\rfloor^2`$ by its constant restriction. One can replace $L$ by any upper bound on one plus the number of changes of helper word along every increasing chain.
* **Upper bound.** For any integer $`0\le u\le\min\{g,r\}`$ put $`K=2^u(g-u+1)`$. A polynomial-size helper circuit achieves $`\log_2(1+C)=O_\epsilon(W_K(d))`$. The same upper bound holds for every OR of $d$ explicitly given nonempty positive terms, with gate cost polynomial in their total length. This identifies the worst cost up to constants in the logarithm for these DNFs at zero NOTs.
* **Sharp case.** For $`r=0`$ the two estimates coincide up to constants depending only on $`\epsilon`$, uniformly in $g$. Polynomial cost for either resource is possible exactly when $`g+1=\Omega(\log d)`$ along the family. This is a different threshold from the [exact case](exact.md#matching-costs-and-the-number-of-exposed-bits). With one exposed positive bit the logarithm of each optimum has order $`d^{1/4}\sqrt{\log d}`$.
* **No exposed bits.** Even arbitrary raw literal cubes with no certification requirement need $`\log_2(1+C)=\Omega_\epsilon(\sqrt d)`$ for pointwise approximation of the decision on the **whole** cube at fixed $`\epsilon\lt1/2`$. At $`1/2`$ the constant half is enough in that relaxed model.

## The tree test

Put $`\delta=1-\epsilon`$. We can assume $`d\ge16`$. Set

```math
\begin{aligned}
A&=\log_2\!\left(8d(1+C)/\delta\right),\qquad P_0=1,\\[0pt]
D_i&=\left\lfloor\frac{A}{\log_2(2P_i)}\right\rfloor,\qquad
k_i=2+\left\lceil 32D_i^2/\delta\right\rceil,\qquad
P_{i+1}=P_i k_i .
\end{aligned} \qquad (5)
```

**Claim.** $`P_L\gt d/4`$. To prove it, suppose that $`P_L\le d/4`$. Use a rooted tree of depth $L$ with $`k_i`$ children at each node of depth $`i\lt L`$. The number of nodes at that depth is $`P_i`$.

**One restriction for the tree.** Assign distinct pair indices to the $`P_L`$ leaves by a uniform injection. Independently choose $`(0,1)`$ or $`(1,0)`$ fairly for every pair as its base state. Activating a leaf changes its pair to $`(1,1)`$. Thus any nonempty set of leaves makes the decision true, and the empty set makes it false. Compare nodes by the inputs activating just their descendant leaves. A child input is below its parent input.

At a node at depth $i$, leave its leaves variable and all other pairs at base. A column survives if its raw test is consistent there. Write $v$ for the number of its free leaf variables. The node has a uniform set of $`P_L/P_i`$ indices. As in [the weighted restriction](exact.md#a-restriction-that-prices-all-slices-at-once), the expected contribution per touched pair conditional on index membership is bounded by $`1/2+2P_i I`$, including a factor $`2P_i`$ for a free variable. Expand the product and use sampling without replacement. The expected survival weight $`(2P_i)^v`$ including zeros for dead columns is at most

```math
(1/2+2P_i P_L/(P_i d))^{\#\text{ touched pairs}}\le 1 .
```

Apply this to each original term with weight one for support or $`|c|`$ for mass. There are fewer than $`2P_L`$ nodes, so one embedding has total weighted cost over the entire tree at most $`2dC`$. This choice precedes the descent and ignores all code tests. In particular the node bounds hold also when an adversary chooses which child to visit.

**A drop at every step.** Use the [rank](exact.md#why-a-helper-word-must-recur-on-a-whole-interval) with values from zero to $`L-1`$. Suppose some internal node has no child of smaller rank. Every nonempty union of whole child groups lies between a child and the node. It therefore has the node's helper word $y$. Freeze that word. After discarding terms of width $`v\gt D_i`$ the lost support count or absolute mass is at most

```math
2dC/(2P_i)^{D_i+1}\lt\delta/4 .
```

For the support argument there is no such surviving term at all. This step permits arbitrarily large coefficients. For the mass argument the loss is a uniform bound on evaluation error. Identify the variables in each child group to one bit. A surviving term is a polynomial of degree at most $`D_i`$ on the $`k_i`$ child bits, even if some literals repeat. Their truncated signed sum is exactly zero at the origin by raw certification and takes values between $`3\delta/4`$ and two on every nonzero input.

For completeness, average that polynomial on layers to obtain $p$ of degree at most $`D_i`$. A squarefree monomial in $a$ variables has average $`\binom ta/\binom{k_i}a`$ at weight $t$. Write $`B=\max_{[0,k_i]}|p|`$. The [Markov inequality on an interval](https://web.vu.lt/mif/s.jukna/boolean/Nisan-Szegedy.pdf#page=8) gives $`\max|p'|\le2D_i^2 B/k_i`$. The nearest integer is within one half, hence $`B\le2+D_i^2 B/k_i`$ and $`B\le4`$. Now $`\max|p'|\le8D_i^2/k_i\le\delta/4`$, impossible between zero and one. Thus a child of smaller rank exists. Descent through $L$ steps requires $`L+1`$ ranks. This proves the claim.

**Reading the bound.** The factors $`k_i`$ are nonincreasing, so $`\log_2 P_i\ge(i/L)\log_2 P_L`$. For $`1\le i\lt L`$ this exceeds $`iH/(2L)`$. Thus for a constant $`c_\epsilon`$ we have $`k_0\le c_\epsilon A^2`$ and $`k_i\le c_\epsilon(AL/(iH))^2`$ for $`i\ge1`$ up to $`L-1`$. Consequently

```math
d/4\lt P_L
\le c_\epsilon^L\frac{A^{2L}}{H^{2(L-1)}}
\left(\frac{L^{L-1}}{(L-1)!}\right)^2
\le (c_\epsilon e^2)^L\frac{A^{2L}}{H^{2(L-1)}} .
```

Use the exponential series for the last inequality. Taking roots gives $`A=\Omega_\epsilon(W_L(d))`$. Private inputs already force $`C\ge\delta d`$, so $`A=O_\epsilon(\log_2(1+C))`$. This proves the lower bound, including for growing $L$.

**Uncertified raw sums.** With no helper, set $`\delta=1-2\epsilon`$ in (5). The same root argument gives $`p(1)-p(0)\ge\delta/2`$ after truncation, using the full-cube error at zero as well. All integer values still have magnitude at most two. The contradiction gives $`A=\Omega_\epsilon(\sqrt d)`$ for $`L=1`$. Subtracting the additive $`O_\epsilon(\log d)`$ now suffices without private inputs. When a helper is available and certification is dropped, a single helper can compute $`B_d`$ itself. The fixed-word origin value was essential.

## The matching construction for positive helpers

Let $t$ be the number of true terms out of $d$. We first explain the list for one bin of positive counts in a real interval $`[a,b]\subseteq[1,d]`$. Use the Chebyshev polynomial $`T_m`$ of the first kind and

```math
p(t)=1-\frac{T_m(1+(a-t)/b)}{T_m(1+a/b)},\qquad
m=\left\lceil\sqrt{\frac{2b}{a\epsilon}}\right\rceil .
```

There is no constant term. On the interval the numerator has magnitude at most one. The denominator is at least $`1+m^2 a/b`$, by writing $`1+a/b=\cosh v`$ and using the series for $`\cosh(mv)`$. Thus $`|p(t)-1|\le\epsilon/2`$ there. In $`t/d`$ the sum of absolute coefficients is at most $`1+(7d/b)^m`$. Indeed the affine argument has coefficient sum at most $`3d/b`$ and the recurrence $`T_{j+1}=2X T_j-T_{j-1}`$ gives the bound by induction. Every positive power of $`t/d`$ expands as an average of products of raw witnesses with replacement. Repetitions collapse and every product still certifies the output. This expansion bounds mass regardless of the number of formal terms.

Use $`J=\min(K,\lceil H\rceil)`$ bins and $`\alpha=(d/H^2)^{1/J}`$. Endpoints are

```math
1,\ \alpha,\ \alpha^2,\ \ldots,\ \alpha^{J-1},\ d .
```

Assign boundary integers once, for example to the later bin, and omit empty bins. When $`J=1`$ use $`[1,d]`$. In the first $`J-1`$ bins the degree is $`O_\epsilon(\sqrt\alpha)`$ and the logarithm of the mass bound is $`O_\epsilon(H\sqrt\alpha)`$. The last bin has ratio $`\alpha H^2`$ but $`d/b=1`$, giving the same log bound. Also $`H\sqrt\alpha=W_J(d)=O(W_K(d))`$ including when $`K\gt\lceil H\rceil`$. Summing over at most $`\lceil H\rceil`$ bins preserves this order.

A positive count table takes $`O(d^2)`$ binary gates beyond the input terms. Use the recursion for at least $j$ successes in the first $i$ terms by OR of the old test with the current term AND the old test at $`j-1`$. The bin index is increasing, so its thresholds are among these tests. Assign count zero to the first index. Use the [binary phases and unary offsets](exact.md#matching-costs-and-the-number-of-exposed-bits) on the ordered bins, with at most $u$ shared NOTs. Unused bits may be omitted. For clarity, if $`g\ge J-1`$ just use positive thresholds. Otherwise $`g\le J`$ so the phase circuit also has polynomial size. Gate each column by its full code. At any true input only its own bin applies. No approximation is required of other bins there.

**Simultaneous support bound.** Let $V$ be the expanded mass before merging. Sample columns independently proportional to their absolute coefficients, using the column times its sign and $V$ as one observation. With $`O_\epsilon((d+1)V^2+1)`$ samples there is a fixed empirical average within $`\epsilon/2`$ of the constructed sum for all $`2^d`$ patterns of term outcomes. The code is a function of this pattern. The two tails at one pattern total at most $`2\exp(-s\epsilon^2/(8V^2))`$ for $s$ samples, by the [bounded-sample argument](https://github.com/amcnamara/research-complexity/blob/20926929dff9a393ce9ec9da667c78fc191627a7/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-outputs/labels.md#mass-to-support-with-no-increase-in-final-error). Apply the union bound. The empirical mass is at most $V$ and its support is at most the sample count. Merge and keep this single nonuniform list. Actual evaluation uses no coins.

## A polynomial source and a superpolynomial target in the proof model

For every sufficiently large raw length $N$ take $`d=\lfloor(\log_2 N)^7\rfloor`$ and

```math
f_N=B_d\land\bigwedge_{j=1}^{N-2d} z_j .
```

Use a conjunction at the finitely many lengths where the construction does not fit. Every coordinate is essential. One read-once positive formula computes the bit, so $`S_1(f_N)=S_0(f_N)=N-1`$. Give the signed proof at most two exposed bits.

* With one NOT the helper has four bins. If $`b_i`$ tests that the zero-based index is at least $i$, expose $`b_2`$ and $`b_3\lor(b_1\land\neg b_2)`$. Attach all extra positive literals to each term. The list and its two costs are bounded by $`2^{O_\epsilon(W_4(d))}=N^{o(1)}`$, with polynomial total gate and literal cost. Here $`W_4(d)=O((\log N)^{7/8}(\log\log N)^{3/4})`$.
* With zero NOTs set the extra coordinates to one. A positive helper remains positive. Every representation has $`\log_2(1+C)=\Omega_\epsilon(W_3(d))`$ for **each** cost, with $`W_3(d)=\Omega((\log N)^{7/6})`$. Both costs exceed every fixed power of $N$ eventually. This allows all redesigns in the specified model. At zero error, (2) already rules out a polynomial source list with these fixed helper budgets.

For any fixed $`q\ge1`$ take $`g=2q`$, $`L=(g+1)2^{q-1}`$ and $`K=(g-q+1)2^q\gt L`$. Replace seven by any fixed power strictly between $`2L`$ and $`2K`$. The same conclusions hold at $q$ versus $`q-1`$ NOTs in the helper circuit. In all cases the decision remains positive.

**Direct tournament version.** To keep the witnesses of the tournament lift, use four exposed bits and $`U_n`$ on $`n=\lfloor(\log_2 N)^{31/6}\rfloor`$ vertices, again AND with all spare bits. A one-NOT helper gives eight bins on $`s=\Theta(n^3)`$ term outcomes. The upper log cost $`O_\epsilon(W_8(s))`$ is $`o(\log N)`$ since $`(31/6)(3/16)=31/32\lt1`$. A zero-NOT helper has five ranks, giving lower log cost $`\Omega_\epsilon(W_5(\lfloor n/3\rfloor^2))=\omega(\log N)`$ since $`(31/6)(2/10)=31/30\gt1`$. The decision still has a positive formula of size $`O(N)`$. The upper bound here counts all stars and triangles, while the lower bound uses a restriction with a quadratic number of pairs.

## Why extra shared signals change the conclusion

For **any** target in the model, delete the last NOT from a helper DAG with $s$ gates, $g$ output bits and $`r\ge1`$ NOTs. Expose its input $G$ and both versions of the $g$ bits with that NOT's output pinned to zero or one. Share the upstream computation. Duplicate each downstream gate at most once. This uses at most $`2s`$ gates, $`r-1`$ NOTs and $`2g+1`$ visible bits. Duplicate each column, testing $G$ and the appropriate bank of helper bits. At any input exactly the correct bank contributes. This preserves pointwise error and increases each list cost by at most a factor of two. Negative literals of exposed bits are legal in the list. That decoding privilege does not produce a positive decision circuit.

Thus an adjacent jump is real in the fixed-interface signed proof model and disappears when this increase in the interface is allowed. A transfer to decision size would need, in particular, a reason every cheap smaller-budget circuit yields cheap lists under the original fixed exposure cap. Both examples disprove that implication. They leave the unrestricted circuit comparison open.
