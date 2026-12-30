# How accurately the label has to locate the weights

Use [the split lift (2)](split.md) over the **whole** fractional box, with both wings arbitrary and all prices retained. We quantify the best residual among readings of this lift. The result does not charge any information in the weak orders. It thus holds even if their variation is unrestricted.

## One cheap addition with tied and untied choices

Let $L$ be a power of two and map the ordinary weight interval at each of the $h$ pairs affinely to $[-1/2,L-1/2]$, with homogeneous input $U_e$ on prices. Sum the polygons with evaluations
```math
                 2aU_e-a^2\lambda,\qquad a=0,\ldots,L-1 .
```
This defines $J$ using only the ordinary weights and the scale. It has a **bounded** lift with $2h\log_2 L$ inequalities by the successive interval reflections in [the earlier refinement](../continuous-walls/refinement.md) at `d12d8fa890cf6158ce1ed3726554104d74a76432`. In particular the two copies in the split lift cost $4h\log_2 L$. Their additional cost is within counting for polynomial $L$. No margin is used anywhere in the representation.

Write $A$ for all the independently chosen core choices and any independent wing data supplied before the weights. Fixing that data may specify arbitrary fractional wing rules depending on the weights. Let $H=\mathcal H(\Gamma\mid A)$ in nats. We measure the experiment on independent uniform coordinates $U_e$, either on the continuum or on a common list of $m$ unit-spaced positions in the interval. For the continuum put $m=L$. Examples include $m=L$ at integer centers and $m=L-1$ at the internal half-integers. At the latter list every coordinate has **two equal maximizing labels**. One can also keep the weights nonuniform everywhere by fixing distinct guard weights.

**Claim.** For any permitted reading, with $B$ as in (2),
```math
        \frac{d+B}{Mh}\ \ge\space
        \frac{m^2}{2\pi\mathrm e}\exp(-2H/h)-\frac13 .                \qquad (4)
```
In the other direction, for every $0\le H_0\le h\ln m$, a reading with $H\le H_0$ and weak orders independent of $A$ given the weights achieves
```math
        \frac{d-B}{Mh}\ \le\ 16 m^2\exp(-2H_0/h).                     \qquad (5)
```
In particular when $M\ge B+1$, a residual $O(Mh)$ forces $H\ge h\ln m-O(h)$. If $L$ grows polynomially with a fixed positive exponent, $H=O(h)$ costs order $MhL^2$ on the three indicated examples. This can be made arbitrarily large **without changing the width**. The statement is conditional on the chosen base width. A cheap starting representation of the full box is not assumed.

### Proof of the lower estimate

For a fixed translation use its designated point $v$ in (2). Express it as sums of averages of polygon vertices. Call the mean index on edge $e$ by $b_e$. At unit scale the gap equals the sum of the mean squared distances from $U_e$ minus the nearest squared distances. Thus it is at least
```math
                  \sum_e(U_e-b_e)^2-h/4 .                             \qquad (6)
```
The vector $b$ depends on the label and the pair only. Choose a uniformly random tested pair independent of everything else, and disclose its identity along with $A$ and $\Gamma$. By (2) and (6), the squared error of this estimate per coordinate in expectation is at most $(d+B)/(Mh)+1/4$.

On finite lists add independent uniform noise on $[-1/2,1/2]$ per coordinate, hidden from the label. This adds $1/12$ to the mean squared error. In either version the resulting continuous vector has entropy $h\ln m$ given the independent data and pair. Revealing the label lowers that entropy by at most $H$. For completeness compare the conditional density with a spherical Gaussian centered at the estimate with common variance $V$ equal to the overall mean squared error per coordinate. Nonnegative relative entropy gives a conditional differential entropy upper bound of $h\ln(2\pi\mathrm e V)/2$ after averaging. This proves (4). The continuous argument assumes measurable readings. For finite tests no measurability is necessary.

### Proof of the upper estimate

Use $k=\lfloor\exp(H_0/h)\rfloor$ consecutive groups of almost equal length on each coordinate, grouping the levels in the discrete version. Label by the group indices. Choose a nearest available integer to the center of each group. Its distance from any member is at most $2m/k$. The gap at this product of polygon vertices is therefore at most $4hm^2/k^2$. Add one fixed point of $Q_0$ and take zero offsets. The residual is at most the actual gap, which includes at most $B$ from $Q_0$. Since $k\ge\exp(H_0/h)/2$, (5) follows. The chosen translation depends on the weights alone, and actual columns are fixed, so all conditional weak order informations in (19) vanish.

### What drifts across a common core

Use two prices with the same designated pair and label, even if their wing assignments differ. Their two residuals obey
```math
       R+R'+2B\ \ge\ \frac{M}{2}\left(\|U-U'\|^2-h\right) .           \qquad (7)
```
Indeed use the same $b$ in (6) and complete the square. At integer centers omit the subtraction of $h$. This gives the necessary change of translation when residuals are small. At **equal** matrices the same payment can be optimal on all wings, even if all wing total vectors vary. It is the repeated need to identify that common matrix, under identical column and offset choices at a label, which gives (4). A large number of overlaps at just one matrix cannot supply the missing accuracy across matrices. The [product lift](split.md) removes this whole payment at zero label cost. In particular (4) is a sharp test of the proposed inference *before* changing the lift.
