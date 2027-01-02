# Arbitrary pure heights and identical pure averages

PARABOLA · [slack](../../../../../../OBLIGATIONS.md) · author candidate. This is a redesign for **all** real laws on ordinary positive triples, with every word and every serving vertex. It takes the initial witness as given. Neither the size of an interpolation error nor the discrepancy of two laws on the same pairs is a stable charge against redesign.

## Exact price

Use $`m\ge6`$ labels, triples $e$ and their pair indicators $`t_e`$. Write $`W=\sum_e\lambda_e t_e`$ with any $`\lambda_e\ge0`$. Its mass and label incidences are
```math
             M=\tfrac13\sum_{i\lt j}W_{ij},\qquad
             p_i=\tfrac12\sum_{j\ne i}W_{ij}.
```
Use mass one unless indicated. The word $x$ colors the labels in two colors. Its loss is
```math
             U_W(x)=M-\tfrac12\sum_{i\lt j:\ x_i\ne x_j} W_{ij}.
```
This is the mean monochromatic indicator. Include the extra common winner $`\ast`$ with zero loss throughout. For a nonempty polytope $R$ write $`h(W)=\max_{q\in R}q\cdot W`$. Count $a$ inequalities in any real lift of $R$ with equations free and possibly unbounded fibers, plus $b$ nonnegative products
```math
 S_W(x,q)=U_W(x)+h(W)-q\cdot W=c(W)^\top f(x,q)
                    \quad(q\in\mathrm{vert}(R)).                      \qquad (1)
```
The minimal sum is denoted $`L_m^+`$. Unit laws, their positive multiples and zero give the same price by homogeneity. One choice per $W$ always suffices even if initially given different rows for different laws.

This is the [section table](../cc-parabola-section/transfer.md#the-local-price) at `61f5a64c04869fa19a8d228bf81601e7e651d110`. Indeed in sign coordinates the constant is $`M/4`$, each pair coefficient is $`W_{ij}/4`$ and there are no singletons. This linear map has a left inverse. Use the adjoints for the two directions, choosing a preimage vertex for each image vertex. Consequently
```math
                     L_m^+\le B(24m)\quad(m=3r+2\text{ large}) .       \qquad (2)
```
This uses real mixtures, all transversal words and the original zero word. The transfer takes the serving face at the center and carries all deficits in its adjoint image. For general larger $n$ with $`\lfloor n/12\rfloor\ge2m`$, pad each mask by the same additional labels and switch those labels off in the words. The added pairs are masses or singletons of the old price, hence linear readings. Restricting columns and taking the adjoint again costs nothing. Thus a lower bound of order $`m^3/\log^c m`$ here would suffice for all large $n$ by taking the largest such $m$. No grid cost is converted.

## Adding an arbitrary lift

For an arbitrary second polytope $K$, replace $R$ by $`R+K`$. Each new vertex is a sum of old vertices, by exposing it. Fix one decomposition once for all words. In fact one can keep columns for **all** these sums, even nonvertices. The support and deficits add separately. If a lift of $K$ has $s$ inequalities, the lift cost increases by at most $s$ by using independent preimages. The width increases by at most $s$ as well. One dual certificate for each maximized reading applied to fixed preimages of all vertices gives those products for the added deficits alone. The maximum is finite and attained, so ordinary polyhedral duality applies even with unbounded fibers. For a hull of $s$ listed points one may simply use $s$ products for their individual deficits.

In particular a segment with endpoints $`0,v`$ adds the following amount to the pure-to-mixed drop $`\sum_e\lambda_e h(t_e)-h(W)`$.
```math
     \sum_e\lambda_e(v\cdot t_e)_+-(v\cdot W)_+
       =\min\left(\sum_e\lambda_e(v\cdot t_e)_+,
                  \sum_e\lambda_e(-v\cdot t_e)_+\right).
```
It costs at most two inequalities and two products at **any** positive scale. For $`v\cdot W=p_i-p_j`$ the pure positive part averages to $`p_i-W_{ij}`$, so the increment is $`\min(p_i,p_j)-W_{ij}`$. If one label from the pair is always taken with both choices of positive probability, this alone creates a positive drop at every vertex and word.

## Programming the pure heights

Given arbitrary real numbers $`c_e`$, use $m$ linear scores
```math
       \ell_i(W)=\sum_{\{j,k\}:\ i\notin\{j,k\}} c_{\{i,j,k\}}W_{jk}
                         -A(M-p_i),\qquad A\gt4\max_e|c_e|.
```
At $`t_e`$ each $`i\in e`$ scores exactly $`c_e`$. Each other label scores strictly less, as it sees at most three terms and pays the full penalty. The hull of the $m$ coefficient vectors realizes all these heights using a simplex lift. Its projection can contain cubic data. In this nonuniform model there is no charge for the number of coefficients, and **no bit length or fast generation claim**.

Add this hull with $`c_e=-h(t_e)`$ and call the sum $`R_1`$. Every pure height is now zero. Hence every interpolation drop is exactly $`-h_1(W)`$, independent of the representing law. In particular all octahedral discrepancies vanish. This already works after any other prescribed comparison additions, with their costs retained.

Add one more body with a box lift of size $`2m`$, using the $`2^m`$ scores
```math
         -T D_z(W),\qquad
             D_z(W)=\sum_{i:\ z_i=0}p_i+\sum_{i:\ z_i=1}(M-p_i),
                       \quad z\in\{0,1\}^m.
```
Indeed the coefficient vector is affine in $z$. Its support is $`-T d(W)`$ with $`d(W)=\sum_i\min(p_i,M-p_i)`$. This retains zero pure heights. Denote the resulting body by $`R_0`$, support by $`h_0`$. For any requested $`\epsilon\gt0`$ and all large enough $T$,
```math
              T d(W)\le -h_0(W)\le(1+\epsilon)T d(W) .                \qquad (3)
```
To check this on unit laws, $`h_1`$ is Lipschitz with some finite constant $K$ in pair one-norm. For an independent pair of samples $`e,e'`$,
```math
 \begin{aligned}
 0\le -h_1(W)
     &\le K\,\mathbb E\|t_e-W\|_1
      \le K\,\mathbb E\|t_e-t_{e'}\|_1\\[0pt]
     &\le 6K\Pr(e\ne e')\le12K\sum_i p_i(1-p_i)\le12K d(W).
 \end{aligned}
```
The last probability estimate uses the union of label disagreements. Also $`d(W)=0`$ occurs exactly at a single triple, or zero in the homogeneous extension. Thus the comparison is relative even arbitrarily close to a pure row. The **table** is exact everywhere.

## Linear factors on all pure rows

The lift of $`R_0`$ costs at most $`a+3m`$, and the old list with the added deficits gives width $`b_0\le b+3m`$ on the whole table. There is also a special list of $`2m^2+1`$ products for the pure rows of **the same body**. Include both lists if desired, setting the inactive row coefficients to zero. The pure row coefficients in the special list have a linear average $`P(W)`$ for every law, with
```math
               P(W)^\top g(x,q)=U_W(x)-q\cdot W
                            =S^0_W(x,q)-h_0(W).                      \qquad (4)
```
Here $q$ is any vertex of $`R_0`$ and $`S^0`$ is its table. This is a representation of the **average of its pure rows**. The next question is how to decrease those coefficients to obtain the actual mixture.

Fix a column and decompose $q$ into a point $`q_1`$ of $`R_1`$ and a box score at $z$. For $`y_i=1_{i\in e}`$ the required pure value is
```math
                      B(y)+T\sum_i|y_i-z_i|,
```
where $B$ is the quadratic for $`U_{t_e}(x)-q_1\cdot t_e`$ obtained by substituting $`y_iy_j`$ for each pair entry. For $`\ast`$ take the word part zero. If $z$ has weight three then $`B(z)\ge0`$ by the zero heights of $`R_1`$. Otherwise add a multiple of $`\sum_i y_i-3`$ to $B$ to make $`B(z)\ge0`$. This does not change any requested pure entry. All such choices are made on the finite list of original vertices and corners, **before** fixing $T$.

Telescope from $z$ to $y$ in index order. At step $i$ the difference is $`|y_i-z_i|(b_i+\sum_{j\lt i}a_{ij}y_j)`$, since $`y_i-z_i=(1-2z_i)|y_i-z_i|`$. The coefficients depend on the column only. For $T$ large enough $`T+b_i+\sum_{j\lt i}\min(0,a_{ij})\ge0`$ at every step of every column. Pay this nonnegative coefficient on the mismatch literal, and for each $`j\lt i`$ pay $`|a_{ij}|`$ on the mismatch literal times $`y_j`$ or $`1-y_j`$ according as $`a_{ij}`$ is positive or negative. Add $`B(z)`$ on the constant. This uses just the constant, all $`2m`$ literals and all four products for each distinct pair. Their averages are linear in the pairs, by using $`M,p_i,W_{ij}`$. This proves (4) at every vertex, including those that lose strictly. For two laws on the same eight corners with the same pairs even the two averaged **coefficient vectors** agree.

## The corrected test

Use the three-bank notation of [cells](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-dense-cover/cells.md), [the correction](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-dense-cover/packing-correction.md) and [the review](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-check-packing/review.md), all at `bf0f05490ae032a6f00f10d51cdaa1f6bcc378cf`. In that argument the sum of two residuals at a single-background winner misses a background deficit. For the comparison laws one uses $`W(2J+t_0+\mu_x)`$, since each residual subtracts one copy of $J$. In reversing the chain the first replaced mass is at most one by the restored monochromatic mass. This uses the actual mixed $`\mu_x`$. The reviewed packing consequences use that repair.

After the redesign all pure heights are zero. Take the zero pair correction for those heights. At any winner of the doubled test the residual sum is **exactly**
```math
                   q\cdot W(2J+t_0+\mu_x)=h_0(W(2J+t_0+\mu_x)).
```
It is strictly negative on a nonpure test by (3), with arbitrarily large magnitude under scaling. The same holds for every positive bank average on more than one triple. Pure interpolation, the hypothesis used to convert affine heights to common contacts in the zero-discrepancy case, has failed. The price of the body and the list rose by only $`3m`$ each before selecting the special pure factors. There is no contradiction with the repaired packing conclusions. The new cells may have nonpure vertices, and large lists of marked pairs are permitted.

[height.py](height.py) checks all 998,400 pure entries on six labels for a two-point initial body, including all zero words, all sign corners and all point decompositions, even redundant ones. In units of six the initial score is the positive part of the number of hits on $`t_0`$ minus two, scaled by six. The even and odd height sums start at six and zero. After the additions the sums are both zero and the common unnormalized support is $`-49188`$. The separate pair comparison gives the same positive increment on both laws. A one-step chain on twelve labels checks all eight cases of the twelve-atom comparison law on a one-triple test bank at the doubled background, the exchanged law, and the restored monochromatic mass. The general derivations are by hand.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-parabola-defect
python3 -B "$d/height.py"
```
