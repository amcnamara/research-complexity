# One dilation pays all residuals

**KERNEL · [slack](../../../../../../OBLIGATIONS.md) · sufficient condition.** Fix a body $Q$ of lift cost $a$ in the [direct table](../../../../MODEL.md), with no joint solution assumed. Put $`d=\mathrm{rank}(G)`$. Suppose every full winning region has target nonnegative rank $d$. If the shifted coefficients below have common nonnegative width $b$, one dilation gives joint width at most $`b+a`$ and hence $`B(n)\le b+2a`$.

**Model check.** At $`j=|A\cap V|`$ substitution gives $`-u_A(p(x))=t(1-s)+(s-t)j+\binom j2=g(s+1-t+j)\ge0`$. The zero word is tight throughout the simplex. A lift of the sum gives fixed slacks at each word plus vertex and dual multipliers at each finite attained maximum, even with free equations and unbounded fibers. Thus $`B(n)\le V(C_n)`$, with no inherited floor. Single and double label words in mode $`(0,0)`$ or $`(1,0)`$ and the empty payload in mode $`(0,1)`$ span the constant, single and pair readings. The [historical comparison](../om-kernel/segment.md#model-and-scope-check) uses this same span and one extra factor for the other part at **one fixed order** only.

**Extension.** Use closed cells $`K_q=\{\lambda:T_\lambda(q)=0\}`$. The full ones cover by finiteness and closure. At a relative interior point of a nonempty $`K_q`$, choose a full cell containing it. Its defining deficit is affine nonnegative on $`K_q`$ and vanishes there at this point, hence on all of $`K_q`$. Use any full cell for an empty region. Choose a width-$d$ target factorization on each full cell and use the chosen containing one at $q$. Write it as $`\sum_i c_{qi} f_{qi}(x)`$. Full-dimensional restriction preserves the rank of the affine word functions. Thus the $d$ word factors are independent and the coefficients on that cell are unique linear combinations of word evaluations. Extend by those combinations. Then $`G_\lambda(x)=\sum_i c_{qi}(\lambda) f_{qi}(x)`$ everywhere by affine spanning.

For each index choose $`M_{qi}\ge0`$ making $`H_{\lambda,qi}=c_{qi}(\lambda)+M_{qi}T_\lambda(q)\ge0`$. It suffices to dominate $`-c_{qi}/T(q)`$ at the finite subdivision vertices of positive deficit. At zero deficit the chosen basis already works. Affine interpolation on each closed cell proves the assertion even arbitrarily close to a tie.

**Common factors.** Write $`H_{\lambda,qi}=r_\lambda^\top j_{qi}`$ at width $b$, and $`T_\lambda(q)=u_\lambda'{}^\top v_q`$ by the $a$ negative slacks. Choose $`\gamma\ge1`$ at least $`m_{qx}=\sum_i M_{qi}f_{qi}(x)`$ for every vertex and word. Then

```math
  G_\lambda(x)+\gamma T_\lambda(q)
   =r_\lambda^\top\sum_i j_{qi} f_{qi}(x)
       +u_\lambda'{}^\top\big((\gamma-m_{qx})v_q\big).
```

All factors are nonnegative. The residual scales **columns**, so the $a$ slots are paid once. The vertices of $`\gamma Q`$ are exactly the scaled vertices, with unchanged lift cost. This pays every losing column too. No bound on real magnitudes is needed. The identity uses no restriction on signed corrections in the original table. It gives no converse from arbitrary joint factors. Inverting the local word factors can introduce negative entries.

**Adverse test.** At $`r=1`$ use vertices $`0,z,z/2+e_s,e_t`$ with $`z=e_{tv_1}-e_{tv_2}`$. Their readings are $`0,X,X/2,-1`$ for $`X=\lambda_1-\lambda_2`$. The third vertex wins only on the tie and the fourth never wins. In the first cell use $`(-X,2\lambda_1,\lambda_3)`$ with word factors $`(G_2,(G_1+G_2)/2,G_3)`$ for pure target rows $`G_i`$. Swap the first labels on the second cell. Assign the first basis to both exceptional vertices. Only the first coefficient needs a shift. With vertices numbered from zero, use multiples $`1,1,2,1`$ respectively, giving $`T_1,T_0,2T_1,1+T_1`$. Thus five shared functions suffice. The third multiple is sharp for that basis since $`T_2=X/2`$ for $`X\gt0`$. Dilation two suffices. This tests the extension, with no claim of optimal bases.

At `c9e4ddef8ada2220513290f1a20f8a72733c434b`, [GROUP (17)](../om-group/slice.md#exact-width-of-a-single-translated-slice) bounds slices separately. [GROUP (33)](../om-group/local.md) starts with a joint solution and changes the body. [DUAL](../om-dual/exposed.md) obstructs restricted repairs of a given dictionary. None supplies or excludes the optimized common $b$ here.

[Dilation.lean](Dilation.lean) checks the composition, its signs and the sharp tie calculation. Four Lean 4.19.0 reports at trust zero use only `propext`, `Classical.choice` and `Quot.sound`. [dilation.py](dilation.py) checks 6,144 exact entries, all 32 relevant words and all four vertices at 48 mixtures including six ties and perturbations of size $`10^{-60}`$. The general geometry is by hand. No priority or independent verification claim.
