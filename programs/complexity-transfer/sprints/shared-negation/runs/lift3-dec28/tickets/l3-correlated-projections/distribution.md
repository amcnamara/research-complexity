# One distribution against many interacting tests

**PRIOR · compare · candidate.** On the actual residual, the [history obstruction](histories.md) survives **arbitrary monotone combination of different tests**. They can share producers. Even achieving inverse-polynomial advantage on a particular equally weighted pair of distributions requires escaping the model below. This addresses the [distributional and interval proposals](https://github.com/amcnamara/research-complexity/blob/ca1eda4005d919725d2c0ace29347b03d748963d/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-023129-hour-three.md) under a restriction on what information passes between modules. The unrestricted proposals remain open.

## A drop bound

Use $`E,I,Y(z,f,g),N(f)`$ from [the marker comparison](histories.md#physical-meaning). Choose the positive by a uniform point $z$ and then independent uniform rows $f,g$ subject to $`f(z)=0`$, $`g(z)=1`$. Independently choose the negative by a uniform row from $I$. In particular the positive weight is $a$ and the negative weight $`a+w-1`$. The distribution is specified **before** seeing any test.

Test $j$ uses $`s_j`$ interacting monotone bits as in that comparison. It has its own choice of which private side to use at each message. Its answer on the tested positives must be constant over presentations for a fixed $z$. The rest of its positive history can take up to $`K_j`$ values there. A natural example has $`K_j=1`$, when the entire positive history is determined by the two joint projections. There is no negative invariance requirement on this layout. Individual tests can make errors on both classes.

Let $X$ consist of points where the answer of one such test is high, and $B$ of negative indices where its answer is low. Restrict the [first-drop proof](histories.md#first-drops-separate-all-opposite-pairs) to $`X\times B`$. Coverage by the ordered rectangles still follows from the last bit. For any $`z\in X`$ and opposite $`f,g\in B`$, the positive against **that pair** is accepted, so its slot still separates the two columns. The area bound for a row-constant rectangle has not changed. Hence for the independent draws just described,

```math
 |X|\cdot |B|\le 2^n s_j^{2K_j},\qquad
 \Pr[T_j(Y)=1,\ T_j(N)=0]\le \frac{s_j^{2K_j}}{2(2^n-1)} .
```

There is also a version for varying counts. Charge as an additional error the positive probability of points with more histories, or where the positive answer varies with presentation. Apply the argument on the remaining points. No information on negative transcripts is charged.

Let $G$ be any increasing function of all the test answers. Other inputs to this function may be fixed or ordered low to high on every positive-negative pair, including the two residual outputs, and common selector flags if the interval lies in one bucket. Whenever $G$ drops at least one test drops. Even without any independence between **tests**, the advantage over one half in classifying the balanced mixture is at most

```math
 \frac{\Pr[G(Y)=1]-\Pr[G(N)=1]}{2}
 \ \le\ \frac{\Pr[G(Y)=1,\ G(N)=0]}{2}
 \ \le\ \frac{\sum_j s_j^{2K_j}}{4(2^n-1)} .\qquad (1)
```

For the variant with additional errors add half their sum to the last expression. This remains true for a randomized choice of test bank, independent of the sample, by averaging. In particular a polynomial number of individually positive-sound tests cannot cover the negatives by their rejections under the displayed bounds. The product argument applies to each component individually, so one never multiplies their history counts.

### At physical cost

Suppose the distinct outputs supplied to the readout are physical signals of a DAG of size $S$. There are at most $`S+P+2`$ of them and each history can use that many distinct actual producers, even with arbitrary sharing. The history requirement is a hypothesis on the indicated decomposition into local computations, including any raw bypasses. We charge the actual circuit once. The sum in (1) bounds an event by counting, with no assertion of disjoint gates.

For any fixed $`S\le P^D`$, $`D\ge1`$, $`w\to\infty`$ up to $`C\ell`$, and $`\max_j K_j=o(w)`$, the numerator is $`2^{o(n)}`$ since $`n=(w-1)\lfloor\ell/2\rfloor`$. Advantage is exponentially small in $n$ and smaller than every inverse power of $P$. This covers both target widths, arbitrarily slow divergence and subsequences. For greater width use an included interval. A successful exact decision or inverse-polynomial advantage therefore needs at least one test with $`\Omega(w)`$ histories, presentation dependence of an answer, or a failure of the assumed architecture. No assumption about the frequency of any NOT history was used.

## Same weight if both sides respect the projections

The [single-release version](histories.md#a-stronger-scale-with-a-second-invariance) allows $`n=\lfloor cP/\ell^2\rfloor`$. Designate two of the extra padding ones, one private to each side. In a negative, release the public bit and lower exactly one designated private bit. All tests are now at the **single** raw weight $a$. Assume each test's negative history is independent of the hidden strings and which bit was lowered, for a fixed negative row. The coherent projections are indeed unchanged by those choices. Take the uniform negative row with any such presentation.

When comparing against the left row of a positive, choose the same hidden string and lower the **right** pad. Then the public and left inputs have only increased. Against its right row lower the left pad. The first drops still have opposite sides. The common negative history makes the comparison valid for the sampled presentation. Equation (1) holds unchanged. Here even $`\max_j K_j=o(P/\ell^3)`$ gives exponentially small advantage in $n$ at every fixed polynomial size.

At one known weight the unrestricted circuit can implement each missing literal by a threshold on all other inputs. Within these examples the role of this escape is especially transparent. One positive threshold on the two private pads can even recognize the displayed positives. Its **internal private messages** reveal which pad was lowered on the negative, violating the assumption. This is why the single-weight conclusion is separated from the result with arbitrary negative histories.

## An affine alternative and a failed weakening

For the [fully affine experiment](interface.md#first-challenge), take uniform common singleton positives and uniform complementary affine hyperplane negatives, using a fixed presentation of each. At $`n=\lfloor c\sqrt P/\ell\rfloor`$ each increasing interactive test of [the whole affine projections](feedback.md) gives (1) with $`K_j=1`$. Indeed the first drop for a point and a negative must occur on the side whose affine space omits that point, by monotonicity in the local relation and previous bits. This gives the same separation directly. Here the abstract monotonicity condition includes the dependence on earlier bits. Neither the implication lists of the marker construction nor any claim about their odd projections is needed.

Simply limiting the number of histories with no condition on the **answer** does not give a weak bound. In the marker experiment a private row's offset is explicitly present at its parity pin, with the right required parity reversed. For example accept when the left offset is zero and the right offset is one. This AND of two raw permissions has a description with two messages. It never accepts the equal-row negative. At point zero it accepts every tested positive. At any other point it accepts a fraction $`((2^{n-1}-1)/(2^n-1))^2`$, since each normal is independently uniform nonzero. This gives constant advantage with at most four histories. The unrestricted weak-test approach must be evaluated on its full set of distributions. A law that only obstructs a projection interface cannot refute it.
