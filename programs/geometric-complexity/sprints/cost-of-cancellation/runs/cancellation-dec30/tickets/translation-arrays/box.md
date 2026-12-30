# A box reading only tuple membership defeats polynomial pattern counts

WILD · Author counterexample for the common **tested** table

Use the prices, full columns and patterns of [the transfer](transfer.md). Put $`\omega_7=\log_2 7`$. Even for the second segment family at the end of [contrast](../dense-mixtures/contrast.md) at `25079de5effcb086fa39e8cff71314ca447e56bd`, with a **polynomial dilation**, one can achieve

```math
 r=O(n^{\omega_7}\log(2n)),\qquad m=2tp .                             \qquad (9)
```

Here $m$ pays for the addition. Its unique winning point at each tuple is independent of the entire weight matrix, even over the closed box $`1-\delta\le X_{aj}\le1+\delta`$. The factors are nonnegative and common across all rows, words and translations. The proof constructs a certificate for a prescribed table of slacks. No lift of the true sum on other prices is inferred.

## What this implies for the cheapest factors

Assume balanced sizes and fixed $`0\lt\delta\lt1`$. Apply [inequality (20)](../dense-mixtures/contrast.md) on the sign cube to **any** factorization of width at most a constant times (9) meeting the one-optimizer premise. For every simultaneous choice of optimizers and one section across rows,

```math
 \frac1r\sum_\ell\ln M_\ell
 \ \ge\ \frac{c\delta^2tpq}{r\ln^3(4096rp/\delta)}-1
 \ =\ \Omega\big(n^{3-\omega_7}/\log^4 n\big)
 \quad\text{as a lower bound}.                                    \qquad (10)
```

In particular the maximum $`M_\ell`$ exceeds every polynomial eventually. This holds at the **minimum** for the specified box. It holds at the minimum over **all** additions satisfying the premise, also under any negative budget admitting the box. Charging positive and negative sizes together does not change the implication, since the winning total bounds the positive width. An outer lift containing all sums with exact tested support values also admits this conclusion at its own minimum. Indeed the factors give such a lift with at most $2D$ further inequalities to bound the visible coordinates, and lift slacks at any chosen preimages give common factors by optimal duality. These implications use (20) as a mathematical input, without assuming a review of that argument.

## The two translates and the signed error

Let $`q_-=q(1-\delta)`$, $`\lambda=w\cdot c_0/P`$ with $`c_0`$ as in the transfer. Use exactly

```math
 Q=\sum_{ia}[-H d_{ia},H d_{ia}],\qquad
 w\cdot d_{ia}=b_{ia}-q_-\lambda/2 .
```

Here $`\lambda=1`$ at the tested prices. Each sign is strict, positive for $`A_{ia}=0`$ and negative for $`A_{ia}=1`$. Use the corner $`z_B=H\sum_{ia}(1-2B_{ia})d_{ia}`$ with word $c$. Write $`\Delta=A-B`$ and $`D_{ia}=|\Delta_{ia}|`$. The exact deficit and target change are

```math
 \begin{aligned}
 E(w,z_B)&=\sum_{ia} e_{ia}D_{ia},&
 e_{ia}&=2H|b_{ia}-q_-/2|\ \ge\ Hq_-,\\[0pt]
 T_A(c)-T_B(c)&=\sum_{ij}(\Delta X)_{ij}Y_{ij}
                 -\sum_{ia}\Delta_{ia}R_a y_i x_a,&
 Y_{ij}&=y_i v_j .
 \end{aligned}                                                      \qquad (11)
```

The change vanishes on the diagonal. For just one differing bit the box pays at least $`Hq_-`$ while the signed change has magnitude at most $`R_a`$. A separate correction for each triple would cost cubic width. We factor the first term by paying for disagreements inside fixed Boolean computations of the tuple. Use (3) and its two penalty terms for $`T_B(c)`$. Reserve $`R_aD_{ia}`$ from each box payment for the last term of (11). The combined contribution takes two products per bit. For $`A_{ia}=1,B_{ia}=0`$ it is $`R_a(1-y_i x_a)`$, for the reverse orientation $`R_a(1+y_i x_a)`$, and otherwise zero. Each orientation uses separate row and column indicators.

## A nonnegative accounting rule for shared Boolean gates

Run the same fixed fan-in-bounded Boolean circuit on $A$ and $B$ separately. For any wire $b$ set $`D_b=|b(A)-b(B)|`$. Suppose an output bit is to contribute

```math
 (b(A)-b(B))\,F(X)\,G(c),\qquad |F|\le U,\quad |G|\le V
```

with $`U,V\gt0`$. Charge $UV$ on that wire. Adding $`UV D_b`$ gives at most four nonnegative products. Split by orientation $`\epsilon=b(A)-b(B)=\pm1`$ and use the indicators on the two sides times

```math
 UV+\epsilon F G=
 \frac{(U+F)(V+\epsilon G)+(U-F)(V-\epsilon G)}{2}.                  \qquad (12)
```

The charge is a required coefficient of disagreement, not an extra factor per input path.

Accumulate charges backwards. At a gate with input slots $I$ and outputs $J$ with accumulated charges $`w_j\ge0`$, pass $`\sum_{j\in J}w_j`$ to each input slot. Include the local residual

```math
 \left(\sum_{j\in J}w_j\right)\sum_{i\in I}D_i
                 -\sum_{j\in J} w_j D_j .                          \qquad (13)
```

If any output differs then some input differs, so (13) is nonnegative. It has at most $`2^{|I|}`$ products by conditioning on the row input pattern, leaving a nonnegative function of the column inputs. The gate is charged once after collecting **all** uses. Wire copies simply pass the charge, with repeated slots counted. Constants have zero disagreement. Summing (12) with its indicators and (13) cancels the internal charges exactly. The result is the desired signed sum plus $`\sum W_{ia}D_{ia}`$ on raw bits. If $`e_{ia}\ge W_{ia}+R_a`$, the unused part $`(e_{ia}-W_{ia}-R_a)D_{ia}`$ takes two more oriented products per bit. This proves actual factorization once the circuit size and charges are bounded.

## Seven products with polynomial charges

Pad all matrices in the first term of (11) to square order $`N=2^d`$ with $`N\lt2n`$. Use the seven products of [Strassen, pp. 354–355](https://deltadbu.github.io/UCAS_algorithm_course/Lectures/Lec5-Matrix-Multiplication-Strassen1969.pdf#page=1). To specify every use, take quadrant names $(a,b,c',d')$, $(e,f,g,h)$ and $(s,t',u',v')$ in reading order for the three arguments of $`\langle \Delta X,Y\rangle`$. Recursively sum the same trilinear expression on the following triples.

```math
 \begin{array}{ccc}
 a+d'& e+h &s+v'\\[0pt]
 c'+d'&e&u'-v'\\[0pt]
 a&f-h&t'+v'\\[0pt]
 d'&g-e&s+u'\\[0pt]
 a+b&h&t'-s\\[0pt]
 c'-a&e+f&v'\\[0pt]
 b-d'&g+h&s
 \end{array}                                                       \qquad (14)
```

This identity follows also by expansion with blocks. At a leaf the second and third scalars have magnitudes at most $`N(1+\delta)`$ and $N$ by doubling. The first scalar is the difference of the same signed integer form evaluated on $A$ and $B$.

Represent each intermediate integer as two nonnegative binary words added, minus two other such words added. Use the raw bit and three zeros initially. Subtraction interchanges the positive and negative pairs on the second input. Thus each sign separately needs to reduce four words to two. Use two layers of carry-save addition, each reducing three words to two by ordinary full adders, returning the parity bit at its position and the majority bit one place higher. There is no ripple. This is the [three-to-two step described by Wallace, pp. 14–15](https://www.ece.ucdavis.edu/~vojin/CLASSES/EEC280/Web-page/papers/Arithmetic/Wallace_mult.pdf#page=1). Allow two more positions per recursion level so even unused leading carries fit. There are $O(1+d)$ bits per entry. At level $k$ there are $`7^k(N/2^k)^2`$ entries. Summing this geometric increase and charging each physical adder once gives $`O(7^d(1+d))`$ gates and output bit occurrences in total.

At a leaf, a bit of weight $`2^h`$ is used in (12) with the sign and weight absorbed into one form. Its charge is $`2^h N^2(1+\delta)`$. Going backwards, if charges per unit of bit weight are at most $J$ on the outputs of one full adder, the input charges per unit are at most $3J$, since a carry has twice the weight. Two layers cost at most a factor nine. Each first-argument entry is used at most four times in (14). Hence

```math
 W_{ia}\le 36^d N^2(1+\delta),\qquad
 H=\frac{(36^d N^2+q)(1+\delta)}{q(1-\delta)}
 \quad\text{suffices}.                                             \qquad (15)
```

For fixed contrast this is polynomial. No dependence on the minimum spacing between the allowed matrices is needed. This is a Boolean calculation on two **tuple labels** to certify factors, with rows and columns evaluated separately. It uses no maximum or objective-dependent column choice. Even if Boolean gates are implemented with binary maxima on bits, an adder takes a constant number via conjunction, disjunction and complementation. The width count here is for the products themselves.

## Coincidences, counts and scale

For any point of the box use any convex combination of corners, combining the column functions for the same word. This is exact since the deficit is affine in the translation. Distinct corner sums cannot collide in this example. The box directions change only selector-left pairs and the first selector singleton. Equality of two sums would require a change of $`2H\gt1`$ in a selector-left pair whenever any corner bit differed, impossible for binary words. Within a corner the word is determined. Give corner prescriptions priority and choose one common vector at each remaining sum. The same value is required on all its decompositions at every price. Zeros of the sum are exactly the tied words with a maximizing translation, by the two nonnegative terms. No optimum or tie is discarded.

This proves (9). In the construction the local table (13) depends on at most three column input bits per gate. Each factor in (12) depends for its support on at most the one output bit of $B$ and the fixed word query. The other correction factors also use one bit. Thus these coordinates have $`M_\ell\le8`$, and only the $pq$ coordinates of (3) require the exponential allowance. This gives a check on the logarithmic scale of (10). It does not presume minimality of the constructed factors.

One can choose a smaller scale. For $`N=2^d\le\min(t,p,q)`$ block the three index sets into groups of size at most $N$. Apply (14) independently to each triple of groups, padding each block with zeros. A tuple bit is used in at most $`\lceil q/N\rceil`$ triples. Thus replace $`36^d N^2`$ in (15) by $`\lceil q/N\rceil 36^d N^2`$ and keep the other terms. The required radius is $`O_\delta(N^{1+\log_2 36})`$ and the width is

```math
 O\big(D+tpq\,N^{\omega_7-3}\log(2N)\big).
```

For example any fixed power growth $`H=n^\epsilon`$ with $`\epsilon\gt0`$ suffices eventually for a polynomial saving from cubic in balanced sizes, by choosing a sufficiently small positive power for the block side. A larger radius just increases the unused oriented products' coefficients. Unit radius remains open here.

## Comparison

[The continuous control (32)](../dense-mixtures/repeated.md) at `045ae13d5bd828b1c537374acf54b7b4b91db15c` gives the same width order with a freely designed addition. [The sign box](../sign-cell-control/proof.md) at `bd1bd4a02e622d70f1cfa200eddbc886edd15cab` has a different winner at every sign matrix and pays for errors by completing squared distances. The second segment family distinguishes the **other** input uniformly over the weights. Here its disagreement pays through (13) with bounded local truth tables. The conclusion about every minimum needs the optimizer premise in (20), which the sign box itself lacks. Neither arithmetic multiplication alone nor counting the box vertices would prove a nonnegative width bound.
