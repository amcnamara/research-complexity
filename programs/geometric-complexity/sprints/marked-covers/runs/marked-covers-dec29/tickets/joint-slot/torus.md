# Making the five-sheet framing change visible in the same slot

Use the [geometric convention](../framed-period/period.md) $R(a,b)=(b,b^{-1}ab)$ on downward labels, and $M\lambda^{15}=1$ for the filling. We count connected five-sheeted classes up to relabeling over the base. All knots below have the orientation of the indicated connected sum.

## Why a slot confined to an unknot fails

On a filled action into $S_5$ sign vanishes and every nontrivial image is $A_5$ because the source group is perfect and all proper subgroups of $A_5$ are solvable. A meridian of order three or five is impossible since the commuting longitude then has fifteenth power one. A trivial meridian forces the trivial action. Thus every action contributing to the count has double-transposition meridians. See [the earlier argument](../one-slot/five.md#counting-per-joining-meridian).

On two such colors $a,b$, putting $h=ab$, the update after $P$ letters is $(ah^P,bh^P)$. For $P\equiv30\bmod60$ **every** pair returns. There is a bijection on exterior tables of these colors by retaining the top tuple. This includes any tables that might fill only after the edit. If the moving slot at the initial exponent lies in an isolated unknot summand, its restriction is cyclic, so the two slot colors are equal. By the [two-strand path formula](../framed-period/period.md#the-two-physical-strands), the two inserted paths are then both $a$. In oriented travel each contributes $M$ after transport to the front and together they cancel. The writhe change is even. Thus the entire filled count is unchanged at **every** such $P$, although $60\nmid P$. This applies to any fixed context joined to the [old fold](../one-slot/proof.md#fixing-the-braid-for-larger-degrees) with the edit still confined to the fold.

## Coupling one torus copy to the slot

Take $q$ ordinary copies of $T(3,5)$, one distinguished copy $A=T(3,5)$, and an even $n$-port plat with braid $W^{-1}\sigma_2^P W\beta$, where $n\ge6$ and $\beta=\sigma_1\cdots\sigma_{n-1}$. Use the [earlier upper joins](../short-witness/proof.md#literal-accounting). In a six-strand torus copy use $C(\sigma_1\sigma_2)^5 C^{-1}$ with $C$ given by the positive indices $2,3,4,5,3,4$. Perform the ordinary torus words after the joins. Delay the word of $A$ until after the moving plat. The next formula uses local numbering on $A$ together with the moving plat, so that $A$ occupies ports one through six and the moving power is on eight and nine.

Insert $V$ directly before the moving power and $V^{-1}$ directly after it. Write words in execution order, with $[F,G]=FGF^{-1}G^{-1}$. Define

```math
\begin{aligned}
D&=\sigma_3\sigma_2\sigma_3\sigma_5\sigma_4,\\[0pt]
U_i&=\sigma_7\sigma_6\cdots\sigma_{i+2},\\[0pt]
B_i&=U_i\,\sigma_{i+1}\sigma_i^2\sigma_{i+1}\,U_i^{-1}
\qquad (i=1,3),\\[0pt]
V&=D[B_1^{-2},B_3^{-3}]D^{-1}.
\end{aligned}
```

This is a pure word of length $126$. At the actual site print

```math
V \,\sigma_8^{-1}\sigma_{10}\,
\sigma_8^{1+P}\,
\sigma_{10}^{-1} V^{-1}.
```

The separators commute with the power, so we can calculate with $V\sigma_8^P V^{-1}$. They isolate one maximal slot of initial exponent one. At $P=0$ both surrounding inverse pairs cancel and the whole source is the sum of the $q+1$ torus knots and an unknot. The permutation of the braid does not change for even $P$.

**Cyclic input on the distinguished copy.** Whenever $A$ has top tuple $(M,M^{-1})$ repeated three times, $V$ and $V^{-1}$ each give identity on colors and trivial raw paths for **arbitrary** incoming moving labels. Indeed $D$ permutes the six commuting letters into order $1,4,3,6,2,5$. The first and second blocks of two letters now each have product one. The route $U_i$ takes port eight over all intervening ports. The double exchange in $B_i$ gives port eight path one and both block strands the port-eight label as path. The route back cancels the intervening paths since that label is unchanged. The block's product stays one. The commutator therefore cancels every block path and restores every color. The two copies of the route $D$ cancel on paths as well. The permutation is identity, so insertion and its inverse see the same strand directions on the two sides of the even power. Their oriented writhes cancel. This proves the claimed compatibility with the preferred longitude even for noncommuting moving colors.

## Effect on a noncyclic five-sheet table

Fix the last meridian of $A$ to $a=(12)(34)$ at its fifth port. The [cap table](https://github.com/amcnamara/research-complexity/blob/956d99050bf7caac34831782a8f2c2a006a9749d/branches/unmarked-icosahedral-fillings.md#L27-L39) gives one cyclic table with preferred longitude one and eight surjections with longitude $a$. All eight are conjugate fixing $a$, since their conjugation stabilizers in $S_5$ are trivial and the centralizer of $a$ has order eight. At $P=0$ the moving unknot has constant colors $a$ and they remain constant through $W^{-1}$.

For a representative, take the three pair starts in $A$ to be

```math
(25)(34),\qquad (13)(45),\qquad a.
```

Their adjacent pair tuple closes on the torus word and $V$ takes the two slot colors from $a,a$ to $(14)(23),a$. This finite calculation can be reproduced by [torus.py](torus.py) using $R$ and $R^{-1}(u,v)=(uvu^{-1},u)$ at each printed index. The script also verifies the assertion on every table. Consequently all eight noncyclic tables give distinct commuting colors at the edited power.

For $P\equiv30\bmod60$ these two commuting involutions $b,a$ contribute raw paths $a,b$ respectively. This follows from $x^{-P/2}(ba)^{P/2}$ on strand $x$, and the paths invert to themselves if traversed upwards. The product of the inserted factors transported to a common meridian is that meridian. To see this, start at the passage with label $b$. Let $T$ be the old oriented path between the two visits, so $T^{-1}bT=a$. It lies in $A_5$ and fixes the common fixed letter of $a,b$. Its action on the three nonidentity elements of their Klein four factors through the cyclic quotient of $A_4$ of order three. Since $TaT^{-1}=b$, it follows that $TbT^{-1}=ab$. The inserted factors give $aTbT^{-1}=b$. Thus at any basing the preferred longitude is multiplied by $M$. The even writhe change has no effect. This is the commuting case of [the six-plat path test](../framed-period/sharp.md#the-color-test-and-the-missing-path-test), now applied at the two visits without a restriction on the intervening word.

## Exact difference

At a fixed joining meridian the other $q$ copies have numbers of tuples with even and odd longitude parity equal to $(9^q+(-7)^q)/2$ and $(9^q-(-7)^q)/2$. Indeed each copy contributes one choice of parity zero and eight choices of parity one, independently given the meridian at its join. Changes of basing carry each local meridian to the common meridian. The initial longitude parity includes $A$ as one more such copy. After the edit the contribution of $A$ cancels for every noncyclic choice and stays zero for its cyclic choice. The exterior tables are the same throughout, because the scalar color update returns before $V^{-1}$. Filling requires odd parity.

Each surviving action is transitive and free under simultaneous relabeling, so each class has eight representatives with the specified joining meridian. If $C_5(P)$ denotes the number of connected classes, this gives

```math
C_5(0)=\frac{9^{q+1}-(-7)^{q+1}}{16},
\qquad
C_5(P)=\frac{9(9^q-(-7)^q)}{16},
\qquad
C_5(P)-C_5(0)=-(-7)^q .
```

In particular **odd** $q$ gives strict growth. The small literal replays at $q=0,1,2$ give respectively $1$ to $0$, $2$ to $9$ and $67$ to $18$. They use a six-port unknot with empty $W$. The argument above works for every $W$ of the specified shape.
