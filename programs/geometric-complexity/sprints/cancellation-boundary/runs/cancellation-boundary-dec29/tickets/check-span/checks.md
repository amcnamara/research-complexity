# Verification of the aggregate span comparison

[Review and proof](review.md) · [Pinned statement](https://github.com/amcnamara/research-complexity/blob/916648f8b8f3453f86e3ccb472c5aa48aba4cde7/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/aggregate-ports/statement.md)

## Exposure and tests

Before this assignment I had reviewed the boundary, host, prices, depth, direct transfer and images claims. I knew the paired-row equality argument, restrictions of common sums, correlation faces and the rectangle bound. Earlier search and summaries included codimension and shared directions. I froze this exposure and a test involving conflicting endpoints, simultaneous changes of faces, unbounded lifts and the leftover rows before opening the parent proof for this review.

[contrast.py](contrast.py) builds its own row assignments and evaluates the actual displayed vectors with a single aggregate coefficient. It shuffles ports, the active pool, incidences and the role order at interior copies. At both widths it enumerates every input and every permitted completion with zero primary loss. It checks that switching changes exactly the external pair and its two exits when the associated monomial is one. It also checks the exact score loss for every tested switch word.

| Data $`(n,m,k)`$ | External endpoints | Completions | Score comparisons |
| --- | --- | ---: | ---: |
| $`(3,28,28)`$ | Distinct third ports, own fallbacks, exactly enough labels | 190 | 12,160 |
| $`(3,32,28)`$ | Distinct third ports, one repeated fallback outside $T$ | 190 | 12,160 |
| $`(3,32,29)`$ | First ports and ordinary rows, arbitrary fallbacks | 190 | 12,160 |
| $`(4,52,50)`$ | Distinct third ports, own fallbacks, exactly enough labels | 2,674 | 8,022 |

The first three cases use all 64 switch words. The last uses three. All 44,502 comparisons passed. The script prints the requested dimension threshold as a parameter check. The examples test face geometry and do not assume the existence of a small lift at these sizes.

Two adverse controls start with all bits in the active paths set to one and all switches enabled. Pairing one reader to its source loses one binding and earns one spurious reward. Joining two distinct readers by a forbidden pair loses two row rewards and gains two spurious rewards. Both tie the intended winners if the primary multiplier is one. At multiplier two they lose one and two respectively. With switches off, activating an inactive label in $T$ whose grouped ports all use their own exits costs exactly two, even though $U$ increases.

## Formal coverage and replay

From the repository root run

```sh
d=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-span
python3 -B "$d/replay.py"
```

[replay.py](replay.py) reads the original code via `git show` at the exact pin. It keeps the two pinned Python modules together temporarily, then runs the independent checks. Use the checkout's Lean 4.19.0 toolchain with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` in the sibling math workspace. All modules passed at trust zero with warnings fatal.

* [Charge.lean](Charge.lean) verifies the copy intervals and proves a directed loss estimate from the row equations, binary data and matching exclusion. `globalBound` sums it from a disjoint allocation of nonnegative losses. The assignment of actual rows to these blocks is justified in the review.
* [Readout.lean](Readout.lean) proves the simultaneous switch choice in a common quotient. Given the exposed chart, direction containment and injection modulo $W$, `readout` recovers the exact target set by a linear map after translation and one equation on the lift. No boundedness of its fibers is needed.
* [Rows.lean](Rows.lean) verifies the maximal disjoint family and the number of untouched rows. `supported` and `dimension` prove the stronger estimate when the removed contrasts read zero and retained reference contrasts and exit changes give the coordinate units. The review identifies these readings.
* The pinned [Paired.lean](https://github.com/amcnamara/research-complexity/blob/916648f8b8f3453f86e3ccb472c5aa48aba4cde7/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/aggregate-ports/Paired.lean) handles the inactive bound, the earlier large multiplier and the switch at zero primary deficit. [Span.lean](https://github.com/amcnamara/research-complexity/blob/916648f8b8f3453f86e3ccb472c5aa48aba4cde7/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/aggregate-ports/Span.lean) handles one exchange and the dimension budget with a subtraction. The pinned [paired.py](https://github.com/amcnamara/research-complexity/blob/916648f8b8f3453f86e3ccb472c5aa48aba4cde7/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/aggregate-ports/paired.py) and [span.py](https://github.com/amcnamara/research-complexity/blob/916648f8b8f3453f86e3ccb472c5aa48aba4cde7/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/aggregate-ports/span.py) both passed, including the latter's 32 local states, 4,512 assignments and 96 quotient tests.

All declarations reported by `#print axioms` use `propext`, `Classical.choice` and `Quot.sound`, except `SpanCheck.separate` which uses `propext` and `Quot.sound`. The construction, interpretation of the coordinates, assembly of the formal steps and the application of the published extension bound remain human proofs.

## Attribution and scope

The [paired-row construction](https://github.com/amcnamara/research-complexity/blob/7f4606352866d56b144770002cdf978e05b5e86b/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-transfer/paths.md#L14-L28) exposes equality along paths. The [earlier row comparison](https://github.com/amcnamara/research-complexity/blob/852994d9c6557baa4041336cc4929bfba6617723/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-015116-rows.md#L42-L73) already switches monomials independently with individually priced products. The [first aggregate argument](https://github.com/amcnamara/research-complexity/blob/916648f8b8f3453f86e3ccb472c5aa48aba4cde7/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/aggregate-ports/paired.md#L32-L56) uses a primary multiplier of $`q+1`$. For the exact coefficient budget the relevant input is the [revised placement and charge](https://github.com/amcnamara/research-complexity/blob/916648f8b8f3453f86e3ccb472c5aa48aba4cde7/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/aggregate-ports/span.md#L38-L66), where a multiplier of two suffices.

[Aboulker et al., Observation 5](https://arxiv.org/pdf/1806.00541v2#page=3) give the related graph contraction by equality faces. Choosing independent representatives of pairs of columns is a special case of [Rado's theorem, Schrijver, Corollary 41.1c](https://page.math.tu-berlin.de/~felsner/Lehre/SemMatS/Literatur/Schrijver-41%3AMatIntersection.pdf#page=3). The short exchange proof here is self-contained. [Kaibel and Weltge, Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3) supplies the ordinary correlation threshold. [Hertrich and Loho, p. 3](https://arxiv.org/pdf/2411.03006#page=3) minimize the combined lift cost over all pairs. This review conditions on the positive lift of a fixed pair and concludes a dimension bound on aligned directions.

I searched the shared program and archive indexes, the semantic paper index and the offline academic graph for Minkowski summands, correlation projections, exposed faces and independent transversals. I checked citation and reference leads under preprint and published identifiers where available. Coverage included the November 10, 2026 CS graph with abstracts from 2018 and citing publications from 2020, arXiv release 316 with updates through December 29, 2026 and July 2026 Crossref-to-arXiv links. The local graph missed several journal identifiers, including Rado, Hertrich and Loho, and Aboulker et al. I used the cited texts separately. Earlier literature, corrections and publication versions are incompletely covered. Priority remains open. Later parent files and the separate support-network variant are outside this verdict.
