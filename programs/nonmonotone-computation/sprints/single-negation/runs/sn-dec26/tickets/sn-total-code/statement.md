# A criterion for one total majority extension

**COMPOSITION · statement for review.** All circuits are exact, nonuniform DAGs for one increasing Boolean output $f$ on a full cube of $n$ bits. Each binary AND or OR and each unary NOT costs one, including input complements. Inputs, constants, wires and fan-out are free. Depth and sharing are unrestricted. Positive circuits use no NOT. Count shared gates once in any supplied implementation.

## The two representations

**Total code.** A positive encoder $`E(x)=(x,P(x))`$ has $r$ output ports. Two positive branches $`A\le B`$ on $r$ independent bits give

```math
F(z)=A(z)\lor(B(z)\land\neg[2|z|\ge r]).
```

Require $F$ to be increasing on the **entire** port cube and $`F(E(x))=f(x)`$ for every $x$. Pay for all ports and all gates, including the ordinary majority implementation. There are no conditions on the old guard or the old frozen branches.

**Two positive circuits with intersecting short proofs.** Choose $m$ labels and nonnegative integers $a,b$ with $`a+b=m-1`$. Give each label two positive tests $`P_i,Q_i`$ on $n$ inputs. Require

```math
P_i(x)\land Q_i(\bar x)=0
```

for all $i,x$, where the bar denotes bitwise complement. We may require equality $`Q_i(\bar x)=1-P_i(x)`$ instead. Take positive circuits $U,V$ on the labels. Write $`U(S)`$ for evaluation on the indicator of $S$.

* Every $`f(x)=1`$ has $`S\subseteq P(x)`$ with $`|S|\le a`$ and $`U(S)=1`$.
* Every $`f(x)=0`$ has $`T\subseteq Q(\bar x)`$ with $`|T|\le b`$ and $`V(T)=1`$.
* For **every** $`S,T`$ with $`U(S)=V(T)=1`$, $`|S|\le a`$ and $`|T|\le b`$, require $`S\cap T\ne\varnothing`$. This includes pairs of sets outside the test images.

Short means few **distinct** labels. Equivalently unfold a proof using both children at AND, one at OR and independent choices at repeated uses. Count all $m$ labels and the positive gates for the tests and the two circuits. The two test banks are evaluated on separate abstract inputs. Complemented raw bits are not supplied to the encoder.

## Claim

These representations have polynomially equivalent costs, counting $n$ in the second cost. The equivalence survives replacing the equality by $`a+b=m-1-d`$ for any fixed nonnegative integer $d$. The following bounds quantify both directions.

* For $`r\ge3`$ a total code gives the second representation with $`m=r+2`$, $`a=\lceil r/2\rceil`$, $`b=r-\lceil r/2\rceil+1`$, and at most four times the old gate count plus four positive gates. This uses $`d=0`$. For prescribed $d$ add $d$ unused labels. Constant and smaller arities have bounded overhead.
* For arbitrary $`d\ge0`$, if the second representation costs $c$ positive gates, set $`R=(n+1)m+n`$. A total code exists with $`2R`$ ports and at most

```math
2c+8R^2+8R+4+
(d+1)(c+2m^2+1)\sum_{j=0}^d\binom mj
\qquad (1)
```

gates. For $`d=0`$ the last term can be replaced by $c$.

Thus for size-$`s`$ one-NOT sources, discarding unused inputs, one fixed polynomial in $`s+1`$ suffices universally for total codes if and only if it suffices for these proof systems with any one fixed $d$. The existence question itself is left open. This is a criterion with two freely redesigned positive circuits and a global intersection test.
