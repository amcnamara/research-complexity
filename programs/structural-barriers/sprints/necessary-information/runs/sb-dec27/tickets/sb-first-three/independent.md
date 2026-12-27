# Seven values suffice for independent hidden normals

**Scope.** The [erased-symbol lower bound](https://github.com/amcnamara/research-complexity/blob/1c82382ee9d5fcaa24cb3bfdec61486b562eeaf9/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/erased_symbol.md) requires at least six values for the first separate message at pointwise error $1/3$. In its word problem, seven values suffice. The same upper bound works for the [ordered-pair task](https://github.com/amcnamara/research-complexity/blob/9d20bcc38cae2f78083b45fe3da375358b599753/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-short-input/proof.md#task) when the allowed hyperplanes have linearly independent distinct normals. This includes **all** observer sets of size at most two together. The argument does not by itself handle all sets.

## Equality with an erased symbol

A supplier knows a word $A$ over a finite alphabet. A receiver knows an index $u$ and a proposed word at every other coordinate, and must test agreement on all visible coordinates. Fix the pair of inputs first. Independently per coordinate $v$, publicly choose one of two ways to assign the symbols labels in $`\mathbb Z/7\mathbb Z`$.

* With probability $21/64$ give each symbol an independent label by drawing a uniform integer in $`[0,127]`$ and reducing modulo seven. Call this a full coordinate.
* With probability $43/64$ choose a direction $`d_v`$ by reducing a fresh uniform integer in $`[0,127]`$ modulo six and adding one. Give each symbol independently label zero or $`d_v`$ by a fair coin. Call this a binary coordinate.

All these choices are independent of the fixed inputs. The supplier sends the sum of the word's labels modulo seven. Use three fixed bits, leaving one string unused. The receiver rejects if $u$ is full. Otherwise subtract the sum of visible proposed labels from the message and accept if the result is zero or $`d_u`$. On agreement the acceptance probability is exactly $`43/64\gt 2/3`$.

Suppose there is a visible mismatch. Condition on a binary erasure. Fix a mismatching position $`j\ne u`$ from the inputs, and reveal all randomness outside $j$. Acceptance requires that the difference of two distinct symbols' labels at $j$ lie in a particular set of two residues.

* A full coordinate hits this set with probability at most $`38/128`$. Even fixing one label, the other has each atom at most $`19/128`$.
* At a binary coordinate, the difference has mass $1/2$ at zero. Each nonzero residue has probability at most $`11/128`$, since each possible direction has probability at most $`22/128`$ and the two signs each occur with probability $1/4$. Thus any two residues have mass at most $`75/128`$.

Including rejection at full erasures, the false acceptance probability is at most

```math
\frac{43}{64}\left(\frac{21}{64}\frac{38}{128}
                   +\frac{43}{64}\frac{75}{128}\right)
=\frac{172989}{524288}\lt\frac13.
```

The calculation allows arbitrarily many mismatches. The receiver need not know their locations. The label tables can be large and all sampling uses finitely many public fair bits. Neither the coordinate types nor the directions need to be sent.

## Which hyperplanes this handles

For a linear map $`R:D\to B`$ over the binary field, suppose the distinct allowed normals form an independent set in the dual of $D$. Extend them to a public basis of the dual and take its dual basis $`(e_v)`$ in $D$. Encode the word of symbols $`A_v=R(e_v)`$ in alphabet $B$. For the hyperplane of normal $u$, precisely the basis vectors other than $`e_u`$ form a basis for the hyperplane. Evaluating a proposed linear map $W$ on these vectors gives the visible word. Agreement is equivalent to exact restriction equality. Use the observer's prescribed diagonal test and table bit on acceptance, zero otherwise. This covers every false proposal, every legal reader position and every allowed color in the restricted task.

In the ordered-pair task write $`n_{u,0}`$ for all ones in slot $u$ and zeros elsewhere, and $`b_{u,ij}`$ for the two coordinates of that slot at labels $`(i,j),(j,i)`$ with $`i\ne j`$. Singletons use $`n_{u,0}`$. Pairs use $`n_{u,0}+b_{u,ij}`$. The repeated label $`(1,1)`$ and the disjoint unordered pairs give independence at each slot, and the slots have disjoint supports. Hence the seven-value code applies. The [six-value requirement](https://github.com/amcnamara/research-complexity/blob/1c82382ee9d5fcaa24cb3bfdec61486b562eeaf9/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/erased_symbol.md#at-least-six-messages) already uses a fixed two-element observer set. Thus the optimal fixed bit length on this subfamily is three for every balanced color, subject to that lower bound.

For three distinct positions, the normal of their triple is the sum of the three pair normals within the slot. Larger sets give further dependencies. Choosing a basis from the allowed normals would leave some erasures spread over several symbols. This is the first missing implication in applying this control to the full task. In particular, a four-bit lower bound cannot follow just from the erased-symbol problem.

[The finite check](independent.py) enumerates the difference laws and every two-residue acceptance set. It also tests independence and the triple relation at three through twelve positions. Run `python3 -B programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-first-three/independent.py` from the checkout root.
