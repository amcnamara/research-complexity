# Sharp exceptional exponent on the matching experiment

Fix the [finite test (38)](coverage.md). Let $`g=G(P)`$ be the minimum for exact homogeneous support on all real prices. Suppose

```math
3g+6D+4\le B,\qquad \log(B+2)\le c\sqrt N.
```

There is a single exact homogeneous graph within budget for which a **fixed singleton list** occurs on a set of probability at least

```math
\exp(-2T\log t-O(T))=\exp(-O(L)) \qquad (41)
```

under **every** compatible mask. On this set only one backward coefficient is negative. Its comparison is strictly off there, and strictly on at a common opposing price in the finite support. Thus the fixed-list probability in (38) is sharp up to absolute factors in the exponent, even with exactness on all real prices. At polynomial budgets the same holds for the probability that some mask needs fewer than the stated order of interactions, with the small constant in the lower bound. This does not give an upper bound on the number required at typical prices.

The graph uses at most $`(9+o(1))g`$ physical maxima by (37). V3 or separately V4 suffices for existence of a polynomial budget meeting the assumptions, as in [the two premise checks](charge.md#separate-upper-bound-premises). The construction itself uses only an arbitrary exact graph for this tractable control. All choices precede the price.

## An event on which separate stars are tight

Fix one side $S$ of size $2T$, leaving the other labels on its complement. At each stage require the $t$-set to contain exactly one remaining label of $S$, require that label to be the singleton paired outside the set, and require its partner also to belong to $S$. Each stage consumes exactly two labels of $S$. With $n$ labels left of which $s$ are in $S$, the conditional probability is

```math
\frac{s\binom{n-s}{t-1}}{\binom nt}\cdot\frac1t\cdot\frac{s-1}{n-t}
=\frac{s(s-1)}{n(n-t)}\frac{\binom{n-s}{t-1}}{\binom{n-1}{t-1}}.
```

Here $`n\ge N/2`$, $`s\le N/(t+1)`$ and $`t=o(N)`$. Every factor in the last binomial ratio is at least $`1-4/t`$ for large $N$. Multiplying over stages gives probability at least $`\exp(-O(T))(2T)!/N^{2T}`$. Since $`T=\Theta(N/t)`$, this proves (41), independently of the final completion and noise.

Let $`F=h_P`$. Write $`E_i`$ for the edges incident to label $i$ staying within its side. Use

```math
H(w)=\frac12\sum_i\max_{e\in E_i}w_e.
```

Use a chain for each star, with the previous maximum as the first slot and the next edge as the second. Each hinge in such a chain has a nonnegative backward coefficient under a positive readout, even at ties, by collecting $`\max(a,b)=b+(a-b)_+`$. The cost is $`\sum_i(|E_i|-1)\le 2D`$.

On the specified event the winner $M$ stays within the sides. Every star selects its own edge of $M$ uniquely. Indeed each vertex outside $S$ first frozen inside a row has the leading internal digit tied with any other incident edge in that row. The next digit selects its frozen edge. A vertex in $S$ has no within-side edge in the internal digit. Its first positive incident digit selects the frozen pair. Earlier digits do not touch remaining vertices, and the last matching digit settles the unused labels. Dominance of a first differing digit is preserved even with noise of size $2R$, since the base $A$ exceeds $8D$. The matching also wins uniquely at that noise radius by the last digit. Throughout this neighborhood $`F=H=M\cdot w`$ as linear forms.

## Enforcing the same behavior on every mask

The identity obtained by adding both signed hinges of $`F-H`$ to $H$ could leave arbitrary masks at their ties. We use a strict margin instead. Index the edges from zero to $D-1$, put $`v_e=4^e`$, and use the common linear function

```math
a(w)=\frac{\sum_e w_e}{16D^2 4^D A^J},\qquad J=2T+1.
```

Define one nonnegative margin by

```math
\eta(w)=\left(\frac{a(w)}4-\max_{\sigma=\pm1}
\big[F(w+\sigma a(w)v)+H(w-\sigma a(w)v)-F(w)-H(w)\big]\right)_+ .
```

For any winning linear forms $M$ of $F$ and $Y$ of $H$ at $w$, the maximum in brackets is at least $`|a(w)|\,|(M-Y)\cdot v|`$ by testing those same forms at the new prices. The entries of $`2(M-Y)`$ are integers between $-2$ and two. For distinct forms their highest nonzero digit dominates the sum of all lower ones in base four, so $`|(M-Y)\cdot v|\ge1/2`$. Consequently $`\eta\gt0`$ implies $`F=H`$ at that price, including on boundary ties. At event prices $`a(w)\gt0`$ and $`\lVert a(w)v\rVert_\infty\lt R`$ since $`\lVert w\rVert_\infty\le2RA^J`$ and the leading digit is nonempty. Both forms stay the same at both perturbations, so $`\eta=a(w)/4\gt0`$.

Now output

```math
H+(F-H-\eta)_+-(H-F-\eta)_+ .
```

If $`\eta=0`$ this is $F$, and if $`\eta\gt0`$ both hinges vanish and $`H=F`$. Use three copies each of $F$ and $H$ plus four comparisons. Reuse the unperturbed outputs everywhere. At event prices the final two hinges are strictly off. Their backward coefficients are $1$ and $-1$, and neither transmits anything. The unperturbed $H$ has only nonnegative backward coefficients. Every gate used only for $F$, for perturbed evaluations or for the margin has zero backward coefficient. This reasoning allows every fractional choice at any internal tie.

Choose an opposing terminal price $u$ whose first row has exactly two vertices of $S$ and $t-2$ others. Every label in the row now has a within-side neighbor in the row. On that digit $H$ scores $t/2$, while $F$ scores $`(t-1)/2`$. The absolute effect on their difference of all later digits and noise is at most $`2N a_1/A`$, since both support functions have slopes of one-norm $N/2$. Thus $`H(u)-F(u)\ge a_1/4`$ and $`\eta(u)=0`$. As $`\lVert u-w\rVert_\infty\le2a_1`$, this witnesses (27) for the negative hinge at every event price. The same singleton suffices throughout. Translating by the average matching and appending the final hinge gives the triangular control with one further physical comparison. That last hinge is strictly active at these unique winners.

This example uses positive scalings and signed linear operations in the real model. The perturbing linear maps have polynomial bit length. If an explicit integral version is needed, the comparisons can be scaled together to clear the common denominators, with one known positive rescaling of the output. The lower bound (38) measures the original scalar normalization.

[exception.py](exception.py) checks all 10,395 vertex scores at each test on twelve labels. It verifies the stage counts, strict margins, common opponent, ties and exact output on the indicated finite samples, including zero. The event mass is $1/66$ with one stage of size five and $1/495$ with two. The second test deliberately proceeds one step beyond the asymptotic stopping rule. Run `python3 -B exception.py` here. The asymptotic and all-mask assertions are hand proofs.
