# Independent prefix orders inside the mixture cone

**OUTER · [faces](../../../../../../OBLIGATIONS.md) · author candidate.** At the [direct prices](../../../../MODEL.md) one can keep **every individual label frequency fixed** and force
```math
  2^b \ge (m!)^d,\qquad
  d=r-2,\quad m=\left\lfloor\frac{r+4}{2}\right\rfloor,\quad
  r=\lfloor n/12\rfloor\ge 3 .
```
Here $b$ counts the common nonnegative factors in (1), or the inequalities of **any** outer lift containing $`C_n+Q`$ and attaining support $`h_Q`$ on this mixture cone. In particular $`B(n)=\Omega(D\log D)`$ for $`D=n(n+1)/2`$. No cap on $`\mathrm{xc}(Q)`$ is needed. The estimate holds even on the abstract additive table below. This proves a floor for the smaller test directly. Whether the floor is attainable after charging both lifts remains open.

## Which mixtures suffice

Reserve two labels $`i^+,i^-`$ for each of $m$ positions and two labels $`a^*,a^\circ`$ for each of $d$ selectors. This uses $`2m+2d\le 3r`$ labels. Choose one permutation $`\pi_a`$ of positions for **each** selector, independently, with smaller rank earlier. Use one mask for each **ordered** pair of distinct positions,
```math
 A_{ij}=\{i^+,j^-\}
  \cup\{a^*:\pi_a(j)\lt\pi_a(i)\}
  \cup\{a^\circ:\pi_a(i)\lt\pi_a(j)\}.
```
Each mask has size $`2+d=r`$. Take the uniform mixture on the $`m(m-1)`$ masks. Each position label has frequency $`1/m`$. Each selector label has frequency $`1/2`$ since exchanging $i,j$ exchanges its two choices. Unused labels have frequency zero. These frequencies hold across all arrays.

Use the **same** columns for every array. Set $`(s,t)=(0,1)`$, set only $`a^*`$ among all selector labels, and set the pair $`(i^+,i^-)`$ to $`(x_i,1-x_i)`$ for a binary word $x$. Other labels vanish. On this word the hit count in $`A_{ij}`$ is
```math
    h=1+x_i-x_j+\mathbf 1_{\pi_a(j)\lt\pi_a(i)} .
```
If $i$ comes first, $`g(h)=(h-1)(h-2)/2`$ is one exactly at $`(x_i,x_j)=(0,1)`$, and zero otherwise. If $j$ comes first the loss is one exactly at $`(1,0)`$. Both orientations therefore count the same inversion. The target loss in the mixture is
```math
   \frac{I(\pi_a,x)}{\binom m2},\qquad
   I(p,x)=\#\{(i,j):p(i)\lt p(j),\ x_i=0,\ x_j=1\}.
```
The zeros are the prefixes of that order, including the empty and full words. The unique prefix of each size determines the next position, hence the complete family of ties determines the array. Repeated orders in different selectors are allowed.

## Why no common translation is required

Multiply each test row by $`\binom m2`$. Let $z$ range over the same nonempty column set for all rows. Permit any offsets $`T_\pi(z)\ge 0`$ attaining zero, possibly on entirely different sets for different arrays. Suppose
```math
 I(\pi_a,x)+T_\pi(z)=c_\pi^\top f(a,x,z)
```
with both factors nonnegative of length $b$. For each row, the pairs $`(a,x)`$ for which **some** $z$ gives zero are precisely its prefixes. This projection of the zeros is determined by the support of $`c_\pi`$ alone. Indeed, a dot product is zero just when every column entry on that support vanishes. Thus $`(m!)^d`$ different arrays require as many distinct supports. This proves the displayed bound. Even support inclusion forces reverse inclusion of prefix families and hence equality of the orders. For the growth rate use the last $`\lfloor m/2\rfloor`$ factors of $`m!`$, all at least $`m/2`$.

In (1), take $z$ to run over every vertex of $Q$, and take its scaled actual deficit for $`T_\pi`$. This includes all losing translations. A redesign, high width on every partition tree, extra optimizers or signed changes to coefficients along a kernel cannot remove this subtable with nonnegative final factors. Omitting the losing **word** columns when an order changes would lose the strict disagreements between prefix families.

For an outer lift, choose once any preimage of each sum of a word and a negative vertex. The inequalities' slacks give the fixed column entries. Pull the price back through the affine reading. The optimum is attained by the common zero target word and a maximizing vertex of $Q$. An optimal dual certificate gives nonnegative row entries with the exact support slack, without a constant term. Equations contribute zero and unbounded fibers are harmless. The argument applies to a polyhedral outer image even when it is unbounded away from the tested directions. Contact of a translated target column still requires **both** deficits to vanish. Extra maximizers elsewhere in the image have no effect.

The earlier [review of independent orders, sections 1–2](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79` supplies the prefix and face-count comparison. Its prices are unrestricted. The contribution here is the ordered pair of masks with fixed marginals that realizes the inversion counts **inside** this cone, and the direct count for the table. The [fixed-order comparison](../../../../MODEL.md#comparing-the-two-layouts) need never change the historical order array. These permutations are encoded in the mixtures of the subset masks themselves. The same counting method cannot give a larger order just from the projected target zero sets. They are faces of the binary moment hull, of which there are at most $`(D+2)^D`$ by section 4 of that review.

## Checks and attribution

* [Orders.lean](Orders.lean) checks the two-bit hit calculation, nonnegativity, zeros, order identification by prefix inclusion and the factorial inequality from the scaled factorization with arbitrary offsets. `hit` uses no axioms. The four remaining declarations use only `propext`, `Classical.choice` and `Quot.sound`. Label allocation, averaging, passage from geometry and growth are hand proofs.
* [orders.py](orders.py) tests all $4$, $216$ and $576$ arrays respectively at $`(m,d)=(2,2),(3,3),(4,2)`$, with $`32,5184,18432`$ selected word evaluations. A segment changing the difference of the two pair readings against the first real selector has opposite optimizing endpoints and ties at the midpoint mixture. The script tests every direct word on the twelve labels and two mode bits, and both endpoints, at the three mixtures. It verifies $`98\,304`$ entries including $`1\,228`$ zeros, their projection and the common subtraction. Unused ambient bits do not enter the prices.
* [Castillo and Ferroni, v1, Theorem 3.1](https://arxiv.org/pdf/2608.27247v1#page=6) use a permutation and triangular heights for a different binary hull. [Hertrich and Loho, v4, Lemma 4.4](https://arxiv.org/pdf/2411.03006v4#page=14) give the Minkowski face comparison. Here the outer image need only have the right support. The program index, including a semantic query for ordered prefixes, led back to the earlier counts. I checked the named primary versions and sampled the local citation graph in both directions for the two preprints and `10.1137/25M180130X`. The local arXiv 316 supplement ran through 29 December 2026, S2AG CS through 10 November with citing years from 2020, and Crossref links through July. Some identifiers lack reference edges and journal versions were not collated. Priority and independent verification remain open.

Replay from the repository root with the adjacent Mathlib checkout and Lean 4.19.0.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-outer
python3 -B "$d/orders.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Orders.lean"
)
```
