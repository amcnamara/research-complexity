# A common restriction for all answers

Fix a universe of $M$ addresses, $1\le n\lt M$. Observe membership in any set $X$ of at most $n$ marks. Compute parity of $`|X|`$ exactly. The usual parameters are $`M=4^n`$ and polynomially many queries in the length $m$ of the outer input, where $`n=n(m)`$ is polynomially bounded.

## Model

Prepare two boards in parallel and receive their two threshold bits. Use the [parent conventions](https://github.com/amcnamara/research-complexity/blob/a86f577887c6d02b338950c60c9ac9fdab2d8405/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-few-faces/counts.md#geometry-and-signs) for all $X$, including the fixed exterior, literal right half, sign agreement and coverage. Each board has a separate promise on the **total unsigned** number of full triangles. Use neither a list nor their count. In the supplied version preparation also provides one valid full face per board. Each threshold must be correct given any valid supplied face. Neither threshold transmits a face or additional data.

Write $`d_i`$ for right charge and $`F_i`$ for the number of full faces of board $i$. One sign polynomial will represent $`2d_i-1`$. It is the sum of the right face signs and the negatives of the left face signs since total charge is one. Thus every active address contributes a unit. More generally allow families of signed words of values $`0,\pm1`$, comparing the signed sum strictly with zero. Use twice each word and one negative constant in this case. Let $`H_i(X)`$ be the number of active units after this normalization, so $`H_i=F_i`$ on boards, and $`H_i=2(A_i+B_i)+1`$ for counts $`A_i,B_i`$. Put $`H=H_1+H_2`$.

One normalized unit may use $q$ adaptive membership inspections, including all setup needed for its evaluation. The same bits and computations may be reused across both boards and all units. Deterministic computation independent of the unknown bits is free for the lower bound. A polynomial-time oracle reduction qualifies. Use a common finite padded address space with exactly one encoding per possible actual face, including its triangle bit. Recompute preparation, return zero for absent addresses, and evaluate all three labels, exterior override and half. Charge the whole description including gates, wire addresses, oracle inputs, side lengths, other headers and supplied addresses. Evaluating each physical gate once per vertex suffices even with reconvergence. Sharing can only lower this query budget. A smaller observed $q$ strengthens the bound.

Allow a decoder depending on the entire setup, with more adaptive membership queries after receiving the two answers. Let $Q$ cover all distinct addresses visited in the empty input setup and the four subsequent empty membership runs, one per answer pair. Clock even counterfactual branches, with a default output for unused branches. Their behavior elsewhere will be immaterial. In the polynomial model both $q,Q$ are polynomial. Algorithms running with exact zero error and uniform worst-case bounds may also fix their coins on this finite domain. No approximate or average-case correctness is used.

## Paying for both boards on the same input

Choose a uniform $n$-set $A$. Let $`\epsilon=nq/(M-n)\lt1`$ and $`\mu=\mathbb E H(A)`$. Except with probability at most

```math
 \frac{nQ}{M}+\frac{\epsilon}{1-\epsilon}\mu,                    \qquad (1)
```

the following hold simultaneously throughout the subcube $`X\subseteq A`$.

1. Setup and all four branches use the same transcripts as on the empty set. There is one fixed table of two bits. Gate evaluations at individual addresses still depend on $X$.
2. Each score is a sum of $`H_i(A)`$ signed unit monomials $`[U\subseteq X]`$, with arbitrary distinct or repeated supports $`U\subseteq A`$. Both its degree and its coefficient norm after collecting identical monomials can decrease by cancellation.

For the first event, avoid the $Q$ addresses, with failure probability at most $`nQ/M`$ by a union bound. For the second, expand **each** normalized unit inspection into its nonzero leaves, with no inconsistent paths or repeated tests. A leaf needs positives $U$ and negatives $V$. Call it spoiled if $`U\subseteq A`$ and $`V\cap A\ne\varnothing`$. Conditional on $`U\subseteq A`$, the probability of a negative hit is at most $\epsilon$ by sampling without replacement. Ignore impossible positive sets. Thus

```math
 \Pr[\text{spoiled}]\le\frac{\epsilon}{1-\epsilon}
             \Pr[\text{leaf fires on }A].
```

Sum over **all** such leaves on both boards. For each unit the firing leaves are disjoint and their sum is its activity indicator. Thus the expected number spoiled is at most the second term of (1). When none are spoiled, every nonzero leaf possible anywhere on this subcube fires at the top, and requires only its positive tests on the subcube. This proves the two assertions. The proof requires no union bound over all $`2^n`$ possible inputs or over exponentially many inactive addresses. It upgrades the [one-score expectation estimate](https://github.com/amcnamara/research-complexity/blob/a86f577887c6d02b338950c60c9ac9fdab2d8405/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-few-faces/weights.md#a-single-signed-test-on-each-restriction) to a simultaneous representation.

## Three disjoint error sets

Consider a positive dimension $t$ and write

```math
 B(t,j)=\sum_{0\le a\le\lfloor(t-j-1)/2\rfloor}\binom ta.
```

Any nonvanishing real polynomial of degree at most $j$ on the Boolean cube disagrees in sign with either prescribed parity orientation on at least $`B(t,j)`$ inputs. This is the parity application of Aspnes, Beigel, Furst and Rudich, [Theorem 2.2 and Section 3 in the September 1993 text](https://www.academia.edu/24600100/The_expressive_power_of_voting_polynomials), [Combinatorica 1994](https://doi.org/10.1007/BF01215346). For completeness, if there are fewer errors, some nonzero multilinear $h$ of degree at most $`\lfloor(t-j-1)/2\rfloor`$ vanishes at every error by dimension. Multilinear monomials are independent as functions, by evaluating successively on sets of increasing size. Multiply the score by $`h^2`$. Its degree is below $t$, so its alternating sum vanishes, term by term on a free coordinate. Yet every nonzero summand now has the same strict sign and at least one exists. For $`j\ge t`$ the bound is zero.

Let nonvanishing scores of degrees $`j_1,j_2`$ decide parity on this cube with **any fixed truth table**. The two constant tables fail. Each balanced table is a projection or XOR up to complementation. Then a single score or their product must have degree at least $t$ by the alternating sum.

For every remaining table one has

```math
 B(t,j_1)+B(t,j_2)+B(t,j_1+j_2)\le 2^{t-1}.                     \qquad (2)
```

Such a table has one exceptional entry. Negate scores as needed so that the exceptional entry is $`(+,+)`$, and orient parity to be positive precisely at that entry. On the positive side both scores and their product are positive. On the negative side exactly one of these three is positive, even when both scores are negative. Hence the three error sets partition the negative side. The preceding bound applied three times proves (2) for these tables. This step tolerates completely different errors on each layer of the cube.

In particular if both degrees are at most $j$ and

```math
 2j\lt t,\qquad 2B(t,j)+B(t,2j)\gt 2^{t-1},                    \qquad (3)
```

no table works. The two requirements exclude the balanced and exceptional tables respectively. One may orient either score after restriction. This is important for arbitrary answer order and free decoding.

## Quantitative consequence

Choose $`1\le t\le n`$ and $`j\ge0`$ satisfying (3). On a good $A$ every $t$-subset of $A$ contains a monomial support of size at least $`j+1`$ from the two scores together. Otherwise setting the other variables to zero contradicts (3). Each such support hits at most $`\binom{n-j-1}{t-j-1}`$ of the $t$-subsets. Thus on every good top input

```math
 H(A)\ge L=\frac{\binom{n}{j+1}}{\binom{t}{j+1}}
        \ge (n/t)^{j+1}.
```

Taking expectations and using (1) gives

```math
 \boxed{\displaystyle
 \mu\ge\frac{(1-nQ/M)L}{1+\epsilon L/(1-\epsilon)}}.           \qquad (4)
```

This bound charges both boards on one input of size exactly $n$. The larger individual cap must be at least half the right side. For $`t=\lfloor n/4\rfloor`$ and $`j=\lfloor\sqrt t/2\rfloor-1`$ the conditions hold for large $n$. Indeed by symmetry $`2^t-2B(t,j)`$ comprises at most $j+1$ central layers. The largest binomial coefficient is at most $`2^t/\sqrt{t+1}`$, by induction from even size to the next even size using the ratio $`(t+1)/(t+2)`$ for normalized maxima, with the same ratio to the intervening odd size. Thus $`(4j+3)/\sqrt{t+1}\lt2`$ suffices for the second inequality. Use the smaller $`4^{j+1}`$ as $L$ in (4) if desired. For $`M=4^n`$ and $`q,Q=2^{o(n)}`$ this gives $`\mu\ge(1-o(1))2^{\sqrt n/2-O(1)}`$.

## If a pair of answers never occurs

If at most three answer pairs occur on a good restriction, any labeling of them extends to an affine Boolean map. Any three distinct points of the binary square are affinely independent. Parity is nonconstant, so it agrees up to sign with one score or their product in sign. In fact for a projection one has $`H_i(A)\ge3^n`$, and for the product one has $`H_1(A)H_2(A)\ge3^n`$. To see this, take the alternating sum with weights $`(-1)^{|X|}2^{n-|X|}`$. Each positive monomial contributes $`(-1)^{|U|}`$ and a product of two monomials is the monomial on their union. A nonzero integer score of the required sign contributes total magnitude at least $`3^n`$. This also handles a fixed affine decoder with all four patterns. An arbitrary exceptional-entry decoder using all four patterns is the essential extra case.
