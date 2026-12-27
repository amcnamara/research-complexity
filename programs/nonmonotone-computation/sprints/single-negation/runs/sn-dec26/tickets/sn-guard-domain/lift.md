# Exact realization at guard zero prices positive decision

**Transfer theorem.** Given any increasing one-NOT source $f$ with $n$ used inputs, there is another increasing one-NOT source $F$ with the properties below. The construction is nonuniform. It transforms instances for testing a universal assertion. Each proposed redesign must use only the inputs of the instance it is given.

Write $`f=H(x,\neg G(x))`$, with positive $H,G$, and put $`A=H(x,0)`$, $`B=H(x,1)`$. Write $`S_0(f)`$ for minimum positive decision size. Count physical binary AND and OR gates and unary NOTs once, including all ancestors. Raw inputs, constants, wires, depth and sharing are free. Use exact answers on the whole cube.

* If the source has size $s$, the new source has size $`O(s+E)`$ where $`E=(n+1)\log^5(n+2)`$. Its raw input count is $`O((n+1)\log(n+2))`$.
* Given an exact producer of $B$ with $b$ gates and a support-only language $K$ with $`A\lor J_K=f`$ and total rectangle count $R$, the lifted instance has the same kind of witness, with $`\widehat b\le b+O(E)`$ and $`\widehat R\le R+O(E)`$.
* Let a new positive producer $Q$ with $g$ gates agree with the one cofactor of $F$ wherever its guard vanishes. Give it **any** support-only language $L$ with $`J_L=F`$ and let $r$ be the **maximum** number of rectangles needed at any one physical node. Then

```math
 S_0(f)\ \le\ \max\{g,r\}. \qquad (1)
```

The [extraction proof](extract.md) gives more. At small prices almost every restriction in a specified collection turns the producer itself into a positive circuit for $f$. It uses the producer's errors on guard-high inputs. Full agreement there is never assumed.

## Proof and price conventions

An OR proof picks one tagged child, an AND proof uses both in order. Repeated uses may choose independently. A one leaf uses no label and zero has no proof. The support is the set of distinct raw labels used. A proof is enabled on every input containing this set. A positive producer is true precisely on inputs enabling a proof. A support-only language gives identical answers to all complete proofs with identical supports. $`J_K`$ tests for some enabled accepted proof.

At each physical node take all subproofs as rows and all complete contexts with one hole there as columns, over every occurrence. Membership after filling gives the matrix. All-one rectangles with arbitrary sides must cover its ones. Include leaves in the total. This is the [preceding model](https://github.com/amcnamara/research-complexity/blob/54b4e8525fda1ce5e7d4d20fcfc61798b007e0d0/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-overlap/source.md#model). Prime rows, prime columns and product repairs are not charged.

Retain the distinct raw inputs in the source output cone. The wire count gives $`n\le s+1`$. Any further variables used by the supplied producer can be set to zero. Retain its remaining proofs and restrict the old covers. A zero leaf cannot be used, so no new proof is introduced. The target on all original coordinates is recovered by ignoring the discarded ones. Constant targets satisfy the decision comparison immediately.

## An auxiliary bank of symbols

Choose an integer $`m\ge\max(n,3)`$ with $`m=O((n+1)\log(n+2))`$ and distinct odd primes

```math
 2m\ge t_0\gt t_1\gt\cdots\gt t_n\ge m.
```

This is possible by the [prime number theorem](https://dlmf.nist.gov/27.12), since $`\pi(2m)-\pi(m)\sim m/\log m`$. Increase the constant for finitely many small $n$.

Put $`q=2^{256}`$ and take $`32m`$ positions. Each position has $q$ **separate input bits** for its possible symbols. Write $y$ for this bank. A pure word selects exactly one symbol per position. Use a code of $`q^{16m}`$ pure words with the two properties below.

1. Agreement outside any set of at most $`12m`$ positions implies equality of codewords.
2. Every assignment on $`a\le12m`$ positions extends to exactly $`q^{16m-a}`$ codewords.

Use the [fixed alphabet construction](https://github.com/amcnamara/research-complexity/blob/54b4e8525fda1ce5e7d4d20fcfc61798b007e0d0/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-overlap/fixed.md#two-properties-of-the-pure-words) with its length parameter equal to $`2m`$. That part and its membership circuit work for every integer parameter. For clarity, take the binary graph of a square Toeplitz matrix on $`16m\cdot256`$ bits. For any fixed nonzero vector a random such matrix sends it to a uniform vector by exposing one fresh diagonal bit per row. The transpose has the same law. The probability of a nonzero vector supported on at most $`12m`$ symbols in the graph or its orthogonal complement is at most $`2^{1+32m}q^{-4m}\lt1`$. Fix a matrix avoiding both events. Differences prove the first property and surjectivity of the projections proves the second, since a missing dimension would supply a nonzero dual vector supported there.

Let $P(y)$ require occupancy of every position and either a collision (two distinct symbols at one position) or membership in the code. This has a positive circuit of size $`O(m\log^4 m)`$. On pure words obtain both rails of the symbol bits and check the Toeplitz product by the [binary circuit construction](https://github.com/amcnamara/research-complexity/blob/54b4e8525fda1ce5e7d4d20fcfc61798b007e0d0/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-overlap/fixed.md#the-original-price). Behavior of this check off pure words is immaterial. Dense multiplication instead gives a self-contained quadratic alternative by computing each bit as a sum modulo two and storing both rails.

## A separate threshold for each old support size

Give an unordered pair of distinct symbols its binary inner product modulo two as color. Write $`D_t(y)`$ for existence of a choice of pairs at $t$ different positions with odd total color. Define the positive test

```math
 W(x,y)=\bigvee_{j=0}^{n}\big([|x|\ge j]\land D_{t_j}(y)\big). \qquad (2)
```

At weight $j$ all available thresholds are at least $`t_j`$. On a word with exactly $`t_j`$ double positions and singletons elsewhere, (2) is true precisely for odd total color of the forced pairs. Deleting one old input bit makes the least available threshold strictly larger. Deleting a member of a pair leaves too few doubles. These statements only concern such words and their subsets.

All the thresholds share a small circuit. Let $a,b,c$ count positions offering an odd pair, an even pair, and either kind, respectively. Evaluate the three availability bits separately at each position by ORs of pair products, using $`O(mq^2)`$ gates. The alphabet size is constant. For odd $t$ the exact criterion for $`D_t`$ is

```math
 c\ge t,\qquad a\ge1,\qquad
 \left\lfloor\frac{a-1}2\right\rfloor+\left\lfloor\frac b2\right\rfloor
 \ge (t-1)/2. \qquad (3)
```

Indeed one needs $`2h+1`$ odd choices and $`t-2h-1`$ even ones for some $h$. The two individual capacities and the total distinct capacity suffice by choosing odd-only positions first. Any shortage there can be drawn from the common positions, leaving at least the requested number of even positions. The last inequality in (3) is precisely feasibility of such a split when $`a\ge1`$.

Sort the three lists of availability bits by positive comparators. Merge the threshold bits for $`a\ge3,5,7,\ldots`$ and $`b\ge2,4,6,\ldots`$ by sorting their concatenation. For $`a\ge1`$ their combined number of ones equals the left hand side of the last inequality. Also sort $x$ for all its thresholds. [Batcher sorting](https://doi.org/10.1145/1468075.1468121) costs $`O(m\log^2 m)`$ binary gates for these lists. This shares all queries in (2) without one copy per threshold.

## The new source

Use the following positive cofactors and guard.

```math
\begin{aligned}
 \widehat B &= B(x)P(y),&
 \widehat A &= \widehat B\,(A(x)\lor W(x,y)),\\[0pt]
 \widehat G &= \widehat B\,G(x),&
 \widehat H(x,y,z)&=\widehat A\lor(\widehat B\,z).
\end{aligned}
```

The one cofactor is exactly $`\widehat B`$. On the whole cube,

```math
 F=\widehat H(x,y,\neg\widehat G)
   =P(y)\big(f(x)\lor (B(x)W(x,y))\big). \qquad (4)
```

For $`BP=0`$ both sides vanish, using $`f\le B`$. For $`BP=1`$ substitute $`f=A\lor\neg G`$ on this region. This proves (4) and monotonicity. The source needs at most two positive copies of the continuation and one of the guard, with one paid NOT on $`\widehat G`$. The stated size follows.

There is an important reason for including $`\widehat B`$ in the guard. Every admissible $Q$ necessarily satisfies

```math
 F\le Q\le\widehat B. \qquad (5)
```

The first inequality is forced by exact enabled realization. Wherever $`\widehat B=0`$, agreement at guard zero forces $Q=0$. Conversely an intermediate producer in (5) already agrees at guard zero since there $`F=\widehat B`$. Thus **all extra positives in the interval are allowed**. The redesign need never produce a particular false codeword. The supplied guard itself specifies the agreement domain.

## Transporting the hypothesis

Take the AND of the supplied producer and the positive circuit for $P$ on disjoint labels. It computes $`\widehat B`$. Accept a proof exactly when its projection to the old labels belongs to the old support rule. This is support-only. Its enabled answer is $`P J_K`$, so (4) and $`A\lor J_K=f`$ give the required coverage after adjoining $`\widehat A`$ to that bit.

At every old node the new contexts duplicate the old columns according to the independent proof of $P$. Pull back every old rectangle without increasing its count. At nodes inside $P$ the outside already decides acceptance. One rectangle per node and at most one at the new root suffice. Even if leaves for constants are merged, such a leaf has at most one row. This proves the additive price bound. If the original language is the default rule testing zero guard on the support, the new language also is, since the support of a complete proof satisfies $`\widehat B`$. The proof uses no evaluation circuit for the old language.
