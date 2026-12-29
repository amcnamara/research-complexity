# One shared register that can normalize a change of two

An even change really can be forced. With both inputs fixed to one, a switch whose two raw outputs are fixed to zero has change two throughout the fiber. Its scalar is $`1/2`$. This invalidates the step of [discarding offers on even cells](../bit-joint-cell/rank.md#parities-and-offers) at `e5e55cc0101bef0e6e8853ed905ece324a549f91`. It does not by itself cover all inputs. For instance route the initial $`2n+1`$ ones to match a target with $n$ activities one, except for one extra one at a padded target. Every switch can be correct, and just one comparison has change one. In any partition all other cell changes vanish.

We give the entire [identity (8)](rank.md#why-this-covers-the-requested-choices), using even changes whenever one of a designated family is available. The [paired list](../bit-joint-cell/paired.md) at the same pin already suffices as an upper bound by choosing only odd cells. The following modification tests simultaneous even choices at the same order of cost.

## Partition and readings

Use $`K=\lceil\log_2 n\rceil`$, $`k=\lfloor\log_2 K\rfloor\ge4`$, $`J=2^{k-1}`$, $`b=J/2`$, $`l=\log_2 b=k-2`$. These are local parameters for this witness. In each of the 512 copies, divide each sweep separately into slabs of $l$ consecutive directions, allowing a short last slab. Vary $l$ label bits including those directions and fix all other bits in every possible way, giving cells of $b$ positions. In a final slab group comparisons in aligned batches of $b$ positions. Keep comparison pairs together.

Split off the $J$ first-row switches with input labels $`4b,\ldots,8b-1`$ as singleton cells $`T_0,\ldots,T_{J-1}`$ in order. Both inputs of each are constant one. Each of the four affected first-slab cells retains $`l-1\ge1`$ rows, with the singleton outputs as its entering word. Thus every cell change $`D_i`$ is the difference in weights of two boundary words, of length $b$ or two. In particular $`|D_i|\le b`$, including the residual cells. This cancellation uses the same actual wire value at both occurrences.

Pair the cells, pairing $`T_0`$ with its own residual. Label sides zero and one. The resulting number $g$ of groups is

```math
2g=\frac M b
\left(512\left(\left\lceil\frac m l\right\rceil+
\left\lceil\frac{m-1}l\right\rceil\right)+1\right)+J .
\qquad (17)
```

Use a balanced binary tree on the groups. The sum of the cell changes is $`2n+1-2\sum_j a_j`$ for raw activities $`a_j`$, hence odd. Expose the parity of the left child at each internal node, with the node parity defined by summing all descendant cell changes modulo two. Starting at the root descend left for one and right for zero. This reaches an odd group with exactly one odd cell. Let $`P_u`$ denote the conjunction of these path literals for group $u$.

Expose also the two raw outputs of $`T_0`$ as affine XORs of their original pairs. Their values are absent from the group parities since both go to its own group. The group parity image is the full odd space. Indeed, the graph on steps joined by wires is connected by the first complete sweep, and identifying steps of each group preserves connectivity. Its incidence columns generate every even vector by paths. The fixed root and left-child bits determine the group vector, so the left-child bits have rank $`g-1`$. Both extra bits are independent of them, giving

```math
r=g+1=\Theta(S/(K\log_2 K)).
\qquad (18)
```

## Register and printed list

Define one $k$-bit word for every original assignment. The high bit $E$ distinguishes two cases.

* If any $`T_j`$ has two zero outputs, put $`E=1`$ and write the least such $j$ in the remaining $`k-1`$ bits. Select $`T_j`$ and use $`1/2`$. Denote this complete word by $`z_j`$.
* Otherwise put $`E=0`$. Use the remaining bits for the odd side $t$ of the reached group, the sign $`\sigma`$ of its change and the $`k-3`$ bits of the magnitude index $p$ in $`D=\sigma(2p+1)`$. Select that side of the group specified by the affine path and use $`\sigma/(2p+1)`$.

This uses at most $`2J=2^k\le K`$ joint settings. The two readings at $`T_0`$ make a fiber with both outputs zero force the first case and the exact scalar $`1/2`$.

For each switch or comparison $v$, let $`C_{v,a}`$ be the original indicator of a complete forbidden lifted local setting $a$ and $`e_v(a)`$ its integer change. A step in a singleton cell is denoted by its cell name as well. For **every** singleton $`T_j`$ print the following for all its nonzero local patterns, with $`H_0`$ the two affine zero-output tests on $`T_0`$, and $`H_j=1`$ for $`j\ne0`$.

```math
\frac{e_{T_j}(a)}{2}\ C_{T_j,a}\,{\bf1}\{z=z_j\}\,H_j .
\qquad (19)
```

For the other case use [the reciprocal expansion (4)](../bit-logarithmic-helpers/normalize.md#one-shared-output-and-one-reciprocal-expansion) at `f1042abec81a545675a1af3423c3d1340807ba59`. On the $`k-3`$ index bits there are nonnegative weights $`c_U`$ summing to one with $`\sum_U c_U\prod_{h\in U}(1-p_h)=1/(2p+1)`$. To see this, in a uniform permutation of one distinguished token and blocks of $`2^{h+1}`$ tokens indexed from zero, record the blocks $U$ having a token before the distinguished one. The product tests that the distinguished token comes first among itself and the blocks of set bits. That set has $`2p+1`$ tokens. The weights are fixed permutation frequencies.

For **every** cell $i$ on side $`t_i`$ of group $u$, including every singleton, every $`v\in i`$, every forbidden local pattern $a$, both signs $s$ and every mask $U$, print

```math
s\,e_v(a)c_U\ C_{v,a}\,{\bf1}\{E=0\}\,P_u\,
{\bf1}\{t=t_i\}\,{\bf1}\{\sigma=s\}
\prod_{h\in U}(1-p_h).
\qquad (20)
```

Equations (19) and (20) are a **single list**, both reading the same word. For $`E=1`$ only the chosen singleton in (19) survives, contributing $`D_{T_j}/2=1`$. For $`E=0`$ only the selected cell in (20) survives. Summing the source patterns and then the masks gives $`D\sigma/(2p+1)=1`$. This includes errors of magnitude two and any opposite changes in the selected cell. No gate-inconsistent input to the definitions is required.

## Full charge

A singleton has four lifted patterns of change two and eight of change one. Its charge in (19) is eight. Count all rows, including rows impossible after substitution. The total mass is

```math
8J+2\sum_{v,a}|e_v(a)|\le 8J+1024S+32M .
\qquad (21)
```

There are at most $`12J+b(256S+16M)`$ terms, with at most $`8+\lceil\log_2 g\rceil+k+2`$ literals each. A common denominator $`2(b-1)!`$ costs $`O(b\log b)`$ bits. The weights may be computed by subset subtraction as in the pinned expansion, since the sum over subsets of a zero-bit set is the known reciprocal. Indexed terms including coefficients cost $`O(SK\log^2 n)`$ bits.

Compute all cell boundary bits by XOR and their parities by XOR separately from the integer counts. Balanced pairwise ripple additions of word weights use $`O(b)`$ binary gates per cell and depth $`O(k^2)`$, since level $h$ uses $`O(hb/2^h)`$ gates. Compare and subtract, and discard the low magnitude bit. Use a fixed sign at zero and the next $`k-3`$ bits even on unselected cells. Zero-pad singleton words to length $b$ if needed. Multiplex side and magnitude data by the first cell parity within a group and by the left parity above groups. Append the sign in the same selection. Separately form the $J$ two-zero flags. A balanced tree combines two candidate indices by choosing the left one if its flag holds and OR-ing the flags. A final multiplexer writes just the selected payload and mode. Only the specified affine readings and this one root word are used in the list.

The physical count is $`O(bg+kg+kJ)=O(S/\log_2 K)`$ binary gates and gate-input incidences at depth $`O(k^2+\log g)=O(\log n)`$. This includes the flags, both branches and all intermediate registers, with literal occurrences charged separately above.

## Simultaneous tests

Take $`n=32769`$, $`K=16`$, $`b=4`$ and $`J=8`$. Start all variable raw sites at zero. For any subset of the eight singletons put both outputs of its members at zero and both outputs of every other singleton at one. The changes at these singletons are two or zero and the residual cells receive an even number of ones. These choices change no group parity.

Pair the cells on labels $`0,1,2,3`$ and $`0,4,8,12`$ in the first two slabs of the first copy. Set their common wire at label zero to $x$, and put ones at labels $`0,4,8`$ at the second cell's output. Their changes are $`4-x,x-3`$. Four other cells are odd. One contains the last three initial ones at $`65536,65537,65538`$ and three in the third slab receive a single one each. Pair those four among themselves. This leaves the indicated group as the only odd group for both values of $x$. Pair all remaining cells consistently with (17).

For $`T_0`$ outside the subset, the same readings allow **each** of seven later singletons to be chosen with scalar $`1/2`$, or either member of the odd group at totals $`-3,3`$ when the subset is empty. With $`T_0`$ inside, the readings force its change two independently of the other choices. The four changes in the cell of total three at $`x=1`$ are $`2,2,-1,0`$. Using the even scalar on an individual change of two there would violate the common whole-cell scalar rule.
