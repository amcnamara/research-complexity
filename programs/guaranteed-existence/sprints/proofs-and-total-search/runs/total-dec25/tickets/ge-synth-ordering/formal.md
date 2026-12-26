# Charging every formal side term in the balanced construction

**Candidate cost transfer.** [Potechin and Zhang, ICALP 2024, Definition 9 and Remark 10](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=5) exempt Boolean and complement equations. Suppose we require a formal polynomial identity in independent twin symbols and additionally charge each unit monomial multiplying a side equation. [Braulov, Filmus and Smal, v1, Lemma 3.1, Theorem 3.4](https://arxiv.org/pdf/2612.37676v1#page=10) give a general polynomial conversion. A generic polynomial overhead can change the coefficient of a squared logarithm in the exponent.

For [the balanced list](../ge-primal/proof.md) at `bd69bae5f5b897701484e3b7e60b639450b4a55f` let $C(n)=n+T(n)$ be the [reviewed cost](../ge-check-two/review.md) at `56464b631f16faf61c752bee85b0ce4d15356ea7`. For $`n\ge3`$ I obtain a formal identity keeping these same original terms with at most
```math
 H(n)\le \tfrac72 T(n)
```
additional unmerged unit occurrences. All are multiples of complement equations. Degree including each axiom stays at most $n$. This preserves the linear term as well as the leading term in the logarithm of the printed count. It gives an upper bound on the charged minimum. Evaluation still transfers the lower bound on unrestricted real mass.

## Local residuals

Use independent indeterminates $`x_{ij},x_{ji}`$ and write $`\delta_{ij}=x_{ij}+x_{ji}-1`$. For a nonempty set $A$ define
```math
 s_i(A)=\prod_{j\in A\setminus\{i\}}x_{ij},\qquad F(A)=1-\sum_{i\in A}s_i(A).
```
Use $A+i$ for adjoining a new vertex. Even off the complement variety, the next identities hold formally over the integers. First write the two-copy step on a nonempty set $S$ and distinct new labels $u,v$. For each $k$ put $`p=x_{ku},q=x_{kv}`$ inside the corresponding summand. Then
```math
\begin{aligned}
 M &= \sum_{k\in S}s_k(S)(p x_{uv}x_{vk}+q x_{vu}x_{uk}),\\[0pt]
 E &=-\delta_{uv}+\sum_{k\in S}s_k(S)
  (p q\delta_{uv}-p x_{uv}\delta_{kv}-q x_{vu}\delta_{ku}),\\[0pt]
 F(S+u+v)&=x_{uv}F(S+u)+x_{vu}F(S+v)+M+E .
\end{aligned}
```
Indeed the two new stars cancel directly, the constants leave $`-\delta_{uv}`$, and the old-star coefficient before subtracting $M$ is $`x_{uv}p+x_{vu}q-pq`$. Expanding the deltas verifies the displayed correction. Each local summand has degree at most $`|S|+2`$. For the difference step subtract $F(S+v)$ and replace the first two guarded copies by
```math
 x_{uv}\big(F(S+u)-F(S+v)\big)+\delta_{uv} F(S+v).
```
Expand only the last multiplier into a constant and the indicated stars.

For disjoint blocks $B,R$ of sizes $a,b$ use $`B_i=s_i(B), R_j=s_j(R)`$. The other formal step is
```math
\begin{aligned}
 F(B\cup R)={}&F(R)+\sum_{i\in B}B_i(F(R+i)-F(R))
 +\sum_{j\in R}R_j F(B+j)\\[0pt]
 &+\sum_{i\in B,j\in R}B_i R_j\delta_{ij}.
\end{aligned}
```
The mixed contribution before the correction is $`B_iR_j(1-x_{ji}-x_{ij})`$ per pair. The correcting terms have degree $a+b-1$. These calculations use no Boolean reduction.

## Total charge

Let $`H(2)=1`$ for the negative complement equation on a pair. For three through five,
```math
 H(n)=2H(n-1)+1+3(n-2),
 \qquad (H(3),H(4),H(5))=(6,19,48).
```
The corresponding triangle counts are $2,8,22$. From six onward take $`a=\lceil n/2\rceil`$, $`b=\lfloor n/2\rfloor`$. The difference step uses $`|S|=b-1`$. Its local correction costs $`1+3(b-1)+(1+b)=4b-1`$. Thus
```math
\begin{aligned}
 H(n)&=(2a+1)H(b)+bH(a+1)+a(5b-1),\\[0pt]
 T(n)&=(2a+1)T(b)+bT(a+1)+2a(b-1).
\end{aligned}
```
Since $`5b-1\le7(b-1)`$ for $`b\ge3`$, induction gives the claimed bound. Ancestor guards add at most the drop in order at each recursive call. In the difference step the side multiplier with the largest local degree costs at most $b+1$ including its equation, and $B_i$ adds $a-1$. Adding the full stars to the root proves the result. Explicit printing takes $`O(C(n)n\log n)`$ indexed bits with unit signs and polynomial time in that output.

For [independent ordered inputs](pairs.md#transport-of-the-proofs), take the same algebraic identity on the selected ascending coordinates and their twins. When replacing a directed factor $x$ by the formal twin of the reverse input $y$, write $`\delta_x=x+\bar x-1`$ and similarly for $y$. Use
```math
 x-\bar y=xy-\bar x\bar y-x\delta_y+\bar y\delta_x .
```
For $`\bar x-y`$ swap and negate. Each change needs two further side occurrences, so the side count is at most $`H(n)+C_D(n)-C(n)`$ at degree at most $n+1$. In either encoding the upper uses no square equations. If reverse literals instead have to be expanded into **ordinary monomials** without twin symbols, these bounds do not price that expansion.

## Reproduction

[formal.py](formal.py) uses the pinned generator through [pairs.py](pairs.py). It compares coefficients of ordinary monomials in the free ring on **all** directed symbols, checking the degree, absence of any repeated unordered pair within a product and side counts. For $3$ through $18$ labels the residual is zero. At $18$ it prints $10992$ original and $29065$ side uses. The induction and further ordered-input conversion are hand proofs. This check is separate from the pointwise verification of the reviewed construction.

```sh
tickets=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets
python3 -B "$tickets/ge-synth-ordering/formal.py" "$tickets/ge-primal/verify.py"
```
