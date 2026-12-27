# Exact tests of the menu and both fits

Run `python3 -B programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-grid-menu/control.py` from the repository root. Only the decimal approximations of the asymptotic coefficients use floating point. The root brackets in [the threshold calculation](scale.md) use integer powers. The other checks below use integer counts or rational probabilities.

## Counting requests literally overcharges a list

On seven sites, allow at most two requests and charge a list for at most three sites. The seven cyclic translates of $`\{0,1,3\}`$ modulo seven cover each pair exactly once. Together with a required empty stop this is eight entries, hence three bits. Seven nonempty entries are necessary since each covers at most three of the twenty-one pairs. Naming each subset of size at most two exactly would use twenty-nine entries, hence five bits. This control isolates the selection cost. The grid also has to pay for every added edge.

## Two neighboring errors really can interact

In a square of side four, condition on correct potential strong votes and take one first read per remaining edge. Take the request threshold zero. The four interior sites have twelve distinct incident edges. The code enumerates all $`2^{12}`$ reply patterns for each of the sixteen interior words. This is a local test below the allowed side, before report compression. A public uniform XOR of the interiors lets us average those words for every fixed input. Adjust replies by the corresponding known parities and remove the true perimeter values using their correct decisions. Use smallest integer word on ties. A pattern with $f$ failed first replies has weight $`3^{12-f}`$ out of $`4^{12}`$ for that word.

All sixteen request sets occur. Compare buying exactly the requested stars to grouping the interiors in horizontal pairs and buying both stars of each hit pair. A cap of one group aborts to a fair guess if both groups are hit.

| Rule | Distinct second lists including empty | Most fresh edges | Mean fresh edges | Largest interior error |
|---|---:|---:|---:|---:|
| First fit only | 1 | 0 | 0 | $`27595/131072`$ |
| Exact requests | 16 | 12 | $`9566709/4194304`$ | $`167715/2097152`$ |
| Horizontal pairs | 4 | 12 | $`15380547/4194304`$ | $`134163/2097152`$ |
| At most one pair | 3 | 7 | $`12121599/4194304`$ | $`808231/8388608`$ |

The abort probability in the last row is $`271579/4194304`$. Padding here lowers the menu size while increasing mean reads. The smallest cap gives back some of the accuracy.

**Adverse history.** Number the interior site masks $1,2,4,8$ in row order. The edge masks in increasing bit positions are $`1,1,2,2,4,4,8,8,3,5,10,12`$. Consider replies with integer mask $31$ and true word $2$. The preliminary fit is $3$ with three disagreements. Only site $4$ is requested. Its correct strong replies leave words $0$ and $2$, both with five disagreements. The refit picks $0$. Site $2$ was wrong at the end even though its true flip score was zero. Its preliminary gap was two. The initial error at site $1$ changed the shared parity. The enumeration finds 852 such occurrences of a masked zero score with a preliminary four-edge error in the exact-request rule, counting word, reply and affected site without weighting. Thus an argument charging only a negative tail at an unrequested site misses an actual event. [Equation (14)](construction.md#when-an-unrequested-star-can-still-fail) pays for the overlap.

## A full instance at the smallest allowed side

Take $`n=1`$, $`\eta=1/20`$, $`B=20`$. The feedback and report floors are respectively $89$ and $52$ bits. Use [the two fits](construction.md) with $`t=14`$, $`g=79`$, $`h=6`$, and pair up the $324$ interior sites horizontally into $162$ groups. Abort above $21$ hit groups. The menu including stop fits because

```math
\left\lceil\log_2\sum_{j=0}^{21}\binom{162}{j}\right\rceil=87,\qquad
\left\lceil\log_2\sum_{j=0}^{21}\binom{324}{j}\right\rceil=109 .
```

The second number charges all literal request subsets of size at most $21$. It need not be a lower bound on reachable lists. Each pair adds at most seven edges. The first cost is $`684\cdot14+77\cdot79=15659`$. The total is at most $`15659+21\cdot7\cdot79=27272`$. In one positive-probability history, the all-zero word has tied edge votes exactly on stars centered at the first $21$ sites in rows $`1,3,5`$ and odd columns $`1,3,\ldots,17`$ in row order, with zero-based coordinates. All other votes favor zero unanimously. Fit zero on ties. These stars hit $21$ groups and the second cost is $10191$ after deduplication.

Here is a pointwise error certificate for the full protocol. Put $`P(k,z)=\Pr(S_k\le z)`$. For even $k$ the central mass times $`3/2`$ bounds $`P(k,0)`$ by the successive mass ratios. The central coefficient $`2^{-k}\binom{k}{k/2}`$ decreases along even $k$. For cycles of length at least six use

```math
x=3(3/4)^{t/2},\qquad
d_0=\tfrac32\,2^{-6t}\binom{6t}{3t},\qquad
U=\frac{d_0x^6}{9(1-x^2)},\qquad
V=\frac{d_0x^6(6-4x^2)}{9(1-x^2)^2}.
```

From a fixed dual edge, choose the traversal direction in advance. There are at most $`3^{\ell-2}`$ ways to complete a simple cycle of length $`\ell`$ because backtracking is excluded and the final step is forced. For a fixed site, allow $`\ell`$ starting crossings to its left. Summing the resulting bounds over even lengths at least six gives $U$ for a fixed edge and $V$ for a fixed site.

* Failure of any potential strong vote costs at most $`761 P(g,0)`$.
* With correct strong votes an incident preliminary error costs at most $`A=5P(4t,0)+4U`$ per star. At most five short cycles touch a star. If at least $22$ requests occur, either at least $16$ stars have incident preliminary errors or at least seven sites have true scores at most $h$. In the latter case some color has at least four, with independent scores on that color. Thus the abort charge is $`324A/16+2\binom{162}{4}P(4t,h)^4`$ by Markov and the union bound.
* With correct strong votes and no abort, charge $`V+P(4t,-h)+4U+4(3/4)^{3t}`$ at a site, by the same witnesses as in (12)–(14). All three bullets use unconditional upper bounds for the indicated events.
* A cover of radius $128$ fits since $`2^{52}\binom{400}{128}\ge401\cdot2^{400}`$. Use the public mask and uniform shift in the report proof. The compression charge is $`128/400`$.

Rounding each of the first three bounds up gives $`0.000657961`$, $`0.010791642`$ and $`0.000761489`$. The unrounded sum including compression is at most $`0.332211091\lt1/3`$. Even a shift obtained by reducing twenty uniform bits modulo $400$ costs at most another $`400/2^{20}`$ in total variation. This is a feasibility check. It makes no finite optimality claim.
