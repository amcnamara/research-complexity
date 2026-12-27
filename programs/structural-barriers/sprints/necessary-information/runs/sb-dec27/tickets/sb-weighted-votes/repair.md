# Repair with arbitrarily small rectangle weights

This lemma describes one field of an exact deterministic report. Its inputs are supplied by [the vote and removal proof](proof.md). The reader knows a public color of its question. The observer knows which questions of that color need repair. Neither index names nor supplier names are sent.

## One color

Fix a finite supplier set $F$ with probability $`\mu`$. For each question $z$ let $`A_z\subseteq F`$ be its support. A triangular list on questions $E$ consists of $`(x_i,z_i)\in F\times E`$ with $`x_i\in A_{z_i}`$ and $`x_i\notin A_{z_j}`$ for $`i\lt j`$. Write $`r(E)`$ for its greatest possible length, including zero.

Fix constants $`0\lt\eta,\rho,c\le1`$ and $`D\ge1`$. Let $E$ be the set of questions requiring repair in one color for this observer input. Assume

```math
\begin{aligned}
\mu(A_z)&\ge\rho,\qquad \mu(A_z\cap A_v)\ge c &&(z,v\in E),\\[0pt]
\mu\left(F\setminus\bigcup_{z\in J}A_z\right)&\le 2^{-\eta r(J)} &&(J\subseteq E).
\end{aligned} \qquad (1)
```

For a finite set of rectangle indices $I$, let $`U_i\subseteq F`$ have positive weights $`w_i`$ on the indices. Write $`\omega(B)=\sum_{i\in B}w_i`$. Each question uses indices $`T_z\subseteq I`$. Assume for some public bound $`L\ge1`$ that

```math
\begin{aligned}
\omega(I)&\le L,\qquad \omega(T_z)\le D,\\[0pt]
i\in T_z &\implies U_i\subseteq A_z,\qquad
\sum_{i\in T_z} w_i\mathbf1[x\in U_i]\ge\mathbf1[x\in A_z].
\end{aligned} \qquad (2)
```

For the actual labeling $`h:F\to[2^b]`$ the reader has a Boolean predicate $`t_z`$ constant on $`h(A_z)`$ for each $`z\in E`$. We must return that bit. The reader does not know $E$ or $h$.

**Claim.** For some integer $d$ depending only on the four fixed constants, the field length can be

```math
O\big(b\log(2L)+L(\log(2L))^{d+2}\big). \qquad (3)
```

The hidden constant depends only on those same constants. In particular $`L=O(b)`$ gives $`O(b^2)`$ bits, since for fixed $j$ the ratio $`(\log(2b))^j/b`$ is bounded for $`b\ge1`$. If $E$ is empty, send just padding of the prescribed length.

The proof sends two lists of masks on a short tuple of suppliers. A mask from an individual rectangle can give a wrong answer on a different question. For every such possibility the other list contains a mask of the whole support of that question. The reader tests these whole supports first.

## 1. One tuple that detects all required intersections

Put

```math
\alpha=\rho/(4D),\qquad
2^{-\eta d}\le\alpha/4,\qquad
\varepsilon=\alpha/(4d)
```

with $`d\ge1`$ integral. Choose constants $`\tau,\kappa\gt0`$ so that

```math
D^2\tau\le c/4,\quad D\tau\le\varepsilon/2,\quad
\kappa\le\min\{c/4,\rho\varepsilon/16\}.
```

Draw $`s=\lceil C\ln(2L)\rceil`$ independent suppliers $`x_1,\ldots,x_s`$ from $`\mu`$ for a sufficiently large constant $C$. For $`B\subseteq F`$ its mask is $`m(B)=\{j:x_j\in B\}`$. Put $`M_i=m(U_i)`$ and $`S_z=m(A_z)`$. Use ordered pairs, including repeats. Call a pair $`(i,j)`$ missed if

```math
\mu(U_i\cap U_j)\ge\tau,\qquad M_i\cap M_j=\varnothing .
```

There is a tuple with both of the following guarantees.

* The sum of $`w_i w_j`$ over missed pairs is at most $`\kappa`$.
* The weight of indices with $`\mu(U_i)\ge\alpha`$ and $`M_i=\varnothing`$ is at most $`\rho/8`$.

Indeed the two expectations are at most $`L^2\exp(-s\tau)`$ and $`L\exp(-s\alpha)`$, respectively. Choose $C$ making each expectation at most one quarter of its target and apply Markov's inequality and a union bound. This uses only total weight, independently of the number of positive terms.

For **all** $`z,v\in E`$, $`S_z\cap S_v\ne\varnothing`$. Otherwise $`M_i\cap M_j=\varnothing`$ throughout $`T_z\times T_v`$. Multiplying the two covering inequalities in (2) pointwise and integrating gives

```math
c\le\mu(A_z\cap A_v)
\le\sum_{i\in T_z,\ j\in T_v} w_iw_j\mu(U_i\cap U_j)
\le D^2\tau+\kappa\lt c.
```

The last bound charges terms below threshold by their total product weight, and all larger terms to the missed pairs. This proves pairwise intersection and nonemptiness of the full masks without a union bound over questions.

## 2. A short list of rectangle masks

For each $i$ put $`e_i=\sum_{j:(i,j)\text{ missed}} w_j`$. Keep indices satisfying all three tests

```math
\mu(U_i)\ge\alpha,\qquad M_i\ne\varnothing,\qquad e_i\le\varepsilon/2.
```

The last test discards weight at most $`2\kappa/\varepsilon\le\rho/8`$ since $`\sum_i w_i e_i\le\kappa`$. For each $`z\in E`$ we have

```math
\sum_{i\in T_z}w_i\mu(U_i)\ge\mu(A_z)\ge\rho.
```

The indices below $`\alpha`$ contribute at most $`D\alpha=\rho/4`$ to the sum. The two other tests lose at most $`\rho/8`$ each. Thus the weight of kept indices in $`T_z`$ is at least $`\rho/2`$.

For each actual mask $`S_z`$, the set of kept indices with $`M_i\subseteq S_z`$ therefore has weight at least $`\rho/2`$. Draw

```math
u=\left\lceil(2L/\rho)(1+s\ln 2)\right\rceil
```

times from the kept indices proportionally to weight. A given such mask fails to contain any selected mask with probability at most $`\exp(-u\rho/(2L))`$. There are at most $`2^s`$ different full masks. Fix a list meeting every containment requirement.

Containment here is only on the tuple. The selected index need not be in the original $`T_z`$. This distinction allows arbitrarily many questions with the same mask and different lists of rectangles.

## 3. All necessary overrides fit

For each selected index $i$ form

```math
E_i=\{z\in E:M_i\cap S_z=\varnothing\}.
```

For every $`z\in E_i`$, we have $`M_i\cap M_j=\varnothing`$ for each $`j\in T_z`$. By (2) and the row bound on $`e_i`$,

```math
\mu(U_i\cap A_z)
\le\sum_{j\in T_z} w_j\mu(U_i\cap U_j)
\le D\tau+e_i\le\varepsilon.
```

Consequently $`r(E_i)\lt d`$. In fact, if $J$ consists of the questions of a length $d$ list from $`E_i`$, then (1) implies

```math
\alpha\le\mu(U_i)
\le\sum_{z\in J}\mu(U_i\cap A_z)
+\mu\left(F\setminus\bigcup_{z\in J}A_z\right)
\le d\varepsilon+2^{-\eta d}\le\alpha/2.
```

There are at most $`(s+1)^d`$ distinct full masks from $`E_i`$. For a target $`S_z`$, use the positions **outside** it. Select outside positions successively so that some question of $`E_i`$ hits the new position and misses all previously selected positions. At most $d$ positions can be selected. At termination the union of masks from $`E_i`$ missing the selected positions is precisely $`S_z`$. It contains the target, and cannot include an outside position by the stopping rule. Padded lists of positions give the claimed count. Only the count matters to the reader.

## 4. One rule for all inputs

Send the $s$ labels $`h(x_j)`$, the $u$ selected rectangle masks, and for each of these the distinct full masks from $`E_i`$, in $`(s+1)^d`$ slots. Each mask takes $s$ bits. Pad with zero masks, which are ignored. The public parameters fix the length

```math
bs+us+us(s+1)^d.
```

First test all the nonempty full masks for constancy of $`t_z(h(x_j))`$ on their positions. If any is constant, return that bit. Every stored full mask meets the true $`S_z`$ for $`z\in E`$, so all such constants are correct.

Otherwise test the rectangle masks for constancy and use any constant found. For $`z\in E`$ some rectangle mask is contained in $`S_z`$, hence is constant. Any rectangle mask giving a wrong constant would have to miss $`S_z`$. But then $`S_z`$ itself was sent among that index's full masks, and the first test would have returned the right bit. This proves correctness. Use a default if neither test succeeds off the required domain.

All selections can be fixed by public tie breaking, including choices depending on the observer input. No random bits, input-dependent field sizes, hidden identifiers or precision parameters reach the reader.
