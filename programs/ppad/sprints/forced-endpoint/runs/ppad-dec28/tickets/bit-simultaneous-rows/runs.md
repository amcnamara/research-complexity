# Starts and ends of runs with a simultaneous XOR

Assume the long path of [the parent](../bit-four-excess/verify.md) at `1932fa7f68727426b99c404ea509650bd02dae5e`. Write $`N=100(M+1)`$ and take $`L\ge N^{16}`$ mutual edges from the valid zero source. Use its [normalized signals](../bit-four-excess/xor.md). Each of $U,V$ is zero through time zero and one at time one. For $`Y\in\{U,V\}`$ write $`Z`$ for the other signal. They satisfy

```math
 Z_t=Y_t\oplus Y_{t-h},\qquad 1\le h\le M .
```

The backward AND has leads $`1\le p\lt q\le 2M`$. The row that starts the path uses earlier signals with delays $`1\le m,n\le 3M`$. We work in the interior, so these equations and their translates by up to $2N$ are available on $`[4N,L-4N]`$.

We use the [linear tests](../bit-four-excess/phase.md) as follows. Any affine identity in shifts of $U,V$ of magnitude at most $5M$ on $`N^8`$ interior times must vanish identically after the XOR substitution. We also use this for a Laurent polynomial in $Y$ supported in $`[-N,N]`$. Indeed, solve for its last bit and advance a window of $4N$ bits of $Y$ beginning $2N$ positions before word time. Every coordinate decodes affinely by the [depth identities](../bit-four-excess/tracks.md) since the first ones are by time $2M$. Losing $4N$ positions on either side still leaves more than $`1+4N+\binom{4N}{2}`$ edges. The full forward and backward tests of degree at most two force a mutual cycle, impossible on a source path. We also exclude a shifted inequality of a signal against itself at any nonzero lag of magnitude at most $N$ over the whole interior. At most one strict change per residue would leave a long interval of equality.

## The NOR starting row with a negative backward input

The following combination is impossible for **either** choice of $Y$.

```math
 U_t=V_{t+p}\land\neg V_{t+q},\qquad
 V_t=\neg U_{t-m}\land\neg U_{t-n}.
```

The argument also handles $q=m$, $q=n$ and $2p=m+n$, where the [earlier elimination](../bit-four-excess/xor.md#further-necessary-delay-equalities) can vanish. Keep the second signal in the translated counts.

Put $`i=q-m,\ j=q-n,\ a=p-m,\ b=p-n`$. If $a$ or $b$ is zero then $`U_t=1`$ would require $`V_{t+p}=1`$ despite a one in the NOR inputs. Hence both are nonzero. Use $`x_k=U_{t+k}`$. Substituting the forward equation gives

```math
 x_0=(x_i\lor x_j)\land\neg(x_a\lor x_b),\qquad
 1-V_{t+q}=x_i\lor x_j .
```

Two ones of $U$ cannot be separated by $q-p$, since a one forces $V$ to be zero at lead $q$ and one at lead $p$. Thus $`x_i=1`$ forces $`x_a=0`$, and $`x_j=1`$ forces $`x_b=0`$. For $`k\in\{i,j\}`$ let

```math
 R_k(t)=(1-x_0)x_k,\qquad D_k(t)=x_0(1-x_k).
```

Three facts follow over the integers.

1. $`1-V_{t+q}=x_0+R_i(t)+R_j(t)`$. If both shifted bits $`x_i,x_j`$ equal one then $`x_0=1`$. If just one equals one and $`x_0=0`$, exactly its rise contributes.
2. $`R_i(t)\le D_i(t+b)`$. A rise requires $`x_i=1`$ and $`x_0=0`$, so $`x_a=0`$ and $`x_b=1`$. Also $`x_{i+b}=0`$ by the equation at $t+i$. Likewise $`R_j(t)\le D_j(t+a)`$.
3. $`R_i(t)-D_i(t)=x_i-x_0`$, and the same holds for $j$.

Sum on $`[4N,L-4N]`$. The sum of a binary signal changes by at most the absolute shift on translating an interval. Thus at most $`|b|+|i|`$ positions fail equality in the first inequality of step 2, and at most $`|a|+|j|`$ in the other. The total is below $N$. There are $`N^{12}`$ consecutive good positions with another $2N$ good positions on each side.

## A nonzero leading term

Use forward translation $z$ and now work over $`\mathbb F_2`$. Steps 2 and 3 give

```math
 (1+z^b)D_i=(1+z^i)U,\qquad
 (1+z^a)D_j=(1+z^j)U .
```

Multiply step 1 by $`E=(1+z^a)(1+z^b)`$. The constant disappears. The result is

```math
 E z^q V =
 \big[E+ z^b(1+z^i)(1+z^a)+z^a(1+z^j)(1+z^b)\big]U .
```

Since $a,b$ are nonzero, the left coefficient is monic of degree $`q+\max(0,a)+\max(0,b)`$. Every term on the right has strictly smaller degree since $`q\gt0`$, $i\lt q$ and $j\lt q$. Replacing the other signal $Z$ by $`(1+z^{-h})Y`$ preserves the strict gap in either orientation. All exponents have magnitude less than $N$ since each is a sum of at most four shifts of magnitude at most $3M$. This contradicts the linear tests.

## Three further coincidences

These exclusions will let a finite check use strict inequalities at the origin.

* Suppose $`U_t=V_{t+p}\land V_{t+q}`$, $Y=V$, and the starting rule is $`U_t=\neg U_{t-m}\lor\neg V_{t-n}`$. If $q=p+h$, then $`U_{t-q}`$ and $`U_t`$ are the AND and XOR of the same two bits. They cannot both be one. Consequently $`U_{t-q}\le U_{t-m}`$. A nonzero lag is impossible. If $m=q$, the starting equation and disjointness give complementary equality at lag $q$.
* Suppose $`U_t=V_{t+p}\land V_{t+q}`$ and $`V_t=U_{t-m}\lor\neg V_{t-n}`$. If $q=p+n$, then $`V_{t+p},V_{t+q}`$ cannot both be zero. Their AND equals one plus their XOR over the binary field. This gives a nontrivial affine identity because the term at $q$ survives the substitution for $Z$.
* Suppose $`U_t=V_{t+p}\land\neg U_{t+q}`$, $Y=V$, and $`V_t=U_{t-m}\lor\neg V_{t-n}`$. If $n=h$, then $`U_t=0`$ gives $`V_t=V_{t-h}`$. The forward rule forces these two bits and $`U_{t-m}`$ to be one. Hence $`U_t=1`$ implies $`U_{t+q}=0`$ and therefore $`U_{t+q-m}=1`$. This excludes $q\ne m$. At equality, a zero of $U$ forces a one $q$ steps earlier, and a one forces a zero $q$ steps later. Thus $`U_t`$ and $`U_{t+q}`$ are complements.

[Runs.lean](Runs.lean) checks the local counts, the degree inequalities and the bit tests for the coincidences. The translation bounds, elimination, path reduction and assembly are paper arguments. No independence or randomness of the bits is used.
