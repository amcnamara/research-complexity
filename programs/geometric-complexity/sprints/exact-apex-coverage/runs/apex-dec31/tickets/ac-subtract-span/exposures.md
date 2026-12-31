# Which common exposures can change the conclusion?

**A sharp distinction for the proposed readout.** A generic wall face always gives a separate segment for each word. There is no list bound in that fact. One shared face of the aggregate costs at most $`2g`$ inequalities for $g$ physical maxima, but its average loss needs a separate argument.

For the [two-pyramid graph](fan.md), one such face gives **zero** loss at every balanced word. This does not contradict the fan obstruction. Taking a face can change the fan. Below we modify the graph so even allowing every common exposure preserving all balanced ties fails, at unchanged asymptotic cost. Two exposures, each retaining half of the balanced words, recover zero loss on the modified example. All of these statements concern one fixed graph at a time.

## 1. What is automatic for every cover?

Use [the same notation and prices](shear.md#1-prices-faces-and-the-test). Write $P$ for the sum of all physical maximum polytopes, each once. The [merged load lift](../ac-subtract/flags.md#budget-and-identity) gives $`\mathrm{xc}(P)\le2g`$. Each exposed face inherits the bound, with a face equation free.

At any price in the closure of the simple wall for $X$, the face of $P$ contains a segment of difference $`\lambda H_X`$ with $`\lambda\ge1`$. Indeed take a sequence of generic simple contacts. Keep a fixed witnessing maximum and a fixed nonpoint face along a subsequence. Its distinct endpoint slopes have integral height difference at least one. Add exposed points of all other summands at the limit price.

* At a generic simple contact itself every summand face is a point or parallel to $`H_X`$. Thus the **whole** aggregate face is a segment. As a new body it costs two inequalities and has zero Jensen gap for $X$, since all its points tie at every mark. This permits one body per word, potentially exponentially many.
* Suppose a common exposure $u$ has $`H_Z\cdot u\ge0`$ for all words, with equality on a set of balanced words. For each such $X$, $`u+\epsilon z_X`$ belongs to the same wall closure for every positive $`\epsilon`$. Indeed the other gaps remain nonnegative, and an arbitrarily small perturbation in the wall can make them strict. By finiteness, $`(P^u)^{z_X}=P^{u+\epsilon z_X}`$ for sufficiently small $`\epsilon\gt0`$. Thus the **one paid face** $`P^u`$ has all these segments at the tested means. This argument gives no loss estimate.

The [layer theorem](../ac-subtract/layers.md#2-directional-width-and-the-jensen-gap) requires just a list of paid bodies reaching a constant fraction with the prescribed small ratio. The second observation supplies the length and the lift simultaneously on the retained words. The obstruction below concerns the loss even after changing the support within the restricted fan.

## 2. A common face that undoes the first fan example

For a word $Z$ put $`q=|Z\cap[n]|`$, $`b_1=\mathbf1_{\{1\in Z\}}`$. Choose the price $u$ with gap

```math
                 H_Z\cdot u=2(q-2r)^2+|Z\setminus[n]|+b_1(q-2r).         \qquad (1)
```

This is a constant plus single and pair coefficients, so it defines a price. The gap is positive off the balanced slice and zero throughout that slice. The difference of the first two single prices is $`2r-1`$. In [the original block (2)](fan.md#1-two-differently-ordered-pyramids) both balanced gaps vanish and the transverse coordinate is strictly positive.

In the aggregate face at $u$, the first chain therefore contributes, up to translation, a point and the supports $`\max(0,x)`$, $`\max(0,x,y)`$. The second chain contributes points. Every unpaired maximum contributes a point. At any marked row, all balanced gaps are nonnegative, so both displayed supports vanish. The same holds at their mean. At the appropriate mean the three-way term exposes both required segments. This gives one paid face with zero loss on **all** balanced words. Here and below take the graphs without the optional folds.

## 3. A modification that survives every full balanced exposure

Call a price $u$ preserving if $`H_Z\cdot u=0`$ for **every balanced** $Z$. No condition on the other words is needed for the negative result. One can take any finite sequence of such exposed faces, always on the original slope space. Allow also arbitrary convex functions linear on the chambers of the resulting common wire fan. Even the common refinement from many such sequences, including the empty one, will obey the same estimate.

Order each pair $`X,Y=[n]\setminus X`$ so $`1\notin X`$. Fix any $`i\in X`$ and $`l\in Y\setminus\{1\}`$ for this pair. Write

```math
            Z_1=(X\setminus\{i\})\cup\{1\},\qquad
            Z_2=(X\setminus\{i\})\cup\{l\}.
```

Use the previous two chains in their original order, with $`x=-H_X\cdot w`$ and $`y=-H_Y\cdot w`$. Replace their transverse coordinate by

```math
                  t_X(w)=\big(A(H_{Z_1}-H_{Z_2})+H_X\big)\cdot w,       \qquad (2)
```

where $`A\ge128 n^2`$ is a power of two. All four words are balanced. The transverse coordinate now depends on the pair. Its implementation uses

```math
 \begin{aligned}
 L_Z(w)&=c_Z\cdot w,\\[0pt]
 t_X(w)&=A L_{Z_2}(w)+a - A L_{Z_1}(w)-L_X(w).
 \end{aligned}
```

Compute the linear sums by additions, then use two length-$`\log_2 A`$ doubling chains per block. For every arm write it as a difference of two nonnegative linear forms and translate the whole chain by the sum of the subtracted forms. This uses only additions and preserves every face direction. The cost is $`O(2^k(k^2+\log A))`$, hence $`O(2^k k^2)`$ for the choice $`\log A=O(\log k)`$. There are no auxiliary comparisons. Both signs of the transverse coordinate are still covered by the chains, irrespective of its new dependence on prices.

**Theorem.** For the modified graph, even in the enlarged class of this section, every support $`h_M`$ satisfies

```math
                        J_X(M)\ge \frac A{68}W_X(M)                      \qquad (3)
```

for every balanced $X$. This includes $`M=P^u`$ for any preserving $u$. The graph has exact coverage without a minimum margin.

### Why only the intended pair can contribute

On a mark for the pair $`X,Y`$, write $`b_i,b_1,b_l`$ for the three membership indicators in $B$. By the square identity,

```math
 t_X(w_B)= A\big((b_1-b_i)^2-(b_l-b_i)^2\big)
         = A(b_1-b_l)(1-2b_i).
```

Both signs of $A$ occur with the same probability $`p\ge1/4`$ each. The two outside positions are in the same half and the inside position is selected independently with probability one half. In particular $`t_X(z_X)=0`$, and the three forms $`x,y,t_X`$ are independent since $`x=y=0`$ on marks while $`t_X`$ varies there.

For another balanced center $`z_D`$ and a balanced $Z$, put $`q=|D\cap Z|`$. Then

```math
                  H_Z\cdot z_D=\frac{q(2r-q)}{2(2r-1)}.                 \qquad (4)
```

Indeed $`|B\cap Z|`$ is the sum of two independent counts on halves of size $`2r`$, with $q$ and $`2r-q`$ designated positions. Its mean is $r$. Each designated position is chosen with probability $`1/2`$ and a pair within one half with probability $`(r-1)/(2(2r-1))`$. Expanding the second moment gives (4).

If $`D\notin\{X,Y\}`$, the residual numerator for $`H_X`$ in (4) is strictly between zero and $A$. The other two terms in (2) contribute an integer multiple of $A$ over the same denominator. Thus $`t_X(z_D)\ne0`$. The small last term in (2) is essential to this separation.

At a preserving price every arm within every paired block ties. Hence **every paired wire polytope is unchanged** by any sequence of such exposures. Unpaired comparison polytopes remain the original segments or become points. At $`z_X`$ all unpaired wires are locally linear, since the only balanced ties are $X,Y$ and no unpaired word ties. Every other paired block is also locally linear, by strict exclusion of its two word arms and the nonzero transverse value just proved. Thus even the union of all the tested sequences leaves exactly the six local prefix functions of the chosen pair, modulo linear forms. The same conclusion holds if at an intermediate stage one takes compatible convex supports and then their preserving faces. Indeed the derivative at the exposing price is linear on the incident chambers, so it coarsens the corresponding fan of wire faces.

### Price of the added height component

Apply the [local reduction and width inequality](fan.md#2-localization-at-the-actual-mean) to those six functions, with $`\pi=(x,y,t_X)`$. For the three-dimensional support $H$ let $`\omega=H(0,0,2)+H(0,0,-2)`$. The planar diagonal width is at most $`8\omega`$. Now $`\pi e=(-1,-1,1)`$. Subadditivity in both directions gives $`W_X(M)\le8\omega+\omega/2`$. On marks the third coordinate is zero or $`\pm A`$, with the first two coordinates zero. Therefore $`J_X(M)\ge p A\omega/2\ge A\omega/8`$, proving (3). The two words in the pair have the same mean and mark law, so the estimate covers both.

## 4. Two paid faces still suffice on this example

Use two prices defined by $`H_Z\cdot u_0=b_1`$ and $`H_Z\cdot u_1=1-b_1`$ on all words. They are ordinary linear prices. Each retains exactly half of the balanced words, dropping one member of each complementary pair.

* At $`u_0`$ the triple $`(x,y,t_X)`$ is $`(0,-1,A)`$. The only nonpoint exposed prefixes are two copies of $`\max(0,x)`$ up to translation.
* At $`u_1`$ it is $`(-1,0,1-A)`$. The only nonpoint exposed prefixes are two copies of $`\max(0,2y)`$ up to translation.

Each unpaired comparison either contributes a point or its original hinge, equal to a linear term on every row and every mean since all the apex gaps there are nonnegative. The same linearity holds for the retained hinges of the paired blocks. Thus $`P^{u_0}`$ and $`P^{u_1}`$ have zero loss, and one or the other exposes the required positive segment for each balanced word. Each has a lift with at most $`2g`$ inequalities. There is no conflict with the layer bound since this graph has exponentially many gates.

The tests therefore separate an obstruction with **all** balanced ties kept from the stronger desired obstruction against selecting subsets of them. The two prices are a control for this example. For an arbitrary graph the argument in Section 1 retains the length and pays the lift on those two faces, while an estimate on the loss is still missing. This example does not prove such an estimate or exclude alternative choices of prices.

## Verification

[Exposures.lean](Exposures.lean) checks the exchange formula, the scalar variance calculation, discrete separation, the change in the height bound, the loss constant and the two sign tests. Six axiom reports use at most `propext`, `Classical.choice` and `Quot.sound`. [Exact finite checks](profiles.py) give 372,144 row pairs, 1,000 balanced means and 440 exchange signs for $`r=1,2,3`$ with one representative pair per size. The geometric proof, sampling law, circuit and cost remain author arguments. Earlier project references use `4c1e2fe2871d3ac57cf2c83585a611d4b0bd1709`, with [shear](shear.md) at `4c39ead3a19d7b08f3add3036c3397481c70ede2` and [fan](fan.md) at `14e85c0c021666f7d4ee35924654a43c80a0dd40`.

```sh
d=programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/tickets/ac-subtract-span
python3 -B "$d/profiles.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Exposures.lean")
node graph/github_math.cjs "$d/exposures.md"
```
