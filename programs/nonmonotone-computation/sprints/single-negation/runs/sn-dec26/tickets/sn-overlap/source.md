# Polynomial positive decisions can require large proof covers after any redesign

**Claim.** There are total increasing bits $f$ on $N$ inputs, each with a one-NOT source and an exact producer of its one cofactor $B$, for which the following hold.

* Source size $s$, producer size $b$, total one-hole rectangle count $R$ for the supplied language and even positive decision size $`S_0(f)`$ are all $`O(N^{3/2})`$. The supplied language uses at most one rectangle per physical node and satisfies $`A\lor J_K=f`$, where $A$ is the zero cofactor.
* For **every** positive producer of $B$ with a language depending only on support and having $`J_L=f`$, either the number of gates or the number of rectangles at a single gate is $`N^{\Omega(\sqrt N)}`$ along these lengths.

In particular adding $`S_0(f)`$ to the old price cannot make the proposed polynomial conversion valid.

## Model

Charge each physical binary AND or OR and each unary NOT once, with free wires, constants, inputs and fan-out. Allow nonuniformity, arbitrary depth and repeated children. A proof takes one tagged child of an OR and both ordered children of an AND. Repeated occurrences make their choices independently. One has an empty proof, zero none. The support is the set of distinct raw labels at the leaves. It enables this proof on every input containing the support. A positive gate is true exactly when it has an enabled proof, by induction.

A language accepts complete proofs. It is support-only if two proofs with identical supports have identical answers even across different branches. Its enabled bit $`J_L`$ is one when at least one accepted proof is enabled. At each physical gate or leaf the rows are subproofs, the columns are complete contexts with one occurrence left open there, and an entry is the language answer after filling that hole. Cover the ones by all-one rectangles, allowing arbitrary row and column sets. The total price sums the counts over all nodes. These are the [preceding conventions](https://github.com/amcnamara/research-complexity/blob/27bef279a511d7d6216bec098340791024b7ec40/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-change-language/construction.md#model-and-parameters).

## A producer with many prescribed pure inputs

Let $t$ range over large primes. Use $`n=12t`$ positions, $`k=6t`$ and $`q=2^\ell`$ the smallest power of two at least $n$. At each position $i$ give each symbol $`a\in\mathbb F_q`$ its own raw bit $`x_{i,a}`$. Fix a vector basis identifying the symbols with binary strings of length $`\ell`$. Include two selector bits $`u_0,u_1`$. Thus $`N=nq+2=\Theta(t^2)`$. There is no input promise.

Use the following tests on the data bits.

* $D$ means every position has a present symbol. $C$ means some position has at least two distinct present symbols. With $D$ true and $C$ false the input is a **pure word**.
* Fix distinct field points $`\alpha_1,\ldots,\alpha_n`$. Call the evaluation vectors of all polynomials of degree below $k$ **codewords**. Any $k$ coordinates determine the polynomial and all $`q^k`$ assignments there occur. This follows by interpolation.
* Take a positive circuit $P$ agreeing with codeword membership on pure words. Put $`B_0=D\land(C\lor P)`$. Thus on pure words $`B_0`$ recognizes exactly the codewords. All occupied inputs with a collision pass.

Give the unordered pair of distinct symbols $a,b$ color $`\langle a,b\rangle`$, their binary inner product modulo two. Let $F$ require a choice of $t$ distinct positions and a pair of distinct present symbols at each, with odd sum of their colors. This is an increasing bit. On an occupied input with exactly $t$ double positions and singletons elsewhere, all pairs are forced. On fewer than $t$ double positions with the rest singletons, $F$ is false.

## The source and the supplied language

Set

```math
\begin{aligned}
 B&=B_0\land(u_0\lor u_1), & G&=u_0,\\[0pt]
 H(x,z)&=B\land(F\lor(u_0\land u_1)\lor z),&
 A&=B\land(F\lor(u_0\land u_1)),\\[0pt]
 H(x,1)&=B,& f=H(x,\neg G)&=B\land(F\lor u_1).
\end{aligned}
```

Here $x$ denotes the whole input. The last identity follows by examining the selectors. It proves monotonicity and gives a positive decision. On a pure codeword, selector $`(0,1)`$ defeats the zero pin and $`(1,0)`$ defeats the one pin. The source uses one paid NOT on a single raw bit.

Supply a producer $Q$ consisting of $`B_0`$ joined by an AND to the selector OR, with no selector reads inside $`B_0`$. Let $K$ accept a proof when its support contains $`u_1`$. Each proof selects just one selector, so this is also the guard-zero rule on $Q$. Its enabled bit is $`B_0\land u_1`$ and $`A\lor J_K=f`$ everywhere. Inside $`B_0`$ a column already fixes acceptance. At the selector OR and the final AND a row fixes it. Leaves have one row. Thus one rectangle per node suffices, independent of all data sharing.

## Physical costs

Use balanced ORs and a running test for a second present symbol for $D,C$. For $P$, on pure inputs obtain both bit values and their complements by ORs of the corresponding symbol labels. Use the first $k$ values to predict the rest by the fixed interpolation matrix. Multiplication by a fixed field element is a binary linear map on $`\ell`$ bits. All predictions and comparisons use $`O(n^2\ell^2)`$ Boolean gates. Implement both rails of every Boolean gate by De Morgan's rules with negation only swapping rails. This yields a positive circuit of size $`O(nq\ell+n^2\ell^2)`$. Its behavior off pure words is immaterial to $`B_0`$.

For $F$, at each position OR the pair products separately for the two colors. This costs $`O(nq^2)`$ gates. After each position record whether one can choose $j$ positions of each resulting parity, for $`0\le j\le t`$. Initialize only count zero and even parity to true. Either skip the next position or AND a previous count $`j-1`$ and parity with a pair test of the needed color there, and OR the options. This costs $`O(nt)`$ gates and computes $F$ on every input, including larger sets of symbols. The desired state is count $t$ and odd parity. All displayed components and their ancestors fit the claimed size. Only $`H(x,\neg G)`$ requires a NOT.

## Where acceptance is compulsory

Use selector $`(1,0)`$ throughout the [cut argument](cut.md). On the occupied inputs with only singletons and doubles and at most $t$ doubles, the target is true precisely at $t$ doubles with odd color sum. Each of these true inputs is **minimal for truth of the target**. Deleting a singleton or the selector loses occupancy or selection. Deleting either member of a pair leaves fewer than $t$ doubles.

If $`J_L=f`$, any accepted proof has a true support by testing at that support. At a minimal true input some accepted proof must be enabled and its support must be the entire input. Consequently **every** complete proof having that support is accepted by a support-only language. At a false input every proof with that support is rejected. The next step forces a large matrix of these two kinds of supports in every small producer, regardless of which proofs were intended to witness truth.
