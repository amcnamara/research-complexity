# Freezing coupled copies with common mixtures

**EXTRACT · A test on supplied lifts.** In the [coupled example](../ud-dual/result.md) at `c079dc0c15125e47f46647f472f0d4f8c64b1cc9` the changing range of each physical single forces large residuals on ordinary coordinate cubes. For its zero-addition starting case, the **same coupled presentation** admits a single exact group on $`n-1`$ logical bits. The tightened body projects to a translate of the entire $`C_{n-1}`$. No primary face, change of presentation or extra inequalities are needed. This uses mixtures that lose the physical single readings. It respects the adverse result's stated domain.

## 1. Split copies of any common body

Start with an arbitrary base lift for $`R_0=C_n+Q_0`$, with output $x$. Consider any finite number of independent additions to both sides. For one addition use copies of the same system with variables $`y_j`$,

```math
 F y_j\le \alpha_j(x) g,\qquad H y_j=\alpha_j(x)d,\qquad
 \alpha_j(x)\ge0,\qquad \sum_j\alpha_j(x)=1 .
```

The scales are affine in $x$, with nonnegativity and total one on the base body. At unit scale the image $`K`$ under $`y\mapsto Py+p`$ is nonempty and bounded. Read the total added output as $`P\sum_j y_j+p`$. In particular, every fixed $x$ permits exactly $K$ as added output. Summing the constraints gives containment and a shared unit preimage times the respective scales gives the reverse. This covers arbitrary output scaling absorbed into $P,p$ and unbounded fibers. The presentation may also include the implied scale bounds. All displayed physical rows that are used count as supplied.

**Freezing lemma.** Suppose all scales have the same respective values at the chosen base columns. Fix one unit preimage per addition and use its scaled copies at every column. The combined translation is the base translation plus the fixed added points. After simultaneous tightening, each added output is still fixed, even if the base moves.

Indeed let $`\bar y_j`$ be the chosen copies, constant across columns. On tightening,

```math
 F(y_j-\bar y_j)
 \le(\alpha_j(x)-\alpha_j(\bar x))g
```

for any chosen base column $`\bar x`$. The equations give the analogous equality. Therefore $`\sum_j(y_j-\bar y_j)`$ is a recession direction of the unit system and has zero linear output. This step does not assume the scales stay fixed at the new optima. In particular the tightened body projects inside the sum of the tightened base and the fixed added points. Every original column remains. Thus every upper bound on a base residual for these same columns transfers at no larger loss. Extra inequalities can only help once the preimages have been specified.

## 2. All single readings

First let all scales depend only on physical singles. Use a reference label $h$, and logical bits $`Y_i=X_i\mathbin{\mathrm{xor}}X_h`$ on the remaining $`k=n-1`$ labels. Write $`D_{ij}=X_i+X_j-2X_{ij}`$. The readings

```math
 Y_i=D_{ih},\qquad Y_{ij}=(D_{ih}+D_{jh}-D_{ij})/2
```

are linear and equal the bits and their products on every physical word. The target projects exactly onto $`C_k`$. Choose $`c_B`$ as the midpoint of the physical word with $`X_h=0`$, other bits $`1_B`$, and its global complement, in correlation coordinates. Thus every physical single is $`1/2`$ across all columns, and every logical reading equals the one at the intended logical vertex. With one translation $`q_0\in Q_0`$ the base columns $`c_B+q_0`$ therefore have fixed scales. The usual price of one on logical singles in $A$ and minus two on their pairs scores $`2t-t^2`$, $`t=|A\cap B|`$, with true maximum one.

If the projected $`Q_0`$ is a point, the freezing lemma gives the claimed whole translate by containment and convexity. In particular this applies when $`Q_0=\{0\}`$ to the two copies at scales $`f_i(x),1-f_i(x)`$ of [DUAL's triangular system](../ud-dual/survival.md#2-padding-for-simultaneous-tightening) at the above revision. It also applies to the [two scaled load systems](../ud-red/tightening.md#a-lift-with-a-positive-load-at-each-comparison) at `6815dddb37278f9dce33f2a06eb1cffd5ea2aed7`. The conclusion allows any addition size, including the arbitrary magnifications there. For a general $`Q_0`$ this transfers only the actual base guarantee.

## 3. Pair measurements and outside compensation

Write the vector of all scales as an affine function of physical singles and pair coordinates, with coefficient vectors $`a_{ij}`$ on the pairs. Retain a set $I$ of $`k+2`$ physical labels and write $O$ for its complement. It suffices that

```math
 \mathrm{span}\{a_{ij}:i,j\in I,\ i\lt j\}\subseteq\mathrm{span}\{a_{ij}:i,j\in O,\ i\lt j\}.                       \qquad (18)
```

For instance, if the pair coefficient matrix has rank $s$ and $`2s+k+2\le n`$, avoid the endpoints of $s$ basis columns. The test also works for a matrix of rank up to $`\binom{|O|}2`$ if the outside columns already span it, or when every scale ignores the internal pairs.

Choose one reference in $I$ as above. On the other $`k+1`$ logical readings use one selector and the $k$ data bits of [equation (12)](selector.md#1-the-common-optimum). Let $`c_0`$ be the correlation average when all physical bits in $I$ equal a common fair bit and those in $O$ are independent fair bits independent of the first. Let $`p_B`$ be the analogous average realizing logical selector one and word $`1_B`$, with a fair reference. Internal physical singles remain fair. In both averages outside singles and pairs and all cross pairs agree. The change of the scale vector can therefore be canceled by a signed combination of outside pair axes, say $`d_B`$, by (18).

For all sufficiently small common $`0\lt\epsilon\lt1`$ take

```math
 c_B=(1-\epsilon)\left(c_0+\frac{\epsilon}{1-\epsilon}d_B\right)
                +\epsilon p_B .
```

The first point in parentheses is feasible. The vector of outside pair moments at fixed fair singles has a full neighborhood of its independent value. To see this, weight the uniform outside signs $`s_i=1-2X_i`$ by $`1+\sum_{i\lt j}\theta_{ij}s_i s_j`$ for $`\sum|\theta_{ij}|\le1`$. Total mass stays one, single means stay zero in signs and each binary pair changes by $`\theta_{ij}/4`$. Keep the reference independent. Finiteness of the columns gives one positive scale for all of them. This construction leaves all outside and internal singles fair and cross pairs unchanged.

By construction the base columns after adding $`q_0`$ have the same scale readings. Their target parts give exactly the logical columns of [the selector test](selector.md), with scale $`\epsilon`$. Apply the freezing lemma. Again a singleton projected base addition gives zero residual. In that case the entire $`C_k`$ can also be recovered after tightening. Subtract the known translation, project onto the logical coordinates and intersect with the free equations

```math
 z=\epsilon,\qquad Y_i=(zY_i)\quad(1\le i\le k),
```

where the right side denotes the **stored product coordinate**. These equations hold on every chosen column. Any point of the intersection is in the logical correlation body. In its mixture of words, no data bit can be one when the selector is zero, since each $`Y_i-zY_i`$ is nonnegative on words and has zero expectation. The selector is one with probability $`\epsilon`$. Dividing the data singles and products by $`\epsilon`$ gives a point of $`C_k`$, and all vertices occur. The section is optional and is taken only for this ordinary lift conclusion.

**Cost and limit.** The whole-body conclusions force $`b\ge(3/2)^k`$ for the supplied positive count by [Kaibel and Weltge, Theorem 1, v6](https://arxiv.org/pdf/1307.3543v6#page=3), using the equivalent full symmetric matrix with singles on the diagonal. In the zero-base-addition case the base lift alone was already expensive. What changes here is the reach of extraction without replacing the coupled presentation. This argument requires the stated split constraints and common scale values. Observing every pair separately defeats (18) for every $I$ of size at least two. General couplings need not be split copies at all.
