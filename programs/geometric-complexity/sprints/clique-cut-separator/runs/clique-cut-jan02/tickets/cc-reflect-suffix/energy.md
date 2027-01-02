# An obstruction on actual products at the threshold

**REFLECT · [slack](../../../../../../OBLIGATIONS.md) · candidate.** The universal-list control in [the threshold theorem](threshold.md) uses a common set of row and column words. Here we test **only the actual disjoint lists**, even just the retained [interior comparisons](interior.md) with all their allowed omissions. At error $`\epsilon/\sqrt{u+4}`$ the individual factors of every inexpensive list require exponential rank across one split of their own inputs, on almost every copy below. This survives arbitrary product replacement, a shift tending to zero and polynomial or quasipolynomial width. With any fixed exponent below $`1/2`$ a polynomial list can have polynomial ranks on this same test.

This rules out a way of computing or sharing product readings. The width model itself gives a factor an arbitrary nonnegative value on each input, regardless of the ranks proved here.

## Measurements

Take any fixed $`\delta,\nu`$ from the [interior statement](interior.md#restricted-test). Write $L$ for the packed or physical length. At clique size $R$ fix

```math
 0\lt\theta\lt\min(1,9\delta/2,9\nu),\qquad
 m=\lfloor R^\theta\rfloor,\qquad M=2^m,\qquad h=u+3 .
```

Each tag gives a list of literal words indexed by $`c,z\in\{0,1\}^m`$. At $`W_{cz}=(-1)^{c\cdot z}=-1`$ they are required rows. At $`W_{cz}=1`$ they are forbidden columns. Different tags give disjoint lists, and the two sides are disjoint. At one tag restrict the $u$ left factors to its required words. Fill in the missing values of each on the whole context versus word square in **any nonnegative way**. Do the same separately for the right factors at the forbidden words. Write $b$ for the dimension of the joint column space of the $u$ completed matrices on the side being tested. The sum of the individual ranks bounds $b$ from above.

Except on a fraction $`2^{-\Omega(L^{2/9+\delta/2})}`$ of tags, on **both** sides and under **every** such completion,

```math
 b+1+L+L^2\ \ge\ \frac{\sqrt{M-1}}{4h+2}.                       \qquad (18)
```

Here $u$ can be any quasipolynomial budget, including polynomial budgets. In particular some individual left factor and some individual right factor have minimum nonnegative-completion **ordinary** rank $`2^{\Omega(m)}`$. The two factors may be different. A representation using only a quasipolynomial sum of products of a function of $c$ and a function of $z$ per factor that stays nonnegative on missing words cannot work. Even signed values there suffice for the argument if the virtual diagonal product sums are nonnegative. No assumption concerns which products are active.

## Many literal copies in the interior

Use the [odd-cycle construction](https://github.com/amcnamara/research-complexity/blob/3ac2b7c461fa173cab9af3b5405c8818bac71e6a/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect/cycles.md#the-restriction) directly at $R$, with the $m$ pairs $`c_i,z_i`$. Its $`5m`$ variable labels, pin and $R$ fillers fit for all sufficiently large $R$. Let $`D=\binom{3R}2`$ and write $w$ for the large unsigned width. In the high band reserve

```math
 B=\lceil\log_2(8R^3+1)\rceil,\qquad w_0=(1+7m)B
```

bits per field, using **one** block of $B$ bits per possible edge with multiplier $`2^{(j+1)B}`$ for edge number $j$ from zero. The bottom block of this band holds the positive and negative constants of that construction. The proof by the alternating cycle identity or the two-color cut allows these scales. Every assembled edge is nonnegative. On the forbidden side the cut loss before scaling is $`-R(R-1)`$. Each varying digit is a literal in one input, every input is displayed and each block has a high zero. Thus the high part alone gives distinct names and arrays. This is the [printed section](walsh.md#the-two-lists) with fewer repetitions.

Put $`\ell=w-w_0`$, $`q=\ell-\lceil\log_2(32R^2D^2)\rceil`$. Use all the [independent low fields](interior.md#keep-many-digits-independent) of width $`\ell`$ and free width $q$. Each low background is one tag. The full number $K$ of tags has $`\log_2 K=Dq`$ for packing and $`2Dq`$ for raw words. Within a fixed tag the raw bits and the packed binary bits remain literals or constants. The positive low field dominates the negative field on every pair. For packing, the signed high part is nonnegative with no borrow between blocks. The high zero in each block separates different literals. Thus the complemented Gray digits are literals or constants too.

The cube of radius $`2^q`$ about the background lies in the cone. As in [the sign check](interior.md#all-signs-and-the-free-region), the contribution to every nontrivial word reading is at least $`2^q/(R(R-1))`$ and at most $`2^\ell/4`$. The high contribution before multiplication by $`2^\ell`$ is integral. This follows by evaluating each word on the constituent uniform filler averages, which have integral pair entries and integral singleton totals since the nonfiller sets are fixed and the averages are multiplied by $`R(R-1)`$. Thus all the required and forbidden words here have the specified interior margins for large $R$. No cofactor bound is needed since every word already has one of these two statuses.

Indeed $`L-\log_2 K=O(R^2 m\log R)=o(L^{2/9+\delta/2})`$ and the negative binary logarithm of the margin guaranteed in (15) with these parameters is $`O(m\log R)=o(L^\nu)`$. By [the same count](interior.md#count-the-untested-pairs) at most $`S=2^{2L-\Omega(L^{2/9+\delta/2})}`$ entries between tags are exempt from the tolerance, including all pairs too close or unbalanced. For the full test take $`S=0`$.

## Find a tag with a mean square gap

Take the left side first. Suppose $n$ tags admit completions violating (18). Choose one such completion per tag. If $`n\gt 2h^2+2h\sqrt S`$, then $`n^2\gt 2h^2(n+2S)`$. The [independent set argument](copies.md#from-entries-to-copies) gives more than $`s=2h^2`$ such tags with all crossing entries tested. Restrict to them.

Use the completed left factors for **all** words of these tags and the actual right factors on their forbidden words. The resulting residual

```math
 E=P-\big((a(x)-a(y))^2-\epsilon\big)
```

has ordinary rank at most $h$. It includes a row at each forbidden word, with residual at least $`\epsilon`$ on its own column since the completed sum is nonnegative there. This diagonal property is the only use of the signs on the missing rows.

Apply [the Gram selection argument](threshold.md#repair-via-a-short-list-of-rows) to the **columns** of $E$, taking $s$ of them with repetitions. Every column is a combination with **squared Euclidean coefficient norm** at most $`h/(s-h+1)`$. Fix a tag absent from the selected columns. At that tag write $`v_i(c,z)`$ for the residual at selected column $i$. Define

```math
 H(c,z)=\frac{1}{s}\sum_i v_i(c,z)^2,\qquad
 A=\frac{\epsilon^2(s-h+1)}{sh},\qquad B_0=\frac{\epsilon^2}{h+1}.
```

On observed rows, $`H\le B_0`$ since every chosen column comes from another tag. On missing rows, $`H\ge A`$ by expressing the reading at the corresponding forbidden column in the chosen columns and using Cauchy–Schwarz. In particular

```math
 \frac{B_0}{A}=\frac{sh}{(h+1)(s-h+1)}\le\frac{2h}{2h+1}.        \qquad (19)
```

For right factors apply the same argument after transposition. The missing class changes sign.

## Recover the square root in the rank bound

In this tag restrict the contexts to $`c\ne0`$. All vectors $`v_i(\cdot,z)`$ lie in one subspace of dimension $`d\le b+1+L+L^2`$. Indeed $P$ uses the completed factors, and all distance columns together require at most $`1+L+L^2`$ further context functions. The packed integer is affine in its binary digits. For an arbitrary raw bit order the folded location expands into a constant and a sum of $L$ prefix sign products. Each such product separates into a function of $c$ and one of $z$ because the digits are literals. Squaring gives the stated bound. Every nonzero context sees missing words, so there are no identically zero rows in this joint space.

Use the [row balancing argument](walsh.md#a-support-estimate-on-this-split) with all weights one. Choose a nonempty set $I$ of contexts maximizing its size divided by restricted rank, breaking ties by smallest size. With $`a=|I|`$ and restricted rank $`d_0`$, we have $`a/d_0\ge(M-1)/d`$. Positive row scalings $`t_c`$ make the projection $`\Pi`$ onto the scaled restriction have constant diagonal $`d_0/a`$.

Let $`J_z`$ be the diagonal sign matrix on $I$, positive on the missing class and negative on the observed class. Its signs are Walsh or their negatives according to side. Put

```math
 q_z=\min(1,\|\Pi J_z\Pi\|_F),\qquad
 p_z=\frac{\sum_{c\in I\text{ missing at }z}t_c^2}{\sum_{c\in I}t_c^2}.
```

For the rescaled vectors at each $z$, their signed squared norms are bounded above by $`q_z`$ times their squared norms. This follows from the Rayleigh bound on the projection space and the fact that the diagonal signs have magnitude one. Sum over the selected columns. Writing $`U,V`$ for the sums of $`t_c^2H(c,z)`$ on the missing and observed classes respectively, this gives $`(1-q_z)U\le (1+q_z)V`$. Insert the lower and upper bounds for $H$ to obtain

```math
 p_z-\frac{B_0}{A}(1-p_z)
 \le q_z\left(p_z+\frac{B_0}{A}(1-p_z)\right)\le q_z .
```

Every context in $I$ is balanced over the words. Thus the mean of $`p_z`$ is $`1/2`$ even with these scalings. By (19) the mean of $`q_z`$ is at least $`1/(4h+2)`$. Cauchy–Schwarz and Walsh orthogonality now give

```math
 \frac{M}{(4h+2)^2}\le\sum_z q_z^2
 \le\sum_z\|\Pi J_z\Pi\|_F^2
 =M\sum_{c\in I}\Pi_{cc}^2
 =\frac{M d_0^2}{a}\le\frac{M d^2}{M-1}.
```

Here the trace expansion is exactly the one in [the support estimate](walsh.md#a-support-estimate-on-this-split). This proves (18), contradicting the chosen completions. At most $`2h^2+2h\sqrt S`$ tags can therefore fail on either specified side. Divide by $K$ and sum over the two sides. The bound is exponentially small as claimed.

## Contrast below the threshold

The [complementary parity construction](threshold.md#a-cheap-payment-below-the-threshold) for $`\alpha\lt1/2`$ has a polynomial number of products and polynomial joint column dimension on **every** tag. Its factors already extend nonnegatively to all words. The preceding parity sign of a subset of literals separates across $`c,z`$. Each of its two indicators is therefore a sum of at most two separated terms. The current bit is itself a literal or constant. Grouping on these states costs constant rank per parity factor. Each reflected radius is a sum of at most $`L+1`$ separated terms by the prefix or suffix expansion, and grouping on a digit preserves a polynomial bound. Sum the ranks across the polynomial list.

Thus the obstruction is to the complexity of the individual readings on actual inputs, including arbitrary choices on their unobserved part. It persists independently of the use of universal formulas on unequal pairs. A low-width lift could still store high-rank functions. For the exact section alone the [two-half construction](replacement.md) demonstrates just this distinction.


## Checks and scope

The prior steps and source comparisons are [the literal section and balancing proof](walsh.md#scope-verification-and-prior-methods), [the background and counting proof](interior.md#checks-and-scope) and [the column selection estimate](threshold.md#comparison-and-verification). The new step is the transfer from the missing diagonal to the mean square gap and its use under row balancing with arbitrary exceptions. No priority or independent verdict.

[Energy.lean](Energy.lean) checks the relative gap (19), use of the Rayleigh bound after unequal row scalings, the implication from Cauchy–Schwarz to forced energy and the last density comparison. All four declarations report only `propext`, `Classical.choice` and `Quot.sound` in Lean 4.19.0 at trust zero. [energy.py](energy.py) uses [walsh.py](walsh.py) and [window.py](window.py). It checks 288 strict violations and 512 literal words at eight tags in the two orders with $`R=8,m=3`$ and shortened fields, plus 1,120 energy inequalities including unbalanced row weights. The graph, rank, projection, asymptotic and width arguments are by hand.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect-suffix
python3 -B "$d/energy.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Energy.lean")
```
