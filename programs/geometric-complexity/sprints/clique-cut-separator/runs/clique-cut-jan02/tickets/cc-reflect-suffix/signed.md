# Signed continuations on both sides of the count test

**REFLECT · [slack](../../../../../../OBLIGATIONS.md) · candidate.** In [the replacement control](replacement.md#signed-completions-change-the-conclusion) one side can use a quadratic count polynomial with **negative** values at missing words. The other side tests the count exactly. Can both sides use small polynomials while retaining arbitrary signs off their lists? The following obstruction holds even at the [repair tolerance](threshold.md). It allows arbitrary dependence on a whole context and different adaptively exposed bits in each factor. The test measures a particular model of the readings, with no lower bound claimed on unrestricted width.

## What is allowed

Take the [literal section](walsh.md#the-two-lists) of the actual registered grid with $m$ pairs of bits $`c_i,z_i`$. On the full square the count is $`j(c,z)=\sum_i c_i z_i`$. Odd counts give genuine rows, even counts forbidden columns. Let the target be the packed square or normalized original fold square minus any one positive decrease $`\epsilon`$. The $u$ products are nonnegative on the actual lists. Write $`h=u+3`$. Allow additive error $`\eta=\epsilon/\sqrt{h+1}`$.

On a copy, extend the factors separately to missing words. The following two kinds of products may be mixed in any proportions.

* **Signed count formulas.** For fixed $c$, on each side independently, partition the $z$ cube into subcubes fixing at most $s$ bits each. On each piece the factor is a polynomial of degree at most $d$ in $`j(c,z)`$. Sets, coefficients and partitions may depend arbitrarily on the factor, side and $c$. The extension may take either sign off the prescribed list. This includes reading up to $s$ bits adaptively and then choosing a polynomial. Require $`s+d\le m/128`$.
* **Other products.** Require their **sum** on every virtual diagonal within the copy to be nonnegative. For all their completed factors on both sides take a common set of at most $`2^{m/4}`$ parity characters in the variable $z$ with coefficients allowed to depend on $c$. The character set is fixed before varying $c$. In particular polynomially many ordinary mismatch and fold corrections on this code are allowed.

The promise includes only comparisons of actual rows and columns. All extension choices are available after the products have been fixed. A different list is allowed at each size and shift.

**Full test.** On this one section no such list exists for all sufficiently large sizes, **regardless of width**. This applies also to every replacement of a full-grid list. One may take $`m=\lfloor(2r-1)/5\rfloor`$. The other-products allowance is optional.

**Interior test.** On the [many copies in the interior](energy.md#many-literal-copies-in-the-interior), take the same $`m,\delta,\nu`$ regime as there and even the entire error and omission allowance of [the restricted test](interior.md) at tolerance $`\eta`$. At polynomial or quasipolynomial width, only a fraction $`2^{-\Omega(L^{2/9+\delta/2})}`$ of tags can admit such extensions. Each admitted tag may choose its own partitions, exceptional products and character set. The construction for [any smaller exponent](threshold.md#a-cheap-payment-below-the-threshold) instead fits the second kind alone at polynomial width on all tags. For a fixed tag each parity used in that construction is a parity of literals, and all the product factors therefore have a common polynomial-size character set. Their extensions are nonnegative.

The first distinction from [the energy test](energy.md) is that a signed count product can give an arbitrarily negative virtual diagonal. The second is the joint constraint on the two sides. The proof finds a single averaging distribution under which **every** signed count product has nonnegative expected diagonal, while the proposed readings force the sum to have strictly negative expected diagonal.

## A common context and pinned bits

First use one tag in the full test. For the interior version suppose there are $`8h^2`$ admitted tags with every comparison between distinct tags tested to tolerance. We will bound the count of admitted tags without this supposition at the end.

Fix $`2s+1`$ positions of $z$ at one and a disjoint $`2s+1`$ positions at zero. Require the same $`4s+2`$ positions of $c$ to be one. Call the other $`v=m-4s-2`$ positions free. On the free cube a character is $`(-1)^{a\cdot z}`$ for a fixed binary frequency $a$, restricting both vectors to the free positions.

For each $c$ the signed count factors use only characters of weight at most $`s+d`$. Indeed a subcube indicator is a polynomial in at most $s$ bits. Multiply it by the count polynomial and sum the pieces. Multilinear reduction and conversion to parity characters preserve the degree bound. This argument holds even if the exposed bits are selected differently at every context.

Also include the characters of the other products and those needed for the squared distances against any fixed opposite position. The latter cost at most $`1+L+L^2`$ per tag. The binary packed digits are literals or constants. Each prefix sign product in the physical fold is a single parity character times a sign depending on the context. The frequency sets can therefore be chosen independently of $c$. Restricting fixed positions only deletes bits from the frequencies.

For all sufficiently large sizes the union $`\mathcal F`$ has size at most $`2^{m/3}`$. The low weight family has size at most $`(1+1/128)^m128^{m/128}\lt2^{m/10}`$. In the full test $L$ is polynomial in $m$ and the union uses just one tag, with no width factor. In the interior test the number of tags in the union is quasipolynomial in the large size and $m$ grows as a fixed positive power.

Choose the free mask $c$ of weight at least $`v/2`$ outside $`\mathcal F\mathbin{\mathrm{xor}}\mathcal F`$. This is possible since that set has size at most $`2^{2m/3}\lt2^{v-1}`$. The two parity classes have the same size $`N=2^{v-1}`$, counting all choices on the free cube. Use the uniform distribution there, common to all terms and tags.

## The trace must be negative

On the chosen context and free cube form the completed residual on all ordered pairs, including pairs of different tags,

```math
 E=P-\big((a(x)-a(y))^2-\epsilon\big).
```

Its ordinary rank is at most $h$, even after the signed extensions. Holding either input fixed, the other input within one tag has frequencies in $`\mathcal F`$. The square of this function has zero coefficient on the chosen free mask. Thus its sum of squares on the odd class equals the sum on the even class, since their signed difference is exactly the missing Fourier coefficient times the cube size, up to the sign from the pins.

Consider the square of **even** inputs as both rows and columns. On a column in tag $j$, the sum of squared entries over the $N$ even rows in tag $i$ is at most $`N\eta^2`$ whenever the actual odd-by-even comparison is tested throughout this block. This holds for $`i=j`$ on the full test and for $`i\ne j`$ in the interior argument. The analogous fact on the odd square uses rows and the transposed equality.

For the full test the even and odd squares separately have Frobenius norm at most $`N\eta`$. The absolute trace on each is at most $`\sqrt h`$ times this norm by projecting onto the column space and using Cauchy–Schwarz. Since $`\sqrt h\,\eta\lt\epsilon`$, each square has trace strictly below $`N\epsilon`$.

**Untested blocks in the interior argument.** In the even square select $`2h`$ columns by [the Gram estimate](threshold.md#repair-via-a-short-list-of-rows). Every column is a combination with sum of absolute coefficients at most $`\sqrt{2h}`$. In the odd square do the same on rows. Remove tags touched by either selection from the trace test, retaining $`k\ge4h^2`$ tags. Keep the selected vectors for the estimates. On the even rows of a retained tag, the selected columns have Euclidean norms at most $`\sqrt N\,\eta`$ by the cross-tag comparisons. Thus any column in the diagonal block on that tag has norm at most $`\sqrt{2hN}\,\eta`$ there. Use the same reasoning on odd rows by transposition.

Either retained square now has squared Frobenius norm at most $`kN^2\eta^2(k-1+2h)`$. Its squared trace is strictly below $`(kN\epsilon)^2`$ because

```math
 h(k-1+2h)\lt(h+1)k .
```

In both cases, on the virtual diagonal $`P=E-\epsilon`$. Combining the two equal-size parity classes shows that the mean diagonal of $P$ over the retained tags and the free cube is strictly negative. This argument does not assume signs on any extensions.

## Why a count product cannot supply the negative mean

Take any one signed count product on a retained tag. Intersect its two subcube partitions and condition on one nonempty piece inside the pinned cube. At most $`2s`$ bits are specified by the two formulas combined. Among each kind of pinned bit there is still one not used by either formula. All the remaining free bits are independent fair bits. The count is a constant plus a variable $X$ counting $n$ independent fair bits, with $`n\ge v/2-2s`$.

The two functions on this piece are polynomials $`p(X),q(X)`$ of degrees at most $d$. One is nonnegative on the even integers in $`[-1,n+1]`$ and the other on the odd ones, with order determined by the constant offset. Indeed every level from zero through $n$ is attainable, and the two additional levels are obtained by changing an unused pinned one or zero. This keeps the **original** pieces of both formulas, since neither specifies these two positions. This is why the pins were chosen before using the trace.

We claim

```math
 \mathbb E_{X\sim\mathrm{Bin}(n,1/2)} p(X)q(X)\ge0
 \qquad\text{if }n\ge10d+2 .                                     \qquad (20)
```

The parameter choices give this inequality for all sufficiently large $m$. Its proof occupies the next two steps.


### Roots on alternate grids

It suffices to test pairs of extreme rays of the two cones of allowed polynomials. To see this, normalize each nonzero polynomial by setting the sum of its values on its permitted grid equal to one. There are more than $d$ nodes in each grid. The slice is bounded by interpolation, since all these values are in $`[0,1]`$. At a vertex at least $d$ distinct nodes are roots, or a two-sided perturbation would preserve the normalization and all active equations. Consequently the roots are simple, exactly $d$ in number, and lie on the permitted grid. The constant case also fits. Bilinearity reduces the expectation to vertex pairs.

Between consecutive nonroots on a parity grid there is an even number of roots since the signs at the two ends are positive. Pair each interior run consecutively. In an odd boundary run leave the outermost root unpaired, pairing all the others. Thus a polynomial on either grid is a positive multiple of a product of two kinds of factors.

* Paired roots at $`a-1,a+1`$ give $`(X-1-a)(X+1-a)`$.
* An unpaired outer root gives $`X+1`$ or $X$ on the left boundary, and $`n+1-X`$ or $`n-X`$ on the right.

The sign of the constant follows by evaluating at any nonroot of that grid. In the product of the two polynomials the paired terms are $`F(X-1)F(X+1)`$ with $`\deg F\le d`$. At most four boundary terms remain. Write each of those as a sum of a nonnegative constant and indicators of individual successes or failures in the $n$ trials. On expanding, contradictory choices vanish. Each remaining term fixes at most four bits, leaving a positive multiple of an expectation

```math
 \mathbb E\, G(Y-1)G(Y+1),\qquad
 Y\sim\mathrm{Bin}(b,1/2),\qquad b\ge n-4,\quad\deg G\le d ,
```

where $G$ absorbs the constant count of fixed successes.

### Two extra bits

On $`b+2`$ independent fair bits use the symmetric function $f$ given by $G$ of the number of successes minus one. Its Fourier degree is at most $d$ by expanding the polynomial. The sum of squares of the Fourier coefficients involving one particular bit is at most $`d/(b+2)`$ times $`\mathbb E f^2`$. Indeed summing over the choice of bit counts each coefficient square with its degree, and symmetry gives equal totals.

Use signs $`u,v`$ with success encoded by $`+1`$ on the final two bits. Conditional on the first $b$ bits, write $`f=a+c(u+v)+euv`$ by symmetry. The two opposite evaluations at both failures and both successes multiply to

```math
 \begin{aligned}
 G(Y-1)G(Y+1)
 &=(a-2c+e)(a+2c+e)\\[0pt]
 &\ge \tfrac12(a^2+2c^2+e^2)-5(c^2+e^2).
 \end{aligned}
```

The difference is $`\tfrac12(a+2e)^2+\tfrac72 e^2`$. On averaging, the first parenthesis has expectation $`\mathbb E f^2`$, and the last has expectation equal to the sum of coefficient squares involving the final bit by orthogonality. Since $`b+2\ge n-2\ge10d`$, the result is nonnegative. This proves (20).

Unconditioning proves nonnegative average for this signed count product. The argument used the **same** pinned distribution for every product even when the conditioning pieces differed. The remaining products have nonnegative combined diagonal by hypothesis. Summing contradicts the trace bound.

## Scope of the obstruction

In the interior version, if $`n_0`$ tags were admitted and $S$ denotes the number of exceptional entries from [the count](interior.md#count-the-untested-pairs), the [conflict graph estimate](copies.md#from-entries-to-copies) gives at least $`n_0^2/(n_0+2S)`$ tags with all cross comparisons tested when $`n_0\gt0`$. This must be below $`8h^2`$, so $`n_0\le8h^2+4h\sqrt S`$. The asserted fraction follows from the [tag count](energy.md#many-literal-copies-in-the-interior).

The count limitation has the right linear order on the basic section. Allow degree $m$ there. The [signed count control](replacement.md#signed-completions-change-the-conclusion) uses exact indicators of one of the $`m+1`$ counts on a side, which are polynomials of degree at most $m$ by interpolation. Its other factors use only a constant number of exposed bits and quadratic or lower dependence on the count. The fold corrections have zero combined diagonal and polynomial character support. The control pays all actual comparisons of the section at polynomial width even at the largest normalized shift. It makes no extension claim for the larger interior table.

This leaves open arbitrary simultaneous signed continuations of low ordinary rank. A low rank condition alone need not give a partition with low count degree. More generally the unrestricted width price permits functions of all the input bits with no regularity. The result is a restriction on such descriptions under the exact same observed table, with no alteration to the original signs, mixtures, or the treatment of the gap.

## Sources and verification

The discrete root pairing is classical. [Peled, Yadin and Yehudayoff, Theorem 2.2](https://arxiv.org/pdf/0801.0059#page=10) attribute the corresponding consecutive-node pairing with a distinguished endpoint to Prékopa, Theorem 9. Here the two permitted grids alternate and either end can be a root. I proved the version used above and checked the linked account. The binomial product estimate, the common pins, the use of the two parity-square traces and the application to arbitrary replacements are deductions here.

I searched the program and historical indexes for discrete nonnegative polynomials and the public semantic and offline indexes for binomial moments, adjacent roots and shifted polynomial products, with [the earlier snapshot limitations](context.md#sources-and-verification). Citation queries for `0801.0059` and `10.1002/rsa.20329` gave two indexed S2AG citations and one Crossref link, with no indexed references. I did not verify the original 1988 edition. Two newer search hits had identifiers corresponding to unrelated works in the local arXiv snapshot and were excluded. No priority or independent verdict.

[Signed.lean](Signed.lean) checks the root identity, the two-bit estimate and averaging, the parity balance implication, the strict Frobenius reserve and the negative diagonal conclusion under the displayed inequalities. All six declarations at trust zero with Lean 4.19.0 report only `propext`, `Classical.choice` and `Quot.sound`. [signed.py](signed.py) checks 103,287 extreme ray pairs through degree four including 101,237 with negative terms, 360 symmetric polynomials and 848 character balances. These are finite arithmetic checks. The dimension and Fourier arguments, extraction of tags and the general polynomial proof are by hand.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect-suffix
python3 -B "$d/signed.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Signed.lean")
```
