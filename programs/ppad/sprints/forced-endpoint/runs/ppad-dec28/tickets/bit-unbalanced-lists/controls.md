# Distance three, including the other components

These fixtures test the direct read charges in [the earlier physical bound](../bit-approximate-labels/physical.md) at `5ed01174db6581d1e13e566054be1268a13ae82b`. All label positions are counted. Each fixed fixture uses $M=m$ with the identity label. A constant output print on a specified old instance is a literal projection on that singleton. None of these fixtures implements a projection on all two-edge instances.

## One block

Use a flag $a$ and a triple $`z_1,z_2,z_3`$. Write the proposals on these four coordinates as

```math
                    F=(1,a,a,a),\qquad G=(z_1,0,0,0).
```

Set every padding position to zero in both maps. Use the flag first for red, or put a constant zero colour coordinate first for blue. Use this same pair as the old instance. Suppressing the fixed zeros, $G(F(x))=(a,0,0,0)$, so the only edges form the path $`0000\to1000\to1111`$. The zero source is valid. The terminal sink has the correct colour and zero label errors, with no detached endpoints. Its full distance from the first successor is three.

There are three forward reads, all naming $a$, and one backward read naming $`z_1`$. Every other row is constant. This uses at most three jointly at each coordinate, and every nonconstant table is unary. With two reserved name fields, two arity bits and four truth entries per row, the target print costs $`4m\lceil\log_2(m+1)\rceil+12m`$ bits plus framing even for a constant print. No old print bits need be copied on that singleton. This attains equality in the two direct charges $`D\le R_F`$ and $`D\le3R_G`$ for distance $D=3$. It says nothing about handling all independent query addresses.

## Parallel blocks and all endpoint labels

Put a fixed blue coordinate first, use $s$ blocks in the above order and set $m-1-4s$ remaining coordinates to zero. As an old two-edge instance use one flag at the first block, a constant one on that flag in the successor, and copies of this flag at all other block positions. The predecessor copies the first triple bit to the flag and sets everything else to zero. This old instance has just the source path with final label one on all $4s$ block positions, zero elsewhere. The old list has no occurrence cap.

For the **target** use independent parallel copies of the one-block proposals. They make $3s$ forward and $s$ backward genuine reads at joint cap three. Let $X(u)$ have flags $`u\in\{0,1\}^s`$ and zero triples, and $Y(u)$ have all flags one and the triple in each block equal to three copies of its corresponding bit of $u$. The only edges are

```math
                  X(u)\to Y(u),\qquad u\in\{0,1\}^s .
```

Indeed $G(F(x))$ resets everything except the flags. The only overlap is $`X(1^s)=Y(0^s)`$, giving the correct two-edge zero path. Every other nonconstant $u$ gives a detached edge. For weight $j$ with $`0\lt j\lt s`$, its source has $4s-j$ errors and its sink has $3(s-j)$ errors. All colours are correct. There are $`2^s-2`$ nonzero sources and $`2^s-1`$ sinks. Nonzero padding cannot occur at either end of a mutual edge.

For two blocks the error lists are $(7,7)$ at nonzero sources and $(0,3,3)$ at sinks. Here are the one-percent decisions.

| Width and readable length $m$ | Budget | Failing nonzero sources | Failing sinks |
|---|---|---|---|
| 9 | 0 | 2 | 2 |
| 299 | 2 | 2 | 2 |
| 699 | 6 | 2 | 0 |
| 700 | 7 | 0 | 0 |

The change in the last row comes from counting padding among the specified label coordinates. The path still has length two throughout. The 699 case shows why checking every sink would be insufficient to validate an asymmetric construction. In the lower bound it is legitimate to use just the zero-path sink because even that weaker requirement forces the stated costs.

## The bank test

A large opposite list really can move a useful lookup across many rows. Use two disjoint aligned blocks of size $`n=2^k`$ at physical positions $n$ and $2n$. For each $`0\le j\lt n`$ the large list sets row $2n+j$ to $`X_j`$ times the input bit at $`n+(A\mathbin{\oplus}j)`$. A small row in the other list reads $2n+A$. All names are fixed literals or complements of the low address bits with fixed prefixes. There are $n$ physical reads in the first direction and one in the second, with no repeated physical name on a print. If $X$ is supplied by old truth entries each is used once, and each bit of $A$ occurs $n+1$ times across the printed names.

On a word with a one just at position $n$ in the first block, the read returns $`X_A`$. Over all addresses, every large row can be the unique row reaching the useful coordinate. This rules out bounding the union of such rows by a constant times the number of useful input coordinates. With all unspecified rows zero, the large map sends zero to zero and the two lists by themselves give no valid source. The lookup identity alone provides no endpoint correspondence. The [first-departure argument](exit.md) leaves those outside rows unrestricted.

## Replay

Run `python3 -B controls.py`. The [script](controls.py) enumerates every possible mutual tail in the parallel blocks through seven blocks, checks red and blue one-block cases and 2,048 lookup entries. It also checks the partial-subcube marginals on 41,796 pinned literal systems, 8,100 pairs of two-input functions, and the lower-tail moment on 4,096 adaptive histories with overlapping header and address certificates. For each history it checks the read guarantee over all remaining assignments. These finite checks are separate from the asymptotic argument.
