# Can a free label do more than a paid preprocessing DAG?

In the range up to $`\lceil\log_2 n\rceil`$ output bits, a free input-dependent label in [model (1)](elimination.md) is equivalent to a polynomial-size deterministic preprocessing DAG for each of the following existence questions.

* Polynomial support at zero error or at fixed rational error $`\epsilon\in(0,1)`$.
* Polynomial absolute mass at fixed rational error $`\epsilon\in(0,1)`$. In this case one can attain both polynomial charges together.

The proof works for every polynomial number $a$ of distinct codes with polynomial bit lengths. At or above the displayed bit budget the last-record construction already suffices. For this comparison the code itself may change at every input. Retaining a specified arbitrary function as the literal DAG output could be much harder. There is no claim for polynomial mass **alone** at zero error with fewer helpers.

## Pricing arbitrary real coefficients

Fix the list and original helper choices, assuming support $T$ is polynomial. There are only $T$ unknown coefficients. Retain, for each input, the two inequalities on their sum on its active columns. Fix each coefficient's sign to its original weak sign and use nonnegative magnitudes as variables. If polynomial mass is also known, add its rounded-up polynomial bound as one more inequality. The matrix has entries in $`\{0,1,-1\}`$ and all right-hand sides are rational with a common fixed denominator and polynomially bounded numerators.

There is a feasible vector with $T$ independent tight constraints. Indeed choose a feasible point with maximum rank of tight rows. If this rank is deficient, move along a nonzero common null direction chosen with some negative coordinate. The nonnegativity constraints stop the ray at finite distance. At the first new tight row, all old ones remain tight and the new one is independent, a contradiction. There are finitely many constraints, even though their number may be exponential.

By the determinant expansion and Cramer's rule the magnitudes can therefore be written with one common positive denominator and numerators of bit length $`O(T\log(T+1)+\log n)`$, and the same bound on the denominator. The determinant of the coefficient matrix has magnitude at most $`T!`$. Replacing one column by the cleared right side costs at most another polynomial factor. This argument does not guarantee small absolute mass from small support.

Hardwire these rational coefficients. Evaluate the raw conjunctions once. For each candidate code, add the selected positive and negative numerators separately and compare the difference with the cleared rational endpoints. For $`N=\binom n2`$ and bit bound $B$ above, $`O(N(T+1)+aT(B+\log(T+1))+ag)`$ binary gates suffice, including input complements, full adders, comparisons, a first accepted code and its encoding. The output tests are constants during each trial of a code. At least the old code is acceptable at every tournament. This prices an existence proof for a **nonuniform** DAG without having to compute the original assignment of labels. Any shared internal values used to make the decision are charged. Only the resulting $g$ bits are exposed as additional literals.

## Mass to support with no increase in final error

Suppose only the absolute mass $M$ is polynomial and $`0\lt \epsilon\lt 1`$. Apply the [error reduction of Göös et al., Section 4.1 after (4)](https://arxiv.org/pdf/2205.02168v3#page=14) to the entire sum on the graph. Replacing $F$ by $`F(2-F)`$ gives error $`\epsilon^2`$. Products are still valid columns or zero, with total absolute mass $`M'\le 2M+M^2`$. The same helper word is used in both factors.

Choose terms independently, proportional to their absolute coefficient in this expansion, and average $D$ samples of the signed column times $`M'`$. Each fixed evaluation has the correct mean and each sample lies in $`[-M',M']`$. For $`\delta=\epsilon-\epsilon^2`$, the probability of deviation exceeding $`\delta`$ is at most $`2\exp(-D\delta^2/(2(M')^2))`$. Indeed the log moment generating function of the centered sample has zero value and derivative at zero, and second derivative given by the tilted variance, at most $`(M')^2`$. Integrate twice and use the exponential bound on each tail.

Take $`D=\lceil 2(M')^2(N+2)/\delta^2\rceil`$. A union bound over the $`2^N`$ consistent evaluations fixes a table with error at most $`\epsilon`$, support at most $D$ and mass at most $`M'`$. Apply the preceding construction including its mass constraint. This argument pays no probability of failure at evaluation. At zero error the deviation allowance vanishes.

## A second necessary condition at positive error

Write $`F_y`$ for the frozen slices. If either cost is polynomial, $a$ is polynomial and $`\epsilon\lt 1`$ is fixed, then on winnerless inputs

```math
\max_x\sum_y F_y(x)^2\longrightarrow\infty . \qquad (10)
```

Otherwise on a subsequence the sum lies in $`[p,C]`$ for fixed $`p=(1-\epsilon)^2\gt 0`$ and $`C\ge p`$. At each input its actual code gives the lower bound. Multiply by $`2/(C+p)`$. The resulting raw list has error at most $`(C-p)/(C+p)\lt 1`$ there. Its support is at most $`aT^2`$, or its mass at most $`2aM^2/(C+p)`$, by product expansion. This contradicts the [unassisted positive-error theorem](https://github.com/amcnamara/research-complexity/blob/150524b8f2e26ccc14fed58822e53d323ee8a09f/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-error/result.md) with its [review](https://github.com/amcnamara/research-complexity/blob/6cc19c7b636334ebc47c44d2caac9c798dd56303/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-approx/review.md). In particular, **any fixed** bound on all unchecked slices suffices to exclude a constant number of output words. The bound need not be small enough for direct residual multiplication.

For one bit and unrestricted signs at error $`1/3`$, a polynomial transfer therefore needs both unbounded off-graph values by (10) and growing on-graph cancellation by [the load theorem (8)](load.md), possibly at different tournaments. A polynomial upper bound on either list cost does not conflict with these two conditions by itself. The free-label comparison reduces the support problem exactly to two raw lists of polynomial support whose acceptable sets cover all tournaments. A common helper is then computable by the argument above. The first missing implication is a lower bound for this two-list cover or a construction using the two exceptional behaviors.
