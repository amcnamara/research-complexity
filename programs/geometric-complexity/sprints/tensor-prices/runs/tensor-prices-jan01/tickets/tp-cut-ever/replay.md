# Finite controls on the exact comparison and the cost of the hull

Use [the table proof](ever.md) at `126bb52e37d2748e6324bfd6c7f5eda8439398a2` and [the boundary construction](hull.md) at `c886368ac340aaaa403fbbc04b8fa62933dd536a`. These are author tests, with integer and rational arithmetic.

```sh
p=programs/geometric-complexity/sprints/tensor-prices
python3 -B "$p/controls.py"
python3 -B "$p/runs/tensor-prices-jan01/tickets/tp-cut-ever/checks.py"
```

[The local checks](checks.py) use no external packages.

* On the smaller direct example with $r=6$ take five points with distinct ignored coordinates. One projects into a tied segment and two share a strictly dominated reading. Every pair of quarter frequencies for pairs 12 and 34 is realized by an explicit four-mask law. For scales $1,2,17$ check both endpoints of an added segment, the zero word, word losses and the prescribed exact columns. There are 3,750 entry comparisons.
* With $r=6$ and smaller size parameter $m=4$, check all 16,384 relevant words at one canonical small mask by relabeling the outside slots, and the singleton and constant pullbacks on all 495 small masks.
* For the hull alone use $r=3$, with 77 masks omitting the pair 12. The 34 coordinates on that face are the remaining pair readings except pair 89, centered by subtracting the uniform face means times $h$ and the full means times $p/p(u)$. Multiply by $13937/2$. The signed law changes for each coordinate are checked on **all** pairs. A bound by the absolute row sums gives strictly positive laws on the entire box $`[-6,6]^{34}`$. This also tests the switch outside the guard region. The code evaluates explicit rational laws at the node prescriptions through five coordinates and selected ties and extremes.
* Add the old intervals along $e$ and $`5h+t_1`$, using scale seven for the new body. On all 64 simple graphs on four nodes use nine values per node, including the switch and both box walls. Check the highest $L$ among all tied choices at each price, including both choices for every tied node. The 419,904 graph and price cases give exactly 545 graph and independent set pairs at the claimed score. There are 12,977 cases with a node tie at the maximum. Without guards the old term raises the score above the analogous proposed maximum in 47,898 cases.

The last check uses endpoint sums of winning faces, which may include nonvertices. The convex hull argument is needed to pass to vertices. These checks neither estimate nonnegative rank nor verify the external graph theorem.
