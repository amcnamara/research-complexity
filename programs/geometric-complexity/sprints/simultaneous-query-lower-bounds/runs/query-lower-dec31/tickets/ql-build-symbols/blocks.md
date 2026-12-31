# Arbitrary real multipliers and groups of slots

**BUILD · stronger obstruction.** One may drop the magnitude hypothesis in [the first estimate](conditioning.md), and allow repeated directions within groups. The remaining geometric condition is on the output directions across groups. It concerns ordinary real inner products.

Use $`j=u`$ outputs, $`m\le u`$ independent signs, $`O(u)`$ slots and at most $u$ symbols per slot. Each slot contributes a fixed real output direction times an arbitrary real multiplier times the fixed scalar form at its symbol. The symbol and multiplier may be arbitrary functions of the whole word. For full recovery allow a fixed output basis and arbitrary common output sign tags, including the stipulated parity tags. Use the basis in which the target has these diagonal tags.

**Theorem.** Group the slots into groups of bounded size. Write $`E_g`$ for the span of the slot directions of group $g$, with orthogonal projector $`P_g`$. Suppose for different groups

```math
 \|P_g P_h\|_{\mathrm{op}}=O(1/\sqrt u).                         \qquad (1)
```

Then full exact recovery forces $`m=O(\sqrt u\log u)`$. No separation, independence or conditioning assumption within a group is needed. The conclusion also holds if the hypothesis is met after orthogonal projection onto any $`\Omega(u)`$ output dimensions, taking the spans again after projection. One may discard any set of words leaving relative density at least $`\exp(-O(\sqrt u\log u))`$ and allow $`O(u^{3/2}\log u)`$ arbitrary extra vector functions in the recovery span.

A slot may also split into copies with directions summing to its direction, using the same symbols and multipliers. Apply the theorem if the **expanded** presentation satisfies the hypotheses. For instance this covers a bounded number of mutually unbiased output bases with each slot a combination of a bounded number of basis vectors and each basis vector used a bounded number of times. Group the copies by basis vector. The copies need no new measurements. This test is about the existence of such a presentation. No slot count is inferred from a smaller distinct-label count.

## Quantitative statement

Retain a nonempty word set $`X_0`$ of log inverse density $`H_0`$ and a rank $J$ orthogonal projection $P$ as in [the set-up](conditioning.md#set-up-and-charge). For every row $i$ and output $s$, require

```math
 t_{is}(x)=P e_s\tau_s(x)x_i,\qquad |\tau_s(x)|=1
```

to belong to the sum of spaces $`U_g`$ of vector functions, plus a space of dimension at most $e$. For $n$ slots and alphabet size bound $q$, let group $g$ have $`k_g`$ slots. Put $`k=\max_g k_g`$ and $`L\ge\max(1,\sum_g\dim U_g)`$. Each $`U_g`$ takes values in $`E_g`$. On each letter of a variable $`\sigma_g`$ with at most $`q^{k_g}`$ letters, the restriction of $`U_g`$ has dimension at most $`k_g`$. For slots use their joint address, and take the span of the functions $`P v_h\mu_h(x)\mathbf 1_{\{\sigma_h^{\mathrm{slot}}(x)=a\}}`$ for the corresponding slots and letters. Then $`L=\max(1,nq)`$ suffices. On a joint letter there is just one function per slot, even for completely unrelated, unbounded or vanishing multipliers. Matrix units give the required inclusion.

Use natural logarithms and put $`\gamma=\max_{g\ne h}\|P_g P_h\|_{\mathrm{op}}`$ with maximum zero when there is no pair. For any $`\kappa\ge1`$ set

```math
 K=32\kappa^2L^3,\qquad H_* = H_0+(n\log q+1)/\kappa,\qquad
 F_* = 2\gamma^2\big(n^2+k\kappa L\log(Kkq^k)\big).
```

For $`n\ge1`$, the bound is

```math
 mJ/2 \le 8n(H_*+k\log q+1)+4jH_*+16F_*+4e.                      \qquad (2)
```

Taking $`\kappa=\sqrt u`$, $`q=u`$ and $`L=nu`$ proves the theorem. In particular, when the other size hypotheses hold with $`k=O(1)`$, the quantitative bound gives $`m=O((1+\gamma\sqrt u)\sqrt u\log u)`$ by taking $`\kappa=\sqrt u/(1+\gamma\sqrt u)`$ rounded up to at least one.

## 1. A sign law controlling every subsequent reweighting

Write $`H(p)=D(p\Vert p_0)`$ where $`p_0`$ is uniform on the whole cube and $D$ denotes relative entropy. Write $`\mathcal H`$ for Shannon entropy, $`p_g`$ for the law of $`\sigma_g`$ under $p$, and $`d_g(p)`$ for the dimension of $`U_g`$ restricted to the support of $p$. Over all probability laws on $`X_0`$ minimize

```math
 \kappa H(p)+\sum_g\mathcal H(p_g)+L^{-1}\sum_g d_g(p).
```

A minimum exists by compactness. Ranks can drop at vanishing probabilities, giving lower semicontinuity. Comparison with the uniform law on $`X_0`$ gives $`H(p)\le H_*`$. Fix a minimizer and work on its support. Put $`d_g=d_g(p)`$.

For **every** probability law $r$ supported there we have

```math
 \sum_g D(r_g\Vert p_g)\le\kappa D(r\Vert p).                       \qquad (3)
```

Indeed the rank terms are constant in the relative interior of this face. At $p$ the first derivative toward $r$ vanishes since motion in both directions is possible. The exact remainder after subtracting the linear part from the entropy terms is $`\kappa D(r\Vert p)-\sum_g D(r_g\Vert p_g)`$, by expanding the logarithms. It is nonnegative by minimality along the open segment, then by continuity at its endpoint. This includes $r$ on smaller supports.

Also **every** surviving nonzero function in each individual group has nonzero probability at least $`\delta=1/(16\kappa^2 L^2)`$. If the probability is $`z\le1/2`$, condition on whether this function is zero. The mean increase in $`H(p)`$ is binary entropy $`h(z)`$. Address entropies cannot increase on average by concavity. The rank of this group drops by at least one on the zero branch, with no rank increases. Thus $`2\kappa\sqrt z\ge\kappa h(z)\ge(1-z)/L`$. Here $`z\log(1/z)\le\sqrt z`$ and $`-(1-z)\log(1-z)\le z`$. This proves the assertion, which is automatic for $`z\gt1/2`$.

## 2. One common weight controls all group bases

Let $`B_g(x)`$ have as columns any basis of the restricted group, viewed at $x$. Omit zero groups. There is a single scalar weight $`0\lt w(x)\le1`$ with $`\mathbb E_p w\ge1/2`$ such that for

```math
 M_g=\mathbb E_p w B_g^\top B_g,\qquad A_g(x)=\sqrt{w(x)} B_g(x) M_g^{-1/2}
```

we have

```math
 \mathbb E_p A_g^\top A_g=I_{d_g},\qquad
 \sum_g\|A_g(x)\|_{\mathrm F}^2=K(1-w(x))\le K .                   \qquad (4)
```

To prove this, minimize over weights in $`(0,1]`$ on the support

```math
 \sum_g\log\det M_g+K\mathbb E_p(w-1-\log w).
```

All $`M_g`$ are positive definite. For each group there is $`c_g\gt0`$ such that every unit vector $a$ satisfies $`\|B_g(x)a\|^2\ge c_g`$ on a set of mass at least $`\delta`$. For each fixed $a$, use its finite nonzero support and the preceding paragraph. The same set works in a neighborhood at half its positive minimum, then take a finite subcover of the unit sphere. Put $`R=\mathbb E_p(-\log w)`$. Jensen on this set yields $`M_g\succeq c_g\delta\exp(-R/\delta) I`$. Thus the objective is bounded below by a fixed constant plus $`(K-L/\delta)R`$. The coefficient is positive, so a minimizer stays away from zero.

Differentiate at each word and divide by its positive probability. The derivative is $`\sum_g\mathrm{tr}(M_g^{-1} B_g^\top B_g)+K(1-1/w)`$. At $`w=1`$ it is nonnegative and at a minimum there must also be nonpositive. Thus it vanishes everywhere. Multiply by $w$ to get (4). Taking expectation gives $`\mathbb E_p w=1-\sum_g d_g/K`$. The same weight multiplies every column and every target by $`\sqrt w`$, preserving the joint inclusion.

## 3. Charge group overlaps by conditional covariance

Use the inner product in $`L^2(p;\mathbb R^j)`$. Regard $`A_h`$ as an isometry from its coefficient space to this space. Fix a group $h$. On letter $a$ of $`\sigma_h`$ the matrix

```math
 C_a=\mathbb E_p[\mathbf 1_{\{\sigma_h=a\}}A_h^\top A_h]
```

has rank at most $`k_h`$ by the restriction premise. Take its positive eigenpairs $`(\lambda_t,z_t)`$, with unit eigenvectors, indexing $t$ over all letters and writing $`a(t)`$ for the letter. We have $`\sum_t\lambda_t z_t z_t^\top=I`$, $`\sum_t\lambda_t=d_h`$ and at most $`k_h q^{k_h}`$ terms. Introduce probability laws

```math
 \frac{r_t(x)}{p(x)}
 =\frac{\mathbf 1_{\{\sigma_h=a(t)\}}\|A_h(x)z_t\|^2}{\lambda_t}
 \le K/\lambda_t.
```

By (3), and the bound of squared Hellinger distance without the factor one half by relative entropy, we get

```math
 \sum_{g,b} e_{gb}\le\kappa d_h\log(K k_h q^{k_h}),\qquad
 e_{gb}=\sum_t\lambda_t(\sqrt{r_{t,g}(b)}-\sqrt{p_g(b)})^2 .         \qquad (5)
```

Indeed the sum is bounded by $`\kappa\sum_t\lambda_t\log(K/\lambda_t)`$. Use entropy of the weights $`\lambda_t/d_h`$ and $`d_h\ge1`$. The Hellinger estimate follows from $`-\log v\ge2(1-\sqrt v)`$ on positive ratios, summing over the support of the first law.

On a word with letter $a$, $`A_h(x)`$ kills the kernel of $`C_a`$ by positivity. Expanding any vector in the remaining at most $`k_h`$ eigenvectors and applying Cauchy–Schwarz therefore gives

```math
 A_h(x)^\top A_h(x)\preceq
 k_h\sum_{t:a(t)=a}\|A_h(x)z_t\|^2 z_t z_t^\top.
```

Restrict this bound to letter $b$ of group $g$ and average. Using $`r\le2p+2(\sqrt r-\sqrt p)^2`$ for nonnegative numbers gives

```math
 S_{gb}=\mathbb E_p[\mathbf 1_{\{\sigma_g=b\}} A_h^\top A_h]
 \preceq 2k_h p_g(b) I + D_{gb},\qquad
 D_{gb}\succeq0,\qquad \mathrm{tr}(D_{gb})=2k_h e_{gb}.              \qquad (6)
```

Here $`D_{gb}`$ sums the squared differences in (5) with their weights times $`2k_h z_t z_t^\top`$.

For $`g\ne h`$, enlarge the range of $`A_g`$ to the orthogonal sum of its separate letter restrictions. Let $`Q_{gb}`$ project onto one such restricted range of dimension at most $`k_g`$. Since that range takes values in $`E_g`$, we have

```math
 A_h^* Q_{gb} A_h\preceq \gamma^2 S_{gb}.
```

Indeed, on that letter first project the values in $`E_h`$ onto $`E_g`$, which costs at most $`\gamma`$ in norm. The left side has rank at most $`k_g`$. Taking its trace on its range and using (6) bounds the trace by $`2\gamma^2 k_h(k_g p_g(b)+e_{gb})`$. Summing over letters, ordered pairs of distinct groups and using (5) proves, for the concatenation $A$,

```math
 \|A^*A-I\|_{\mathrm F}^2
 =\sum_{h\ne g}\|A_g^* A_h\|_{\mathrm F}^2\le F_* .                 \qquad (7)
```

## 4. The surviving target energy

Let $T$ be the matrix of target columns multiplied by $`\sqrt w`$ in this same Hilbert space. Then $`\|T\|_{\mathrm F}^2=mJ\mathbb E_p w\ge mJ/2`$. For any law $r$ on words and rank $l$ orthogonal projection $Q$ on sign coordinates, the [Gaussian moment estimate](conditioning.md#3-count-target-energy) gives

```math
 \mathbb E_r\|Qx\|^2\le4H(r)+2l .
```

Indeed apply Jensen to $`\exp(\|Qx\|^2/4)p_0(x)/r(x)`$ under $r$. Thus the scalar covariance still has total excess above $4$ at most $`4H(p)`$. Multiplication by $`\sqrt w\le1`$ and projection by $P$ are contractions, so the target energy on any $d$ dimensions is at most $`4d+4jH(p)`$, as in the first estimate.

On letter $b$ of probability $`p_g(b)\gt0`$, a unit vector function $f$ supported there satisfies

```math
 \|T^* f\|^2\le p_g(b)(4H(p\mid b)+2),
```

where $`p\mid b`$ is the conditional law. For each output $s$, test $`\mathbb E_p[\sqrt w (P f)_s \tau_s x]`$ against a unit vector, use Cauchy–Schwarz on this letter and the rank-one moment estimate, then sum over $s$. Enlarge to the separate letter ranges as before. Since $`\sum_b p_g(b) H(p\mid b)=H(p)+\mathcal H(p_g)`$, summing yields $`2\|A^*T\|_{\mathrm F}^2\le 8n(H_*+k\log q+1)`$.

By (7), at most $`4F_*`$ eigenvalues of $`A^*A`$ are below $`1/2`$. The other left singular directions have projector bounded by $`2AA^*`$. The additional space needed for all targets has dimension at most $`4F_*+e`$ after orthogonalizing against those directions. Combining the two energy bounds proves (2).

This argument does not bound $`\gamma`$ in an arbitrary presentation. A candidate evading it must also evade allowed projections, splitting and regrouping, or exceed the stated costs. No efficiency of the auxiliary optimizing laws is required.

## Verification boundary

[GroupCharge.lean](GroupCharge.lean) proves the algebraic relative entropy remainder and (3) from stationarity and minimality, the arithmetic for the support threshold, and the coordinate Cauchy–Schwarz bound used before (6). [stress.py](stress.py) uses integer powers to check (3) with $`\kappa=2`$ on $65{,}568$ laws for four cyclic adjacent-bit products under a uniform reference law. It checks $15{,}625$ two-mode inequalities. Its rational leverage control uses a word of probability $`2^{-128}`$ with a multiplier as large as $`2^{2000}`$ and two almost identical functions. An explicit common weight retains half the mass and bounds leverage in either basis. If their difference isolates that rare word, its leverage necessarily exceeds the cap, explaining the rank term. The control tests feasibility, without computing the minimizing weights. The variational, spectral and asymptotic proofs are by hand.
