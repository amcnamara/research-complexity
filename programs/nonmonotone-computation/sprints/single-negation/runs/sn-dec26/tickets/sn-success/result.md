# The price of worst-input success after one deletion

**RANDOM · saving · candidate for review.** Fix one total increasing family, with a polynomial exact source at $q$ NOTs. The target budget $`p=q-1`$ applies on **every draw** of an input-independent law, with success at least two thirds at every word. Allow complete nonuniform redesign of binary AND/OR and unary NOT DAGs with free inputs, constants, wires and reuse. Charge every gate once. Write $`S_p`$ for exact size. Minimize mean and maximum gate cost separately.

| Target | What follows |
|---|---|
| $p=0$ | Polynomial mean cost, polynomial maximum cost and polynomial exact size are equivalent by positive majority. The source hypothesis alone does not settle these conditions. |
| $`p\ge1`$ | Three equal choices give maximum cost at most $`3S_{p+1}+3`$ on the very same bit. This is uniform in $p$. An exact polynomial bound at cap $p$ remains open. |
| Same cap, agreement on NOT inputs | [Two tail bounds](boundary.md#the-statistic-and-the-bound) with sum below one third by inverse polynomial slack suffice to recover exact size polynomially from mean size. Equality can cost nearly a square on [one family fixed before the law](boundary.md#quantitative-separation-on-the-very-same-inputs), under the sparse matching premise. |
| Unrestricted change of law | [Any exact adjacent separation](deletion.md#consequences-under-full-redesign) would imply a one-to-zero separation even against randomized mean size and a two-to-one separation between exact size and randomized maximum size. These implications change family and preserve the respective infinitely-often and eventual hardness quantifiers. |

The main new test concerns **how much the law can concentrate on a single NOT transcript without paying for exact computation**. Group inputs by the median transcript in the law. Within a group, take the largest probability below that median and the largest probability above it, allowing the two maxima at different inputs. Add them. If every sum beats one third in the downward direction by inverse polynomial slack, each input has a strict majority of rows with one common transcript. Compute that word by feeding back shared majorities into the rows. The resulting frozen comparisons have separated yes and no counts at each median. Conversely an exact circuit is itself a law with zero tails.

[At the boundary](boundary.md#realizing-the-tails) a single OR of private copies realizes **every legal split** of the critical one third across left and right at a chosen median, with no dispersion at other medians. The same construction gives the limiting probabilities $2/3$ at one target NOT and $5/6$ at larger target budgets when only the largest atom is constrained pointwise. For fixed positive $p$, universal polynomial recovery at those equalities, under the same source hypothesis, is equivalent to the full exact adjacent question. No bound of this kind is supplied by the success requirement alone in the present argument.

## An unconditional comparison of the three optima

On the same explicit family $`f(x)=\bigwedge_{i=1}^n x_i`$, $`n\ge2`$, at **every** target budget $`p\ge0`$,

```math
S_p(f)=n-1,\qquad R_p^{\max}(f)=\lceil n/2\rceil-1,\qquad
R_p^{\rm mean}(f)=(n-2)/3 .
```

One output with $t$ distinct raw predecessors requires at least $`t-1`$ binary gates by connectivity of its ancestor DAG, even with arbitrary unary gates. This proves the exact lower bound. For any successful law let $A$ be the event of accepting the all-ones word, of probability $`\alpha\ge2/3`$. On that event let $D$ count rejections among the $n$ words missing just one bit, and set $D=0$ outside it. Each such rejection on $A$ forces a distinct raw predecessor. Also every one-hole word is accepted with probability at most one third, so

```math
n(\alpha-1/3)\le\mathbb E D\le\mathbb E[{\bf1}_A(\mathrm{size}+1)].
```

A maximum size $u$ therefore satisfies $`u+1\ge n(1-1/(3\alpha))\ge n/2`$. Mean size is at least $`(n-1)\alpha-n/3\ge(n-2)/3`$. Split the inputs into two nearly equal nonempty halves and choose uniformly between the two half-ANDs and constant zero. Every negative word fails at least one half. This law attains **both** lower bounds. The exact source is already positive, so this example isolates the cost convention.

## Related results and scope

* The [positive majority, three rows and extension](deletion.md) were published at `44f132c6f902884f8996470037ebf15b0f01abe0`. The exact last-NOT implication overlaps the [supervisor's simultaneous tests](https://github.com/amcnamara/research-complexity/blob/5ee54717a120cc6657faf7f47e4fbad1ccb01c01/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/reports/surplus.md) and [SEPARATION's lift](https://github.com/amcnamara/research-complexity/blob/e34279c89142ed8efe2902c2b73ab9edcc144afc/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-one-fall/lift.md). The opening report also records COMPOSITION's majority approach. Count the implication once. This ticket gives a gate-level Lean implementation, the mixed-cost consequences and a different test on the distributions themselves.
* [The calibrated advantage review](https://github.com/amcnamara/research-complexity/blob/93178236d281d34fdcd44b95e4b60c4cac837104/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-advantage/review.md#dependencies-verification-and-limits) needs one exponent and onset for all eligible enlarged ORs to change the source class and the exact margin. One law on a fixed family has no such implication. [The profile example](https://github.com/amcnamara/research-complexity/blob/8db81c852aa01e5c0177ac56b1e62178be715a09/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-profile/result.md) constrains laws preserving acceptance frequencies. Here those frequencies are free to change. The tail assumptions are explicit additional tests. In particular one high-dispersion law never establishes hardness against all alternatives.
* [Morizumi, RIMS 1799 (2012), Theorem 2](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1799-13.pdf#page=2) counts correct falls. An increasing target has no falls. [Fathi v1, 23 December 2026, Lemma 7, Theorems 9 and 47](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=9) uses frozen comparisons, disjoint quota votes and randomized layer pairing. Here the comparison word is reconstructed from the law and the omitted position is chosen to prescribe two tail risks. [The earlier list construction](https://github.com/amcnamara/research-complexity/blob/beb89e357aac099794c7f572a173fb3024c848a6/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-dyadic/capacity.md) uses the sum of all draw ranks and need not preserve the original NOT cap on exact decoding. Its ternary table is prior input.
* I checked [Kardeş v1, sections 5–6](https://arxiv.org/pdf/2612.00464v1#page=10), [Cslib's adjacent transfer](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Circuit/Boolean/NegationTransfer/Transfer.html) and its local source at `5209422955b2c07b2fd943ffcd7e1af8b507d87a`. Neither the fixed savings from ceiling log nor a nonmonotone attached output answers this comparison. The [sparse matching premise](boundary.md#quantitative-separation-on-the-very-same-inputs) is required only for the power lower bound. No external formal project was rebuilt.
* Priority remains open. I searched the program and history indexes for pointwise advantage, frozen prefixes, agreement and transcript concentration, and the academic graph for negation-limited computation. The program search included semantic matches. The local history warned of staleness. S2AG CS v2 is dated 10 November 2026, Crossref-to-arXiv runs through July 2026 and local arXiv metadata through 25 December 2026. The graph lacked complete reference and citation coverage for Fathi and Kardeş. The live Zenodo and ECCC documents were unavailable via the web lookup. I used the [indexed Fathi text](https://github.com/amcnamara/research-complexity/blob/a111801cc22e0dd7601a99f0110db35ec4fa2bc3/metrics/2026-12-25-circuits/documents.tsv) and included the needed two-copy proof explicitly.

## Verification and next decision

The arguments are hand derivations awaiting independent review. [Prefix.lean](Prefix.lean) checks the circuit construction in [the first comparison](deletion.md#checks-and-prior-work). [Agreement.lean](Agreement.lean) checks sequential recovery from a strict transcript majority, odd vote inequalities, empirical separation, two alternative endpoint and interior estimates and the arithmetic of omitting a pair. The seven printed axiom lists use subsets of `propext`, `Classical.choice` and `Quot.sound`. Sampling, the gate count in (2), the full probability law, the asymptotic and external lower bounds remain outside these checks.

Run in this directory with Python 3.10+ and Lean 4.19.0.

```sh
for file in Prefix.lean Agreement.lean
do
  ~/.elan/bin/lean +leanprover/lean4:v4.19.0 -t0 -DwarningAsError=true "$file"
done
python3 -B circuits.py
python3 -B recovery.py
python3 -B boundary.py
```

[Recovery](recovery.py) built 120 common circuits for lists of 15 adaptive DAGs with projected answers. Over 3,600 words it checked the shared guard transcript and every one of 54,000 odd votes, including 2,783 different from the original vote. [Boundary checks](boundary.py) evaluated actual circuits on 5,704 abstract score inputs and 33,024 raw block inputs. Exact rational replay covered 2,058 laws, 101,580 score positions and 270 tight splits. The finite count test found 22,100 strict separations and 1,325 ties. The half-AND law passed 16,380 words. These are checks of the constructions, with no enumeration claim about alternative circuits.

**Next decision for saving.** Review the median induction, the direction of both tails at equality and the pre-padding use of (2). A cheap law meeting strict slack on every eligible family would suffice for exact deletion. The open step is to construct such laws or exclude all of them at every polynomial cost on one family. A single deletion alone gives no unbounded-saving theorem and no class conclusion.
