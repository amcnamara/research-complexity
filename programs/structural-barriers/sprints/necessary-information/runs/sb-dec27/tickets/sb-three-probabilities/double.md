# A probability occurring twice

**Candidate theorem.** In the setting of [the sharing reduction](bridge.md), take two selected receivers. Then $S_U\ge S_I$, hence $T\ge R$. This proves the target for three probabilities whenever some probability has multiplicity at most two, including all $L\le8$. The two selected receivers may even have different independent mask laws. We need neither uniformity in mask size nor a third moment bound at arbitrary fixed prefixes.

Fix the two selected masks and the common values on their intersection $I$. Outside $I$ their two remaining sets $Y_1,Y_2$ are disjoint. Let $Y$ be the random rows on their union and let $G$ be the event both selected receivers succeed. In $S_U$ every other receiver uses its portion of $Y$ and completes privately. Write $H(Y)$ and $J(Y)$ for the two groups' single success probabilities, averaging the respective mask and private rows. Use bars for unconditional averages over $Y$ with the stated data fixed.

The selected tests are independent under this law since they use disjoint parts of $Y$. Thus in $S_I$ the probability that both succeed is still $\Pr(G)$. It suffices to show for nonnegative multiplicities $s,t$

```math
\mathbb E_\nu H^sJ^t\ge\bar H^s\bar J^t,
\qquad \nu=\mathrm{law}(Y\mid G).
```

A null $G$ is trivial. We prove

```math
\mathbb E_\nu HJ\ge\bar H\,\mathbb E_\nu J,\qquad
\mathbb E_\nu J\ge\bar J \qquad (1)
```

and their versions with groups interchanged. In particular there is no need to claim positive covariance under $\nu$. For $s\ge t\ge1$, Hölder with $s$ factors gives

```math
(\mathbb E_\nu HJ)^s
 \le (\mathbb E_\nu H^sJ^t)(\mathbb E_\nu J)^{s-t}.
```

Use one factor $HJ^{t/s}$, then $s-t$ copies of $J^{1/s}$, and $t-1$ ones. This and (1) suffice whenever $\mathbb E_\nu J\gt0$. A zero mean is immediate. For a single group use Jensen.

## One receiver from each other group

Fix the masks of a representative $B$ of the first group and $C$ of the second. We shall factor off $B$ while keeping **all** dependencies among the other three. In formulas, writing receiver names also for their successes,

```math
\Pr(B,G,C)\ge \Pr(B)\Pr(G,C). \qquad (2)
```

In (2) all probabilities still condition on the two selected masks and their intersection values. The probability on the far right ignores the mask of $B$, and $\Pr(B)$ ignores the mask of $C$. Thus averaging over their independent masks proves the first inequality in (1). We may use $C$ with the full mask and a constant success test of one, then exchange roles as necessary, for the single-factor bounds.

Let $V=\mathbb F_2^K$. Denote the kernels of the fixed rows heard on $I$ by $D$ for the selected receivers, $D_B$ and $D_C$ for the representatives. Then $D\subseteq D_B\cap D_C$. Write $X:V\to W$ for the uniform matrix of all fresh rows of $B$, including private ones. The event $B$ requires injectivity on $D_B$. If impossible, (2) holds.

Among rows missed by $B$, the only **fresh shared** rows are those in $Y_i$ heard by $C$, for $i=1,2$. Fix just these two blocks $F_1,F_2$. Every other fresh row outside the pivot $B$ is private. The remaining kernels for the three other receivers before using pivot and private rows are

```math
V_1=D\cap\ker F_1,\qquad V_2=D\cap\ker F_2,\qquad
V_3=D_C\cap\ker F_1\cap\ker F_2 .
```

In particular $M=V_1\cap V_2=D\cap V_3$. Take $V_i=M\oplus E_i$. Then $M,E_1,E_2,E_3$ are jointly direct. Indeed $V_1+V_2\subseteq D$, and $E_3$ meets $D$ trivially. Inside $D$ independence follows from $V_1\cap V_2=M$. [Double.lean](Double.lean) verifies the kernel identity and the directness step.

Conditional on $X$ each remaining test completes independently. For receiver $i$ the success score is a nondecreasing function of $\dim P_i X(V_i)$, where $P_i$ selects the pivot rows used there. Its private rows must fill dimension $\dim V_i-\dim P_i X(V_i)$. This also allows no private completion and constant tests.

Choose the complement $E_3$ in two parts. First complement $M$ in $V_3\cap D_B$, then supplement this intersection in $V_3$. The latter supplement is disjoint from $D_B$, hence its map is independent of the pivot restriction and affects only receiver three. Integrate it out. The resulting score is nondecreasing in $\dim P_3 X(V_3\cap D_B)$, since each new projected column is uniform in the range of $P_3$ and a larger initial space helps. The other two $V_i$ are contained in $D_B$. We have reduced all three tests to $M$ plus separate complements inside $D_B$.

## Compare on the pivot

Here are the remaining details of the [separate parts argument](../sb-erasure-mean/five.md#compare-on-the-separate-parts) in this application. Extend the direct sum to $D_B$. Fix $`A=X|_M`$. The three complement maps and any extra map are independent uniform. Fix every block except the complement map $Z$ of receiver $i$. Its score is nondecreasing in the rank of $P_i Z$ modulo $P_i A(M)$. Pivot injectivity is impossible if the fixed part is noninjective. Otherwise it asks for maximal column rank of $Z$ modulo the image of the fixed part.

Two nondecreasing functions of the ranks of two projections of $Z$ have nonnegative covariance. In fact the two row spaces in the dual of $W$ are coordinate spaces in a common basis. Use a basis for the intersection, extend separately and complete. This gives common independent uniform rows on the domain of $Z$ and two private sets. Conditional on the common rows the tests are independent, with means nondecreasing in their common rank by nesting the common spans. This proves the covariance by the scalar inequality.

Thus one may replace receiver $i$'s score by its mean given $A$ in the joint expectation as a lower bound. The other two scores do not involve $Z$. Integrate and repeat for each score. Given $A$, the three means multiply to the conditional expectation of the product. The remaining pivot probability given $A$ is constant on injections and zero elsewhere. Each mean is nondecreasing in $A(M)$ under inclusion by fixing the complement map. Couple the random image of $A$ with an injective image by using initial segments of a random ordered basis of $W$ at the random rank and at dimension $\dim M$. It follows that the conditional product of means averaged under pivot success is at least its ordinary average. This proves (2) given $F_1,F_2$. The pivot probability ignores these outside rows, so averaging them proves (2).

The disjointness of $Y_1,Y_2$ is essential for this argument. Three selected receivers can have overlapping residual sets. Even with disjoint residual sets, the three kernels inside $D$ need not split into one common part and separate complements.

## Finite controls

[double.py](double.py) verifies (2) for all $37888$ ordered choices of two masks in four small conditional examples, allowing zero or one extra private row for each. It uses exact finite sums and tests the resulting powers for two nonuniform mixtures up to exponent four. In a separate full average over $N=6,K=4$ with $1/3,1/2,3/4$ twice each, [the parent count code](../sb-erasure-mean/counts.py) gives $T=849462985385/18014398509481984$ and $R=1990863195477994509459649623895/249230249209671726169463823802564608$. This small instance also lies in the parent's proved range. The probability inequalities in this note are hand arguments.
