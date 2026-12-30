# How complicated must the actual signed supports be after redesign?

**Author deduction.** Even with completely new payments, counting width requires high threshold degree on many **used** positions. But a single parity of one matrix row can deal with all the matching tests here simultaneously, at constant overhead relative to the true minimum. The inference from high degree to high width fails for this test.

## A lower bound allowing arbitrary payment and partial permissions

Use the balanced problem [(1)](fibers.md) at `609c8cc26a74c3374bf55f7063e0d717ead6743b`. Partition the $`N=m^2`$ cells into $m$ permutation matrices. The cyclic diagonals are one choice. Starting at any binary tuple, independently toggle these $m$ disjoint sets. This gives a cube of dimension $m$. Moving one edge changes $A$ by a signed permutation, so the map difference on the full $X$ space has rank $N$.

On this cube let $`d_\ell`$ be the minimum real polynomial threshold degree of any separator that is positive on tuples with $`u_\ell\ne0`$ and negative on tuples with $`v_\ell\ne0`$. Values elsewhere are free. This asks only for a sign on the two used sets, and allows a fresh separator for every slot and cube. Such a separator exists by diagonal zeros and finite interpolation. Take a strict sign everywhere by a small constant shift. We have

```math
                2mN\ \le\ \sum_{\ell=1}^r
                        \min\{m,8d_\ell\sqrt m\}.                     \qquad (21)
```

In fact every ordered edge needs $N$ different physical positions. On any unordered edge a given position can serve at most one orientation, and only when the separator changes sign. Thus summing the average sensitivities of all separators counts at least $2mN$. Average sensitivity uses a uniform starting vertex and **sums** over the coordinates, with each crossing counted at both endpoints.

For the upper bound use [OpenAI, September 2026, statement](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/Combinatorics/GotsmanLinial/Model.lean#L60) and [theorem `gotsmanLinialStatement`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/Combinatorics/GotsmanLinial/Main.lean#L115) at the same revision. Its uniform bound is $`8d\sqrt m`$ for degree $`1\le d\le m`$. Multilinearize on the sign cube. Degree zero has zero sensitivity. This is an external premise, checked at the source level only. Independently [Kane v1, Theorem 2](https://arxiv.org/pdf/1210.1283v1#page=1) gives $`m^{1/2+o(1)}`$ for fixed degree, sufficient for the fixed-degree separation up to subpowers.

Consequences include the following.

* If every separator on one such cube has degree at most $d$, the width is at least $`N\sqrt m/(4d)`$. For fixed $d$ this is $`\Omega(D^{5/4})`$. The estimate allows either signed side of each slot to be multiplied, separately at each tuple, by arbitrary nonzero scalars. For instance, if one side becomes a polynomial vector of degree at most $d$ after such rescaling, its squared norm and a small threshold give a separator of degree at most $2d$.
* At width $r$, on **each** such cube at least $N$ slots need degree at least $`N\sqrt m/(8r)`$. Indeed lower degrees can pay at most $mN$ of the sum in (21). The remaining terms pay at most $m$ apiece.
* With the original two lists, no residual transmission and even $m$, the odd groups cannot contribute on the test. Raw products can supply at most $2Lm$ terms on each directed edge. For $`L=\Theta(\log m)`$ the sampled products must therefore pay at least $2m(N-2Lm)$ in (21). Their total number is at most $`4w\lceil8N/w\rceil\le36N`$ eventually. At least $N$ sampled positions need degree greater than $`\sqrt m/576`$ on each cube, since the lower degrees together can pay at most $mN/2$ and $`2Lm\le N/4`$ eventually. This holds for either sample with arbitrary coefficients and pooling. Testing the permission masks alone would overlook the freedom to use only subsets of them.

## A joint adverse control

Suppose $m$ is even. Fix two bits on the **whole** tuple cube. Let $p$ be total parity and $q$ the parity of the first matrix row. Every perfect matching toggle preserves $p$ and changes $q$, independently of the chosen partition.

Start with any optimal supported identity of width $s$. Use the following common signed data.

1. On the two orientations of $p$ retain the original odd maps using $2N$ slots per orientation.
2. For each value of $p$, on both orientations of $q$ use another $2N$ slots per orientation. Gate both signed sides by this value of $p$ and their respective $q$ states. Pair

```math
             \begin{bmatrix} -M_B-2I&I \end{bmatrix}
             \begin{pmatrix}I\\M_A+2I\end{pmatrix}
                       = M_A-M_B .
```

3. Use four copies of the original signed data, restricting both sides of each copy to one common state of $(p,q)$.

The three cases are disjoint and exhaustive on every ordered pair. In particular all diagonal ties and **every** off-matching equation are retained. The second group alone supplies all matching edges simultaneously. Every one of its rows or columns is nonzero where allowed by the two signed gates because of the offset. On a test cube at the relevant $p$ each such separator is forced to be parity or its negative on all $m$ variables. Its threshold degree is $m$, by orthogonality to every lower-degree polynomial. Thus these hard separators can be supplied even if the optimum happened to be cheap.

For the numerical products fix any $`0\lt\theta\lt1`$. Scale the old payment in each copy by $`(1-\theta)/8`$ without restricting those payments to the signed states. This leaves $`(1+\theta)/2`$ of the Hamming distance to be paid. Reserve total coefficient $`\theta`$ for the $p$ cut and a sufficiently small positive coefficient for $q$, dividing each equally over the slots of that orientation. Use two XOR trees with the [truth-table rule (22)](../hamming-width/sharp.md) at `2eec908ffff9ad760dd55d9fb8002fc5c41c350d`. Choose the positive propagation margin small enough that the total parity tree consumes strictly less than $`(1+\theta)/2`$ at each raw bit. Then the first-row tree fits by shrinking its coefficient. Give every remaining raw balance both orientations. The two trees and the balances carry no maps. The width is at most

```math
       4s+4N+8N+4(N+m-2)+2N=4s+18N+4m-8 .
```

The old copies may have double zeros, as allowed in (1). Use [the completion (8)](../hamming-width/completion.md) at the same revision first if complete supports are desired, adding at most $8N$ positions to this budget. This is a cost-preserving comparison starting from the true optimum, with no estimate of that optimum assumed. The mechanism is a specialization and refinement of [the earlier parity mixing](../hamming-width/mixing.md). Here the extra bit detects **every** matching, even though total parity detects none of them.

To go further one would have to charge the same readings on changes invisible to the chosen parity and to its possible replacements. No bound here makes threshold degree itself a priced resource.
