# Recovering a low-degree source from quotient polynomials

**CONTEXT · formal.** Work over $`\mathbb F_2`$ with $N\ge1$ variables, binary addition and multiplication, free field elements, inputs and arbitrary reuse. A gate computes an ordinary commutative polynomial. All parameters referring to its monomials are taken **after** cancellation. Let $s$ be the number of gates and $`M=N+s+2`$. For the output $P$ define

```math
 D=\max_{[x^e]P\ne0}\ \sum_i \mathrm{wt}_2(e_i),
```

where the weight counts ones in the binary expansion. Take $D=0$ for zero. Independent substitutions $`x_i\mapsto x_i^{2^{a_i}}`$ shift the digit positions, preserve distinct monomials and leave $D$ unchanged. The formal target $L(P)$ replaces every monomial by the product of its distinct variables, extended linearly. This is the unique multilinear representative on the entire Boolean cube.

Here is a sufficient condition giving the requested cost even for a DAG **without supplied digit labels**. Its parameters are semantic properties of that DAG. The proof gives nonuniform existence. It does not bound the time to find these parameters.

## The cut in each exponent

Choose integers $`q_i=2^{a_i}`$ with $`a_i\ge0`$, possibly different in every coordinate. Set $`R=\prod_i\{0,\ldots,q_i-1\}`$. For any polynomial $F$ write

```math
 F(x)=\sum_{r\in R} x^r F_r(x_1^{q_1},\ldots,x_N^{q_N}),
 \qquad
 F_r(z)=\sum_u [x^{q u+r}]F\, z^u .
 \qquad (1)
```

All vector operations here are coordinatewise. Call $F_r$ a row. At the output put

```math
 T_q(P)=\sum_r x^{\mathrm{supp}(r)}P_r(x),\qquad
 E_q=\max_{[x^e]P\ne0}\sum_i
 \left(\lfloor e_i/q_i\rfloor+{\bf1}_{e_i\bmod q_i\ne0}\right).
 \qquad (2)
```

The support exponent is the zero-one indicator. This circuit need only compute a polynomial of degree at most $E_q$ agreeing with $P$ on every Boolean input. Formula (2) gives precisely that, since a variable occurs in a term just when it occurred before. In particular $`L(T_q(P))=L(P)`$. Set $E_q=0$ for zero.

If all digits on and above each cut lie within a fixed number of positions above it, then $`E_q=O(D)`$. The low digits can be arbitrary. Moving all cuts above all exponents always gives $`E_q\le D`$ but can make the cost of (2) large. For $`P(x)=F(x_1^{q_1},\ldots,x_N^{q_N})`$ only the zero row survives and (2) gives $F$ itself. This includes a common output power. It does not assume the circuit exposes that power.

## Cost of one product

Put $`F=AB`$. For fixed output remainder $r$ and the first remainder $a$, the other remainder and the carry are forced,

```math
 b_i=(r_i-a_i)\bmod q_i,\qquad
 c_i={\bf1}_{a_i\gt r_i},\qquad
 F_r(z)=\sum_{a\in R} z^c A_a(z) B_b(z).
 \qquad (3)
```

Indeed $`a_i+b_i=r_i+q_i c_i`$. This includes $q_i=1$, where $c_i=0$. Sums just add rows. The two uses of a shared gate count independently in (3). Equal operands need no division or special rules.

[Andrews, arXiv:2005.10885v1, Lemmas 3.3–3.4 and Corollary 3.6](https://arxiv.org/pdf/2005.10885v1#page=11) uses the full decomposition modulo $p$ and gives a $`3s p^{2N}+2^N`$ circuit bound for simultaneous parts, in particular for extracting a $p$th root in characteristic $p$. Equation (3) uses the same carry rule with different cuts. Enumerating just the nonzero rows already gives an $`O((s+1)N W^2)`$ bound for (2) when every node has at most $W\ge1$ nonzero rows. Each ordered pair contributes to one output row. The next construction bypasses many dense row sets.

## Charge row dimensions and the polynomials collecting carries

At each node $v$ with polynomial $F$ choose **actual rows** $`H_{v,j}=F_{r(v,j)}`$ forming a basis of the span of all its rows over the ground field. Write

```math
 F_a=\sum_{j=1}^{m_v} f_{v,j}(a)H_{v,j},
 \qquad f_{v,j}:R\longrightarrow\mathbb F_2,\qquad
 m=\max(1,\max_v m_v).
```

The zero span has no basis elements. Coefficients are field constants, never functions of $z$. Do not instantiate the entire table. For a product at $v$ with children $u,w$, and just the selected $r=r(v,j)$, form

```math
 K_{v,j,k,l}(z)=
 \sum_{a\in R} f_{u,k}(a)\, f_{w,l}((r-a)\bmod q)
                  \prod_{i:\ a_i\gt r_i}z_i.
 \qquad (4)
```

At the output node $o$ also form

```math
 J_j(z)=\sum_{a\in R} f_{o,j}(a)\prod_{i:\ a_i\ne0}z_i .
 \qquad (5)
```

Suppose each of (4) and (5) has one of the following two descriptions, chosen separately for each polynomial.

* **Few distinct monomials.** At most $K$ coefficient parities survive in that sum, counting monomials after collection.
* **Small ranks in a common order.** In some permutation of the coordinates, each scalar table in the summand, as a function of $a$, has rank at most $B$ across every prefix versus the remaining suffix. This orders **variables**, keeping an entire remainder as a single letter. For (4) use the same order for both arrays. The coordinate permutations $`a_i\mapsto (r_i-a_i)\bmod q_i`$ leave those ranks unchanged. An order may vary with the polynomial being prepared.

Take $K,B\ge1$. Then

```math
 C(T_q(P))\le O\big((s+1)m^3 N(K+B^4)\big).
 \qquad (6)
```

Here $C$ counts ordinary binary gates. The first description costs $`O(NK)`$ directly. For the second, write a table in the stated order as a product of matrices $`U_i(a_i)`$ with internal dimensions at most $B$ and both end dimensions one. To see existence, use bases of suffix functions obtained by fixing every prefix. Fixing one more letter in a basis function expresses the resulting function in the next basis, giving that letter's matrix. Start with the full function and finish with scalar values. A zero function uses a zero matrix. This is the usual unfolding-rank argument of [Oseledets, Theorem 2.1](https://doi.org/10.1137/090752286), here by linear algebra over the binary field.

In (4), take the tensor product of the two matrices at each letter, the second with its forced argument. For (5) use the single matrix. Replace this matrix-valued function $`V_i(a_i)`$ by

```math
 \sum_{a_i:\ c_i=0}V_i(a_i)+z_i\sum_{a_i:\ c_i=1}V_i(a_i)
 \qquad (7)
```

with $`c_i=[a_i\gt r_i]`$ or $`[a_i\ne0]`$ as appropriate. **Each sum in (7) is a constant matrix.** In the nonuniform model each entry after weighting is zero, one, $z_i$ or $1+z_i$. The exponentially large alphabet is not enumerated by the resulting circuit. Multiplying the matrices from the row end costs $`O(NB^4)`$ by direct matrix-vector updates. Distributivity expands this product to the required sum. Only ranks of the scalar tables in the product are used. The polynomial-valued quotient rows need no common variable order.

An input basis row is one or a variable. At a sum, each chosen row is a field-linear combination of child bases. At a product compute

```math
 H_{v,j}=\sum_{k,l} K_{v,j,k,l} H_{u,k} H_{w,l}
```

by (3). Sums and products with zero children present no difficulty. Finally compute $`\sum_j J_j H_{o,j}`$. There are at most $m^3$ triples per product. Basis elements are computed once and shared across all users. This proves (6), including the cost of the carry polynomials. It is important to charge (5) as well. If the cuts exceed every exponent, even the output span may have dimension one while (5) is itself the requested answer.

## Consequence for the digit question

For any fixed $C$, if $`E_q\le C D`$ and the charge in (6) is polynomial in $M$, we have the desired ordinary-degree source at polynomial cost. The same holds using the nonzero-row bound alone when $W$ is polynomial. Apply the [bounded-output-degree result, (9)](https://github.com/amcnamara/research-complexity/blob/73c8dc5e0a2591bed8745db29bd0b1fef1e2085a/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-degree/crossing.md) to get exact size $`M^{O(1+D/(\log(2+D))^\beta)}`$ for some absolute $`\beta\gt0`$. This invocation depends on an internal proof awaiting review. It needs no external graph estimate. If $`CD\gt N`$, the $`O(N2^N)`$ gate truth-table expansion already suffices, since $`\log M\ge\log(2+N)`$ and one may take $`\beta\le1`$.

In fact a charge of $`M^{o(D)}`$ is enough, **even when it is superpolynomial**. Here is the accounting. Use the [connected-tree proof, (7)–(10)](https://github.com/amcnamara/research-complexity/blob/bd5e86fc970ec0ca872a3704cda498d4eff8cfaa/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-excess/width.md) with zero required slots and excess $`h=\lceil CD\rceil`$, when $h\le N$. The correction through $2h$ includes the entire expansion of a polynomial of degree at most $h$. For any fixed allowable order $r$ the connected pieces cost only $`O(\log(S+2))`$ incident bits each for source states, where $S$ is the new source size. With the [internal complete-graph estimate](https://github.com/amcnamara/research-complexity/blob/73c8dc5e0a2591bed8745db29bd0b1fef1e2085a/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-degree/crossing.md) in place of the external estimate, this gives

```math
 \log(1+C(L(P)))\le O\left(
   \frac{h\log(2N)+r\log(S+2)}{(\log r)^\beta}\right).
 \qquad (8)
```

Take arbitrarily large fixed orders from its sequence, then let $D$ grow for each fixed order. The required edge width threshold is eventually reached. The constants here are absolute. Divide by $`D\log M`$. The contribution involving $S$ tends to zero for fixed $r$, then take $r$ as large as needed. This yields $`M^{o(D)}`$. Composing two unqualified sublinear-exponent bounds directly would not justify this step.

## Explicit sources and boundary cases

* If a circuit for $F$ of ordinary output degree $O(D)$ is already supplied and its inputs are independently raised to powers of two, use $F$ itself on the cube. The same applies to a visible common power at the output. In a general DAG one may bypass any syntactic square, or a product of two semantically equal inputs, **for cube agreement**. This proves a bound only if the resulting output degree is controlled. No repeated-squaring syntax need exist in (1).
* For a hidden square use $`H(G)=G(G+1)+G`$. Its two product inputs differ. Nevertheless $`H(G)=G^2`$ by cancellation. If $G$ is multilinear then $`H^j(G)`$ (iteration) has the same digit weight as $G$. With all $`q_i=2^j`$ it has just one output row. At the last multiplication the polynomial is $`G^{2^j}+G^{2^{j-1}}`$. All preceding operations on $G$ can be taken multilinear, followed by lower iterates whose exponents per coordinate stay below $`2^j`$. The maximum row dimension is then at most two.
* In particular let $`G=\sum_{|S|\le k} x^S`$, $`k=\lfloor\sqrt N\rfloor`$, built by the usual prefix recursion for elementary symmetric polynomials. Its digit weight is $D=k$. At the last product every nonzero-remainder row is zero or one. The zero row $G+1$ is mandatory in an actual-row basis. For that row (4) is exactly $G+1$ with one monomial for every nonempty set of size at most $k$. Each child span has dimension one. The two dense child arrays are supported on letters $0,q_i/2$ and test the number of nonzero letters, allowing counts from zero or one through $k$. Hence their prefix ranks are at most $k+1$ by tracking the count and discarding overflow. At every earlier product there is no carry at this cut, so every (4) is constant. Thus $W$ and the explicit list of carry vectors are each at least $`\binom Nk\ge(N/k)^k`$ for large $N$, yet (6) is polynomial for arbitrary $j$. This separates two methods on the given DAG. One could also simplify the identity $H$ directly.
* Replace $G$ by $`1+\prod_i x_i`$. A single pair at the final product carries in **all** $N$ coordinates. Its single monomial costs at most $N-1$ multiplications. Counting carry locations alone overcharges it. For a long carry in one coordinate, $`(2^j-1)+1=2^j`$ has one outgoing carry at the chosen cut. A full digit lift with no outgoing carry would retain the wrong weight.
* To see the role of order take $`G=\prod_{i=1}^n(1+x_i y_i)`$. At the final hidden product the first child table restricted to letters zero and half the radix is equality between two $n$-bit strings. Listing the $x$ coordinates first forces rank $`2^n`$ at the middle cut. Ordering in pairs gives rank at most two, since at most one pair is unfinished. Deleting the constant term for the second child adds at most one to every rank. These are compatible orders at that product.

The hypothesis on the charge is substantive. Even a rank-one child span can have an arbitrary scalar table. Nothing in $D$ alone bounds the ranks across prefixes or supplies small circuits for all sums in (4).

## Checks

[Join.lean](Join.lean) verifies the one-coordinate overflow rule, the bilinear change of basis and the independent letter sums for fixed intermediate chain indices. Lean 4.19.0, mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero and warnings as errors reports `propext`, `Classical.choice` and `Quot.sound` for all three. Rank existence, gate compilation and asymptotics are hand proofs.

Run `python3 -B radix.py` in this directory. [The script](radix.py) reconstructs 714 selected product rows in 200 seeded tests using exact elimination and local transitions, and checks (2) against direct arithmetic. It also checks 32 instances of the hidden square through 73 iterations, nine order comparisons, a simultaneous carry with a 201-bit shift and independent powers in a shared product.
