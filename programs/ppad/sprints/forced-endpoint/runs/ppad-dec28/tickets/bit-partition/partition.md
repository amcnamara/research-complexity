# Exact communication for a common endpoint colour

For $n\ge 1$, a product of unary descriptions on $`m=3n+1`$ coordinates has deterministic communication cost $`n+1`$ bits. Both parties learn the colour. Every pair has a valid source and just one other endpoint. The only nontrivial path has length one or two. Even here the cost grows linearly in $m$.

## Partition and costs

Fix the [source and endpoint conventions](https://github.com/amcnamara/research-complexity/blob/42aa24a52fe90123a9fdf7eb7d71019900045588/programs/ppad/CONTROL.md). Alice owns **all** successor records and Bob **all** predecessor records, including wiring and truth tables. This cut was fixed before choosing protocols or comparing results. The prediction was that merging labels can erase a rectangle obstruction yet leave a full-rank promised product. The example uses disjointness in place of the initially suggested equality or parity.

Use public dimension $m$, locality cap $K$ and format. For specificity, each of the $`2m`$ records has an arity field of $`\lceil\log_2(K+1)\rceil`$ bits, $K$ name slots of $`\ell=\lceil\log_2(m+1)\rceil`$ bits (one-based, zero for padding), and $`2^K`$ table bits. List genuine values first in lexicographic order and pad with zeros. Thus the printed length is

```math
N=2m\big(\lceil\log_2(K+1)\rceil+K\ell+2^K\big).
```

A self-delimiting public dimension prefix would add $`O(\log(m+1))`$ bits. Each side may read and preprocess its entire half. Count every transmitted bit in a deterministic binary tree, with turn and stopping determined by the transcript, no coins, advice about the pair or timing channel. Require the leaf to supply the answer with zero error on the promise. Measure maximum depth, allowing either answer on other inputs. The lower bound already holds on promised inputs. Local computation is free for this measure. Encoding and decoding costs below count it separately.

## A product with no free cells

Take local inputs $`x,y\in\{0,1\}^n`$. Write vertices as $`(c,t,w,f)`$ with a colour and three $n$-bit blocks. Use cyclic indices starting at zero and put $`(\rho t)_i=t_{i-1\bmod n}`$. The masks, complements and Boolean operations below act coordinatewise. Write $\mathbf0,\mathbf1$ for constant blocks.

```math
\begin{aligned}
 S_x(c,t,w,f)&=(t_0,\mathbf1,\rho t,\neg x\land\rho t),\\[0pt]
 P_y(c,t,w,f)&=(0,q,\mathbf0,\mathbf0),\qquad
 q_i=\begin{cases} w_i & y_i=0,\\[0pt] f_i & y_i=1.\end{cases}
\end{aligned}
```

Each output is a constant or a copy. Alice's last block copies a cyclic input for $`x_i=0`$ and prints a zero for $`x_i=1`$. Bob's choice is a wire name fixed by $`y_i`$ before evaluation. Neither party needs the other's input to print any bit. Each side can write its records or decode its private string in $`O(N)`$ bit work by scanning in order, including constructing or reading each wire index. The varying records recover the strings injectively. No preprocessing messages are needed.

Let $s$ be all zeros. Define

```math
u=S_x(s)=(0,\mathbf1,\mathbf0,\mathbf0),\qquad
v_x=S_x(u)=(1,\mathbf1,\mathbf1,\neg x).
```

Then $`P_y(s)=P_y(u)=s`$ and $`u\ne s`$. A mutual edge has a tail $a$ precisely when $`P_y(S_x(a))=a`$. This forces $`a=(0,t,\mathbf0,\mathbf0)`$ and

```math
t_i=\neg(x_i\land y_i)\land t_{i-1\bmod n}\qquad(0\le i\lt n).
```

One zero forces the whole cyclic block to vanish. The all-ones block works exactly for disjoint inputs. This exhausts **every** possible tail, so there is no extra edge, even in a component away from $s$.

| Input pair | Entire mutual graph apart from isolates | Only other endpoint | Colour |
|---|---|---|---|
| Some overlap | $`s\to u`$ | $u$ | Blue |
| Disjoint | $`s\to u\to v_x`$ | $`v_x`$ | Red |

## Exact leaf cost after grouping

A transcript fixes a rectangle because each new bit restricts only the sending party's side. Local substitution $`x\mapsto S_x`$ and $`y\mapsto P_y`$ pulls such a rectangle back to a rectangle. On the displayed product its colour must equal $`D(x,y)=[x\land y=\mathbf0]`$ everywhere.

The $`2^n`$ pairs $`(x,\neg x)`$ are red. Two such pairs with distinct first inputs cannot share a red rectangle. At some differing coordinate one of the crossed pairs has an overlap, hence is promised blue. The all-ones pair also needs a blue leaf. Thus at least $`2^n+1`$ leaves are necessary. Sending $x$ and returning the bit uses exactly $`n+1`$ bits and $`O(n)`$ additional local bit work on the product. If only Bob outputs, the exact cost is $n$ by omitting his reply and, for the lower bound, appending it to any such protocol.

One can also count both colours sharply. Over any field, complementing the column index gives the matrix $`[x\subseteq z]`$ of subset inclusion. In order of increasing cardinality this is triangular with diagonal one. The red matrix has rank $`2^n`$. For the blue matrix $`J-D`$ the empty row vanishes, and subtracting $D$ from the rank-one all-ones matrix loses at most one rank. Thus blue rank is $`2^n-1`$. Each colour matrix is the sum of the indicators of its leaves. The minimum total leaf count is $`2^{n+1}-1`$, attained by suppressing the reply for the all-zero row. These rank bounds persist for **every** completion of the full problem since every cell used is promised.

Setting both outputs of each extra coordinate to constant zero pads by zero, one or two coordinates. A mutual tail and head have zeros there. For $`m\ge4`$ this yields a communication lower bound $`\lfloor(m-1)/3\rfloor+1`$ at every fixed $`K\ge1`$, hence $`\Omega_K(N/\log N)`$. Padding up to a larger fixed $K$ keeps all unused slots explicit. The rank and leaf arguments are standard disjointness arguments. The contribution here is their local realization with a fixed partition, including the treatment of nonpath vertices.

## Verification

[Cycle.lean](Cycle.lean) uses Lean's standard library. Its block length is the successor of the Lean parameter. The declarations `source`, `tails`, `heads` and `others` establish source validity, both mutuality tests and the precise set of answers. `cycle` proves the recurrence step and `distinct` injects the complementary pairs and one additional overlapping pair into any transcript set satisfying correctness and the rectangle rule. The passage from a protocol to those hypotheses, counts, ranks and printed costs above are by hand.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-partition
(cd lean && "$HOME/.elan/bin/lean" -t 0 -j 2 -DwarningAsError=true "../$d/Cycle.lean")
```

Lean 4.19.0 checked all six printed declarations with only `propext`, `Quot.sound` and, for `others`, `Classical.choice`. This is a candidate derivation with no independent review credit. The [earlier indexed-input formulation](https://arxiv.org/pdf/1608.06580v2#page=14) of Babichenko and Rubinstein, Definition 4.5 and Corollaries 4.6–4.7, already studies a common first bit. Its data are vectors and indices per vertex for three logical bits, in place of the separate short maps used here. No priority claim or time lower bound follows.
