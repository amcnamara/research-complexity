# Exact controls for joint cancellation and transcript counts

Run [check.py](check.py) with Python 3 from this directory. All calculations are on finite sets with integer arithmetic. The controls exercise the two steps of the [lower bound](proof.md) separately.

## Revisit the two-vertex component

Use the [earlier counterexample](../ge-parity-extra/proof.md#why-the-two-group-calculation-fails) on 16 sites. Its two labels carry the constant words $001$ and $010$ and have a directed edge just when both residuals vanish. The first label then acts as an extra source. It reports the tag with constant word $100$ when its residual is zero and its own tag otherwise. The sink reports its own tag. Each of these outputs is valid whenever required. With no retained edge both vertices are isolated.

Conditional on the edge, the third residual is uniform on $`4^{16}`$ values. The fourth tag, with word $111$, has the same residual as the third by affinity. Further conditioning on the third residual leaves just those four tags in the mean of the signed test. The outside terms vanish by translation since each group has at least four rows. The four contrast products in any one group are therefore $`(1,1,a,a)`$, with $a$ the product of contrasts for that part of the third residual.

The script groups partial row assignments by the exact product $a$ and a flag for whether all residuals in that group are zero. It counts these classes by adding one row at a time and separately enumerates the weight using partial injections. The table gives signed totals over the third residuals after conditioning on the retained edge. Divide by $`4^{16}`$ for conditional means.

| Groups | Source reporting third tag | Source reporting own tag | Combined source | Sink |
|---|---:|---:|---:|---:|
| Two of eight rows | −6 | 6 | 0 | 0 |
| Four of four rows | 0 | 0 | 0 | 0 |

Source and sink cancel on each input for any common weight. The stronger fact used in the new argument is that even the combined source alone has zero total here. The table also shows why requiring the two original answer contributions to vanish separately can fail.

## An individual tag can attain the counting bound

On eight sites take three observed tags each with a single selected bit, in the same bit position at three different sites. Specify all three residuals to be $01$ in every row. Their affine span consists of the three unit tags and their sum. Each has a nonzero word somewhere and a nonzero residual there, hence is invalid.

Consider the all-zero tag outside this span. Its residual is the vector of targets. Each of the first three rows must have target $01$ by the zero diagonal. On each of the other five rows the target may be any of four values, with the three relevant columns then determined. All remaining columns have the same multiplicity for every target choice.

The script enumerates the relevant row entries and the resulting target vectors. Exactly $`3^5=243`$ of the $`4^5=1024`$ possible replies make the zero tag valid. Every other even sum of the unit tags is invalid on a forced row. This attains the probability bound $`(3/4)^{t-h-1}`$ at $`h=2`$. It tests one tag in a compatible transcript. It does not assert that the union bound over many tags is sharp or that this is the particular endpoint cell found by the signed argument.

## Necessary depths

The last check compares the least nonnegative depth passing each inequality. No rounded logarithms enter these calculations. These are lower bounds, with no assertion of attainability.

| Sites | Earlier per-answer bound | Joint bound |
|---:|---:|---:|
| 16 | 2 | 4 |
| 32 | 2 | 9 |
| 64 | 3 | 18 |
| 128 | 4 | 37 |
| 256 | 5 | 74 |
| 1,024 | 6 | 300 |
