# Combining parity tables across outputs

**CONSTRUCT · joint construction test for [binary.md](binary.md).** A slot below contributes to many different positions in a requested matrix. One may represent each desired direction by any real combination of eligible slots. The rank test rules out an asymptotic improvement when two slots suffice per position, even after removing a common space of directions of low dimension. A real three-term dependency defeats the binary substitution step. The unrestricted question remains open.

## Construction and bill

Take a set $`D\subseteq[m]\times[j]`$ of $d$ entries. Use the space $E$ of all real $`m\times j`$ matrices vanishing off $D$. For a sign query $x$ and a binary word $T$ of length $m$, write $`\chi_T(x)=\prod_{i:T_i=1}x_i`$. Thus $`\chi_{A+B}=\chi_A\chi_B`$ with binary addition. Write $`e_i`$ for a binary coordinate vector and $`u_s`$ for an output coordinate vector. Choose a binary tag $`S_s`$ for each output. The task at entry $`(i,s)\in D`$ has frequency

```math
 T_{is}=S_s+e_i .
```

Choose $n$ slots. Each slot $h$ has a fixed real direction $`v_h\in\mathbb R^j`$ and an affine flat $`H_h`$ of dimension $`b_h`$ over the two-element field. The design test is

```math
 u_s=\sum_{h:\ T_{is}\in H_h} c_{ish} v_h \qquad ((i,s)\in D). \qquad (4)
```

All coefficients in (4) are real. A single slot may participate in arbitrarily many equations. In particular counting the costs of individual output lists separately here would be incorrect.

Write $`H_h=A_h+\mathrm{span}\{B_{h1},\ldots,B_{h b_h}\}`$ using a binary basis. For each $`T\in H_h`$ write $`T=A_h+\sum_r\alpha_r(T) B_{hr}`$. Store one measurement per $`y\in\{-1,1\}^{b_h}`$ at slot $h$,

```math
 W\longmapsto
 \sum_{(i,s)\in D:\ T_{is}\in H_h}
      c_{ish} W_{is}\prod_{r:\alpha_r(T_{is})=1}y_r .
```

For $x$ select $`y_r=\chi_{B_{hr}}(x)`$, multiply this reading by $`\chi_{A_h}(x)v_h`$ and sum over slots. By (4) the result is $`\sum_{(i,s)\in D} x_i\chi_{S_s}(x) W_{is}u_s`$. Multiply each coordinate by its tag sign to recover $`W^\top x`$. This works for every output combination with one selection. It costs at most $n$ probes and $`L=\sum_h2^{b_h}`$ labels. In particular $`n\log_2(2L)=o(d)`$ along a sequence of such designs would refute the proposed lower bound by the first test in [binary.md](binary.md), using a difference or sum of two sign calls for a bit call. The terminal table acts on many positions jointly.

## Why some real cancellations are necessary

Put $`C=\sum_h (1+b_h)\le n\log_2(2L)`$. Suppose the same eligibility pattern admits vectors and recovery coefficients over the binary field for a subset $F$ of the demands, with the corresponding binary output units. Then

```math
 |F|\le C . \qquad (5)
```

Indeed attach the augmented word $`(1,T_{is})`$ as a second tensor factor to each output unit. For fixed $s$, these words are independent over the binary field. The first coordinate of any vanishing combination forces its coefficient sum to be zero, leaving a relation among distinct $`e_i`$. Different output units are independent too. With binary recovery vectors $`w_h`$, the tensors lie in

```math
 \sum_h w_h\otimes \mathrm{span}\{(1,T):T\in H_h\},
```

of dimension at most $C$. This proof would mix two fields if one used the actual real $`v_h`$ in that tensor product.

## A two-slot obstruction over the reals

Let $F$ be any subset on which (4) can use at most two nonzero coefficients per demand. We have

```math
 |F|\le 4 C. \qquad (6)
```

Choose a uniform order on output positions, and normalize each nonzero real vector by its first nonzero entry in that order. For each coordinate separately map zero to zero and each distinct nonzero normalized value appearing there to an independent uniform bit. Use the same bit for equal values at that coordinate in all vectors. This gives one binary vector per slot.

A one-slot equation survives with probability at least one half. For a genuine two-slot equation at $s$, the two vectors away from $s$ are nonzero proportional vectors, since the two coefficients cancel there. Their supports away from $s$ coincide. With probability at least one half the first position of the union of their supports is outside $s$. After normalization the vectors then coincide away from $s$ and differ at $s$, as proportional full vectors could not solve this genuine pair. Their binary sum is $`u_s`$ with conditional probability one half. A single draw therefore retains at least $`|F|/4`$ demands in expectation. Use a draw with at least that many and apply (5). The argument allows arbitrary overlap and arbitrary conditioning of the real vectors.

More generally, fix **any** subspace $`U\subseteq\mathbb R^j`$ of dimension $r$. Let $F$ consist of all demands that admit a representation modulo $U$ by at most two eligible vectors. Then

```math
 |F|\le mr+4C. \qquad (7)
```

In the quotient choose a basis among the images of the $j$ output units. At most $r$ output positions, hence at most $`mr`$ demands, are discarded. Write all projected vectors in this basis and use (6). In particular one cannot defeat (6) merely by adding a common set of $`o(d/m)`$ helper directions.

There is a concrete constraint on any remaining construction. Fix one representation per demand, choose a maximal collection of disjoint triples of slots, each triple taken from a single representation's support, and let $a$ be its size. After removing their union every support has at most two slots left. Use the span of that union for $U$ in (7). This gives $`d\le3ma+4C`$. A strict saving thus requires at least $`(1-o(1))d/(3m)`$ disjoint triples in every such maximal collection. This restriction concerns this particular design, with no conclusion for general lists.

## A real failure of binary substitution

Take three outputs and six slots $`A,B,C',P,Q,R`$, with directions

```math
 u_1,\ u_2,\ u_3,\ u_1+u_2,\ u_2+u_3,\ u_3+u_1
```

in that order. Use ten rows, zero output tags, and the following demands. Each row lists all eligible slots at its unit frequency. Set each flat to the binary span of the unit frequencies where that slot is listed. No other unit belongs to that span.

| Row | Eligible slots | Requested output positions |
|---|---|---|
| 1 | $A$ | 1 |
| 2 | $B$ | 2 |
| 3 | $`C'`$ | 3 |
| 4 | $`P,B`$ | 1 |
| 5 | $`P,A`$ | 2 |
| 6 | $`Q,C'`$ | 2 |
| 7 | $`Q,B`$ | 3 |
| 8 | $`R,A`$ | 3 |
| 9 | $`R,C'`$ | 1 |
| 10 | $`P,Q,R`$ | 1, 2, 3 |

The first nine equations force the binary vectors uniquely if binary recovery is attempted. The first three must be units. Each of the last three vectors must have both listed unit coordinates and zero in the other one. These vectors span only the even-parity plane. Thus **no reassignment** over the binary field solves the last row. Over the reals the three pair sums have determinant two, and for example $`(P-Q+R)/2=u_1`$ in vector notation. This is the familiar characteristic distinction for the triangle of pair sums. The example isolates the first failed step. Here every slot has dimension three, giving $`C=24`$ versus $`d=12`$, so it provides no asymptotic improvement.

In fact any design with zero tags and linear flats has $`d\le\sum_h b_h`$ over the reals. For each $i$ count independent requested outputs at the common frequency $`e_i`$ by the number of eligible slots. A flat of dimension $`b_h`$ contains at most $`b_h+1`$ unit vectors, and at most $`b_h`$ when it is a linear space. With affine flats the general bound is $`d\le C`$. A real escape here would require varying the tags as well as defeating (7).

## Comparison and exact tests

The characteristic issue is classical. For example the binary matrix in [Peña and Sarria, v3, Theorem 3](https://arxiv.org/pdf/1905.00003v3#page=3) has full column rank off the characteristics dividing a prescribed integer, and loses one rank otherwise. The three pair columns here meet that hypothesis for the integer two. Their rank inequalities concern an arrangement of subspaces. Here one must price the eligible frequencies at every slot and simultaneously recover all specified output units. We make no priority claim for the field dependence.

[parity.py](parity.py) checks all 512 binary tails after the forced singleton positions and the six genuine pair tests under all 48 choices of coordinate order and bits for the value one. Each pair retains exactly twelve of those choices when counting the sufficient event in (6). It also checks all 1,024 sign words on all twelve data units for two choices of tags. For this decoder check one can replace each linear span by the smaller **affine** hull of the frequencies used at that slot. Zero tags then need 24 stored labels. The nonzero tags represented by the bit masks $`5,131,26`$ need 60. Both select six labels across all outputs. Real coefficients are tested after clearing the denominator two.
