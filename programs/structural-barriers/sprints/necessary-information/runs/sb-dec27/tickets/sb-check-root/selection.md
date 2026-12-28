# Testing reversal after sharing the flag

This is an independent calculation of the [observer's test](https://github.com/amcnamara/research-complexity/blob/fb7506716470346b3eabb04be95372e234b14757/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-root-noise/proof.md#when-to-use-a-predicted-sign). It uses a square on each edge instead of diagonalizing the operator for the acceptance bound.

## Which law is in use

Work at the stopped distribution on the two sides $U$ and $V$. Give the observer the designated block alone, including the flag, and call the extended side $W$. This is a function of $V$ and a deterministic block of $U$. Treat the block as known on $U$ too. Condition on flag success **after** this extension. The flag is then a function of either side, so all conditional means given one side on the remaining support agree with those before conditioning in the extended experiment. No restriction to the set in [the depth check](depth.md) has been made.

Fix a fresh first-code tape and a single label. Write $x$ for the indicator of that label. Under the conditioned joint law take the three ordinary conditional means

```math
y=\mathbb E[x\mid W],\qquad z=\mathbb E[y\mid U],\qquad w=\mathbb E[z\mid W].
```

Here $w$ is a conditional mean only in this calculation. For this tape an observer can accept an arbitrary subset of the four labels at each $W$. Its original and resampled conditional probabilities are the corresponding sums of the $y$ and $w$ coordinates. In particular the subset may depend on the estimated signs, the chosen tile and the fresh tape.

## A residual identity

For each label the following is an identity of real random variables.

```math
\begin{aligned}
&(x-4z-y+4w)^2+(3y-4w)^2-x^2\\[0pt]
&\quad=(x-y)(-10y+8w)+(y-z)(8x-16z)+(z-w)(24y-32w).
\end{aligned}
\qquad (1)
```

The three terms on the right vanish in expectation by conditioning on $W$, $U$ and $W$ respectively. Summing in the label and dropping the first square gives $`\mathbb E\sum_i(3y_i-4w_i)^2\le1`$, since the initial vector is one-hot.

For $`h_i=3y_i-4w_i`$ and an acceptance bit $`a_i`$, completing a square gives

```math
2a_i h_i\le h_i+h_i^2+1/4.
```

The four constants cancel the sum $`\sum_i h_i=-1`$. Write $p$ and $r$ for the original and resampled acceptance probabilities. After averaging over the fresh tape we have $`6(p-4r/3)\le1`$. [Selection.lean](Selection.lean) proves this last inequality at each fixed tape in `selected`. Its inputs are joint weights of mass one, normalization of the vectors, and the three conditional-mean equations in unnormalized form. Restricting the law and interpreting the resampling experiment are hand steps.

## Exact checks at the boundary

For a sharp case take a uniform label in four symbols. The observer sees that label with probability one half and otherwise an independent uniform symbol. Let $J$ be the uniform transition. The kernel $`(I+J)/2`$ is symmetric and its cube is $`(I+7J)/8`$. Accept at equality with the observed symbol. This gives $`p=5/8`$, $`r=11/32`$ and $`p-4r/3=1/6`$.

For an order check use two differently labelled rows of masses $`1/10`$ and $`9/10`$ and just one observer. Share a flag isolating the first row, condition on it and accept the first label. If one retains the **old** resampling mean, the expression becomes $`1-4/(3\cdot10)=13/15`$. With the extended observer the return label is certain, and the best acceptance rule accepts nothing. This generic flag tests the rule about conditioning. It need not arise from the particular norm threshold.

Run `python3 -B probability.py` here. [The script](probability.py) checks the identity in expectation and optimizes the gate exactly over 2,480 joint laws with label partitions, using three rows, two columns, entries from zero through two and positive margins. It also checks both boundary examples, the proof constants, 1,006 slot counts and decoding for up to six surviving or discarded indices. The gate optimization is pointwise in observer and label.

## Numerical implication for the chosen test

On a good selection the initial and resampled scores have opposite signs and magnitudes at least $0.318$. Testing for agreement with the initial estimate contributes at least

```math
d=\frac{1+0.318}{2}-\frac43\frac{1-0.318}{2}=\frac{613}{3000}.
```

Nonselection contributes zero. If $q$ is the conditional probability of selection and $e$ bounds the conditional probability of bad estimates, even treating every inaccurate selection as a loss of $4/3$ gives

```math
q\le\frac{1/6+e(d+4/3)}{d}.
```

At $`e=6(10^{-5}+4\cdot10^{-94})`$ this is below $0.817$. In particular a flag of mass at least $1/6$ permits proceeding on more than $1/36$ of the original mass. The margin and accuracy inputs for this substitution are checked in the main review.
