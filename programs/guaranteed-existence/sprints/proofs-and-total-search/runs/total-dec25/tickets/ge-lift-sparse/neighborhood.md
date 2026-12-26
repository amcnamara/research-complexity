# A local obstruction to thinning the matching graphs

Use the [dense control, (1)–(4)](../ge-lift-allfields/balances.md) and its [moment test (7)](../ge-lift-allfields/moments.md) at `2aa4f071a95e742e8a90e30a2b561fbb9d88e469`. Let $`N=2^r`$, $m=Nr$, $D=N/4$ and $`\delta=2^{1-m}`$. In block I delete arbitrary edges and shorten the prefix lists accordingly. Preserve the permanent left sites, the two copies of each right layer sharing their activity, and each integer test

```math
 g_j=s_j-s_{j-1}-e_j,\qquad s_0=0,\qquad s_a=f_v
```

at a site $v$ of degree $a$ with activity $`f_v`$. A single label covers all the cases $`g_j\ne0`$. Require positive degree, or allow an isolated site with its own failure label when active.

## Fix the neighboring flags first

Take a permanent left site in graph $`0\le i\le m-2`$. Its neighbors use $h$ **distinct** flags in the next layer, counting a flag once even if both copies occur. Set all these flags to zero. Write $P$ for the indicator of this partial assignment, the product of the $h$ complementary literals. Even two edges to different copies of a single flag give just one restriction. The site needs a selected edge, while a selected edge forces trouble at its opposite site.

Suppose $Q$ agrees on these flags through degree $h$ with the dense layer prescription, where $`c=N+2^{-(i+1)}`$. The value of a squarefree product of $j$ flags is $`(c)_{\underline j}/(2N)_{\underline j}`$ with falling factorials. For $`h\le D`$ this forces

```math
 Q(P)=\prod_{j=0}^{h-1}\frac{2N-c-j}{2N-j}\ge 4^{-h}.
\qquad (1)
```

Indeed, expanding the complements gives the displayed product for integer counts from zero through $2N$ by sampling without replacement. Both expressions are polynomials of degree at most $h$ in $c$, so agree identically. Each numerator is at least $N/2$ in range. For instance, with one flag forced off the value is $`1-c/(2N)`$, even if this disables two different right sites.

For a matching ansatz in which an edge times the complementary activity at its end vanishes against all remaining literals, every incident edge times $P$ has value zero. The sum of the left gate errors times $P$ then has value $Q(P)$ by telescoping. Exact conditional matching already fails at degree $h+1$.

## Arbitrary signed edge and prefix moments

The following test removes the assumption on edge moments. Suppose only that $Q$ is a linear functional on Boolean polynomials through degree $D$, and for each gate failure indicator $b$ and logical Walsh character $`\chi_T`$ it satisfies

```math
 |Q(b\chi_T)|\le 8N^{2(|T|+3)}\delta\qquad (|T|+3\le D).
\qquad (2)
```

Let $`q=2\lceil\log_2(4N)\rceil+4`$. If $`h+q+3\le D`$, then necessarily

```math
 |Q(P)|\le 2^q\,8N^{2(h+q+3)}\delta \lt 4^{-h}.
\qquad (3)
```

To prove this, work inside $P$. At the left site find a consecutive zero-to-one change of prefix by bisecting the list between the two boundaries. Query a midpoint and retain a half with the same two boundary values. No monotonicity is needed. At most $`\lceil\log_2(4N)\rceil`$ queries suffice since both sides of each graph have at most $4N$ sites. Read the edge at that change. A zero proves a failure there.

For a one, consider its incidence $j$ at the opposite site. If $`s_j=0`$, its own update fails for either value of $`s_{j-1}`$. If $`s_j=1`$, bisect between that one and the terminal zero to find a consecutive one-to-zero change. That gate fails for either edge value. Read any remaining bit at the failing gate if desired. This fits $q$ additional queries. The isolated case needs none.

The leaves partition $P$ into at most $`2^q`$ partial assignments. Each nonempty leaf has indicator $I$ on at most $h+q$ bits and a single failure $b$ with $I=Ib$ on the Boolean cube. The Walsh coefficients of a consistent conjunction of literals have absolute sum one. Thus applying (2) to $Ib$ and summing the resulting bounds proves the weak inequality in (3). For the strict inequality, $`\delta=2N^{-N}`$, $`2(h+q+3)\le N/2`$ and $`q+2h\le N/2`$, so the ratio to $`4^{-h}`$ is at most $`16(2/N)^{N/2}\lt1`$ for $`N\ge32`$. This proof applies even without positivity on any polynomial.

## Cost and scope

Combining (1) and (3) forces **every** such permanent site to see at least $D-q-2$ distinct flags. With $N$ permanent sites in each of $m-1$ graphs this requires at least

```math
 (m-1)N\max(0,D-q-2)=\Omega(mN^2)
```

edges asymptotically. The argument works also with a different activity law wherever the lower bound in (1) survives. With the control's separate $40r$ binary Index reads per edge alone, the physical length is at least $`\Omega(mN^2r)`$. The multiplicity protocol using $`2^i`$ copies still costs $`m+O(\log N)`$ for thinned graphs of positive degree. At this degree and depth the directed exponent therefore stays at most one third up to logarithms within this class.

The [finite check](holes.py) enumerates seven row and target degree pairs, including every choice of the row edge's port at each opposite site and every assignment of internal prefixes and free incident edges there. It checks that the reads determine a valid label and that each leaf contains the claimed number of completions. The $(4,2)$ case spans 524,288 assignments, with at most 16 leaves and depth five per placement of the ports. Exact inclusion-exclusion checks at $`5\le r\le8`$ include the first, second and last variable target layers. At $N=256$ the bound requires at least 38 distinct neighboring flags. At $N=32$ and $64$ this numerical bound is vacuous.

The calculation does not exclude activity laws suppressing all such holes, a different test or an encoding with shared inputs. In particular, (3) constrains the logical neighborhoods used by the moment proof. It places no requirement of independence on the physical tables used to read the logical bits.
