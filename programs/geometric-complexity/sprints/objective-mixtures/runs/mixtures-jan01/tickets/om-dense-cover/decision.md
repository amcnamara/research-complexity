# Decision on simultaneous contact and lift cost

DENSE · [faces](../../../../../../OBLIGATIONS.md) · **partial result, unrestricted question open**. Baseline `3f3376a4f86bde944fa91a25a657cf7ba607685d`. Use [the direct prices and contact definition](order.md#1-prices-and-contacts) from the [reviewed fixed-core comparison](../om-check-edges/review.md). All bounds concern actual support maxima on nonnegative laws of physical triples. Each contact count fixes one labeling, with independent laws and no lower bound on positive pattern mass. No joint upper bound follows.

## What works and where it stops

* [Trees](trees.md) give one real lift of cost $`O(N^2\log N)`$ and at most $`258N^2`$ patterns per point whenever **all opposite pairs form a partial matching**, including constant pairs. Unopposed copies and unused labels are unrestricted. Every admissible point pays the same budget, including ties and fractional preimages. [Root choices](root.md) also allow any bounded number of additional labels in repeated opposed classes, with a further tradeoff for [prescribed edges](exceptions.md).
* For $`N=4m`$ let $`d=1+\dim F`$ at **any** law on the tight triples of a perfect matching, with $F$ its winning face. [Signed pairing](pairs.md) with [the improved count](deficit.md) forces at least $`4(\binom m3-9m^2\sqrt d)`$ simultaneous patterns under a new labeling with **two copies of each sign**. Four changed atom weights per pattern suffice from one nearby tight law, preserving all singleton frequencies. For the trees $`d=O(N\log^2 N)`$ at a generic matched law. Thus even this first repetition admits a fraction tending to one of all patterns there.
* Allowing repeated classes to choose cuts independently encounters [a component cost barrier](cuts.md). For the saturation and fractional mark assumptions there, some component with $a$ lift inequalities and $S$ cross pairs listed with multiplicities has $`(1+a)S^3=\Omega(N^9)`$. This permits caps after averaging. It requires the independent choices within the component.

## Strongest surviving tests

For **any** body, take any law supported on tight triples of a labeling with $b$ occurring free bits. Project its winning face to the pairs of one representative per bit. The projected body has contact count at most $`H(R)`$. Indeed substitute any new labeling on the representatives into the old one, preserving all old tight atoms. Mix the new usable laws separately at a common sufficiently small fraction into the old law. A shared preimage wins on the old face and strict deficits keep outside vertices out, as in [the conditioning proof](local.md#2-reading-the-conditioned-cells). This works even at a nongeneric start. Applying [the single-space estimate](deficit.md#4-sum-the-residual-spaces-before-the-final-pairing) to the projected difference span gives, for $`b\ge3`$,

```math
            \dim F\ \ge\ \dim(\text{projection of }F)
                     \ \ge\ \binom b2-O\big(b H(R)^{1/3}\big).
```

In particular almost every pair dimension must survive on **each** such projection for linearly many bits at the desired count. The [grouped lift test](pairs.md#4-an-application-to-lifts-with-shared-parameters) excludes specified local supports even with unrestricted internal dimensions. Separately, [pure vertices of all optimizer cells](cells.md) force $`\max(\mathrm{xc}(R),H(R))=\Omega(N^3)`$.

**First missing implication.** For arbitrary new cell vertices and large coupled lifts there is no proof that some conditional face loses enough dimensions, or that supplying [crossing edges optimal at the original tight law](local.md#3-an-actual-crossing-edge-with-both-contacts) costs more than the target. [The segment example](crossings.md) has many genuine switches and even comparisons vanishing on the entire tight list. Their endpoints can still fail to win there. The unresolved construction must keep contacts small on every grouping simultaneously.

## Corrections and evidence

* [The direct display](order.md#1-prices-and-contacts) now uses $`(s-t+j)(s-t+j-1)/2`$. At $`(1,0,0)`$ both sides give zero. The [singleton and general checks](trees-checks.md) preserve the monochromatic specialization.
* **Use [the separate correction](packing-correction.md) with [the pinned packing text](packing.md)**. CHECK (`d932fa46f`, `773f1e816`) identified the missing second background deficit. The original inference from (5) to (6) fails, including on the mixed comparisons. The block sum and the ensuing marks, direction covers and segment bounds require the doubled test and the monochromatic mass cap restricted to the comparison laws. The author argument there withdraws the general assertion. The upper bounds, paired tests, dimension estimate, pure-cell theorem and cut barrier above are independent of it.

These are author proofs. The [finite checks and Lean replay](checks.md#replay) cover selected steps only, with limits in the accompanying check notes. See also [source comparisons](checks.md#comparisons), [the tree estimates](trees-checks.md), [partial rank](deficit-checks.md) and [cut checks](cuts.md#5-checks-and-premises). Independent verification of the new results and priority remain open.
