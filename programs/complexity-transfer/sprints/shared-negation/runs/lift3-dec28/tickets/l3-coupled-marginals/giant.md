# Hard inputs to one global cut equation

The [coupled quotient](quotient.md) can carry many monotone-hard trials, all joined to one actual linear component of the unreleased graph. This example fixes the partition before choosing the adverse circuit. It allows arbitrary permissions in the indicated slots and a path chosen after the circuit. Use the same physical promise, ordered host, upper mask $E$, lower witness $B$ and fixed catalogue of [the previous decision](../l3-row-mass/evidence.md) at `67c65048fed2cfd182a1e30068242c379554c600`.

## Contacts at the given order

Take $`t=\lceil C X\ell\rceil`$, $`X\ge1`$, $`G=1+\log_2 X=o(\ell)`$. The skeleton has $`n=\Theta(P)`$ owners, expansion $h$ and maximum degree $`\Delta`$. Use the induced packing premise to remove $`M_0=\lfloor c n/t\rfloor`$ disjoint expanding sets of size $t$, for sufficiently small fixed $`c\gt0`$. The complement has one component $U$ with more than half the owners. Otherwise summing expansion over its components gives $`h(n-M_0t)\le\Delta M_0t`$, impossible. At least $`h M_0t`$ edges leave $U$ and all enter removed sets. Hence at least $`M\ge h M_0/\Delta`$ of the sets touch $U$, since no set has more than $`\Delta t`$ incident edges. Keep all $`M=\Theta(P/t)`$ contacting trials.

Use singleton blocks on $U$ and the leftover owners, and one block for each retained trial. All links between distinct blocks neither of which is in $U$ are fixed to symbol zero on both ends. They can be omitted from the mismatch space in (2). Add to $E$ the positive OR detecting any permission using a different symbol on those links. When this violation is absent every odd assignment gives the unit vector at zero on each omitted end. This incurs $O(P)$ gates and no additional sign. On leftover owners allow just the coherent zero tuple per socket.

## How the trials enter the parity

On $U$ impose the socket first-digit equations from [the single-component test](quotient.md#one-component-that-no-enlarged-subpolynomial-catalogue-releases). Let $b$ be their total right side. At a trial keep all the internal tuple permissions of its induced socket graph. Pad every external link by symbol zero except one designated link to $U$. At its trial socket pad retained tuple $z$ by one of two fixed symbols with first digits $`\lambda_i(z)`$, where $`\lambda_i`$ is any fixed nonconstant binary function. For example take the first digit of the first cycle coordinate. Each internal tuple is wired to exactly one optional physical permission. Disable its other extensions. Link sockets have only one link, so the substitution is well defined. Let $`S_i`$ be the set of attainable bits

```math
 \sum_z \lambda_i(z) a_{i,z}
```

over feasible supported coefficients of the internal trial, using the designated socket. This is empty on failure and may be a singleton or both bits on success. At full trial top it is both, since any specified tuple extends to a coherent row by independently assigning the other edge labels.

Feasibility on the full word is exactly

```math
 b\in S_1+\cdots+S_M\quad\text{over the binary field}.           \qquad (4)
```

Indeed the first-digit condition on the entire connected $U$ is necessary by cancellation. Conversely choose trial coefficients attaining the indicated sum. All boundary odd vectors have thereby been prescribed. The residual parities on $U$ have even total, so fill the internal links along a spanning tree. Complete each owner's cycle, then match the actual prescribed marginal vectors using within-fiber changes. This works even if trial witnesses use many coefficients. A physical success and an affine covering table on failure follow from the fixed embedding. No new source or matching is introduced.

On the cuts meeting $U$ the same singleton-owner moves on $U$ connect all first-digit-one coordinates and connect the others to zero. All are covered by one quotient bit. These moves ignore trial permissions entirely. No link internal to $U$ independently accepts every even adjustment at either end. The original release condition therefore fails even with any larger subpolynomial catalogue. The physical decision of (1) applies simultaneously to all indicated inputs. Its actual circuit keeps only feasibility by syndrome and the resulting joint bit. No choice of an assignment is requested.

## The strengthened disagreement and hard comparisons

Every old catalogue set misses an owner of $U$. On coherent trial rows or other feasible trials all its local tests pass. Indeed fix the trial witnesses and corresponding link marginals, and apply the preceding extension on the induced part of $U$. Each connected part has a free boundary link **to another owner of** $U$, which absorbs its total parity. The same argument works for local trial witnesses on intersections with the catalogue set. At a cut whose trial endpoint is absent simply use an arbitrary symbol there. A partial trial uses its imposed padding even on boundary coordinates.

For negative trial inputs retain only full-alphabet Index columns passing all those internal intersection tests with free exterior and odd totals. These are the [restricted trial promises](../l3-row-mass/next.md#locally-easy-negative-columns-can-be-removed). The old catalogue has logarithmic support. All its intersection tests for one trial together admit monotone enumeration of size $`P^e`$ for a fixed $e$. By the three original premises choose $C$ so large that full-alphabet row versus column hardness exceeds $`P^{e+20}`$. A separator for the retained columns would become one for all columns by AND with the intersection tests. Thus hardness exceeds $`P^{15}`$ on the retained comparison, without a new lifting premise. All designated completions, including failures, have $J=1$, $D=0$, fixed physical repairs and the old stem witnesses. They lie in $Z'$.

Equation (4) genuinely couples the $M$ trials. Fixing every trial to one coherent row makes any prescribed vector of designated digits possible across inputs. Changing a single such digit can reverse the decision even with all trials internally feasible. For a **product restriction only**, fix one trial at its full top. The remaining $M-1$ independent hard tasks now glue on every positive completion and any failed trial still forces a negative. This recovers the baseline order $`P/\ell`$ at $X=1$. The obstruction (3) applies to the entire coupled family before that restriction. It is independent of the path, the law and any probe-only negative witnesses. The construction does not claim a common branch for all postselected partitions.
