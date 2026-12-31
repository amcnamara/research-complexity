# How many common prices can repair the signed span?

**A sharp price count, with one external sensitivity input.** There are full exact covers on which the minimum number of distinct exposing prices needed to reach a constant fraction of balanced words is $`\Theta(\sqrt{k})`$ in the model below. Allowing two prices had defeated the [previous control](exposures.md#4-two-paid-faces-still-suffice-on-this-example). Here even an adaptive choice of $`o(\sqrt{k})`$ prices fails. The positive direction requires only one body and a paid lift. These graphs are exponential in size. This is a separation between exposure budgets, with no conclusion about the minimum graph size.

## 1. Common prices as an extra resource

Use the [balanced marks and exposed width](shear.md#1-prices-faces-and-the-test). Write $`n=4\lfloor k/4\rfloor=4r`$, $`r\ge2`$. Given a graph $G$ start with all its wire supports. Allow arbitrary finite real linear combinations and the operation

```math
     D_u f(v)=\lim_{\epsilon\downarrow0}
           \frac{f(u+\epsilon v)-f(u)}{\epsilon} .
```

For a support $`h_P`$ this is $`h_{P^u}`$. It is linear in $f$, so intermediate functions need not be convex. All limits exist here since the functions are finite piecewise linear. Each price may be applied to any functions and reused in any order. Count the **total number of distinct prices** over the entire list of readouts. The prices may be chosen after seeing the graph. The final readouts must be globally convex. This model charges separately for extra prices, with no allowance for arbitrary new maxima or unrestricted new changes of variables.

Say a balanced word is served if some final support $`h_M`$ exposes a segment of difference $`\lambda H_X`$ at $`z_X`$ with $`\lambda\gt0`$ and

```math
                  J_X(M)\le n^2\lambda .                               \qquad (1)
```

The lower bound thus applies at the smaller thresholds in the assignment as well.

For all sufficiently large $k$, some full cover of size $`O(2^k k^2)`$ has the following properties.

* With $q$ distinct prices even unlimited readouts of unlimited lift size serve at most $`O(q/\sqrt n)`$ of the balanced words.
* With at most $`2\lceil\sqrt n\rceil+1`$ prices one support serves at least $`7/16`$ of the balanced words with zero loss. Its lift uses at most two inequalities per balanced word. The list can also serve any fixed fraction less than one with $`O(\sqrt n)`$ prices, with the constant depending on that fraction.

The first assertion uses the external average sensitivity bound specified below. There is a self-contained weaker $`O(q/n^{1/4})`$ estimate.

## 2. A pair of triangles for every label

For each balanced word $X$ choose a triple of positions $`i\in X`$ and distinct $`j,l\in[n]\setminus X`$. Require the triples of complementary words to be disjoint. Put $`Z_j=X-i+j`$ and $`Z_l=X-i+l`$ in set notation. With a power of two $`128n^2\le A\lt256n^2`$ use the forms

```math
       x_X=-H_X,\qquad
       t_X=A(H_{Z_j}-H_{Z_l})+2H_X .                                   \qquad (2)
```

Forms act on prices by the scalar product. For this word include the two triangles and their first comparisons

```math
              \max(0,t_X,x_X),\qquad\max(0,-t_X,x_X),                  \qquad (3)
```

from the left. Translate each chain by one linear form to implement all arms with nonnegative integer coefficients as in [the paired exposure test](exposures.md#3-a-modification-that-survives-every-full-balanced-exposure). Use a simple hinge between the apex and each remaining unpaired word. There are only constantly many maxima per word, and $`O(k^2+\log A)`$ additions per word. The initial comparisons have to be included in the span. At least one of the triangles presents the required nonpoint face at every contact, since one transverse sign is nonpositive. This includes margins tending to zero. No output is prescribed.

For any balanced word $D$, the only nonlinear local terms at $`z_D`$, **even after arbitrary exposures**, come from its own and its complement's triangles and their prefixes. Indeed if $`D\notin\{X,[n]\setminus X\}`$, write $`H_X\cdot z_D=b/(2(2r-1))`$, where $`0\lt b\le r^2`$ by [the second moment formula](exposures.md#why-only-the-intended-pair-can-contribute). In the same units $`t_X(z_D)`$ has numerator $`Ah+2b`$ for some integer $h$. Its absolute value is greater than $b$ since $`A\gt3b`$. Thus the three prices in each triangle are pairwise distinct there, **even for the losing arms**. Any face or iterated face is locally linear at that price. The unpaired comparisons have strict gaps as well.

For $`Y=[n]\setminus X`$ all four forms $`x_X,t_X,x_Y,t_Y`$ vanish at $`z=z_X=z_Y`$. The exchange formula on marks is

```math
          t_X(w_B)=A(b_j-b_l)(1-2b_i),\qquad b_a=\mathbf1_{a\in B}.     \qquad (4)
```

Both signs occur with the same probability $`p\ge1/4`$ each. The four forms are independent. On marks both $x$ forms vanish, and one can make either transverse form nonzero and the other zero. Take exactly one of the first triple's outside positions and both of the second triple's outside positions. They lie in opposite halves and the remaining positions can fill out the two $r$-sets. The reverse choice also works. The two $x$ forms themselves are independent, as is seen from their single coordinates.

## 3. The only way to obtain a cheap segment

For a price $u$ consider the condition

```math
                       x_X(u)=0,\qquad t_X(u)\ne0 .                    \qquad (5)
```

If (5) holds, one triangle face is just a translated $`\max(0,x_X)`$ hinge. If **none** of the allowed prices satisfies it, no sequence of exposures can produce that edge of either triangle. To retain its two endpoints every price in the sequence must tie them, and to drop the third some such price must distinguish it. A sequence may leave the triangle unchanged. Expanding all linear combinations before taking derivatives is valid even with arbitrary signs, by linearity of $`D_u`$.

For any final $`h_M`$, take its derivative at $z$ for analysis only. By the preceding localization it has the form

```math
       h_{M^z}(v)=L(v)+F(x_X(v),t_X(v))+G(x_Y(v),t_Y(v))
```

for $L$ linear. Because the four forms are independent and the left side is convex, $F$ and $G$ are separately convex on their planes. This follows by restricting to a linear right inverse and holding the other two coordinates zero. In the absence of (5), all possible faces of (3) and their prefixes give, up to linear terms,

```math
 F(x,t)=a\max(0,t,x)+b\max(0,-t,x)+c(x-t)_++d(x+t)_++h(t)_+.            \qquad (6)
```

Reversing a hinge changes only a linear term. The five coefficients in (6) start as arbitrary reals. Each must be nonnegative by midpoint convexity. Here are midpoints and steps giving second differences equal to the respective coefficients.

| Coefficient | Midpoint | Step |
| --- | --- | --- |
| $a$ | $`(0,-2)`$ | $`(1,0)`$ |
| $b$ | $`(0,2)`$ | $`(1,0)`$ |
| $c$ | $`(-2,-2)`$ | $`(1,0)`$ |
| $d$ | $`(-2,2)`$ | $`(1,0)`$ |
| $h$ | $`(2,0)`$ | $`(0,1)`$ |

The width of $F$ in its first coordinate is $`a+b+c+d`$, and that in its second coordinate is $`a+b+c+d+h`$. A segment of difference $`\lambda H_X`$ in $`M^z`$ gives first-coordinate width at least $`\lambda`$ by taking a direction mapping to $`(1,0,0,0)`$. On the marks the mean of $L$ is $`h_M(z)`$ and both first coordinates vanish. By (4), the mean of the $F$ contribution is at least $`pA\lambda`$. The mean of the $G$ contribution is nonnegative by convexity. Since $`h_M\ge h_{M^z}`$, this contradicts (1). Thus **every served word requires (5) at some price in the list**, independently of how many expressions or exposures were used.

## 4. One choice of triples against all prices

Let $`N=\binom n{n/2}`$ and $`m=n/2`$. First take a uniformly random balanced word and a uniformly random swap of one of its positions with one outside it. For a fixed $u$, $`P_u(X)=H_X\cdot u`$ is quadratic on the word indicators, with the spare bits set to zero. We need the probability that it vanishes before the swap and is nonzero afterwards.

**External input.** On a uniform sign cube of dimension $m$, a real multilinear polynomial threshold of degree at most two has average sensitivity at most $`16\sqrt m`$, counting a change in both orientations and summing the probabilities over coordinates. This is the degree-two case of [OpenAI, September 2026, definition](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/Combinatorics/GotsmanLinial/Model.lean#L46-L66) and [theorem](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/Combinatorics/GotsmanLinial/Main.lean#L110-L124), with a nonnegative value assigned the positive sign. Treated as **EXTERNAL-PREPRINT**. The pinned statement and theorem were inspected at source level. No local recompilation of this dependency is claimed.

Choose a uniform perfect matching on the $n$ positions and select one endpoint from each pair by an independent fair sign. A uniformly chosen coordinate flip now gives the uniform directed balanced swap by permutation symmetry. For each matching the indicators are affine in the signs, so the polynomial has degree at most two after multilinearization. A change of zero status changes at least one of the threshold signs of $`P_u,-P_u`$. Dividing the sum of their sensitivity bounds by $m$ gives probability at most $`32/\sqrt m`$ for the directed event we need.

For each complementary pair independently choose its two disjoint triples uniformly among legal choices. Each single triple has the uniform marginal by symmetry within the halves. In particular either neighbor of a uniform label gives the uniform directed swap. Condition (5) requires at least one of these swaps to change zero status. To obtain a **uniform** bound, let $S$ be any zero set of one of the polynomials $`P_u`$. Count a label if it belongs to $S$ and at least one neighbor lies outside $S$. The expected number of labels counted is at most $`64N/\sqrt m`$.

There are at most $`(N+1)^{1+n(n+1)/2}`$ possible zero sets. Indeed take a basis of the word normals lying in the kernel of the price on the free coordinates. The zero set consists precisely of the words whose normals lie in their span. Encode the basis with padding. For one such set let $Z$ be the count of **pairs** with at least one counted label. The indicators are independent between complementary pairs. Hence

```math
 \mathbb E\,2^Z\le\exp(\mathbb E Z)\le\exp(64N/\sqrt m).
```

The probability $`Z\ge128N/\sqrt m`$ is at most $`\exp(-(128\ln2-64)N/\sqrt m)`$. This beats the zero-set count by a union bound for all sufficiently large $n$. Fix a choice avoiding all these events. Each price can then meet (5) at fewer than $`256N/\sqrt m`$ labels. The union over $q$ prices proves the lower bound. This is an existence argument for a single fixed graph. No randomness is supplied at evaluation time.

### Weaker alternatives to the external input

[Kane, v1, Theorem 2](https://arxiv.org/pdf/1210.1283v1#page=1) gives $`m^{1/2+o(1)}`$ for fixed degree, sufficient for the price lower bound up to subpowers. A fully elementary fallback gives $`\Omega(n^{1/4})`$ prices by the same counting argument. Here is the short sensitivity calculation, following the combinatorial method of [Harsha, Klivans and Meka](https://doi.org/10.4086/toc.2014.v010a001).

For a threshold $`f=\mathrm{sign}(P)`$ on uniform signs $x$, let $`D_i`$ denote half the difference of the two restrictions and put $`g_i=\mathrm{sign}(D_i P)`$. Monotonicity of the sign gives $`g_i D_i f=|D_i f|`$. Thus the sum of flip probabilities is $`\mathbb E f\sum_i x_i g_i`$. For a linear threshold the $`g_i`$ are constant and Cauchy–Schwarz bounds this by $`\sqrt m`$. For a quadratic, Cauchy–Schwarz bounds its square by

```math
        m+\sum_{i\ne j}\mathbb E (D_j g_i)(D_i g_j)
              \le m+\sum_i\sum_{j\ne i}\mathbb E |D_j g_i|
              \le m+m\sqrt m.
```

The equality for each cross term follows by averaging over the two signs, since $`g_i`$ omits $`x_i`$. This proves the weaker estimate without invoking a sensitivity theorem. Replace $`m^{-1/2}`$ by $`m^{-1/4}`$ in the sampling and union bound.

## 5. Matching order with one paid body

For **any** legal triple assignment select a random set $R$ of positions by independent fair inclusion. For every integer $d$ with $`|d-n/4|\le\lceil\sqrt n\rceil`$ take the price with gap

```math
                           P_{u_d}(X)=|X\cap R|-d .
```

It uses height $`-d`$ and singles $-1$ on $R$. For any fixed word, its count has mean $`n/4`$ and variance $`n/8`$. With probability at least $`7/8`$ its own count falls in the list. Independently, the two outside positions $`j,l`$ have different inclusion indicators with probability $`1/2`$. At the price for its own count, $`t_X(u_d)=A(\mathbf1_{j\in R}-\mathbf1_{l\in R})`$. Thus some fixed list satisfies (5) for at least $`7N/16`$ labels. Repeating a constant number of times reduces the expected uncovered fraction geometrically.

For each such label choose the corresponding triangle face giving the bare hinge. Take the Minkowski sum of these segments once per covered label. It is a linear combination of the allowed face supports. At every marked row **every** summand has the apex endpoint attaining its support, since all gaps are nonnegative there. Hence the sum has zero loss. At each served mean its own segment lies in the exposed sum up to translation. A product of intervals with affine readout costs at most $`2N`$ inequalities, paid by the size of this example. The count of prices is sharp, and polynomially many prices remain an available route for another argument.

## Boundaries and checks

The proof concerns the signed closure of actual wire supports under the stated directional derivatives. Allowing arbitrary new linear rules on a refinement of all the fans would change (6). Conversely [the separate fan example](fan.md) rules out a guarantee from the original common fan alone. The exact subtraction control, shared additions and extra witnesses are as in [the original span test](shear.md#5-what-the-obstruction-permits). Extra unrelated maxima are not free in a lower bound on all readouts. This construction already counts every prefix of every triangle, and needs no pruning by margin or break count.

The [two-coordinate folds](../../../../TRANSFER.md#failure-test-for-b) can even be appended before granting arbitrary exposures. With the first single as the positive scale, every fold comparison is strict at both $`z_X`$ and $`-z_X`$. At the former the height exceeds the positive scale, so the first descending arm gives a negative value, then the doubling arm is strict. At the latter the height is more negative than the negative scale, so every doubling arm is strict. Difference pairs preserve strictness and the wires expose points by induction. All fold polytopes lie in a plane. Any edge on which the mean is constant would have to be exposed at one of the two opposite prices there, including the case of a whole segment. Consequently every iterated face of every added wire is locally linear at the mean. This preserves the argument even with exponentially many unrelated breaks. One terminal triangle can also be placed last with an identical sum of earlier suppliers added to both arms, preserving the span including all its derivatives.

[Prices.lean](Prices.lean) verifies the five coefficient signs by the displayed midpoint tests, both planar widths, the scalar independence and separation arguments, the price condition, loss estimate and count-level algebra. Seven axiom reports use at most `propext`, `Classical.choice` and `Quot.sound`. It does not formalize the sensitivity theorem, probabilistic existence, geometric localization, graph construction or lift. Compare [the earlier sensitivity use](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/pooled-directions/threshold.md) on permutation toggles, pinned with other earlier work to `4c1e2fe2871d3ac57cf2c83585a611d4b0bd1709`. The matched slice, uniform choice of triples against all prices and application to the exposure budget are author arguments. Independent review and priority remain open.

```sh
d=programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/tickets/ac-subtract-span
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Prices.lean")
node graph/github_math.cjs "$d/prices.md"
```
