# Correlated exposure at the square-root scale

Write $`s=\sqrt k`$, $`R=P/k`$ and $`P=\Theta(k^2)`$. The labels are independent fair bits under $U$. Write $`D(A)=-\ln U(A)`$ in nats with infinite deficit at zero mass. As in the question each label is an edge in a simple bipartite graph. Vertices are parts of the two partitions, called stars, of degrees in $`[a s,Bs]`$ for fixed $`a,B\gt0`$. The increasing vector has support size at most $k$ per output and full-cube weight $`c+2|x|`$. Fix one conjunction of its outputs.

Fix also **any partition of the vertices** into classes. It may put both kinds of stars in the same class. Write $`L=L(k)`$ with
```math
1\ll L\le s,\qquad \ln\ln k=o(\ln L).
```
A support cover for a requirement is a list of at most $`Cs`$ stars whose union contains its essential labels. Here $C$ absorbs the constant from the total size bound and the minimum degree. The lists may differ between requirements.

Call a pivotal deletion dispersed if its endpoints are in the same class and it breaks a requirement whose list contains at most $`s/L`$ stars in that class. At a high word the deleted label is present and the conjunction fails after deletion.

**Theorem.** Acceptance with $`\rho P`$ distinct dispersed deletions, for any fixed $`\rho\gt0`$, satisfies
```math
D\ge c_1 R\ln L . \qquad (8)
```
In particular $`L=s^\delta`$ for a fixed $`0\lt\delta\le1`$ gives the full logarithmic order. There is no restriction on the number of classes or their sizes. The proof allows all decisions about *which* pivotal labels to count to depend on the word.

**Certificate version.** It suffices to choose at each high word one list per required position covering zero certificates of the designated deletions assigned to that position. The list and its certificates can change with the word. A zero certificate forces the position low when its listed zeros stay absent. This extension still uses a common list for the counted deletions at each position on each word. If each assigned label lies in just one listed star, even that common-list requirement can be dropped and the proof does not use conservation. No list of stars needs to be communicated to the tests below.

## Remove the double incidences

On every word of the event fix the assignments, lists and certificates before any random marks. A support cover supplies the needed certificates by using all zeros in the broken support after deletion. A certificate at deletion must include the deleted bit because otherwise it would be effective on the original accepted word.

Write $`r_g(x)`$ for the number of present bits that break required output $g$ on deletion. Apply [the deletion estimate (7)](https://github.com/amcnamara/research-complexity/blob/09b86a49884e4ee60cafe6a4fef7c6a65fe08d17/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-deficit/deletions.md) with the divisor $`\sqrt L`$. Acceptance with at least $`\rho P/4`$ distinct labels breaking positions with $`r_g\le k/\sqrt L`$ already has deficit $`\Omega_\rho(R\ln L)`$. Indeed $`\sqrt L/\sqrt{\ln P}\to\infty`$ and the log of this ratio is asymptotic to $`(\ln L)/2`$.

By monotonicity and conservation each deletion changes exactly two positions, so there are at most $`2P\sqrt L/k`$ positions with larger $`r_g`$ at this word. For one such position, let $`m_j`$ be the number of its listed stars in class $j$. Dispersed labels covered at **both** endpoints in its list number at most
```math
\sum_{j:m_j\le s/L}m_j^2\le (s/L) Cs=Ck/L
```
by simplicity. Their total over the large positions is at most $`2CP/\sqrt L=o(P)`$. After discarding the previous event we still have at least $`\rho P/2`$ dispersed pivots each covered at just one endpoint in its assigned list. It suffices by a union bound over the two sides to prove (8) for words with at least $`\rho P/4`$ of them having their listed endpoint on the left. Denote that subfamily by $A$. In the single-coverage version one may start here directly.

## Two levels of marking

Fix $`0\lt\lambda\le 1/(8(C+1))`$. Activate each class independently with probability $`1/L`$. Mark each vertex of an active class independently with probability $`q=\lambda L/s`$ and leave the other vertices unmarked. A vertex has marginal mark probability $`p=\lambda/s`$. Retain just the labels within classes with **both** endpoints marked. All marking is independent of the word. Reveal the other labels, without looking at the retained values.

For a marked left vertex $v$ let $`n_v`$ count its retained incident labels. On these bits test the entire conjunction after setting all **other retained labels** high, keeping the exposed labels as observed. Count the number $`Y_v`$ of pivotal present bits for this test when high, or zero if low. Also set $`Y_v=0`$ if $`n_v>M`$, where
```math
M=16(B+1)L.
```
The experiment specifies all tests and cutoffs without knowing any assigned lists.

At a word in $A$, each of its selected labels has probability $`pq`$ of retention. Conditional on retaining that label, in its own class the other members of its assigned list have marking probability $q$. The other endpoint of the label is absent from the list by single coverage. In other classes the marginal remains $p$. Hence the chance of any additional mark in the assigned list is at most
```math
q s/L+p Cs\le 1/8 .
```
Also conditional on retention, $`\mathbb E n_v\le1+Bs q`$ by simplicity, since the remaining neighbors of $v$ are different vertices. Markov gives $`\Pr(n_v\gt M)\le1/16`$. When neither exception occurs, every retained bit of the deletion certificate has to touch $v$. The test is high and counts this pivot. Summing over distinct labels gives
```math
\mathbb E_{\rm marks}\sum_v Y_v\ge (\rho P/8)pq
=(\rho\lambda^2/8)RL . \qquad (9)
```
Independent marks of probability $`1/s`$ on both sides would only give order $R$ here. Correlating the endpoints preserves the cost of marks in other classes.

## Entropy cost without assuming independent successes

Take $Q$ uniform on $A$. For fixed marks the chain rule bounds $`D(A)`$ below by the expected relative entropy of the retained law from fair bits given the exposure, averaging with the exposed marginal under $Q$. Given the exposure, under the fair reference the marked-left tests use disjoint bits and hence are independent. This uses the maximization of all other retained bits in each test.

For an increasing test on $n$ fair bits the expected count of present pivots when high, zero otherwise, is at most $`\sqrt n`$. Indeed it equals the expectation of the test times the sum of independent input signs, by conditioning on each bit separately, and Cauchy gives the claim. Put $`t=(\ln M)/(2M)`$. For a marked left vertex, $`0\le Y_v\le M`$, and its fair conditional mean is at most $`\sqrt M`$. Thus
```math
\mathbb E_U\exp(tY_v)
\le 1+(\sqrt M-1)\mathbb E_U Y_v/M\le2
```
by the chord bound for the exponential. Multiply over marked left vertices. If their number is $N$, the conditional relative entropy is at least $`t\mathbb E_Q\sum_v Y_v-N\ln2`$, with expectations conditional on the exposure and marks. This follows from nonnegativity of the relative entropy to the law tilted by $`\exp(t\sum_v Y_v)`$.

Average over exposures and marks. We have $`\mathbb E N\le Pp/(as)=O(R)`$ even with arbitrarily dependent marks within a class. By (9)
```math
D(A)\ge t(\rho\lambda^2/8)RL-O(R)=\Omega(R\ln L).
```
The lower order losses of the two unions above do not affect (8). The charge uses expected test count, so no assumption that activated class sizes are concentrated was necessary.

## Adaptive choices

For a list of $`N_0`$ fixed vertex partitions subtract $`\ln N_0`$ from (8) for their union. One may also expose arbitrary labels by an adaptive tree first, including independent randomness in the transcript $T$. Keep the original graph, ignore previously fixed bits in the sampling experiment, use lists for the restricted gates and require $`\rho P`$ **remaining** dispersed pivots. The fair leaf law is uniform. On leaves capable of success its dimension is between $`\rho P`$ and $P$, hence still $`\Theta(k^2)`$. There are no more vertices than before and the same support and slope bounds apply. Thus the result is uniform over leaves, with the original $R$ and changed constants.

For a family $F$ of words let $X$ be uniform on $F$. If a choice $J$ of vertex partition after the transcript succeeds with probability $`\theta`$, then
```math
D(F)+I(X;J\mid T)\ge \theta c_2 R\ln L-\ln2 . \qquad (10)
```
Compare with a fair word, the same tree, and the conditional law of $J$ given $T$ from the first experiment, extended arbitrarily on missing transcripts. The log density ratio splits into the word deficit and the conditional information. In the comparison experiment the success probability is bounded by the leaf estimate. Projecting to the two outcomes gives (10). Choices determined solely by the transcript have zero extra information cost. This does not license adapting to unqueried labels for free.
