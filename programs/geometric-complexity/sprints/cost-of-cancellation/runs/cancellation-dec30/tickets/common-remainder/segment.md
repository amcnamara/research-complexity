# The exact optimum on four prices

A small example isolates the issue in (3) without any asymptotics. Restrict (1) to the empty-payload winning word and a word with one selected payload label at the same selector. Its loss is a payment $`t\in\{0,1\}`$. Realize it by splitting a single edge of weight one there, with other incident edges paying away. Independently vary a disjoint weight between $1-\delta$ and $1+\delta$, and write $x=\pm1$ for its centered value divided by $\delta$. The four prices are equiprobable. Use the segment whose endpoint evaluations are zero and $Mx$, with $M\gt0$. At a translation parametrized by $\lambda\in[0,1]$ the deficit is
```math
       \Delta=M\big(\lambda I_++(1-\lambda)I_-\big),\space
       \qquad I_\pm=\mathbf1\{x=\pm1\} .
```
Here $\lambda$ is the coefficient of the zero endpoint. All translations are optimal at the mean.

Take the four actual functions
```math
                  M I_+,\quad M I_-,\quad M I_++2t,\quad M I_-+2t.
```
The winning column uses coefficients $\lambda,1-\lambda,0,0$. For the other column split the first two coefficients equally between the unmodified and modified copies. The cone consists of $aI_++bI_-+ct$ with $a,b,c\ge0$ and $Mc\le2(a+b)$, by dividing the available first two coefficients between the copies. The three displayed basis functions are independent on this test.

After any simultaneous refactorization let $d$ be the remainder. Since $d$ and $\Delta-d$ are in the cone, both have zero coefficient at $t$. Write $d=aI_++bI_-$. Then $d+t$ requires $a+b\ge M/2$. The bound is attained at $d=\Delta/2$, so the exact minimum mean is $M/4$, independent of the chosen translation.

For the dual let $\mu$ be the uniform distribution and put
```math
       \nu'=(1/2+M/4)(\mathbf e_{+,1}-\mathbf e_{+,0}),\qquad\space
       \nu=\mu-\nu'.
```
Both functionals are nonnegative on the four rows. In (4) test the second word against $\nu$ and the winner against $\nu'$. This gives the same $M/4$ bound even with no cone constraint on $\Delta-d$. Equivalently, $t$ itself is a signed difference of two of the row functions divided by two. Allow that new nonnegative function as a row and the entire deficit can be removed.

The example concerns just two words. A one-bit label giving $x$ would also suffice to defeat it by choosing the maximizing translation in each class. [The many-readings construction](readings.md) prevents such conditioning from repairing most of the relevant rows at once, and [the table](construction.md) keeps all words and translations.
