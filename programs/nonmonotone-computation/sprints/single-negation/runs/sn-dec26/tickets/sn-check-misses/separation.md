# Audit of the separation used for the price comparison

I checked the [marker construction](https://github.com/amcnamara/research-complexity/blob/27bef279a511d7d6216bec098340791024b7ec40/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-change-language/construction.md#model-and-parameters), [conditional moment estimate](https://github.com/amcnamara/research-complexity/blob/27bef279a511d7d6216bec098340791024b7ec40/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-change-language/moment.md) and [positive circuit bound](https://github.com/amcnamara/research-complexity/blob/27bef279a511d7d6216bec098340791024b7ec40/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-change-language/separator.md) at `27bef279a511d7d6216bec098340791024b7ec40`. This is a hand audit. I give the details to delimit the premises of the two growth assertions. The moment argument below uses a weighted generating function for the number of touches, so it never has to condition on a future collision. No outside hardness estimate is needed.

## Inputs to the comparison

Let $q$ run through sufficiently large primes. Put

```math
r=\lfloor q^{1/5}\rfloor,\qquad h=200r,\qquad
d=(2h+1)r,\qquad L_0=\lfloor q/(2d)\rfloor,\qquad \lambda=q^{3/2}.
```

Take $`2d`$ disjoint groups of $`L_0`$ field points each. A raw label consists of a point and a value in $`\mathbb F_q`$. The inputs mark arbitrary subsets of labels. We can either omit unused points or include them and set them to zero in these tests. There are at most $`q^2`$ raw labels and at least $`q^2/2`$ on the used points for large $q$.

* The positive test $X$ independently chooses one uniformly random label per group.
* The negative test $Y$ places at each used point the value of one uniformly random polynomial of degree less than $d$.

A record is a set of at most $r$ labels on used points with at most one per group. Its probability of being contained in $Y$ is $`q^{-|T|}`$ for record $T$, since evaluation at $d$ distinct points is a bijection on coefficient vectors. Indeed a nonzero polynomial of degree less than $d$ cannot vanish at all $d$ points. The same observation gives independence of new evaluations after conditioning on earlier ones while the total number of distinct points is at most $d$.

**Claim.** If an exact positive binary DAG of at most $`q^{r/40}`$ gates rejects every $Y$, it accepts $X$ with probability at most $`2q^{-r/40}`$. In particular it cannot accept all words that fail to fit any such polynomial. Conditional on the points chosen by $X$, the first $d$ values determine one polynomial and the last $d$ values match it with probability $`q^{-d}`$. If the circuit uses extra untested inputs set them to zero first. The proof concerns this restriction.

## Conditional hitting

Condition on a record $C$ being contained in $Y$. Consider any distribution on nonempty records $T$ in groups outside $C$, satisfying

```math
\Pr[E\subseteq T]\le\lambda^{-|E|}
```

for every label set $E$. We need the conditional probability that **none** of the records in the support hits $Y$ to be at most $`q^{-8r}`$.

Put $`W_T=q^{|T|}{\bf1}_{T\subseteq Y}`$ and $`Z=\mathbb E_T W_T`$ for fixed $Y$. A miss forces $`(Z-1)^{2h}=1`$. Expand the conditional expectation of this even power using $`2h`$ independent draws of $T$. Each tuple together with $C$ involves at most $`(2h+1)r=d`$ points. A tuple with a record sharing no point with any other record contributes zero, by independence and centering.

For other tuples put $`D=\sum_j |T_j|-|\bigcup_j T_j|`$, counting duplicate **labels**. In the expansion of the product of centered terms, each subproduct of the uncentered terms has expectation zero if it demands different values at the same point. Otherwise its expectation is $q$ raised to the number of duplicate labels in that subtuple. Deleting terms cannot increase this number. The absolute value of the full centered expectation for a tuple is therefore at most $`2^{2h}q^D`$.

Read the tuple in either direction. For past union $S$, define a touch to mean that a new record uses any **point** seen in $S$, possibly with a different value. Write $I$ for the past points and $`m_i`$ for the number of distinct old values at point $i$. A new draw has factor $`F=q^{|T\cap S|}`$. Weight a label on these points by $q$ if already in $S$, by one otherwise. On a touch the product of its label weights is bounded by the sum of products over all nonempty subsets, since this includes the full subset. Take expectations using the spread bounds. There is at most one label at each point in a record. Including impossible choices across a group only increases the bound. Thus, for every fixed past,

```math
\begin{aligned}
\mathbb E[F{\bf1}_{\rm touch}\mid S]
&\le\prod_{i\in I}\left(1+\frac{qm_i+q-m_i}{\lambda}\right)-1\\[0pt]
&\le \exp(4hr/\sqrt q)-1\le1600q^{-1/10}=:\delta .
\end{aligned}
```

Here $`|I|\le 2hr`$, $`\sum_i m_i\le 2hr`$ and $`4hr/\sqrt q\le800q^{-1/10}`$. In particular $`0\lt\delta\lt1`$ eventually.

Let $B$ be the number of touches in this order. Without a touch the factor is one. Consequently the conditional mean of $`F\delta^{-{\bf1}_{\rm touch}}`$ is at most two, independent of the past. Multiplying and iterating conditional expectations, using $`\prod F=q^D`$, gives

```math
\mathbb E[q^D\delta^{-B}]\le 2^{2h},\qquad
\mathbb E[q^D{\bf1}_{B\ge h}]\le 2^{2h}\delta^h.
```

Every index of a tuple with no isolated record touches in at least one of the forward and reverse orders. Thus some order has $`B\ge h`$. Accounting for both orders and the centered expansion bounds the miss probability by $`2(16\delta)^h\le 2q^{-h/20}\le q^{-8r}`$ for large primes. This proves the required conditional estimate. The distinction between sharing a point and repeating an exact label is necessary for the zero-expectation step and for the weight bound, respectively.

## Closed families and local errors

Represent a gate by a family of records. Its value at an input is one if the input contains some record. Keep only inclusion-minimal members. Whenever a record $C$ has no subset in the family and the conditional hit probability on $Y$ given $`C\subseteq Y`$ is at least $`1-q^{-8r}`$, insert $C$ and minimize again. Every insertion grows the upward closure strictly. There are at most $`(1+q^2)^r\le q^{3r}`$ possible records, by padding a list of labels to length $r$. The gain on negatives at any insertion is at most $`q^{-8r}`$, even before multiplying by the probability of containing $C$. The resulting closed family therefore gains at most $`q^{-5r}`$ in total negative probability and loses no hits.

For a closed minimal family $`\mathcal F`$ and any set $C$ put

```math
M(C)=\sum_{T\in\mathcal F,\ C\subseteq T}\lambda^{-|T\setminus C|}.
```

I get $`M(C)\le1`$ directly. Take a maximizer with positive value if there is one. It is a record. Draw the extensions $T$ proportionally to their summands. For every $E$ disjoint from $C$ the probability that the remainder contains $E$ is $`\lambda^{-|E|}M(C\cup E)/M(C)\le\lambda^{-|E|}`$. A set meeting $C$ has zero chance of being contained in the remainder. If all extensions are strict, their remainders use only new groups and the conditional estimate forces insertion of $C$. No proper subset of $C$ can already be present by minimality of those extensions. This contradicts closure. So $C$ itself belongs and is its only extension, giving maximum one.

Start input leaves at their singleton, zero at the empty family and one at the family containing the empty record. At OR take a union of families. At AND take the unions $`T\cup W`$ of one record from each child and discard those of size greater than $r$ or having two distinct labels in a group. Minimize and close at every node. Let the closed child families at an AND be $`\mathcal F`$ and $`\mathcal G`$. No independence between them is assumed. For fixed $T$, group the records $W$ by their exact intersection $I$ with $T$. For that group $`|W\setminus T|=|W\setminus I|`$, so their extra weights sum to at most $`M_{\mathcal G}(I)\le1`$. There are at most $`2^r`$ possibilities for $I$. Using $`M_{\mathcal F}(\varnothing)\le1`$ gives

```math
\sum_{T\in\mathcal F,\ W\in\mathcal G}\lambda^{-|T\cup W|}\le2^r.
```

On $X$, simultaneous hits cannot use two distinct labels in a group. A legal union of size $a$ has hit probability $`(L_0q)^{-a}`$. A local loss at AND requires an oversized union. Since $`L_0\ge q/(4d)`$ and $`d\le401q^{2/5}`$, summing over pairs gives a loss bound of

```math
2^r\left(\frac{\lambda}{L_0q}\right)^r
\le \left(\frac{8d}{\sqrt q}\right)^r\le q^{-r/20}
```

eventually. No OR or leaf loses hits. On $Y$ no local gain is possible except at closure.

## From local errors to the whole DAG

Merge identical input and constant leaves. Even with them there are at most $`2q^{r/40}`$ physical nodes eventually. Outside the union of negative gain events, a hit implies a true gate by topological induction. Since the output rejects every $Y$, its final family hits with probability at most $`2q^{r/40-5r}\lt q^{-r}`$. Each single record hits with probability at least $`q^{-r}`$. The output family must be empty.

On $X$ outside the union of local loss events a true gate implies a hit, also by topological induction. Emptiness bounds acceptance by $`2q^{r/40-r/20}=2q^{-r/40}`$ as claimed. No step counts occurrences in an unfolding or assumes that the two children of an AND are distinct.

This establishes the positive separation by an elementary counting argument. It uses the field only for the independence of evaluations on distinct points. All exponents apply for sufficiently large primes. No computation on an individual small field is used to infer a growth rate.
