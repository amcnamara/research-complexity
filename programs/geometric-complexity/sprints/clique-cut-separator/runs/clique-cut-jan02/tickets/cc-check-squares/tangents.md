# A linear certificate against false squares and incorrect bits

This is an independent soundness check of (3)–(4) of the [pinned construction](../cc-marginal-quadratic/fold.md) at `c01d4f5769b873f53e15ae2603b3fa43791c0d86`. Fix a binary name. The target digits below are constants in a proof about that name. The lift never receives them or selects constraints using them.

## One edge and one central system

Let $`H=2^w-1`$. Write $`P_i,Q_i`$ for the two raw bits and $`x=\sum_{i=0}^{w-1}2^i(P_i-Q_i)`$ for their decoded edge value. A private block for this edge sees its own raw fields and the public readings. Its four rows per position and one equation are

```math
A_i\le x,\quad A_i\le HP_i,\quad D_i\ge0,\quad D_i\ge x-H(1-Q_i),
\qquad a_e=\sum_{i=0}^{w-1}2^i(A_i-D_i).
```

At a binary name take the first upper row if $`P_i=1`$ and the second otherwise. Take the last lower row if $`Q_i=1`$ and the other lower row otherwise. The weighted sum of these slacks is $`x^2-a_e`$, hence nonnegative. It can vanish for any $`0\le x\le H`$ by taking the two products $`xP_i,xQ_i`$. This argument works through every cancellation and carry.

A single central block sees all $Y$ and $a$ and no raw bits. Write $`C_j=2^j-1`$. The endpoint equations are $`X_w=x,\ Z_w=a_e,\ u_w=0,\ X_0=Z_0=0`$. For $`1\le j\le w`$ the constraints are

```math
|u_{j-1}-u_j|\le X_j-X_{j-1},\qquad
|u_{j-1}+u_j-1|\le C_j-X_j-X_{j-1},\qquad
Z_j-Z_{j-1}=C_j(X_j-X_{j-1}).
```

The first rows imply $`x\ge0`$ without any promise on $a$. Each absolute value uses two physical rows. No bounds on the private variables are assumed.

## Tangents at the intended integers

For $`0\le x\le H`$ let $`b_j`$ be digit $j$ of $x$ with $`b_w=0`$. Let $`R_j=x\bmod 2^j`$. Put $`t_j=R_j`$ if $`b_j=0`$ and $`t_j=C_j-R_j`$ otherwise. Thus $`t_w=x`$ and $`t_0=0`$. Substitution of $`R_j=2^{j-1}b_{j-1}+R_{j-1}`$ gives two cases.

| Digits | Target | Selected right side $`\delta_j`$ | Multiplier $`m_j`$ |
|---|---|---|---|
| $`b_{j-1}=b_j`$ | $`t_{j-1}=t_j`$ | $`X_j-X_{j-1}`$ | $`C_j-2t_j`$ |
| $`b_{j-1}=1-b_j`$ | $`t_{j-1}=C_j-t_j`$ | $`C_j-X_j-X_{j-1}`$ | $`2t_j-C_j`$ |

Each selected multiplier is at least one since $`0\le R_{j-1}\le2^{j-1}-1`$. For completeness set $`(X_j,Z_j,u_j)=(t_j,t_j^2,b_j)`$. The selected row pair is tight, the other right side equals $`m_j`$ and covers absolute value one, and the difference of squares gives the equation.

For soundness consider **any real witness**. Use the affine tangent residual $`G_j=Z_j-2t_jX_j+t_j^2`$. Expanding the central equation in the two cases yields

```math
G_j-G_{j-1}=m_j\delta_j,\qquad
0=G_0\le G_j\le G_w=a_e-x^2 .
```

In the first case $`u_{j-1}-b_{j-1}`$ differs from $`u_j-b_j`$ by at most $`\delta_j`$. In the second it differs from the **negative** of that error by at most $`\delta_j`$. The triangle inequality gives

```math
|u_{j-1}-b_{j-1}|+G_{j-1}\le |u_j-b_j|+G_j,\qquad
|u_i-b_i|\le a_e-x^2\quad(0\le i\lt w).
```

The raw block supplies the opposite sign. Every feasible choice therefore has **exactly** $`a_e=x^2`$ and all the correct digits. In particular fractional switches cannot enlarge the binary acceptance set. This test uses a weighted sum of affine rows fixed by the input, independently of the unknown intermediate states.

## Cost and scope

The cube costs $2N$, imposed edge by edge in the raw blocks. The local rules and central rules each cost $`4dw=2N`$. The remaining equations cost zero, and all other variables stay private. The central block can equate the affine projection of a single copy of the original lift to the recovered positive fields with zero negative fields. That copy retains every one of its original $p$ inequalities, even with unbounded fibers.

On required names the canonical encoding is also required and the exhibited square witness works. On nonnegative forbidden names the decoded array and every cut sign stay exactly the same. Negative coordinates already fail. A free name may inherit the decision of a different free name. This yields $`s\le p+6N`$. Erasing the privacy and square requirements gives $`p\le s`$, and [full dimension](dimension.md) gives $`p+6N\lt7p`$. The simulation pays for the supplied separator in full and gives no unconditional polynomial upper bound on $p$.

## Checks

[Tangents.lean](Tangents.lean) proves the digit transition, both affine residual bounds per step, and the error bound at any position for an arbitrary finite chain with the indicated target transitions. `C j` in the file is the constant for the step from $j+1$ to $j$. Lean 4.19.0 at trust zero prints only `propext`, `Classical.choice` and `Quot.sound`. Encoding the inputs, assembling the blocks and counting them remain manual.

[rows.py](rows.py) substitutes the endpoint and update equations and compares sparse coefficient vectors, leaving the private variables symbolic. For either sign of one digit error, propagate that sign to higher positions, reversing it at each reflected step. If the current sign is $`\alpha`$ (zero below that digit), use coefficients $`m_j-\alpha,m_j+\alpha`$ on the selected pair of slacks. These are nonnegative. The script checks that the sum is twice the top excess minus twice the signed error. It also checks the negative-input contradiction, the local upper combination and explicit feasible witnesses. Widths one through eight give 87,380 raw names including 43,435 negative names, 1,012 signed values counted by width and 7,172 signed digit certificates. This is an exact coefficient check at small widths, separate from the all-width proof.

```sh
D=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-check-squares
python3 -B "$D/rows.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Tangents.lean")
```
