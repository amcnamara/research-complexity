# Finite tests and replay

From the checkout root run

```sh
d=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-cubic
python3 -B "$d/checks.py"
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

The [Python checks](checks.py) use the standard library with assertions enabled and print

```text
Actual-time and terminal tests 25
Contradictions removed, surviving rows and denominator 32 26100 32768
Direct exclusions, summary exclusions, stable tuples 45 2 78
Cubic scales and width cutoffs 1997 79880
Countdown targets and adjacent time bands 2400 1680
```

* **Clock.** At time 36, the 36th move right visits cell 37 counting the origin. The square test fails, even at horizon 63. Delaying acceptance until 63 permits that visit. The cubic boundary has a similar example at 1331. Both powers face the same submitted and unfinished word test. One sparse example accepts at 36 and would fail at 37 if the machine delayed acceptance.
* **Signed transfers.** The example has $`k=4`$, $`T=3`$, $`B=32`$ and 32 rows sharing a center vertex. The other three vertices of each row identify its label. All positive edges are spokes of a star. First test the edge to the row's second vertex, then require absence of the corresponding edge of the next row, then test the edge to the row's third vertex. Reusing prefixes at the first common state allows the next row's edge to enter the prefix. The next negative test would give a contradiction on exactly one inherited row per recipient. Removing these and filtering both signs on transfer leaves the asserted positive mass. The checks compare integer counts against the bounds after **each** step without renormalization. These small parameters test the induction, independently of whether the final density bound is informative.
* **Nested questions.** Six questions of alternating types can directly probe the graph or use shorter replies. In particular one negative answer can change solely because a shorter answer changed. The background has two edges of a triangle and a frozen missing third edge. Two other triangles give exceptional inputs. Removing the endpoints of one direct probe and excluding the exceptional tuples suffices for all 78 remaining trials. This is a scaled check of the protocol, with the paths specified in advance.
* **Sizes.** The arithmetic checks count the list and graph word bits, verify both sides of the ceiling square-root cutoff and compare the full density exponents. They also count charged binary decrements and check separation of adjacent time bands for the [bounded-ratio transfer](boundary.md#bounded-ratios-with-effective-tests).

The tests do not enumerate the oracle. The [Lean coverage](formal.md) concerns the finite path theorem. The starting checkout revision was `5008db853b301ef666b75c585e455979c6f7e552`.
