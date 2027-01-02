# Making the support linear on classes of triples

This is the additional step for a correction close to **one fixed vector**, even though the [exact nonnegative decrease](drop.md) might vary over a large space. Work throughout on the [real triple table](heights.md#exact-price). All orders below count real inequalities and joint nonnegative products with equations free.

## What the refit achieves

Write $`p=\lceil\log_2 m\rceil`$ and give the $m$ labels distinct strings of $p$ bits. For a triple let $d$ be the first bit where the three strings are not all equal. Let $i$ be the unique label on the minority side there. For $`G=(d,i)`$ let $`T_G`$ consist of labels sharing the prefix of $i$ before $d$ but with the opposite bit at $d$. Then the triples in class $G$ are exactly
```math
                       \{i,j,k\},\qquad j,k\in T_G,\quad j\ne k.
```
Keep nonempty classes only. These form a partition with at most $`mp`$ members. Call $i$ the distinguished label. Class size can be quadratic, for example for a balanced first split.

**Claim.** From any witness of sizes $`a,b`$ we can obtain a body and full joint list with costs $`a+O(m^2),b+O(m^2)`$, with the following properties. The support is zero on every law in a single class. Every law using more than one class has strictly negative support. There is a separate list of $`2m^2+1`$ pure products with a linear average in the pair readings that pays all single-class laws exactly. The claims include every vertex, the common winner and all words. There are no further restrictions on the initial witness.

For a class put $`F_G=[m]\setminus T_G`$ and define
```math
         L_G(W)=M-p_i+\sum_{\ell\in F_G\setminus\{i\}}p_\ell ,
            \qquad L_*(W)=\min_G L_G(W).                              \qquad (1)
```
These forms are nonnegative on genuine readings. On a pure triple $`L_G`$ is zero in that class and at least one in every other. Therefore $`L_*=0`$ exactly on single-class laws, including zero, independently of representation. We have $`L_G+L_{G'}\ge M`$ for any distinct classes. The proof does not use a hidden choice of class.

## A linear change on each class with simultaneous checks on all inputs

The notation for mass and incidences is as in [heights](heights.md). For every input array use the signals
```math
 z_G=(M-2L_G)_+,\quad z=\sum_G z_G,\quad
 u_i=\sum_{G=(d,i)}z_G,\qquad w_{jk}=\sum_{G:\ j,k\in T_G} z_G.
```
Use guards $`M\ge0`$, $`0\le W_{jk}\le M`$, $`0\le p_i\le M`$ and $`z\le\max_G z_G`$. These pass on genuine inputs by (1). On any passing reading at most one class has positive signal. For an arbitrary fixed ordering of pairs let
```math
 v_{jk}=(W_{jk}+w_{jk}-M)_+,\qquad
 b_{jk}=\min\left(z,\sum_{e\le jk}v_e\right)
              -\min\left(z,\sum_{e\lt jk}v_e\right).
```
Then $`0\le b_{jk}\le v_{jk}`$ and $`\sum b_{jk}\le z`$. Put $`B_j=\sum_{k\ne j}b_{jk}`$, using symmetric indexing. Pass the following new array to the original witness.
```math
      W'_{jk}= W_{jk}-b_{jk}-\min(u_j,B_k)-\min(u_k,B_j).              \qquad (2)
```

To verify this computation first consider a positive signal at $`G=(d,i)`$. Only pairs in $`T_G`$ can have $`b_{jk}\gt0`$, and $`B_j\le z=u_i`$. Thus $`W-W'`$ is exactly the triple reading with masses $`b_{jk}`$ on $`\{i,j,k\}`$. If there is no signal, $`W'=W`$. On **every real** input passing the guards, nonnegativity of all word losses at $`W'`$ therefore implies their nonnegativity at $W$, including $`\ast`$.

On a genuine input we have $`z\le p_i`$ in the positive case. Indeed $`L_G\ge M-p_i`$. In **every** representing law at most $`M-p_i`$ of the mass on $`jk`$ can omit $i$. It follows that
```math
               b_{jk}\le (W_{jk}+p_i-M)_+\le\lambda_{\{i,j,k\}}
                             \qquad (j,k\in T_G).
```
All the indicated amounts may be removed simultaneously because their triples are distinct. In particular $`W'`$ remains genuine, without identifying the rest of its law.

On a law supported entirely in $G$, $`z_G=M`$ and the other class signals vanish. Each pair within $`T_G`$ has $`v_{jk}=W_{jk}`$ and all others give zero. The tail pairs sum to $M$. The prefix truncations return the true partial sums and (2) gives $`W'=0`$. Crucially **each positive-part signal is linear on this whole class**. Compute the maximum in the guard by running maxima with zero. They take values zero or $M$. The prefix minima never reduce the sums, and the last minima give zero or the indicated $`B_j`$, since the only nonzero $`u_i`$ is $M$. These facts also give linearity of the differences used to implement minimum by one positive part. They include all ties. The complete computation and guards cost $`O(m^2+mp)=O(m^2)`$ scalar comparisons and inequalities, since the sums defining $w$ are fixed linear forms.

## One lifted support and every losing column

Apply the [comparison lemma](../cc-parabola-section/transfer.md#composing-one-residual-witness-with-comparisons) at `61f5a64c04869fa19a8d228bf81601e7e651d110` to (2), with the same triple cone as input and output. The proof there uses just linear word losses, a common zero word, positive homogeneity and the two implications above. For clarity, with $N$ scalar comparisons and $Z$ guards, its cost is at most $`a+2N`$ and $`b+2N+Z`$.

In more detail, relax each positive part by two lower bounds and put a positive linear combination of the signals ahead of the old support at $`W'`$. Choose coefficients in reverse order to dominate the subsequent Lipschitz constants strictly. Taking the minimum over the relaxed signals forces the exact ones. Duality gives one support lift using $`2N`$ more inequalities. In a second cone retain the relaxed inequalities and guards, and impose the old column equations at the new reading with the height reduced by the linear combination. This takes $`b+2N+Z`$ inequalities. The zero word certifies the height bound. At contact the exact signals are forced, so any winning terminal vertex and the guards imply all input word signs. The [contact argument](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-dual-losers/contact.md#1-an-exact-contact-condition) at `f1b87864983e3a38c79374621cf80d03c950fbcd` now gives one finite dilation sufficient at every generator and losing vertex. Homogeneous duality supplies the common list. Thus the resulting support is a positive multiple of a linear combination of the true signals plus the old support at $`W'`$. On each class it is linear because the signals are linear and $`W'=0`$.

Add the [label hull](heights.md#programming-the-pure-heights) to cancel the pure heights. The distinguished label is present on the whole class. Its score attains the added support at every pure triple there and therefore on their whole cone. The resulting support is zero throughout the class. Denote this intermediate body by $`R_1`$. Add the hull of the scores $`-A L_G`$ for $`A\gt0`$, to be chosen sufficiently large below. This takes at most $`mp`$ extra inequalities and $`mp`$ more products for all deficits. The resulting body $`R_0`$ has support $`h_0=h_1-A L_*`$, zero on single classes and strictly negative elsewhere because $`h_1\le0`$ by subadditivity.

## Linear pure payments on this same body

For any column of $`R_0`$ take a decomposition into $`q_1`$ and one of the class scores $`-A L_G`$. As in [the pure argument](heights.md#linear-factors-on-all-pure-rows), on a pure triple with label indicator $y$ we must write
```math
                            B(y)+A L_G(t_e)
```
using only nonnegative multiples of the constant, literals and products of two literals. Here $B$ is the quadratic for the word loss minus the $`q_1`$ score. In the class $`G=(d,i)`$ this is nonnegative since the intermediate support is zero there.

Prescribe $`y_i=1`$ and all the other bits in $`F_G`$ zero. The difference of $B$ from its restriction to these fixed bits is, by telescoping, a sum over fixed positions of the mismatch literal times an affine form in the other bits. It remains to analyze the restriction on the tail $`T_G`$. Write it as
```math
               b+\sum_{j\in T_G}a_j y_j+\sum_{j,k\in T_G,\ j\lt k}c_{jk}y_j y_k,
             \qquad t=\sum_{j\in T_G}y_j,\quad s=\sum_{j\in T_G}a_j y_j .
```
Its value $`b+a_j+a_k+c_{jk}`$ at each two-label choice in the tail is nonnegative. On every binary tail, the restricted polynomial equals
```math
    \sum_{\{j,k\}\subseteq T_G}(b+a_j+a_k+c_{jk})y_jy_k
                       +(2-t)\big(b(t+1)/2+s\big).                   \qquad (3)
```
Indeed the first sum has constant contribution $`b\binom t2`$ and linear contribution $`(t-1)s`$ before the pair terms. On the triple slice $`2-t=y_i-1+\sum_{\ell\in F_G\setminus\{i\}}y_\ell`$. The last term of (3) is again a sum of mismatch literals times affine forms.

By (1) the penalty adds $A$ times **each** such mismatch. Combine terms at each position and replace a negative slope times $`y_j`$ by its absolute value times $`1-y_j`$ minus its absolute value. Any occurrence of the same position in a product reduces to a literal or zero. A common sufficiently large $A$ makes every leftover coefficient nonnegative, using the finite list of all $`q_1`$, words and classes. This proves the claimed pure payment. Its average is linear in $W$. It equals the actual joint table on every single-class law because $`h_0=0`$ there. The additional scalar coefficients and the choices of $A$ and the comparison weights are nonuniform, with no precision or generation guarantee.

## Checks

[Classes.lean](Classes.lean) checks the forced-mass inequality, prefix truncation, exclusive activation and the polynomial identity in (3). It also contains the two [fixed-vector accounting lemmas](near.md) used in the next argument. [classes.py](classes.py) uses eight labels in 16 classes. It checks 160 complete signal traces for linearity on their respective classes, every pair of distinct triples at weight ratios $`1,8,10^{60}`$, including 2,776 partial removals, and 56 equal-pair parity descriptions with and without a common anchor. The upper mass bound is checked against the actual law, including when another description gives the same signals. All six Lean axiom reports give only `propext`, `Classical.choice` and `Quot.sound`. The general geometric construction, classification and asymptotic costs are by hand.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-parabola-defect
python3 -B "$d/classes.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Classes.lean")
```
