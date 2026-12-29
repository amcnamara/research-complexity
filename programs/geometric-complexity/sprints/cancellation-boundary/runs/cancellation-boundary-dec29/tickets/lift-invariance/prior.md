# Dependencies, adversaries and replay

The [result](result.md) is an author proof candidate. The algebra and information count use only the stated finite groups and observations. The geometric claim uses the earlier constructions at the pins in [geometry](geometry.md). There is no independent verdict on this combination or priority.

## Closest comparisons

* [Separate lifts](../../../../../marked-covers/runs/marked-covers-dec29/tickets/separate-lifts/result.md) at `dca2972a89645dfc14b18f533c58d8437367e1e0` already give a simultaneous direct sum with two generators of order $121$ per active label. We retain those as controls. Using an anchor with fixed nontrivial transport, conjugating a meridian by the variable probe selects a column of our choice. Neighboring labels can share columns, though their orders must still agree on **all** assignments. Neither a sum of signed weights nor a change of the visible objective is required.
* [Integral slots](../../../../../marked-covers/runs/marked-covers-dec29/tickets/integral-slots/comparison.md) at `e77ad1a3394fdd966d51910b55ca82eff44d21b1` already change the abstract homology of matched covers. The [actual printer](../../../../../marked-covers/runs/marked-covers-dec29/tickets/integral-slots/printer.md) gives its growth calculation for a particular supplied tuple. Its slot insertion gives independent cyclic summands. Neither fixes this triangular order dictionary and the paired ambient group while changing the marked subgroup. Our unbalanced variant varies ambient torsion too, without asserting anything new about the reflected printer. Merely preserving five-sheet actions would not justify our homology comparison. The last replacement needs the zero-linking property.
* [Jiang, Lin, Wang and Wu, v2, Example 4.4](https://arxiv.org/pdf/math/9905158v2#page=17) already compute $`2-t-t^{-1}`$ for the Whitehead link. [Garoufalidis and Levine, v2, Proposition 2.6](https://arxiv.org/pdf/math/0005280v2#page=7) realize almost-even Hermitian matrices over the integral group ring by framed links with null-homotopic components. The local boxes and bounded route costs here come from the repository construction. The unrestricted realization theorem alone supplies neither the fixed words and matching of actions under both slopes nor the size control on their descriptions.
* The step isometry in [the path proof](path.md) is an Eichler transvection. Compare [Gritsenko, Hulek and Sankaran, v1, Lemma 3.1, (4)](https://arxiv.org/pdf/0810.1614v1#page=8) with $`e=t,a=-z`$. The local ring version of Witt extension is available in [Schulze-Pillot, v2, Theorem 1.44](https://arxiv.org/pdf/2008.12847v2#page=22). [Fink and Moci, v6, Definitions 2.2 and 2.11](https://arxiv.org/pdf/1209.6571v6#page=4) explain the quotient modules associated to sublists. We give the explicit sparse columns, cyclic subgroup map and failure of one compatible isometry with fixed Gram data. We claim no novelty for unit rescaling, extension of a primitive isometry, diagonalization or the message count.
* [Politarczyk, v1, Theorem 1.1.1](https://arxiv.org/pdf/2612.12781v1#page=1) concerns uniqueness of an equivariant linking form on a regular finite cyclic-group module when one exists. The varying data here are **named lists in the same paired module** on unbranched five-sheet covers. We do not vary the isometry type of the ambient form or assume cyclic deck symmetry. This December preprint is a comparison only.
* The [six-label example](../../../../../../GLN.md#a-six-point-control-against-reconstruction-by-spectra) at `992bb80a75c7a56a9dd0028b4c80212d6e4aaed1` already separates individual spectra from a global fixed point. Here the actual probe actions agree, including every word of the old graph. Even jointly knowing the unpaired subgroup diagram as an abstract diagram does not force a compatible identification with the paired data. The [program control](../../../../../../CONTROL.md) still requires a price for one arbitrary pair across all objectives. The matching chart and port-exit face in this ticket use elementary polytopes and do not require a compilation preprint.

## Coverage

On 29 December 2026 I searched the program and historical indices for lifted homology, lift orders and linking, used the local and DOI semantic index for linking pairings, and searched the academic tables and primary texts for equivariant linking, homology surgery, transvections, local Witt extension and matroids over rings. The local snapshot reported arXiv release 316 with updates through 29 December, July 2026 Crossref to arXiv, and S2AG CS v2 of 10 November with retained endpoints and citing years from 2020. The semantic hits largely concerned unrelated uses of pairing.

I checked incoming and outgoing records under arXiv and available journal identifiers. The snapshots list $18$ and $22$ incoming OpenAlex records for the Whitehead and homology surgery papers, respectively. The queue retrieved the four preprint texts for the transvection, local ring, matroid and rigidity comparisons. The OpenAlex arXiv updates gave $16$ incoming for the lecture notes, $44$ for the matroid paper and zero for the rigidity preprint. The [journal matroid DOI](https://ems.press/journals/jems/articles/13725) returned a different identifier in the refresh and the [orthogonal group journal DOI](https://doi.org/10.1016/j.jalgebra.2009.01.037) refresh failed authorization. OpenAlex outgoing updates were unavailable. The CS snapshot misses the relevant article endpoints. These counts overlap across identifiers, and neither citation coverage nor edition comparison is exhaustive. Priority remains open.

## Checks from the root

```sh
d=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/lift-invariance
for what in switch lifts coupling dictionary; do python3 -B "$d/$what.py"; done
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for what in Switch Slope; do
    "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/$what.lean"
  done
)
node graph/github_math.cjs "$d"/*.md
old=programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets
python3 -B "$old/separate-lifts/box.py"
python3 -B "$old/separate-lifts/check.py"
PYTHONPATH="$old/one-filling:$old/planted-orbit" python3 -B "$old/integral-slots/reflected.py"
```

* [dictionary.py](dictionary.py) checks all $336$ correlation and $123$ perfect matching assignments at orders $4,6,8$, both score conversions with signed coefficients, exact prefix masses and the path counts. It checks the bipartite inverse through order $16$, including the $576$ ties on the $16$-label rectangle there. At $m=4$ it checks the full and projected dictionaries on paired, partially paired and repeated-exit examples. Local factor counts give $256$ and $16$ ties on the two projections of the restricted face. No unrestricted optimization or cover enumeration is used.
* [lifts.py](lifts.py), [switch.py](switch.py) and [coupling.py](coupling.py) test the coefficient and isometry calculations described in their notes, including the common unpaired subgroup map. I reran the two earlier box checks and the short reflected test. The latter reproduces the supplied determinant lengths of $5$, $583$ and $662$ decimal digits at parameters $0,30,60$. I did not rerun the degree certificate or use the growth theorem in this proof. The extra files used for the short test agree with `f43b7c758c35b268fc197567d34049784a906350` in the paths specified by the printer.
* [Switch.lean](Switch.lean) and [Slope.lean](Slope.lean) use Lean 4.19.0 with the local Mathlib build. Only `propext` and `Quot.sound` were reported. They verify the listed algebraic implications. Realization, path normalizations, geometric size, face equations and the information comparison remain hand arguments. In particular the tests do not construct a hyperbolic triangulation.
