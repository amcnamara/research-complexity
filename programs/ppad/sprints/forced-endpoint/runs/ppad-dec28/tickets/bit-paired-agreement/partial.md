# When even the partner bits are only partly forced

The [matching condition](bank.md) can itself use a colour circuit. Here is a sufficient condition with unknown error locations, separate inner graphs and no assumption relating the replies on mixed inputs. It addresses the case in which a small pair predicate is available but its mates are unspecified.

## Partial information at each end

Fix a matching $B$ with a polynomial-size test on the old print and two endpoint names. It has $u$ unmatched answers. Use $\ell$ bits for a partner, including any tags. Choose a rational $0\lt\gamma\le1/2$ with polynomially bounded reciprocal and a polynomial-length encoding. Take $q=2^h$ with $h$ the least positive integer such that, for $k=\lceil\ell/h\rceil$,

```math
q\ge 64\max(1,k)/\gamma^2 .
```

Thus $q$ is polynomial in $\ell+1/\gamma$ by trying a power of two above $64\ell/\gamma^2$. In a fixed binary basis pad the partner word to $kh$ bits as the $k$ coefficients of a polynomial over the field of order $q$. At every field point apply all $q$ binary linear forms to the value. The resulting binary codeword has $J=q^2$ positions. Each position can be computed at polynomial cost.

A fixed circuit per width, given the print and a local endpoint $v$, prepares $J$ locality-two prints of width $H$. The price $b$ includes these complete prints, the pair test and all other helper parameters, including any production from the original input. No partner or successful coordinate is supplied. For a matched vertex call the presentation **adequate** when at least a $1/2+\gamma$ fraction of positions are each source-valid, have at most $L_0$ physical answers, and have every answer coloured by the corresponding code bit of its unique mate. The graphs may differ at every position. Elsewhere there is no requirement. Let $f$ bound the number of matched **pairs** with at least one inadequate end on each input. There is no requirement at unmatched vertices.

**Consequence.** If $u+2f\le R\le C\log_2(m+1)$ for a fixed $C$ on every row of the domain, the [size comparison](transfer.md) holds with outer cap $R$ and helper size at most

```math
h_{\rm map}=
 O\big(J F_2(H,L_0)\big)
 +\big(N_K(m)+b+N_2(H)+\ell+1/\gamma\big)^{O_K(1)} .
\qquad (4)
```

In particular, polynomial separators on all counts imply polynomial choice on this domain when the other prices and widths are polynomial. The actual old and inner counts may both be superlogarithmic. One may use a polynomial menu of these constructions when one set is good per row.

**Proof.** Use an arbitrary eligible separator on the $J$ prints at $v$. At an adequate vertex the reply string agrees with the true codeword on at least a $1/2+\gamma$ fraction, even if every other reply is wrong. For two distinct names the normalized inner product of sign vectors is at most $\delta=(k-1)/q$. Distinct polynomials coincide at most $k-1$ times and different symbols have orthogonal sign vectors. At correlation at least $\gamma$ with any received string the number $z$ of such words satisfies

```math
z^2\gamma^2\le z+z(z-1)\delta,\qquad z\le2/\gamma^2.
```

This is Cauchy–Schwarz against their sum. The true correlation is at least $2\gamma$. Use the [binary list theorem](https://people.csail.mit.edu/madhu/papers/2000/concat-conf.pdf#page=5), Theorem 8 with no erasures. The threshold at correlation $\gamma$ has $\sqrt{\delta}\le\gamma/8$, so the error bound has growing slack as $q$ grows. Bounded exceptional parameters cost finite tables. The [parent bit-cost argument](../bit-growing-choice/transfer.md#standard-list-theorem-and-its-cost) covers this full evaluation and all linear forms. Arithmetic, extracting the coefficient words, filtering by padding and correlation, and checking the proposed pairs are charged in (4). The unique passing mate must appear at an adequate end. Use a disabled proposal when no candidate passes. The pair test prevents any other edge, even at an inadequate end.

Use only reciprocal, role-correct proposals. Every pair with both ends adequate is now spliced. At most $u+2f$ original answers survive. The resulting map uses just a constant number of copies of the displayed local circuits for each graph proposal. The $J$ inner circuit copies are part of a template on a variable vertex. They are **inside the description being compiled**. There is no separate circuit copy for every vertex of an exponentially large graph. The outer printer must generate every bit of this template, including wiring the chosen inner separator DAGs. For polynomial inner price this takes polynomial size.

In (2) take $L=R$ and width at least the compiler threshold $O_{K,C}(m+h_{\rm map})$. Thus the separator used outside may be at a much larger width than $H$. The two numerical cap conditions are separate. An inner cap needs to cover the good coordinates in the fraction above. The outer cap must cover the surviving answers of a good set. Mixed replies are never assumed to encode a consistent word.

The same proof applies to the fixed enlargement if each permitted lost pair has **both** projections valid or one separately guarantees valid projections of all survivors. For example, require every matched end adequate and require that the unmatched labels project correctly. Without this proviso the loss of one auxiliary pair could leave a false witness. Conversely a polynomial joint choice circuit can give exact inner displays for the [single reassignment](bank.md#covering-all-old-endpoints) by computing the mate and printing a constant single edge with the designated bit. This direction charges the entire original choice circuit.

## Can pair tests alone supply the fraction?

Consider the [hidden transpositions](verification.md#a-failed-route-allowing-mistakes-and-a-menu). Even allowing separate graphs for every bit, a pair-query compiler cannot in general provide this much forced agreement cheaply. For every position of one designated sink assume deterministic setup and proposal probes as there, at most $D$ guesses for a source-failure or endpoint transcript including any output decoding. The graphs and positions are individually specified from the matching and public input. There is no adaptive access to earlier separator replies in this test. Code, length and name conventions are fixed independently of the hidden indices.

Hold all other indices fixed and blank the mark in this block. For each coordinate use a failed-source certificate or one certified endpoint as in (3). Write the endpoint colour, or a default bit on failure. Together these outcomes form a single word $y$. For each coordinate on all but at most $D$ values of the hidden index the transcript replays. At such a value a coordinate counted towards adequate agreement must equal $y$ there. In particular a failed-source transcript cannot replay on a good coordinate.

The sum over possible indices of the numbers of disrupted coordinates is at most $JD$. At most $2D/\gamma$ indices can have more than $J\gamma/2$ disruptions. For every other adequate index the corresponding codeword agrees with $y$ on a fraction at least $1/2+\gamma/2$, hence has correlation at least $\gamma$. Distinct indices give distinct partner names. The list bound above proves that **at most**

```math
2D/\gamma+2/\gamma^2
\qquad (5)
```

indices can make the designated end adequate. In the averaging of (3) replace $D+1$ by (5). A polynomial menu with polynomial probe budgets and inverse-polynomial margin must still leave many designated ends inadequate on one common vector. Inadequacy need not force an actual error. This excludes a proof of the hypothesis through the stated interface, leaving the possibility of reading the full verifier or exploiting a different matching open.
