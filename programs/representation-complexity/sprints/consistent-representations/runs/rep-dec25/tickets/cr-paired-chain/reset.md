# A sharp single-link test and a control with many exceptional coefficients

TIMING · `rep-dec25/cr-paired-chain` · [simulation](../../../../../../OBLIGATIONS.md) · 26 December 2026 UTC · candidate

Use both real coordinates of both states at every site, as in [the formal identity](chunk.md). Two sites with the full-rank link require **exactly six real outputs**, even with arbitrary coefficient vectors and only a final norm condition. A positive rank-one link takes exactly four. With a growing number of the full-rank links separated by rank-one resets, 32 outputs suffice in total. On this control the prefix test can have all its mixed classes exceptional, with long differences and no change to the vector. Thus one would need to exploit the uninterrupted interactions in any argument from the number of exceptions alone.

## Exact cost for two sites

Absorb positive boundary weights into the four input variables on each side by square-root scaling, an invertible change. Write the two pairs at the left as complex numbers $a,b$ and those at the right as $c,d$, simply to name their real coordinates. The required polynomial is

```math
(|a|^2+|b|^2)(|c|^2+|d|^2)+|b|^2 |d|^2 .
```

Use the two real coordinates of each of

```math
ac+b\bar d,\qquad -ad+b\bar c,\qquad bd. \qquad (1)
```

The first two are the quaternion product of $`a+b\mathbf j`$ and $`c-d\mathbf j`$. For a rank-one link, absorb its two factors at adjacent sites and use only the first four outputs. Four are necessary in that case by fixing any nonzero input on one side, giving a positive definite quadratic form in the other four real variables.

Suppose now that five real outputs suffice for the full link, padding with zeros if needed. Plug in successively the first, second and third right basis vectors. Write $`A,A',B`$ for the resulting real five-by-four matrices acting on the left variables. Then

```math
A^\top A=(A')^\top A'=I,\qquad
B^\top B=\mathrm{diag}(1,1,2,2).
```

All pairwise cross matrices are skew by the zero mixed coefficients on the right. In particular $`J=A^\top A'`$ is skew, and

```math
I-J^\top J=(A')^\top(I-AA^\top)A'
```

has rank at most one. A real skew matrix has its positive singular values in equal pairs, by its orthogonal block diagonal form. Thus at least three singular values equal to one force all four. Consequently $`A'=AJ`$ and $`J^2=-I`$.

Now $`C=A^\top B`$ is skew and $`(A')^\top B=-JC`$ is skew, so $`JC=-CJ`$. The matrix $`C^\top C=-C^2`$ commutes with both $C$ and $J$. It is nonzero since projection to the image of $A$ can lose at most one of the four dimensions of the image of $B$. Take a unit eigenvector $x$ of positive eigenvalue. The vectors

```math
x,\quad Jx,\quad Cx,\quad JCx
```

are mutually orthogonal and nonzero. Indeed $`J,C,JC`$ are skew, $J$ is orthogonal, and $`\langle Cx,JCx\rangle=0`$. All four have the same eigenvalue for $`C^\top C`$, so this matrix is scalar. But $`B^\top B-C^\top C=B^\top(I-AA^\top)B`$ has rank at most one, while subtracting any scalar matrix from $`\mathrm{diag}(1,1,2,2)`$ gives rank at least two. This proves the lower bound.

The same argument gives six for **any** positive two-by-two link of rank two. Permute the states on one side if necessary and use positive diagonal row and column scalings to reduce to three ones and a lower right entry $`\lambda\gt1`$. Scale the last complex output of (1) by $`\sqrt{\lambda-1}`$. In the proof the last two diagonal entries become $`\lambda`$. Any longer chain with a positive full-rank link also requires at least six outputs by fixing single-letter inputs at all other sites. This last conclusion does not grow with the length. The fixed-form question differs from the worst length over all sums of squares on a Segre variety as studied in [Blekherman, Dunbar and Zhou, Section 1](https://arxiv.org/pdf/2612.06574#page=1).

## Resets and coefficient collisions

Take $`2n`$ sites with unit boundaries, using $M$ within pairs and the all-ones matrix between pairs. These are separate full-rank pairs after factoring at the resets. To handle the six real outputs $`y_0,\ldots,y_5`$ of a pair, act on coordinates indexed by five bits. Put

```math
J_i e_x=(-1)^{x_1+\cdots+x_i} e_{x+e_i}
\quad(1\le i\le5),\qquad
T(y)=y_0 I+\sum_{i=1}^5 y_i J_i.
```

Here the coordinate index changes by a single binary flip. Each $`J_i`$ is orthogonal and skew, and for two different flips exactly the later sign detects the earlier flip. Hence they anticommute, giving $`T(y)^\top T(y)=\lVert y\rVert^2 I`$. This is the standard signed-permutation form of Clifford composition, as in [the earlier construction](../cr-build/labels.md#upper-bound-and-edge-charge) at `9710b9a50d7d03281abdee22ad5db5d66bb278a7`. Multiply on a common tree of pairs with the same two-site split inside each pair. Take one fixed column. The 32 outputs have the required squared norm for all real inputs. The amplitude cost is $`O(n)`$, all joint ranks are bounded by an absolute constant, and separate explicit squares with final sum cost $`O(n^2)`$.

For the [prefix test](profile.md#prefix-restriction-and-a-charge-for-exceptions) at `4948551ca0b389828869b660a573cf6a57ca6baa` take the binary slice using just the real part at each state. The normalized transfer of a pair of zeros is $I$. For a pair of ones, (1) gives the normalized transfer

```math
R=(I+J_4)/\sqrt2,\qquad R^2=J_4,\qquad R^8=I.
```

Use $t$ separated intervals aligned to whole pairs, fixing all outside letters to zero. In each interval choose $q$ different prefix lengths of the form $`8j+1`$ **in pairs**. Then all $`q^t`$ normalized word vectors of that test equal $`R^t e_0`$. The lengths can have arbitrarily large gaps. For example use $`j=0,g,\ldots,(q-1)g`$ with positive integer $g$ and allocate at least $`8(q-1)g+1`$ pairs per interval. Allow an additional gap pair between intervals. Thus the test gives

```math
B=\binom{q+1}{2}^{t}-q^t .
```

Every mixed coefficient in the prefix restriction of the normalized vector is nonzero, since every ordered summand has inner product one. This uses the very same statistic $B$ from (4) of the prefix test. With resets the aligned sum need **not** be the leading coefficient when varying just the remaining full-rank links. Equality at an uninterrupted chain's link is a separate restriction. Thus the example isolates the limitation of the statistic, while leaving that restriction intact for the main problem.

## Checks

[Lean](Reset.lean) checks the real six-output identity, the one-row obstruction after scalar compression and the eighth power in real coordinates, with trust-zero reports using `propext`, `Classical.choice` and `Quot.sound`. [Python](reset.py) checks 1,984 exact integer prefix norms up to 31 pairs, and all 936 mixed classes for three separated intervals with four lengths each. The linear-algebra lower bound, all-length construction and asymptotics use the hand proof.

```sh
python3 -B "$T/reset.py"
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$T/Reset.lean")
node graph/github_math.cjs "$T/reset.md"
```
