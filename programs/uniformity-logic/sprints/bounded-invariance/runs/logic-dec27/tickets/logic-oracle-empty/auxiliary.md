# Why an empty auxiliary machine does not give the stronger clock

The [separation](empty.md) still holds when a caller can build the natural auxiliary machine for each requested horizon. In fact one can force expensive calls on auxiliaries that **really are globally empty**, even when the description contains only linearly many bits in the original code and the binary horizon.

## A general test for substitutions

Fix the oracle from the theorem. Suppose a deterministic reduction decides through-acceptance using the same membership oracle and a service that answers exact through-acceptance questions. The service returns just the decision bit. Suppose the reduction spends at most $`b(M,n)^{a(M)}`$ steps of its own including writing every service input, for a total computable $a$. Assume that on a negative input **all** service questions on the correct path concern globally empty sources. Calls may be adaptive.

Take any deterministic implementation $J$ of this service correct on all pairs, and any total computable $h$. For infinitely many distinct sources $C$ with finite first time $t$, at **every** negative horizon $`t-w\le n\lt t`$ from the theorem for the composite below, some such empty call actually takes more than $`b(C,n)^{h(C)}`$ steps.

Indeed, substitute $J$ for the service, with separate simulation tapes, charging all calls to the common membership oracle. This gives one correct inspector $I$. If each service call costs at most $`b(M,n)^{h(M)}`$ on a given input, the total simulated cost on it is bounded by $`b(M,n)^{f(M)}`$ for a total computable $f$, for example $`f=c(1+a+h)`$ with a sufficiently large fixed integer $c$. The number of calls is bounded by the caller's time, and fixed universal simulation introduces only fixed polynomial overhead. Apply the theorem to $I,f$. On each specified negative input the time inequality forces a slow call. The premise makes it a globally empty one.

In particular if $J$ has the promised clock on empty machines, the lengths of the auxiliary descriptions in such a reduction **cannot** be bounded by any computable function of $M$ alone. Otherwise take the finite maximum of the service exponents over all codes up to that length. Each written unary horizon and description has size at most the caller's time. Combining the bounds gives the forbidden computable choice of $h(M)$. Allowing the source to change with $n$ is consequential even when the number of questions is one.

## One short auxiliary, with explicit accounting

Use explicit transition lists with binary state names of width $`\lceil\log_2(S+1)\rceil`$ for $S$ states, a fixed tape alphabet and the number of tapes in unary. Only the following length comparisons use this particular encoding. Choose it from the start when constructing the oracle.

Given $M,n$, make a blank source $`F_{M,n}`$ simulating $M$ only through time $n$, including the initial configuration. It halts without acceptance on any branch that has not accepted by then. There is an absolute integer $a$ such that its code is produced and all branches finish by the computable bound $`u=b(M,n)^a`$. Hence

```math
t_M\gt n
\quad\Longleftrightarrow\quad
F_{M,n}\ \text{is globally empty}
\quad\Longleftrightarrow\quad
t_{F_{M,n}}\gt u .
```

We can require its description length to satisfy

```math
L=|F_{M,n}|=\Theta\bigl(1+|M|+\log_2(n+2)\bigr).
```

Here is the coding detail to account for binary state names. Use a framed bit string of length $s$ containing $M$ and the binary expansion of $n$, with $`s=\Theta(1+|M|+\log_2(n+2))`$. For example precede each field with its length in unary and a zero. Let $`b_0=\max(1,\lfloor(\log_2 s)/2\rfloor)`$ and split the string into $`N=\lceil s/b_0\rceil`$ blocks of $`b_0`$ bits, padding the last on the right. A deterministic initializer writes these bits on an ordinary work tape.

* A counter tape holds a left sentinel and $j$ ones. Scan the ones from the left in a chain of states numbered zero through $N$. The blank following the ones is encountered in state $j$.
* For $j\lt N$, append one to the counter and use the transition's destination to name the printer for block $j$. There is one printer state per binary string of length at most $`b_0`$. A nonempty state emits the first bit on the output work tape, advances that head and enters the state for the remaining suffix. The empty state starts the rewind of the counter head to the sentinel. Repeat the scan.
* At $j=N$, rewind the output and enter a fixed interpreter. The framing makes trailing zeros harmless. Each tape can use its own left sentinel.

The initializer uses $`\Theta(N+2^{b_0})`$ states with a constant number of transitions each, so its explicit list uses $`\Theta(s)`$ bits, including destinations. Time is $`O(N^2+s+1)`$. This use of transition destinations is related to [introspective encoding, Aaronson, Lemma 17](https://www.scottaaronson.com/papers/bb.pdf#page=16), credited there to [Ben-Amram and Petersen](https://doi.org/10.1007/s00224-001-1052-0). The simple multitape construction here supplies its own time and size estimates.

The fixed interpreter stores the simulated tapes on work tapes, selects legal transitions nondeterministically, counts simulated steps, copies each query to the common oracle, and follows the selected reply with the simulated query tape cleared. There are at most $n$ steps, at most linearly many simulated tapes in the source size and no more than $n+1$ visited positions per tape. Scanning explicit configurations and the transition list at each step therefore fits a fixed polynomial. These operations and the initializer justify the choice of $a$ without an advice string.

## How costly must the empty calls be?

For any correct $J$, compile the auxiliary, write unary $u$, and return $`J(F_{M,n},1^u)`$. This chooses the same acceptance sign for both decisions. Let $`\tau`$ be the actual time of this call and choose a fixed simulation with total time at most $`(b(M,n)+\tau)^c`$ for an absolute $c$ depending on $J$.

Apply the construction of [the lower bound](empty.md#diagonal-stages) to this composite and $`f(M)=|M|+1`$. The construction gives infinitely many distinct $C$ and, for **every** $`t-w\le n\lt t`$ on the selected source, the stronger inequalities

```math
(b(C,n)+\tau)^c\gt T=2^{(\log_2 m)^2},
\qquad m\le n\lt 2m,
\qquad \log_2 m\ge 2(|C|+2).
```

Thus $`L=\Theta(\log_2 n)`$, $`b(C,n)=O(n)`$ and $`u=n^{O(1)}`$ on these inputs. Taking roots and subtracting the linear term gives

```math
\tau\ge 2^{\Omega((\log_2 n)^2)}=2^{\Omega(L^2)}.
```

All these auxiliary sources are empty, and $L$ grows without bound. For this encoding, an empty-source clock $`g(L)(u+2+L)^p`$ with a fixed degree $p$ must therefore have $`g(L)\ge 2^{\Omega(L^2)}`$ at infinitely many lengths. An exponent-only clock requires exponents at least linear in $L$ on the displayed auxiliaries. These conclusions concern the size of the **new** descriptions.

## A sufficient additional hypothesis

At any oracle with this encoding, if a correct inspector instead has an empty-source bound $`2^{O(L+1)}(u+2+L)^{O(1)}`$, then there is a fixed-degree inspector for all pairs with computable setup. On the single compiled call this promise costs at most $`2^{c(|M|+1)}b(M,n)^c`$ for a suitable fixed integer $c$. Simulate up to that cap. On termination return the decision. On timeout return acceptance, since a negative input would have produced a globally empty auxiliary and terminated. Computing and enforcing the cap costs at most fixed polynomial overhead. This gives a sufficient condition for conversion. The estimates leave a gap between the sufficient setup and the obstruction at the constructed oracle.
