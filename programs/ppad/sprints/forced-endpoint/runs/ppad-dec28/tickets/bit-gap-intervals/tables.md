# Finer cover and small caps

Use $B$ for left negatives, $F$ for right negatives and $D$ for the right signed sum. Put $`C_j(v)=\binom vj\bmod2`$, evaluating binomials over the integers. The following three fixed certificates give the remaining upper estimates used in [the comparison](result.md). They depend only on the three counts. No search over grids or over off-promise values is needed to verify them.

## Certificates

Take the support $S$ of triples $`(i,j,l)`$ in the indicated declaration of [Eleven.lean](Eleven.lean). For the listed shifts use

```math
 P=\sum_{(i,j,l)\in S}
 C_{ih}(B+uh)\, C_{jh}(F+vh)\, C_{lh}(D-1+sh).
```

| Support | Allowed $h$ | Cap | $`(u,v,s)`$ | Terms | Degree at most |
| --- | --- | --- | --- | --- | --- |
| `terms` | Any power of two | $`11h`$ | $`(0,8,14)`$ | 63 | $`12h`$ |
| `atSix` | $1$ | $6$ | $`(6,0,7)`$ | 12 | $6$ |
| `atTwelve` | $1$ | $12$ | $`(0,8,13)`$ | 33 | $12$ |

The last column is $h$ times the maximum $`i+j+l`$. Each expression lifts to labelled indicator polynomials of that degree by [coefficient extraction](cover.md#paying-for-the-observations), including the signed argument. Even before a face is supplied it works uniformly on the entire capped family.

Here is the full verification rule. Write $N$ for the cap divided by $h$. Let $`r+1`$ be the winning signed count, and $x,y$ the negative counts ordered as in the [inclusive argument](rounded.md#including-the-endpoints). Then $`x+y\lt Nh`$, $`r\le x`$ and $`x+y\le3r+1`$. On dividing $`(x,y,r)`$ by $h$ and rounding down to $`(a,b,z)`$, use

```math
 0\le a,b,z\lt N,\quad a+b\lt N,\quad z\le a,\quad b\le2a+1,\quad a+b\le3z+c .
```

Here $`c=2`$ for the first row. For the last two use the exact $`c=1`$ since there is no rounding at $`h=1`$. This difference permits the better small-cap bounds.

Let $`V(p,t,w)`$ be the parity of the number of triples in $S$ whose three binary digit sets are respectively subsets of those of $`p,t,w`$. This is evaluation at unit scale, since $`C_i(p)=1`$ exactly when all one bits of $i$ occur in $p$. Scaling uses $`C_{ih}(p)=C_i(\lfloor p/h\rfloor)`$. For every triple in the displayed range the two evaluations give

```math
 V(u+a,v+b,s+z)=1,\qquad V(u+b,v+a,s-1-z)=0.
```

The finite check ranges over 166, 33 and 190 triples respectively. For example the winding quotient in the second evaluation is $`s-1-z`$ since $`D=-r`$. The Lean declarations `table`, `six` and `twelve` check the two values on every such triple, with `entry_ok` verifying the digit test. [tables.py](tables.py) also evaluates the supports with ordinary integer binomials on the unrounded inputs. The small-cap supports use a more selective domain and cannot simply be rescaled to every power.

## Remaining small values

The [earlier lower tests](https://github.com/amcnamara/research-complexity/blob/f21bc0bcdb19fe811e8040e6a709c96f6edc8edd/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gap-degree/binary.md#two-parity-tests) give binary degree at least six for caps five and six, four for cap four, and eight for caps seven and eight. The degree-six certificate above and the bit $`C_Q(D-1+Q)`$ for a power of two $`Q\ge n`$ give equality. At cap two the same bit with $`Q=2`$ suffices. With a left positive supplied, the two remaining votes at population two require AND, giving degree two. By nesting this lower bound also applies at cap three.

At cap three use the supply. Write $A$ for right positives. If a left positive is supplied take $`C_2(B)+C_1(A)C_1(B)`$. At population two each of $A,B$ is at most one and the output is one only at $`A=B=1`$. At population three each is at most two and the required totals $`A+B`$ are zero, one and four. The expression is correct there and at population one. If a right negative is supplied take $`C_2(A)`$. At population two, $`B=0`$ and a high row needs $`A=2`$. At population three a high row requires $`A=3`$, $`B=1`$. On the low rows $`A\le1`$. The other supply types follow by exchanging the count groups of the two sides and complementing the bit. This substitution uses only the count identities and requires no symmetry of the exterior colouring. At cap one the supply already settles the answer.

Finally at cap twelve the lower test at $`k=9`$ gives twelve, and `atTwelve` matches it. This handles the only cap above eight where the comparison in the short unresolved interval would otherwise have a non-strict estimate.
