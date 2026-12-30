# Optimizing affine fan-out with the comparison functions fixed

**Author control.** Even if the designer chooses every signed affine incidence afresh, the optimal advantage in [(7)](advantage.md) can remain unchanged. Here we specify which functions are held fixed. We also give the contrasting optimum under a change of comparisons.

## A modification with an identifiable readout

Take $`t,q\ge2`$. Start from [(1)–(6)](product.md) with these conventions.

* In each local tetrahedron compute $`M=\max(0,u,v)`$ first, then use $`M+[x+u+v-M]_+`$. Compute $B$ by a binary tree of maxima of absolute values, with one hinge per absolute value.
* Multiply all second offsets $`c_{bj}`$ by $`11/2`$, including in their subtractions. This only increases the guaranteed margin. Introduce one new raw price $`\nu`$ and use
  $`A_*=\max(W+\nu,W-\mu)`$, $`B_*=\min(W',W+\mu)`$, $`C_*=\max(A_*,B_*)`$
  in place of the last clamp, so $`W^*=C_*`$. Use a separate binary tree for the final maximum of the address scores.

On every real price, $`C_*=W+[\nu]_+`$. For $`\mu=0`$ the inner minimum is at most $W$, and for $`\mu\gt0`$ it equals $W$. Thus the new support merely permits an optional independent bit in every flagged option, with both choices at $`\nu=0`$. Use $`\nu=-2P`$ on every tested price. The added bit is always absent. The clamp passes $`B_*`$ and hence $`W'`$ strictly. The individual crossed slacks, actual calibrated readings and one-line property of the displayed graph remain exactly as before. The physical cost increases by one maximum.

Fix the list of gap functions on the **whole real price space**, up to ordering the two arguments of a comparison. Allow any acyclic implementation with these gaps and one label per gap, arbitrary affine skips, argument offsets common to both arguments, changes of processing order and arbitrary affine output coefficients computing the new support on all prices. Complementing a gap is free under this convention since $`[-s]_+=[s]_+-s`$. One can also permit a fixed nonzero scalar multiple per gap by undoing the scaling. These transformations swap slots or rescale the factors reciprocally. Work with one designated orientation and scale for each label below.

**Claim.** The optimum over all these implementations and all the choices in (7) is exactly $`\Gamma_l`$. The restriction on fixed gap functions matters. The direct graph using (1) and one additional hinge $`[\nu]_+`$ attains advantage $`1/2`$, the maximum possible, with fewer labels.

## Independence of the data-dependent hinge signals

Consider a linear relation over the reals among the prescribed positive parts of gaps, the raw coordinates and a constant. The following labels have coefficient zero in **every** such relation.

1. All final address comparisons.
2. All three comparisons producing $`A_*,B_*,C_*`$.
3. The last local hinge in each tetrahedron, all first and second data-bank hinges, and all hinges used in $B$ and $`\mu`$ except those depending only on markers.

To see this, a change of slope unique to one remaining term forces its coefficient to vanish. We use the term "hinge" for the positive part of a gap, so that any difference between its slope change and that of the corresponding maximum comes only from its other input.

**Address tree.** Starting at the root, arrange an equality of two child winners with all lower comparisons strict, using the independent address prices. Vary one of those prices across equality. Ancestor coefficients have already been removed, other subtrees do not involve that price, and the child winners vary affinely on this neighborhood. Remove each address coefficient in turn.

**Two price switches.** Work first at a fixed $`\mu\gt0`$. In the remaining relation the only hinges involving $`\nu`$ are those for $`A_*`$ and $`C_*`$. Varying $`\nu`$ through zero isolates the latter since $`A_*`$ is then affine. Varying it through $`-\mu`$ next isolates the former.

**The inner minimum.** Set all markers negative, with $`L=1`$. Vary just one $`x=x_{ab}`$ positively, putting the other data entries zero. For this position the left and right counts are zero. The counted scalar term in $`W'`$ is

```math
 Y(x)=\sum_{k=1}^t[x-(2k-1)]_+,\qquad
 Z(x)=\sum_{j=1}^q[Y(x)-(11/2)(2j-1)]_+.                                 \qquad (23)
```

Its first positive segment starts after $`x=3`$, since $`Y(3)=2`$, and has slope at least two thereafter wherever differentiable. The marker sums in $`W'`$ vanish. Choose one left magnitude equal to one in column $a$, and one right magnitude in column $b$ slightly greater than one. Make all other magnitudes sufficiently large. On an interval containing the first rise of $Z$ and its next crossing with $W$, we then have $`W=x-\lambda`$, where $`\lambda`$ is the sum of the two small magnitudes. In fact the line is already positive when $Z$ starts rising and the latter catches it with slope at least two. The other local thresholds may be placed beyond this bounded interval. For example take the small right magnitude $`5/4`$ and all other large magnitudes above ten. The crossing is $`29/4`$ for $`t=2`$ and $`49/8`$ for $`t\ge3`$. At both choices the first second-bank hinge is strictly active, all its companions are strictly inactive and no first-bank breakpoint occurs. Here $`\mu=0`$ on a neighborhood and the two arguments of $`B_*`$ exchange order with unequal slopes. All earlier hinge signals are affine as functions of $x$ near the crossing. This removes the inner minimum coefficient.

**Individual data hinges.** For each $ab$ repeat the one-variable restriction with all markers negative and $`L=1`$. The first-bank breakpoints are the odd integers in (23). The second-bank breakpoints are distinct, occur in the strictly increasing part of $Y$ and cannot coincide with the first ones since $Y$ takes integer values there. Each local final hinge for position $ab$ has breakpoint $`|u_{ia}|+|v_{jb}|`$. Choose the magnitudes generically with one fixed minimum one, so these sums are distinct and avoid the finite threshold list. All are at least two. The margin breakpoint is $`1/(t+1)`$, and the absolute-value tree has no break on the positive half-line with the other data zero. Every one of the indicated local and bank hinges therefore has an isolated nonzero slope change, giving zero coefficient. This covers every position.

**Margin.** The same restriction at $`1/(t+1)`$ removes the $`\mu`$ hinge. The tree computing $B$ now peels from its root by tying two positive absolute values with the child winners strict, just as for the address tree. Each absolute-value hinge is finally isolated at its own zero. Only marker-dependent hinges remain, so raw coefficients on all other coordinates are also zero. This proves the assertion.

## Consequence for adjoints and sections

Normalize each implementation to the designated positive parts and collect affine operations. Two ways to express a given gap or the output as an affine combination of this common signal list differ by a relation of the kind just tested. Hence all coefficients **out of** the listed data-dependent hinges into every gap and the output are fixed. In particular none of them feeds a marker-only gap after collection. This holds even with arbitrary cancellations in the affine wires and a different topological order. The common triangular reverse recurrence on these labels is therefore fixed on each actual word. The strict signs as functions of price and the forward derivatives are intrinsic to the prescribed gap functions.

Marker-only hinges can acquire different backward responses. They have zero forward data slope, so cannot enter the determinant assignments. All cases allowing tied words in [the original calculation](product.md#actual-continuations) still apply on the other labels. No unused label with a new nonzero data slope can be created by these rewrites. This proves the claimed optimum, even if rewrites with expensive marker responses are admitted. Restricting to polynomial backward lines gives the same optimum because the displayed graph already qualifies. In fact its common reverse changes still lie in the raw kernel as in [the auxiliary comparison](advantage.md#where-the-hidden-changes-go).

This test rules out repairing the graph by optimizing affine coefficients on a fixed collection of comparisons. It supplies no uniqueness theorem for the collection itself. The different comparison list computing the same all-real support directly demonstrates the first failure under unrestricted redesign.
