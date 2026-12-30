# Dense expansions and many local relations can coexist

Here is a test of the [grouped obstruction](groups.md) against the earlier [nullity](product.md) and [basis](basis.md) tests. It uses **values**, with a different factor direction at every slot. This is a local list for one label and the choice fixing the left word at zero. The proposed reading is $`x\otimes y`$. It demonstrates insufficiency of specific necessary inequalities. It is not a feasible decoder, section or lift.

## Construction

Take $`r=2^t\ge128`$, $`m=r^2`$, $`k=m-t`$, $`h=k+1`$ and $`d=m^2`$. Divide each bank by the $r$ possible prefixes of length $t$. Delete the zero word from its class, leaving it in no class. Put $`\delta=2^{-m}`$. Each class has density between $`(1-1/r)/r`$ and $1/r$, and the densities sum to $`1-\delta`$. On each class the $h$ features $`(1,x_{t+1},\ldots,x_m)`$ are independent. Even on the punctured class the nonzero suffixes affinely span, by taking the units and the sum of the first two units. Extend each feature by zero off that class.

In each ordered pair of classes take $2h$ slots. At each use a different positive integer $u$, distinct throughout the list. The left and right factors restricted to the designated classes, zero elsewhere, are

```math
          f_u(x)=1+\sum_{j=1}^{k}u^j x_{t+j},
             \qquad g_u(y)=1+\sum_{j=1}^{k}u^{hj} y_{t+j}.             \qquad (27)
```

They are positive throughout those classes. All products vanish on every winner of this local test. Every pair of nonzero words sees exactly $2h$ slots. The count and support cost are

```math
          n=2r^2h,\qquad s=4rh(1-\delta)\lt d/32.
```

All slots are retained since $`\alpha_i+\beta_i\le2/r\le16s/d`$.

Any $h$ left factors of a class are independent by the Vandermonde determinant. On the right use the distinct nodes $`u^h`$. In a class pair the product coefficient vectors have all powers $`u^{j+hl}`$ for $`0\le j,l\lt h`$. The first $2h$ powers already give independence. Different class pairs have disjoint supports. Thus there is no redundancy to compress among the products.

## Earlier necessary tests

* For every nonzero left word the opposite factors have length $2rh$, rank $rh$ and ordinary nullity $rh$. The span contains the linear coordinates of the right word and vanishes at zero. Its intersection with the affine functions has dimension exactly $m$. The mean nullity modulo affine functions is $`(1-\delta)(rh+m)`$. This holds in both directions. In particular (2) holds since $`s\nu\ge4r^2h^2(1-\delta)^2\ge m^3/4`$. For (3) use $`\phi(16s/d)\ge16s/d\ge 16/r`$ and $`h\ge m/2`$. The one exceptional word has probability $`2^{-m}`$.
* Every signed functional nonzero on any factor of one class kills at most $`h-1`$ of that class's $2rh$ factors. A nonempty selected set $S$ thus has at least $`(2r-1)h+1`$ slots. The opposite rank is at most $rh$, so even ordinary nullity is at least $`|S|(r-1)/(2r-1)`$. The right side of (10) is at most $`|S|m/(32h(1-\delta))\lt |S|/8`$. Neither direction admits a first deletion.
* Each basis from one bank uses $h$ members per class. Every other member has **all** $h$ coordinates nonzero there, by independence of any $h$. This remains true in any class with more than $h$ survivors after deletions. Even after arbitrarily discarding $d/8$ slots, at most $rh$ of the remaining factors can have shorter expansions in either an original basis or a new basis from the survivors. Their share of the weight is at most $`rh/((1-1/r)(n-d/8))\lt1/2`$. Thus (14) holds with room to spare. Indeed $`L\ge h/2\ge m/4`$, while $`d/s\le r`$.
* On the full list each individual dual basis coordinate touches at least $`(2r-1)h+1`$ slots. Its partner sum in (19) is at least $`(2r-1)h(1-1/r)/r\ge m/2`$. For the putative case $H=0$ every coordinate gives a nonzero $`z_l`$ in (18). If the dual killed all free coordinate features of its class, it would only read the constant feature there. All the other basis elements of that class have constant coefficient one, contradicting duality. The free coordinates of $`p(x)=x`$ decompose as sums of those class features. Thus (20) holds as well, since $`rh\phi((1-1/r)/r)\ge3m/4`$. This checks the numerical requirements, without assuming the identity (18).

## What rules the list out

Group a basis by prefix. Each factor uses one group with union density exactly its own support density. The left side of (22) is $s$, already strictly less than $d/32$, whereas the required value is at least $d/20$ even after losing $d/4$ output dimensions. So no choice of joint coefficients can work, even in that quotient.

Here a direct check is also simple. Restrict both words to a single class pair. Each bank affinely spans at least $k$ dimensions, so the outer products span at least $`k^2`$ dimensions before projection. At most $2h$ outputs are available there, and $`k^2-d/4\gt 2h`$. This corroborates the obstruction on (27). The proof of (22) applies more generally when the group supports overlap and there is no isolating pair of classes.
