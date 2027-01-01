# Two adverse tests for the wall rank review

[Run the exact checks](stress.py) with `python3 -B stress.py` in this directory. These are local controls of the [pinned argument](https://github.com/amcnamara/research-complexity/blob/c934d1e0d30bc7d91e5072061d61d592fdf33ef9/programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/tickets/ac-escape-pruned-rank/pruned-rank.md). The first deliberately omits the large incidence guarantees. The second tests the full allowance for interference between two groups. Neither replaces the existence proof.

## A subcube and a collapsed fiber

Take six bits, payload $x$ of three bits and three omitted bits $b$. Use the coordinate projection $`H_{(x,b)}\mapsto H_x`$. Let each value of $b$ have two groups, one per high payload bit. Each group consists of one pair on each side, with low residues $0,1$ on the first side and $2,3$ on the second. Use unit weights, $D=64$ ratios, and one incident group per full terminal. As in the parent use

```math
 B(x,y)=4(x+y)-|x-3y|-|y-3x|,\qquad P_j=\min(f,jg).
```

* At the center with gap $`|b|`$ only the all-zero lift is tight. In each sector that lift must serve both sides. Even slack suppliers cannot replace a terminal, since the projected nonterminal rows use two to four distinct payload labels within one group.
* At the origin all eight lifts coincide over each payload label after projection. Retain first-side terminals only at $b=0$ and second-side terminals only at $b=1$, using binary names. Redirect every ratio in these groups to the required side. Discard the other groups. Near each simple wall the corresponding block equals eight times the vanishing gap, so the terminal changes slope by a factor of $`1+8D`$ or $`1+8\sum_{j=1}^D j`$. This is an exact cover after removing every ratio.
* Alternatively keep representatives $`(0,1,1,0)`$ in residue order. Both surviving groups in a sector must keep all ratios. Their projected ratio columns are identical in pairs since their operands agree. On the simple wall of payload $4$, probing the first sector gives $`[8I\mid8I]`$. The gaps in the test are $`2^{28}(|x|-1)^2+(4j+e)x_1+4x_2`$ with $`e=-1,0,1`$ and bits indexed from the low end. The tie demands force physical comparisons even when value columns coincide.

For the $`8^4`$ representative choices per sector the counts with zero, one or two groups meeting both sides are $2408$, $1576$ and $112$. For every nonempty subset of four local terminals the check tries all $`3^4`$ fixed actions on the two pairs of absolute values. For each resulting pair of lists it tests all three actions at each ratio against the prescribed Hamming contacts. Nonnegativity makes the simultaneous zero demand a separate requirement on each ratio. This checks the need for both the large-set hitting bound and the repeated-pair control.

For the original readings the script uses one full contact per label with Hamming penalties weighted by powers of $128$. It checks strict suppliers and a nonzero terminal difference even for a mixing change of $`1/(2^{127}+1)`$. This finite check is supplemented by the dense-sample argument in the review.

## An oblique map with three independent contributions

Use $`n=k-1\ge11`$ and the origin. Write $`u_i`$ for singleton words. The common map on normals

```math
 AH_{(x,b)}=H_x+b\sum_{\ell=4}^7 x_\ell H_{u_{\ell+4}}
```

is linear in the listed input coordinates and rational. All images are in the smaller cone, with the $b=0$ images already generating it. The test group uses two singletons, the $b=0$ lifts of $`u_1,u_2`$. Probe on the $`u_3`$ wall. The other group has two pairs with $b=1$, one pair at positions $4,5$ and one at $6,7$. Its four image supports are disjoint.

Use smaller gaps $`L(|x|-1)^2+\sum_i p_i x_i`$ with $`p_1=a,p_2=s,p_3=0`$. Split the following four values equally between positions $`\ell,\ell+4`$ for $`4\le\ell\le7`$. Give any remaining positions price $L$ in this gap convention.

```math
 (6L+9a,\ 2L+3s,\ 3L+2a,\ L+2s).
```

At $a=s=0$ precisely the desired triple vanishes. The other side values there are $16L,8L$, so just ratio two ties. For $s=4$, $`a=4j+e`$, $`j=1,2,3`$ and $`e=-1,0,1`$, the block formulas give

```math
 f=16L+6s+18\min(a,s),\qquad
 g=8L+4s+4\min(a,3s).
```

For both $`L=2^{18}`$ and $`L=2^{107}`$ the centered differences at these three probes give the identity on the test group and the following matrix on the other group's first three ratios.

```math
 \begin{pmatrix}0&0&18\\0&8&0\\4&0&0\end{pmatrix}.
```

Its determinant is $-576$. A single tied ratio at the triple can coexist with changes in both of its side functions. All three vectors in the rank estimate can be needed locally. This observation gives no assertion about simultaneous losses over all groups.
