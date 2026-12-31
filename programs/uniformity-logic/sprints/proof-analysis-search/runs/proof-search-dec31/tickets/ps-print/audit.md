# Which proof analysis bounds agree at the same size?

**Specific obstruction.** The polynomial-time claim in Corollary 6.9 is for threshold Frege at one fixed depth. Substituting ordinary depth-two Frege changes the proof system. Theorem 8.5 covers that ordinary system but gives a quasipolynomial time bound. Corollary 6.8 concerns the production of refutations on particular families. These are compatible statements. None gives a time lower bound.

## First test

Write $n$ for the variable count of the underlying CNF $`\varphi`$, and fix the same positive integer $c$ throughout this test. In both papers a decision instance has the form $`(\varphi,\pi,1^s)`$. Membership requires satisfiability of $`\varphi`$ and an outer proof $`\pi:Q\vdash\neg\mathrm{Ref}_s(\varphi)`$. The bracket $`[n^c]`$ means $`s\ge n^c`$. It imposes no upper bound on the binary size $`\lvert\pi\rvert`$. In these two editions the inner statement allows up to $`s+1`$ Resolution clauses, including the final empty clause. See [the November paper, §2.3](https://arxiv.org/pdf/2611.08305v1#page=21) and [the December paper, §2.1.3](https://arxiv.org/pdf/2612.22676v1#page=18) and [equation (6.33)](https://arxiv.org/pdf/2612.22676v1#page=53).

| Printed result | System and quantifiers | Object and cost |
|---|---|---|
| [November, Theorem 8.5](https://arxiv.org/pdf/2611.08305v1#page=57) | Any $Q$ that p-simulates $`\mathrm{PK}_2`$, for each $`c>0`$. Depth two constrains formulas in the simulated ordinary system. No exact depth is imposed on $Q$. | $`\mathrm{PAP}_Q[n^c]`$ is stated NP-hard under quasipolynomial-time many-one reductions. |
| [December, Corollary 6.8](https://arxiv.org/pdf/2612.22676v1#page=52) | There exist $`d_8\in\mathbb N`$, $`\delta>0`$ and two unsatisfiable families with polynomially many variables and clauses in their index $r$. One threshold depth $`d_8`$ works for every $`k\in\mathbb N`$. | Polynomial-size, P-uniform $`\mathrm{TC}^0_{d_8}`$-Frege refutations of $`\mathrm{Ref}_{\lfloor 2^{\delta r}\rfloor}(\psi_r)`$ and $`\mathrm{Ref}_{r^k}(\gamma_r)`$. No PAP reduction time is specified here. |
| [December, Corollary 6.9](https://arxiv.org/pdf/2612.22676v1#page=53) | There exists $`d_9\in\mathbb N`$ such that for **every** $`c\in\mathbb N`$, $`Q=\mathrm{TC}^0_{d_9}`$-Frege. | $`\mathrm{PAP}_Q[n^c]`$ is stated NP-complete under polynomial-time many-one reductions. Neither corollary states a weak pigeonhole premise. |

Take $`s=n^c`$ in the two decision languages. Both admit this value. Neither statement promises that every produced instance lies on this boundary. The corollaries give no numerical depths, no equality $`d_8=d_9`$ and no single polynomial uniform in the exponent.

Even granting a common eligible $Q$, compare time on the **same source length** $L$. The quasipolynomial category includes $`L^{\log_2 L}`$, which exceeds $`L^a`$ for any fixed $a$ once $`L>2^a`$. It also includes $`L^2`$. Thus the category alone neither certifies nor excludes polynomial time. The actual running times remain unverified.

There is a second scale issue. Corollary 6.8 gives no explicit running-time formula in the family index $r$ for its exponential branch. Even the unary field alone would have length $`\lfloor 2^{\delta r}\rfloor`$ in a PAP instance at that value. A polynomial bound in that length cannot be read as polynomial in $r$. The corollary itself concerns refutations, with no input PAP triple.

## Where a direct identification first fails

[Theorem 8.4](https://arxiv.org/pdf/2611.08305v1#page=57) requires $`\mathrm{Res}\le_p S_1\le_p S_2`$ and polynomial growth from $`S_1`$ to $`S_2`$ under substitutions of polynomial-size depth-two formulas. For a constant $`c>0`$ and time-constructible $t$, **both** the unsatisfiable formula sequence and the $`S_1`$ proofs of $`\neg\mathrm{Ref}_{r^{c+1}}(\psi_r)`$ must be $`\mathrm{TIME}[t(r)]`$-uniform. The formulas have at most $r$ variables and $`\mathrm{poly}(r)`$ clauses. The printed conclusion is many-one hardness for $`\mathrm{PAP}_{S_2}[n^c]`$ in time $`\mathrm{poly}(t(n))`$.

Even matching $`k=c+1`$ in the polynomial branch of Corollary 6.8 leaves a gap at that same index. A count of $`r^2`$ variables satisfies a polynomial bound and exceeds $r$ for $`r>1`$. This tests the two hypotheses, without asserting the actual family has that count. The corollary also expressly assigns uniformity to the refutations. It does not separately state uniformity of the underlying CNFs or the simulation and substitution hypotheses. Those identifications remain **unverified**. Corollary 6.9 stands as a separate printed claim.
