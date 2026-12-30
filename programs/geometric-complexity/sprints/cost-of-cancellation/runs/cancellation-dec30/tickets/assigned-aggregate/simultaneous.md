# Full assigned dimension at every reference of one graph

**Signed · author theorem.** The full dimension in [(1)](corners.md) can hold **simultaneously for every reference**, even with only additive overhead linear in the price dimension. This strengthens the reference quantifier for the eligible union and for existence of one legal assignment. The [forced choice](corners.md) and the [retention of the actual mixed functions](packed.md) have different quantifiers.

## Statement and model

Use the same hypotheses as in [the corner proof](corners.md). Here $D$ is the original price dimension, of order $n^2$ for the two families considered. Assume balanced sizes sufficiently large. Without loss of generality $`q\le t`$, exchanging the two banks and transposing the data and output coordinates if necessary. Keep each destination paired with its original no-flag continuation under that relabeling. Partition the flag rows into two groups of sizes differing by at most one, each of size at least two. Let $`P_k`$ be the set of destinations whose flag row is in group $k$, let $`d_k=|P_k|`$, write $`\bar k=3-k`$, and put $`b=\lceil\log_2\max_k d_k\rceil`$.

Given **any** such graph of cost $G$, there is an equivalent graph of cost at most

```math
                   G+r+s-3m+16e+7+5\cdot 2^b                             \qquad (26)
```

plus any marker readers, hence $`G+O(D)`$. The old responses and line bounds persist. Each new backward slot admits at most $d$ lines without separate subtractions. Fix this one new graph. At every reference, every genuine section and every maximum matching the following hold.

1. There is a legal assignment with $`u(I)=N`$. In fact each matched destination can take either of two designated labels per input position independently. **Every** union obtained this way has full dimension, yet its entire centered list is orthogonal to $W$. All its output lines are specified together by just $b$ shared bits.
2. The union of **all** eligible labels has $`u=N`$ too. Its overlap in trace dimension with $W$ can be made arbitrarily small uniformly over those choices. All old labels remain available, so we do not claim full rank for every legal assignment involving old labels.

Consequently nonemptiness at $`G=O(D\log D)`$ with polynomially many backward lines is equivalent to nonemptiness there with these simultaneous dimension properties. The overhead is lower order on the counting scale. This gives no cheap graph outright.

## A scalar identity with two groups of corrections

Use column signs

```math
 \begin{aligned}
        l_a&=(-1)^{\sum_i A_{ia}},\qquad
        r_{k,c}=(-1)^{\sum_{j\ {\rm in\ group}\ k} C_{jc}},\\[0pt]
        \chi_{k,h}&=l_a r_{k,c},\qquad h=ac .
 \end{aligned}
```

Compute marker signals $`q_{k,h}`$ equal to $`P\chi_{k,h}`$ at the tests. This uses iterated absolute differences of scaled bits for parities, then $P$ minus twice the absolute difference of the two column parities. Choose $b$ fixed left-bank bits outside the last row and form their binary value $J$ and scaled value $`J_P=PJ`$ at tests, the latter by affine wiring. Use a fixed numbering from zero within each set of destinations. Put

```math
        B_k(A)=e_{J\bmod d_{\bar k}}\ \text{in }P_{\bar k},
        \qquad a_k=\mathbf1_{P_k}.
```

Here $`B_k`$ is a unit vector supported on the opposite group. Given $J$ the left column signs are still independent uniform signs, since each column has a spare bit. All address probabilities are at least $`1/2^b\ge 1/(2d)`$.

For each group compute three sums with the **same** offsets, using separate data hinges $`g_{k,h,i}`$ for $`i=1,2,3`$,

```math
 \begin{aligned}
    S_{k,i}&=\sum_h\left([x_h+i q_{k,h}]_+ -i [q_{k,h}]_+\right),\\[0pt]
    T&=\left[\min_{k,h}|q_{k,h}|-\max_h |x_h|\right]_+,\qquad
    F(v)=\max(-T,\min(v,T)),\\[0pt]
    L_k&=F(S_{k,1}-S_{k,2}),\qquad
    U_k=F(S_{k,1}+S_{k,2}-2S_{k,3}).
                                                                         \qquad (27)
 \end{aligned}
```

At **every real price**, if $`T=0`$ the two clamped signals vanish. Otherwise the three summands for each $`k,h`$ agree, since they all pass either $`x_h`$ or zero. Both signals again vanish. For $`0\le j\lt 2^b`$ set

```math
      Q_j=P/3-|J_P-jP|,\qquad
      V_{k,j}=[U_k+Q_j]_+-[Q_j]_+ .
```

Add $`L_k`$ to the raw price of **every** address in $`P_k`$. Also add $`\tau V_{k,j}`$ at the address numbered $`j\bmod d_{\bar k}`$ in $`P_{\bar k}`$, for every $j$, with a fixed $`\tau\gt d`$ chosen below. Then feed the resulting raw vector to the unchanged old graph. The entire input map is exactly the identity. In particular there is no change to a winning word, penalty or actual incident gradient. Any prescribed old open incident cell can be refined by the new comparisons. The converse follows by restriction since the vector passed to the old graph is unchanged.

Count $`r+s-3m`$ comparisons for the column parities, $`2e`$ for combining them, $`8e`$ for the three data hinges and **one** shared offset hinge per group and position, $`6e-1`$ for $T$ and eight for the four clamps. The binary address needs no comparisons. Each $j$ costs one absolute value and four hinges. This gives (26), counting even redundant physical maxima. On the parent [folded product](https://github.com/amcnamara/research-complexity/blob/045dc46dc0f371c6a6c05674581ddcac9f98a8fc/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/matched-flips/folds.md), for example, the new whole graph still costs $`3de+o(de)`$ at balanced sizes.

## Actual slots and their eligibility

At all tests $`T\gt0`$, and the clamps strictly pass their arguments. Exactly the two hinges at $`j=J`$ are active per group in the address adjustments. Their net reverse signal to $`Q_j`$ is zero. The two comparisons of each clamp also give zero reverse signal to $T$ in total. The three data hinges have the same strict sign $`\chi_{k,h}`$. Their incoming adjoint differences across all destinations are respectively

```math
          v_{k,1}^*=a_k+\tau B_k,\quad
          v_{k,2}^*=-a_k+\tau B_k,\quad v_{k,3}^*=-2\tau B_k.              \qquad (28)
```

Indeed each adjusted address has the corresponding unit gradient difference, regardless of which incident word realizes the winner. No slope from the marker parities reaches the old computation in net, because each active data hinge cancels its offset contribution. These cancellations are at shared signals, including if a parity comparison ties. All slot rows at an individual data hinge or shared offset are supported on at most $`d_{\bar k}`$ lines, one per possible $`B_k`$. The same bound holds at each clamp by (28) or directly from its input coefficient $`a_k`$ or $`\tau B_k`$. Each address pair has a fixed output direction. The remaining helpers receive zero net reverse signal. Thus no arbitrary separate term on an **old** label has been multiplied by a selector. Such multiplication could destroy an affine line bound after separate subtractions.

For fixed reference $o$ the selected forward row at $`g_{k,h,i}`$ is $`\chi_{k,h}(o)e_h`$. Its selected response is

```math
            \mathbf1_{\{\chi_{k,h}(w)\ne\chi_{k,h}(o)\}}v_{k,i}^*(w).
                                                                         \qquad (29)
```

At a destination in $`P_k`$, a calibration in position $`h'`$ gives $`-2`$ for the first hinge and $`2`$ for the second if $`h'=h`$, and zero otherwise. When both chosen bits enter the parity, only the two singles change it. When at most one enters, the anchored difference vanishes. The third hinge vanishes at that destination. At a destination outside $`P_k`$ the tested flag bit is absent both from $`\chi_{k,h}`$ and from $`B_k`$. Hence all three calibrations there vanish. The offset and address pairs have zero forward data slopes. The clamps have fixed strict signs and their selected responses vanish. All other helpers have either zero slopes or zero reverse signal. Therefore exactly the first two hinges per position and group are eligible among added labels. Either choice independently gives an invertible diagonal calibration and an invertible forward matrix. A maximum matching meets both groups since it saturates the smaller bank.

## Full dimension with zero true overlap

Take only the indicated choices. For each $`k,h`$ let $`\beta_{k,h}`$ count the selected physical hinges in the union, one or two. Let $`\alpha_{k,h}`$ be the indicator of the first minus that of the second. The $h$-th column of the centered aggregate equals

```math
       \frac12\sum_k \chi_{k,h}(w)
            \left(\alpha_{k,h}a_k+\tau\beta_{k,h}B_k(A)\right).
                                                                         \qquad (30)
```

Indeed the reference term in (29) times (28) depends only on the left bank. The remaining term has zero mean over either bank by independence of the column signs given the address.

The scalar functions $`\chi_{k,h}\mathbf1_{\{B_k=e_p\}}`$ with $`p\in P_{\bar k}`$ are mutually orthogonal and nonzero. This follows by first conditioning on $J$ and using the left and right sign orthogonalities, then using disjoint indicators for different $p$ within a group. They are all orthogonal to the true signs since each right factor uses at least two distinct bits. The constant-in-address term in (30) uses the sum of the same indicators. A vanishing scalar combination of the entries with coefficients $`c_{p,h}`$ thus requires, for each $`k,h`$ and $`p\in P_{\bar k}`$,

```math
        \alpha_{k,h}\sum_{p'\in P_k}c_{p',h}
                     +\tau\beta_{k,h}c_{p,h}=0.
```

Taking a largest absolute coefficient contradicts $`\tau\gt d`$ unless all vanish. The rank equals $N$. The mixed target for these assignments is still carried in full by a subset of the omitted labels, namely the original graph. Its [angle test](https://github.com/amcnamara/research-complexity/blob/045dc46dc0f371c6a6c05674581ddcac9f98a8fc/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/matched-flips/angles.md) and [(21)–(25)](information.md) apply there unchanged.

For all eligible new labels together, $`\alpha=0`$ and $`\beta=2`$. Thus (30) is a list of orthogonal functions, with smallest synthesis singular value at least $`\tau/\sqrt{2d}`$. The eligible old sum has bounded synthesis norm, say $C$, uniformly over all choices, since there are finitely many words, slopes, references and subsets in the supplied graph. Its values are independent of the adjustment scale once old words are fixed. Choose $`\tau`$ with $`\tau/\sqrt{2d}\gt C`$. Even after addition the smallest singular value is at least $`\tau/\sqrt{2d}-C`$. The projection onto $W$ of any unit vector in the resulting span has norm at most $`C/(\tau/\sqrt{2d}-C)`$ by bounding its coefficient vector. The overlap trace is at most $N$ times the square of this ratio. This proves the simultaneous assertion with arbitrarily small trace.

The third hinges supply exact opposites of the new eligible aggregate in the omitted sum. Thus a very large full-rank list can coexist with very poor conditioning when the two aggregates are combined. No claim about the principal angles at individual merges of a tree follows from this. This argument uses positive and negative reuse at zero net scalar change. It gives no conclusion about graphs required to minimize the exact number of comparisons.
