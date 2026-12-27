# From simultaneous changes to one positive circuit on a face

**Supervisor synthesis at the admission cutoff · sn-dec26.** The [triple comparison](../tickets/sn-three-at-once/result.md) leaves a gap between inverse-square and inverse-linear advantage. The size of the tested set changes the question. For any schedule with $`N^\delta\le k(N)\le N`$ eventually, for fixed $`0\lt\delta\le1`$, either of the following universal statements is equivalent to polynomial deletion of the last NOT.

1. At every sufficiently large length, every source has a positive vector law with polynomial mean price and a fixed inverse-polynomial pointwise advantage over half for each simultaneous test of $`k(N)`$ positions.
2. The advantage is merely strictly positive at each test, and both support and maximum price are polynomial. Real probabilities are allowed.

The polynomials are uniform in $`N+B+1`$. Use one law per source chosen before the test and word. In fact, the sufficiency proof works even with separate laws for each specified test and each setting of the other positions, as long as the law is fixed before the remaining word. This quantifier matters for comparison with [the single law on smaller sets](ordered-sets.md).

## One face

Take one increasing bit $`f(x)=H(x,\neg G(x))`$ on the entire $N$-cube with positive continuation and guard. Count the joint $B$ binary AND and OR gates once, plus one shared NOT. Let $h,g$ be the costs of the continuation and guard separately. Inputs, constants, depth, wires and fan-out are free. Allow arbitrary nonuniform redesign. Write $`A=H(\cdot,0)`$ and $`D=H(\cdot,1)`$. A pivot has $`A=0,D=1`$.

Choose a set $E$ of $k$ coordinates and fix its complement to a word $a$. Write $`(z,a)`$ in the resulting coordinate order. For a positive vector $T$ evaluated on that original word, replace all bits in $E$ at once by the complements of their signals. The test succeeds at a pivot if the guard is unchanged. Put $`G_a(z)=G(z,a)`$ and dualize a positive circuit by swapping AND with OR and interchanging constants. The dual satisfies $`G_a^*(v)=\neg G_a(\bar v)`$. The following single positive output costs at most the joint draw price plus $g$.

```math
R_{T,a}(z)=G_a^*(T_E(z,a))=\neg G\big(\overline{T_E(z,a)},a\big).
\qquad (1)
```

At a pivot its agreement with $`f(z,a)`$ is **exactly** test success. Freezing just the untested positions in the guard removes every raw literal of the wrong sign. On a general word with a variable exterior, those literals are the obstruction to using (1) directly.

Let $`L_{E,a}`$ bound the positive price of the exact restricted function. Two options give

```math
\begin{aligned}
L_{E,a}&\le h+2J(u+g)+J(J+1),
& J&=\left\lceil(k+1)/\gamma^2\right\rceil,\\[0pt]
L_{E,a}&\le h+t(V+g)+O(t^2\log^3(2t)).
\end{aligned}
\qquad (2)
```

* For mean draw cost $u$ and success at least $`1/2+\gamma`$, sample $J$ independent draws. The [same majority bound as for triples](../tickets/sn-three-at-once/transfer.md#predicting-on-the-seed) gives failure probability at most $`2^k e^{-2J\gamma^2}\lt1/2`$ anywhere on the pivotal face. Markov bounds the probability of exceeding twice the aggregate expected gate price by one half. Fix a successful list within cost. Positive prefix counting computes strict majority using at most $`J(J+1)`$ gates.
* For $t$ atoms of maximum price $V$ with strict success above half, take the positive weighted threshold of the $t$ outputs (1) at strict half. [The finite comparison](../tickets/sn-real-support/threshold.md) applies with that threshold. Separating the finitely many rejecting and accepting sums gives nonnegative integer weights of bit length $`O(t\log(2t))`$. Sorting columns with unary carries implements the stated gate bound. This uses no real gate or rounding of the probabilities.

In either case feed the resulting bit to every use of the complemented wire in the restricted continuation. At a nonpivot either reply works. These arguments use no independence among coordinates of a single draw.

## Paying for a cover of just one boundary

Let $W$ consist of minimal true words with $`A=0`$. Let $U$ consist of maximal false words with $`D=1`$. Both sets consist of pivots. Suppose a list of $r$ faces, possibly with different tested coordinates, covers **either** $W$ or $U$. Each face has its own decision $`F_{E,a}(x_E)=f(x_E,a)`$ from (2). Then

```math
S_0(f)\le h+\sum_{(E,a)}\big(L_{E,a}+N-|E|+2\big).
\qquad (3)
```

For a cover of $W$, start with $A$ and OR in every term

```math
F_{E,a}(x_E)\land\bigwedge_{i\notin E,\ a_i=1}x_i .
```

A true term gives a true smaller word. Every minimal true word passes $A$ or one term, so monotonicity gives all true words. For a cover of $U$, start with $D$ and AND in every clause

```math
F_{E,a}(x_E)\lor\bigvee_{i\notin E,\ a_i=0}x_i .
```

A false clause gives a false larger word. Every maximal false word fails $D$ or one clause. Both constructions price the mask, the local circuit and the combination, without enumerating a proof of minimality at evaluation time.

For a single fixed tested set all $`2^{N-k}`$ faces suffice. Thus even a law on **one** chosen set suffices when $`N-k=O(\log(N+B+1))`$ and the prices in (2) are polynomial. There is no selection cost for the set or list in this nonuniform model.

## Padding and the two limits of the argument

Given an $n$-bit seed and a schedule in the opening claim, choose $`N=\max\{N_0,\lceil n^{1/\delta}\rceil\}`$ for a fixed sufficiently large $`N_0`$. Append $`N-n`$ inputs and AND them into the answer using at most $N$ more gates, leaving the guard intact. The enlarged output is increasing everywhere. Choose one tested set containing all original inputs. Fix all added inputs to one in the **original** word. The remaining tested positions may also change in the image, but the guard ignores them. Equivalently, use (2) on the entire tested face and then set the added tested wires to one. The cost is polynomial in the original $`n+B+1`$. Conversely broadcasting a positive exact answer works perfectly on every tested set. At a low pivot it makes only deletions and at a high pivot only insertions.

**Price control.** With only strict advantage and mean cost, mix the two constant broadcasts fairly and give an arbitrarily small positive share instead to a perfect broadcast. A finite positive circuit always exists, so that share can keep the mean at most one. With only strict advantage and maximum cost, let $s$ be the number of minimal true words for a nonconstant answer. Give the constant-one broadcast weight $`(s-1)/(2s-1)`$ and each minimal conjunction broadcast weight $`1/(2s-1)`$. The correct answer is broadcast with probability at least $`s/(2s-1)`$ at every word. Each costs at most $N$ gates, but $s$ can be exponential. These are the [rare and minterm controls](../tickets/sn-real-support/controls.md) applied to any set size.

**Cover control.** A cheap answer can have both boundaries too large for (3) to give a polynomial guarantee using small faces. With $m$ data bits, two controls $u,w$, $`j=\lfloor m/2\rfloor`$ for $`m\ge2`$ and $`P_i=[|x|\ge i]`$, take

```math
\begin{aligned}
A&=uw\lor (u\lor w)P_{j+1},&
D&=uw\lor (u\lor w)P_j,\\[0pt]
G&=w\lor uP_{j+1},&
H(x,u,w,z)&=A\lor Dz .
\end{aligned}
```

Juxtaposition means AND. The answer is $`uw\lor uP_j\lor wP_{j+1}`$, positive at quadratic price by prefix counts. For every data word of weight $j$, controls $`(1,0)`$ give a minimal true pivot and $`(0,1)`$ a maximal false pivot. A face of dimension at most $k$ has at most $`2^k`$ words. Either boundary therefore requires at least $`\binom mj/2^k`$ faces even allowing different coordinate choices. This grows exponentially for $`k\le m/2`$. The answer itself gives perfect broadcasts. The control limits this assembly step alone.

**Checks and scope.** [tested_faces.py](tested_faces.py) checks both boundary assemblies on all 2,288 increasing three-bit sources given by positive cofactor and guard truth tables. It tests all pairs of positive signals for each two-coordinate face and guard, then two aggregations, including a nearly tied integer threshold. It checks 35,052 admissible local decisions and the control through ten data bits. The general argument is by hand. No independent verdict or priority claim. The fixed triple case cannot use the polynomial padding step, and the universal laws at growing size remain unproved.
