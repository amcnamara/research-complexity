# A binary tree with few states still has an expensive local cost

Let $`n=2m\ge4`$, $`N=\binom n2`$ and use all perfect matchings $x$ and all odd cuts $y$ of the clique. Put $`b_e=x_e y_e`$. Each matching has exactly $m$ relevant bits. A cut can realize **every odd pattern** on these bits, by taking one endpoint of each desired matching edge and no other vertices. This fact is essential in what follows.

## Local model and bound

For each row the following choices may depend arbitrarily on the entire matching.

* Arrange the matching edges as leaves of a rooted full binary tree, once each. Extra leaves fixed to zero are harmless, so one may use all $N$ edges.
* Each leaf reads its crossing bit. Each internal vertex sees only the two child states as information about the cut. Each vertex deterministically sends one of at most $q$ states to its parent and incurs a nonnegative real cost, using its local information and the row. The cost itself is not a separate message.
* Assign vertices to distinct slots in a common list. The assignment, functions and tree are fixed before seeing the column. Unused slots cost zero. In each slot factor its matrix of costs over the original rows and columns. Let $B$ be the sum of their exact nonnegative ranks.

Assume on every pair that the costs sum to $`\sum_e b_e-t`$, where $`0\lt t\le1`$ may depend arbitrarily on $n$. Then, for an absolute constant $`c\gt0`$,

```math
 \binom{N+B+2q-1}{2q-1}\ge c\,2^{mH_2(1/3)}. \qquad (5)
```

Here $`H_2`$ is binary entropy. This forces $`B=2^{\Omega(n)}`$ at bounded $q$, even if width is counted by ordinary real ranks of the nonnegative cost matrices. With at most polynomially many slots some single slot is exponentially costly. Since the left side is at most $`(N+B+1)^{2q-1}`$, polynomial total width requires $`q=\Omega(n/\log n)`$ states. The parameter $q$ counts the possible values of the message.

The familiar parity merge is included. Charge $`(1-t)b_e`$ at the leaves and $`2t p_Lp_R`$ at a fork with child crossing parities $`p_L,p_R`$. This telescopes by $`p_L+p_R-(p_L\oplus p_R)=2p_Lp_R`$. The [ordered gates](gates.md) are another instance on a comb, reading the entering parity and the next bit. Their widths therefore cannot be made jointly polynomial by choosing an order separately for each matching. The proof below allows more general costs than a fixed telescoping formula.

## Choose a balanced subtree separately on each row

Descend from the root while a child has more than $`2m/3`$ matching leaves. At the stopping vertex take its heavier child. The selected subtree has $`m/3\le j\le2m/3`$ matching edges, collected in $`F_x`$ with endpoint set $`A_x`$. At least one third of the vertices lie outside this set. Fix a vertex $w$ avoided by at least a third of all rows, and retain just these rows. We have

```math
 |\{A_x\}|\ge c\,2^{m H_2(1/3)}. \qquad (6)
```

Indeed, fixing a particular $`2j`$-set as a mask forces the matching to stay inside the two shores. At most a fraction $`\binom m j/\binom{2m}{2j}`$ of all matchings can do that, by [the counting bound (3)](gates.md#counting-masks-more-sharply). This is $`O(2^{-m H_2(1/3)})`$ on the entire band. No independence of the tree from the matching is used.

Write $C$ for the sum of the selected subtree costs and $Z$ for its crossing count. Then

```math
 \mathrm{rank}(C)\le B,\qquad
 Z(x,y)=\sum_{e\in E}[e\in F_x]\, y_e,\qquad
 \mathrm{rank}(D)\le N+B,\quad D=Z-C .
```

For $C$, mask each slot by the row indicator that it was selected. Such masking cannot increase rank. This is why the choice of tree and subtree may use $x$ but must precede $y$.

## Separate the empty pattern using the exterior

Hold $x$ fixed and let $a$ be the binary vector of crossings within $`F_x`$. Write $`p(a)`$ for its parity and $`s(a)`$ for the outgoing state. The subtree cost only uses $a$ for information about the cut. Complete the remaining matching bits in two ways.

* For odd $a$, set every exterior bit to zero.
* For even $a$, set just the exterior matching edge touching $w$ to one.

Both completions are legal. The exterior subtotal $`R_x(p,s)`$ for the specified completion depends only on the chosen exterior and the transmitted state. It is nonnegative on every attained pair. Hence on **every** column with internal pattern $a$, including other exterior completions,

```math
 D_x(a)=t-(1-p(a))+R_x(p(a),s(a)).
 \qquad (7)
```

In particular $`D_x(0)=-C_x(0)\le0`$ and $`D_x(a)\ge t`$ on every odd pattern. There are at most $`2q`$ possible values in the row. If the transmitted state is just parity, then $`D_x(a)=D_x(0)+\alpha_x p(a)`$ with $`\alpha_x\ge t`$. No nonlinear change is needed in that case.

For general states write $`V_x`$ for the distinct row values. Apply a different real polynomial on each row,

```math
 H_x(a)=\prod_{z\in V_x\setminus\{D_x(0)\}}
          \frac{D_x(a)-z}{D_x(0)-z}.
```

This is the indicator of $`D_x(a)=D_x(0)`$. It equals one at zero and vanishes on every odd pattern. Its degree in $D$ is at most $`2q-1`$. No lower bound on the nonzero denominators is needed. This interpolation is only a test of ordinary real rank.

## A triangular matrix of Fourier coefficients

Use columns indexed by **all** subsets $U$ of $`V\setminus\{w\}`$, adding $w$ exactly when $U$ is even to obtain an odd shore. Duplicating identical cuts preserves ranks. Since $`w\notin A_x`$, the transformed row depends only on the shore bits in $`A_x`$. For every subset $T$ of the free coordinates write

```math
 \widehat H_x(T)=\sum_U H_x(a(U))\,(-1)^{|U\cap T|}.
```

If $`T\not\subseteq A_x`$, flip a coordinate of $`T\setminus A_x`$ to see the coefficient vanish. At $`T=A_x`$ the sign is the internal crossing parity sign, by summing the endpoint bits on the selected matching edges. It is positive everywhere that $H$ is one. At least the empty $U$ contributes, so $`\widehat H_x(A_x)\gt0`$. Choose one row for each distinct mask and use these masks as frequency columns in increasing size order. The resulting triangular matrix has nonzero diagonal. Taking Fourier coefficients is a common linear transformation on columns. Therefore $`\mathrm{rank}(H)\ge|\{A_x\}|`$.

For the other direction let $`d=\mathrm{rank}(D)`$ and take a basis of its row space. Every row of $H$ belongs to the span of coordinatewise monomials in these $d$ rows of total degree at most $`2q-1`$, including the constant. Counting monomials proves (5) by (6). This is the proof of [Alon, Lemma 2.3, pp. 4–5](https://web.stanford.edu/class/cs114/readings/JL-Alon.pdf#page=2) applied to a rectangular matrix and with row-specific polynomials. The common spanning family is independent of their coefficients.

**Parity-only refinement.** If the state is just parity, the rows $`p(a)`$ are $`(1-\chi_{A_x})/2`$ on these columns. The distinct nonempty masks give independent rows by orthogonality. From (7), subtract a row constant and rescale rows to get $`B\ge|\{A_x\}|-N-1`$. For a row-dependent comb select the prefix ending at the $`\lfloor m/2\rfloor`$-th matching edge on that row. This improves (6) to $`\Omega(2^m)`$ by the same count, hence also gives $`B=\Omega(2^m)`$ on these combs.

**Limit.** With $`m+1`$ states we can pass the entire count in each subtree, charge zero below the root and put the original matrix at the root. This says nothing about its width. The bound also does not apply to a local cost allowed to inspect the whole cut, to a cut-dependent ordering, to randomized averages charged only after mixing, or to arbitrary regrouping across slots. Restricting an odd-degree row family to its perfect matchings transfers the obstruction whenever the local model survives the restriction.

## Checks

[Tree.lean](Tree.lean) takes the exterior identities, the signs of the costs and the empty input as hypotheses. It proves the short interpolation product and positivity of its full parity coefficient. The two axiom reports list only `propext`, `Classical.choice` and `Quot.sound`. The balancing, counting, triangular minor and degree-to-rank steps are hand arguments. Use the same environment as [Prefix.lean](gates.md#a-narrow-example-and-checks).

```sh
lean +leanprover/lean4:v4.19.0 --trust=0 -DwarningAsError=true Tree.lean
python3 -B tree.py
```

[tree.py](tree.py) uses all 10,395 perfect matchings at twelve vertices to select 322 distinct masks with two, three or four internal pairs. On one row per mask it checks every free shore, using addition modulo two or four with carry costs and final subtraction at the root. All 322 full coefficients are positive in each transformed family. With four states, **270 raw full coefficients vanish** before interpolation. Thus the direct parity test on the untransformed deficit would lose rows. These examples test the proof mechanism and do not establish the asymptotic lower bound by themselves.
