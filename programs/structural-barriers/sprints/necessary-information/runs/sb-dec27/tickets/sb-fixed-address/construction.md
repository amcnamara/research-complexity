# A divergent saving with public intervals

**Candidate theorem.** Take the [fixed-address experiment](proof.md#a-cube-root-bound-from-charging-all-the-rows-on-a-line) including $`h=D^3`$ and $`d_0=2^{-3000/3499}`$. For all sufficiently small fixed $`\epsilon\gt0`$, there is a protocol with

```math
\lim_{D\to\infty} q/h\le d_0-c_*\epsilon^{4/5}
\qquad (1)
```

for an absolute $`c_*\gt0`$. The first two vertical reads each use at most $`3D^2`$ bits, the third at most $`\lfloor\epsilon h\rfloor`$. All three addresses, lengths **and use decisions** depend only on the request and public randomness. The third-read probability tends to a value strictly below $1/1000$ for every vertical, and success on any fixed input gives all answers on the request jointly with no errors with probability at least $2/3$.

The [earlier packing construction](https://github.com/amcnamara/research-complexity/blob/12cba4cede99d89b6d7ae42f541eddfa5848a0ac/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-third-interval/proof.md#lists-and-the-contiguous-third-read) puts a common mask and the short fields of one narrow family in a single interval. Here we split a wider family into many blocks. A short field still works by itself. On a triple the block mask can **enlarge** that field's permission. The horizontal lists of the other two directions can see all the masks. We let their layer threshold depend weakly on each one. The gain comes from a covariance of order the inverse square root of the number of blocks. Each vertical sees only its own block in addition to its first two fields.

A key requirement is that every block index can be interpreted using its own bits. We prove this for an arbitrary fixed word, including letters repeated in many blocks. The encoder searches for the indices in order using a coupled change of measure. The public dictionaries used by the observer remain separate.

## Scales and coverage

Fix $`\beta=10^{-4}`$ and set

```math
\begin{aligned}
m&=\max\{2,\lceil(4\beta/\epsilon)^{1/5}\rceil\},&
K&=m^4,& \alpha&=\beta/m,&\sigma&=\alpha^2,\\[0pt]
\tau&=10^{-5}/m^2=1000\sigma,& t&=\sigma\tau/100,&
L&=3000/3499+t/2,&d&=2^{-L}.
\end{aligned}
\qquad (2)
```

Thus $`4\alpha/K\le\epsilon`$. Throughout the limit in $D$, $m$ and $K$ are fixed. Use the [coverage lottery](https://github.com/amcnamara/research-complexity/blob/12cba4cede99d89b6d7ae42f541eddfa5848a0ac/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-third-interval/proof.md#coverage-parameters) with this smaller $t$,

```math
x=1001/2501+t,\quad a=502/3003+3t,\quad
b=499/3000-t,\quad c=2501/1001000-t .
\qquad (3)
```

With probability $x$ use choice A. Serve all horizontals and a fraction tending to $a$ of verticals. A fraction tending to $c$ of all verticals are triples and use the third read. In choice B serve all verticals, all horizontals of a uniform slope and all horizontals in $`\lceil bD\rceil`$ uniformly selected layers. Singletons use a served horizontal. By direct substitution as in the cited lottery,

```math
x(1-a)\lt1/3,\qquad (1-x)(1-b)\,2/3\lt1/3,\qquad xc\lt1/1000 .
\qquad (4)
```

These strict margins are fixed in the size limit.

### Geometry for A

Use the [offset construction](https://github.com/amcnamara/research-complexity/blob/12cba4cede99d89b6d7ae42f541eddfa5848a0ac/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-third-interval/proof.md#separate-the-two-types-of-triples) with special widths $`(\alpha,2\alpha,\alpha)`$. For clarity, the scaled offsets of a vertical at $`(v_1,v_2)`$ are

```math
w_1=v_2-v_1,\qquad w_2=-2(v_2-2v_1),\qquad w_3=v_2-3v_1 .
```

Any pair parametrizes the base for primes $`D\gt3`$, and their sum is zero. A strip fixes one offset at all heights. Select two intervals of offsets in each direction, special and ordinary, and serve the union of the selected strips. Triples are the bases where all three offsets are selected.

Use the special intervals centered at $`M,M,-2M`$ with $`M=\lfloor D/3\rfloor`$, rounding each half width times $D$ down for its radius. Every special first and third offset pair produces a special second by the triangle inequality. Split the special third offsets as equally as possible into $K$ publicly ordered blocks. The number $`N_g`$ of **rows** of special triples in block $g$ is the product of its third offset count, the entire special first offset count and $D$. Thus

```math
N_g/h=\sigma/K+O(1/D),\qquad N=\sum_g N_g,\qquad N/h\to\sigma .
\qquad (5)
```

For total selected fraction $p$ per direction take the smaller root of $`3p(1-p)=a-c`$, in $`(0.058,0.061)`$. For each ordinary interval use the remaining width and round the radius as before. Center the first two at zero. Shift the third from zero to $`3\lfloor pD/2\rfloor+1`$ in unit steps. No mixed triple occurs. Indeed ordinary representatives have magnitude below $`0.13D`$ eventually and special ones are within $`0.001D`$ of $D/3$ modulo $D$. At zero shift the limiting ordinary triple fraction is at least $`3(0.058-2\beta)^2/4\gt1/400`$ by counting pairs in the smallest symmetric interval with sum also in it. At the last shift the count is zero and one step changes it by $O(D)$. Choose the shift to obtain ordinary triple fraction tending to $`c-\sigma`$. Inclusion–exclusion gives the required union fraction. A uniform translation makes the fractions apply at every fixed vertical.

## A probability law for one test letter

This section describes the distribution **before** any supplier search. Set

```math
r=d^{1/3},\quad s=r+\tau,\quad d'=d-4\sigma,\quad
y=d'/s^2,\quad u=(4y-1)/3,\quad p_0=1/4 .
\qquad (6)
```

Use ordinary strip permissions of probability $r$. Special strips in directions one and two have permission probability $s$. Each special third strip has a short permission of probability $u$. Take independent block bits $`C=(C_1,\ldots,C_K)`$ with probability $`p_0`$, independently of all short permissions. In block $g$ the enlarged third permission is the union of the short permission and the event $`C_g=1`$. Its conditional probability is

```math
G_g(C)=u+(1-u)C_g,\qquad \mathbb E G_g=y .
```

We will use the following loose bounds. From $`0\lt t\lt10^{-10}`$ and the [log bounds](https://github.com/amcnamara/research-complexity/blob/12cba4cede99d89b6d7ae42f541eddfa5848a0ac/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-third-interval/proof.md#encoding-the-two-components-in-one-message) one has $`0.55193\lt d\lt0.552`$. Cubing the endpoints gives $`0.82\lt r\lt0.821`$. Consequently $`s\lt0.822`$, $`0.8\lt y\lt0.821`$, $`0.73\lt u\lt0.77`$. The product of any two incident short permission probabilities is above $d$, since at most one uses $u$ and $`0.73\cdot0.82\gt0.552`$.

### Let all blocks affect one threshold

Use the clipped sum

```math
\phi(C)=\max\left(-1,\min\left(1,\frac{\sum_j(C_j-p_0)}{2\sqrt K}\right)\right).
```

For every $g$,

```math
B=\mathop{\mathrm{Cov}}(G_g,\phi)
\ge (1-u)\frac3{16}\frac1{4\sqrt K}\gt\frac{1}{100\sqrt K}.
\qquad (7)
```

Indeed, the centered sum excluding $g$ has variance at most $`3K/16`$ and is within $`\sqrt K`$ of zero with probability at least $13/16$ by Chebyshev. There both bit values give unclipped arguments and $`\phi`$ increases by $`1/(2\sqrt K)`$. Elsewhere the increment is nonnegative. Multiply its mean by $`(1-u)p_0(1-p_0)`$. By symmetry the covariance is common to all blocks.

Put

```math
A=\frac{d'(1-d'/s^3)}{B},\qquad
T(C)=d'/s+A(\phi(C)-\mathbb E\phi).
\qquad (8)
```

Here $A$ is a scalar used only in defining the threshold for choice A. The numerator is positive and at most $`s^3-d'\le 3\tau+4\sigma\lt4\tau`$, hence $`A\lt0.004`$ since $`\tau\sqrt K=10^{-5}`$. In particular $`0.65\lt T\lt0.69`$ using $`0.66\lt d'/s\lt0.68`$. The threshold is nondecreasing in every coordinate, with change at most $`1/(2\sqrt K)`$ on flipping one bit. It always exceeds $d$. The design identities are

```math
s\mathbb E T=d',\qquad s^2\mathbb E G_g=d',\qquad
\mathbb E[G_g T]=y d'/s+A B=d' .
\qquad (9)
```

They control the sizes of the special first or second horizontal, special vertical and special third horizontal lists respectively. The probability of their joint hit at a special triple is $`s^2\mathbb E[G_gT]=s^2d'`$. It beats the ordinary triple probability by a factor satisfying

```math
\frac{s^2d'}{d^{5/3}}=(s/r)^2(1-4\sigma/d)
\ge(1+2\tau)(1-8\sigma)\ge1+\tau\ge 2^\tau .
\qquad (10)
```

The last inequality uses convexity on the unit interval. To realize this gain we must attain the logarithm of the joint probability within the interval constraints.

## Price the masks and keep them separately readable

Write $P$ for the product law of $C$ above. All logarithms and divergences for the accounting are in bits. For a special triple in block $g$ use the target law

```math
\nu_g(C)=P(C)\frac{G_g(C)T(C)}{d'} .
\qquad (11)
```

This is a probability law by (9). With $`J(v)=-\log_2 v`$ put

```math
D_g=D_{\mathrm{KL}}(\nu_g\Vert P),\quad
U_g=\mathbb E_{\nu_g} J(G_g),\quad
W_g=\mathbb E_{\nu_g} J(T),\qquad
D_g+U_g+W_g=J(d') .
\qquad (12)
```

The identity follows by taking the logarithm in (11). The last two charges are independent of the block by symmetry. They pay for a short permission and a layer test after choosing the block indices.

Reveal the coordinates of the target law in public order. For $`j=1,\ldots,K`$ write $`p_{g,j}(c_{\lt j})`$ for the probability of a one under $`\nu_g`$ given the prefix. Define $`k(p)`$ as the Bernoulli divergence from probability $`p_0`$ and $`D_{g,j}=\mathbb E_{\nu_g} k(p_{g,j})`$. Then

```math
\sum_j D_{g,j}=D_g,\qquad
p_{g,j}\ge p_0,\qquad
D_{g,g}\le2,\quad D_{g,j}\le 16/K\ \ (j\ne g).
\qquad (13)
```

The sum is the divergence chain rule. Given any prefix, compare the two conditional expectations under $P$ of the weight $`G_gT`$ with the next bit forced to one or zero. Their difference is nonnegative by monotonicity. For $`j\ne g`$ it is at most $`1/(2\sqrt K)`$ by (8). The change in the probability of a one from $`p_0`$ equals this difference times $`p_0(1-p_0)`$ divided by the mean weight, which exceeds $`0.73\cdot0.65`$. Thus $`p_{g,j}-p_0\le1/\sqrt K`$ in this case. Use $`k(p)\le(p-p_0)^2/(p_0(1-p_0)\ln2)`$ from $`\ln x\le x-1`$. Also $`k(p)\le2`$ for any $p$ since the smaller reference probability is $1/4$.

The public charge for storing mask $j$ is

```math
R_j=\sum_g N_g D_{g,j},\qquad
\limsup R_j/h\le 18\sigma/K .
\qquad (14)
```

The width follows from (5) and (13). We next prove that these separate charges suffice for arbitrary repetitions, up to $o(h)$ bits for each fixed block.

### One virtual sequence per occurrence

Fix the input word and geometry. Let $F$ be the distinct letters at special triples, so $`|F|\le N`$. For each such letter $l$ and each occurrence at a special triple of block $g$, maintain a virtual sequence with marginal law $`\nu_g`$. At step $j$ compute each occurrence's conditional probability $`p_{g,j}`$ from its own virtual history. Use **one common independent uniform** on $`[0,1]`$ per letter and step, setting a virtual bit to one if the uniform is below that occurrence's probability. Different letters and steps have independent uniforms. Let $`q_{l,j}`$ be the largest of the current conditional probabilities for letter $l$. The actual bit for that letter compares the same uniform with $`q_{l,j}`$. It dominates every virtual bit. This construction is used in the analysis and by the supplier. The observer will recover only the actual bits.

Conditional on the past, actual bits for different letters in $F$ are independent Bernoulli with parameters $`q_{l,j}`$. Since $k$ is nonnegative and nondecreasing above $`p_0`$, pointwise

```math
k(q_{l,j})\le
\sum_{\text{occurrences of }l} k(p_{g,j}) .
\qquad (15)
```

Each virtual sequence has the required marginal by conditional sampling, even with repeated letters. Thus the expected sum over $F$ on the left is at most $`R_j`$. Outside $F$ take independent bits of the original law throughout. Monotonicity of $`G_g,T`$ means the actual requirements on the short fields and layers will be no more costly than the respective virtual tests.

### Simulating each step with a separate index

For each $j$ the public dictionary contains independent candidate masks, each with independent $`p_0`$ bits over the alphabet. Different dictionaries are independent. Allocate $`\lceil R_j+2D^2+3\log_2 h\rceil`$ bits for its index. Given the virtual history, let $Q$ denote the step's target product law on $F$, with probabilities $`q_{l,j}`$, and $`P_F`$ the fresh candidate law on $F$. Set $`M_j=2^{R_j+2D^2}`$. For each candidate with restriction $z$ to $F$, the supplier accepts with probability

```math
\mathbf1_{\{Q(z)\le M_j P_F(z)\}}
\frac{Q(z)}{M_j P_F(z)}
\qquad (16)
```

using a fresh public uniform. Stop at the first acceptance. From an accepted bit for each letter in $F$ the supplier generates the step's common uniform conditional on that bit, uniformly below $`q_{l,j}`$ for a one and above for a zero. This permits the next virtual update. The observer reads the index and simply takes the corresponding mask in dictionary $j$. It needs no history, word knowledge or side information from any earlier mask.

Here is the error bound for (16). Under the ideal virtual experiment, $`\sum_{l\in F} k(q_{l,j})`$ is a sum of independent terms in $`[0,2]`$ across letters with expectation at most $`R_j`$. Repetitions within one letter do not affect independence across letters. Its probability of exceeding $`R_j+D^2`$ is $o(1)$ by Hoeffding since $`|F|\le h=D^3`$. On a history below this threshold the log likelihood ratio under $Q$ has that sum as its mean and is a sum of independent bounded terms. Indeed all weights $`G_gT`$ lie between $0.4$ and one, so both outcomes have probabilities bounded away from zero in each conditional law and for the maximum parameter. The target mass truncated in (16) is then $o(1)$ uniformly by the same inequality.

The acceptance probability is the retained mass divided by $`M_j`$, and the number of candidates is at least $`h^3 M_j`$. Exhaustion thus has probability $o(1)$ on these histories. Conditional on acceptance, the restriction is exactly $Q$ conditioned on retention. Couple this draw to the ideal one with error at most the discarded mass, using identical conditional uniforms upon agreement. The off-$F$ entries are untouched independent fresh bits because (16) tests only $F$. Inducting until first disagreement over the fixed $K$ steps gives total error $o(1)$ uniformly in the word and geometry. The same procedure works for an empty $F$ with no tests. On any search failure the supplier may use a fixed default.

This shows why jointly chosen masks can occupy separate public intervals. The probability weights in (11) need not factor over the blocks, while each accessed index still names an unconditional dictionary entry.

## Local fields and list rules

Given the masks, use independent public dictionaries for the remaining fields as in the [earlier local search](https://github.com/amcnamara/research-complexity/blob/12cba4cede99d89b6d7ae42f541eddfa5848a0ac/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-third-interval/proof.md#local-fields-in-a). A charge $w$ allocates $`\lceil w+3\log_2 h\rceil`$ bits to name the first successful candidate. Whenever the probability of meeting the requirements is at least $`2^{-w}`$, exhaustion has probability at most $`\exp(-h^3)`$. Conditional on finding one, the chosen entry has the fresh law conditioned on meeting the requirements. We can first analyze unlimited arrays with that law and charge any index overflow as a failure. Write $`\rho=D^{3/2}`$.

A strip permission is a set with independent letter inclusions of the stated probability. At each layer a candidate has independent uniform numbers in $`[0,1]`$ for letters. A test at a threshold accepts a letter when its number is below that threshold. All tests on a letter in one layer use the same number.

1. On an ordinary strip require all its letters in its permission and charge $`D^2 J(r)`$. On a special first or second strip do the same with $`D^2 J(s)`$.
2. For a special third strip $S$ in block $g$, let $`n_S`$ be its number of special triple rows. Require its short permission on all nontriple rows, and on special triples only when the block bit of their letter is zero. Charge

```math
(D^2-n_S)J(u)+n_S U_g+\rho .
\qquad (17)
```

3. In layer $z$ require threshold $d$ on all nontriples, $`r^2`$ on ordinary triples and $`T(C)`$ on special triples, evaluated at each actual letter. With $`n_z`$ ordinary triple rows and $`n_{z,g}`$ special triple rows in block $g$, charge

```math
\left(D^2-n_z-\sum_g n_{z,g}\right)L+n_z(2L/3)
   +\sum_g n_{z,g}W_g+\rho .
\qquad (18)
```

4. A vertical incident with one or two selected strips receives a residual set with independent inclusions of probability $`d/\prod_i p_i`$, over the incident **short** permissions of probabilities $`p_i\in\{r,s,u\}`$. This is at most one by (6). Require all its letters, charge $`D(L-\sum_i J(p_i))`$, and attach the residual index to the incident strip of least slope. Other verticals need no residual.

To justify (17) and (18), work under the ideal coupling, paying the $o(1)$ error above only once. In each such local field choose one representative occurrence per distinct special triple letter in that field. The actual special requirements for a given letter are identical within the field. In (17) its log cost is $`J(G_g(C))`$ and in (18) it is $`J(T(C))`$. Either is bounded above by the corresponding virtual cost at the representative, by coordinatewise domination. These virtual costs for distinct letters are independent and bounded by one, with means as in (12). Their sum has expectation at most the special part of the displayed charge without $`\rho`$, since the charges count **all** occurrences. With at most $`D^2`$ representatives the probability of exceeding that part by $`\rho`$ is at most $`\exp(-2D)`$ by Hoeffding. The strongest threshold on any repeated letter suffices, and its price is bounded by the sum of the prices for the different types. This includes coincidences with nontriple and ordinary rows. The other fields also only become easier on repetitions. A union bound covers all fields.

### What the observer uses

In A the horizontal list in an unselected strip is the layer test at $d$. In an ordinary strip use the short permission intersected with the test at $`r^2`$. In a special strip use the test at $`T(C)`$ intersected with its short permission in directions one and two, or its enlarged permission in direction three. Every special horizontal has full access. All three layer thresholds are at least $d$. Hence the nontriple requirements suffice even at a mixed pair of strips.

A vertical with one or two selected strips uses the intersection of their short permissions with its residual. An ordinary triple uses its three short permissions. A special triple uses the first two short permissions and the enlarged third. These lists contain all requested letters on the simultaneous search success event. Unserved verticals need no list.

### Bit locations

Store each selected strip's short permission index and its attached residual indices contiguously in public order. Its field has length at most $`2LD^2+o(D^2)\lt3D^2`$ because there are at most $D$ residuals and all short permission probabilities exceed $d$. The $`U_g`$ term in (17) is at most $`J(u)`$. Within each special third block store its mask index and all its third-strip fields consecutively, without duplication. By (5) and (14) the total length of each such block, divided by $h$, has limiting upper bound

```math
\frac{18\sigma+3\alpha}{K}\lt \frac{4\alpha}{K}\le\epsilon .
\qquad (19)
```

Here the index overhead $`2D^2+O(\log h)`$ vanishes for each of the fixed number of blocks. All charges and lengths depend only on public geometry and parameters. Store the remaining strip fields and layer indices at the other positions.

On nontriples read just the indicated one or two short fields, even inside a special third block. On ordinary triples read the three individual fields in slope order. On special triples take the first two individual fields and **the entire incident third block**. The third interval fits the floor eventually by strict slack in (19) and $`3D^2=o(h)`$. Its location is fixed before any table or reply. Unused third addresses may be set to a public empty interval. Overlapping use of storage by short and long reads does not require any extra copy.

## Size of the lists after selection

Put $`l=\lceil dh+8D^2\rceil`$. For each list first exclude the letters in all local fields' strip, layer and residual tests used to form that list. This excludes at most $`4D^2`$ letters, even when a whole third block was read, since only one of its strip fields is used. Condition on the mask experiment on $F$. All local tests depend on masks only there. Off the excluded local letters, the used local entries retain their independent fresh laws under unlimited searches, including across letters.

* For unselected and ordinary horizontals, ordinary triples and all served nontriples on verticals, the fresh membership probability is $d$ and the tests forming the lists use no block mask. No further exclusions are needed.
* For special horizontals and special triples exclude also $F$. The remaining block bits are independent with the original product law. By (9) the fresh membership probability is $d'$. Even counting all of $F$ as present costs at most $`N=(\sigma+o(1))h`$ extra, covered by the margin $`d-d'=4\sigma`$.

In both cases the resulting expected size including all excluded letters is at most $`dh+4D^2`$ eventually. Hoeffding bounds the probability of an upward fluctuation of $`D^2`$ by $`\exp(-2D)`$. Thus all $`O(D^2)`$ lists fit with probability $`1-o(1)`$ uniformly, including the search and coupling failures in the error. The use of a short permission on nontriple verticals is important. It avoids paying the extra $F$ allowance on these lists.

## Supplier length and the report

In A, on any served nontriple row the residual charge cancels the individual short charges leaving exactly $L$ for the vertical. Nontriples cost $L$ per row in the layer indices whether served vertically or not. Ordinary triples cost $`3J(r)+2L/3=5L/3`$ per row. On special triples (12), (14), (17) and (18) give total charge per row

```math
2J(s)+D_g+U_g+W_g=J(s^2d')\le5L/3-\tau .
\qquad (20)
```

This is an accounting by public reservations for every occurrence. In particular repeated letters do not change any offsets. The overhead per input row vanishes by $`K D^2+D\rho+D^2\log h=o(h)`$. This gives limiting upper supplier length divided by $h$ in A of

```math
(1+a-c/3)L-\sigma\tau .
\qquad (21)
```

In B give one field of charge $`D^2 L`$ to every strip of the chosen slope and to each selected layer. Each names a set of density parameter $d$ containing all its block letters. Use any covering set in public order, using the chosen slope on verticals. This costs one short read on verticals and the same list size and error estimates hold by excluding the block letters. The limiting supplier ratio in B is $`(1+b)L`$.

At $t=0$ both reference coefficients $`1+a-c/3`$ and $`1+b`$ equal $`1/L_0`$ with $`L_0=3000/3499`$. As in the [calibrated budget](https://github.com/amcnamara/research-complexity/blob/12cba4cede99d89b6d7ae42f541eddfa5848a0ac/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-third-interval/proof.md#accounting-for-one-supplier-message), the excess of (21) over one is at most

```math
\left(1/(2L_0)+(10/3)L\right)t-\sigma\tau\lt4t-\sigma\tau\lt0 .
```

The excess in B is $`(1/(2L_0)-L)t\lt0`$. Thus both choices fit in $h$ bits eventually, including rounding, and can be padded to that length.

Use the [table extension report](https://github.com/amcnamara/research-complexity/blob/12cba4cede99d89b6d7ae42f541eddfa5848a0ac/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-third-interval/proof.md#one-report-and-the-limiting-rate) of length $`q=l+\lceil\log_2(1+h\ln3)\rceil`$. A fixed family of $`2^q`$ binary tables can extend every partial assignment on at most $l$ letters because the expected uncovered count for independent uniform tables is at most $`3^h\exp(-2^{q-l})\lt1`$. The observer sends a name agreeing with the given table on the list. The reader applies that table to the addressed letters. Use a default name on an unserved request or if no such name exists.

For every fixed word, table and request, (4) and the uniform vanishing failure bounds give the joint guarantee eventually. The third-read frequency tends to $xc$ regardless of word, table and search outcomes. Random choices can also be implemented to vanishing error with finite public tapes. For fixed size the protocol induces a distribution on finitely many deterministic maps, which can be rounded in total variation without changing the public nature of the reads. Use the entire table as report with no reads for smaller sizes.

Finally $`q/h\to d=d_0\,2^{-t/2}`$. The saving is at least $`d_0 t/4`$ by convexity of $`2^{-v}`$ on $`[0,1]`$. Since $`t=10^{-15}/m^4`$ and $`m=O(\epsilon^{-1/5})`$ for small fractions, this proves (1). The ratio of the saving to the allowed fraction therefore tends to infinity.
