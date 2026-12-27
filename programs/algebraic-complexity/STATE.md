# Two independent starting points

## Formal polynomial versus values

Over $\mathbb F_2$, reducing modulo $x_i^2-x_i$ for every variable gives the unique multilinear representative on the Boolean cube. Equality on that cube determines the representative, but a small circuit for the values may compute a different formal polynomial. The [context calculation](BASELINE.md) bounds the cost of the reduction for a supplied arithmetic graph. No universal bound on the needed contexts is known here.

The OpenAI [scope note for problem 379](https://github.com/openai/math/blob/main/lean/docs/379.md) describes a qualitative separation and identifies an explicit rate outside that formalization. Record the exact family and degree conditions at a fixed revision. Our earlier [tensor notes](../../branches/tensor.md) distinguish the grid input from a Boolean consequence. In a state sum, a formal monomial for each witness can evaluate to parity of the witness count in characteristic two. Two valid witnesses can then contribute zero. Existence requires a separate argument.

## Boolean matrices

[Hrubeš, Theorem 2.3](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=6) supplies a different starting point. It upper-bounds the minimum nonnegative rank of positively shifted Hamming matrices by a linear function of ordinary Boolean circuit size and input length. The [strategy](STRATEGY.md) gives the exact minimization. The hard part is an explicit predicate with a large minimum. Neither the rank of one tensor flattening nor a bound on the cost of a prescribed proof settles that question.
