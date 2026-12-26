# A small circuit for a tournament witness

**SHARE · reuse · candidate.** Use $`n\ge3`$ vertices and $`N=\binom n2`$ independent input bits. For $`i\lt j`$ take $`x_{ij}=1`$ when $j$ beats $i$. A permitted answer is one vertex beating everyone else, or one **oriented** directed triangle. Each unordered triple gives two possible triangle labels. The assignment is an arbitrary tournament. There is no promise, advice input, randomness or error.

There is an exact selector with $`\Theta(n^2)`$ gates returning the answer in binary and $`\Theta(n^3)`$ gates if one indicator for each possible answer is required. Both bounds are optimal for their output conventions. The same one-hot selector admits three useful implementations.

* A shared DAG attains the cubic bound even with exactly $`\lceil\log_2(N+1)\rceil`$ NOTs. This many NOTs are necessary for this **particular** one-hot map, irrespective of size.
* A forest of formulas uses $`O(n^5)`$ gates with no sharing between gates. Each answer formula reads each data bit at most once.
* Each indicator has a width-three ordered branching program which reads the data just once, with the same variable order for all the programs. These are separate programs for the indicators.

Use nonuniform DAGs with binary AND and OR, unary NOT, free wires, constants and fan-out. Count each gate once, including input complements. The constructions below can also be printed deterministically in polynomial time. Count logic only, with no charge for the names of the outputs. Specifying a binary answer means a fixed ordinary encoding with distinct codes for distinct labels and no access to the data by the decoder.

## Finding the answer

Use these three choices in sequence.

1. Let $`P_t=\bigwedge_{a\lt t}x_{at}`$, with $`P_1=1`$. Take $j$ largest with $`P_j=1`$.
2. If no $`h\gt j`$ beats $j$, return winner $j$. Otherwise let $h$ be the least such index.
3. Let $`k\lt h`$ be the least index beating $h$. Return $`h\to j\to k\to h`$.

Indeed $`P_h=0`$ and $h$ beats $j$, so $k$ exists and differs from $j$. If $`k\lt j`$, use $`P_j`$. If $`j\lt k\lt h`$, use minimality of $h$. In either case $j$ beats $k$. The largest label of the triangle is $h$, and its outgoing edge within the triangle identifies $j$ uniquely. Thus indexing the answer by this triple introduces no duplicate labels.

Write

```math
\begin{aligned}
J_j&=P_j\land\bigwedge_{t\gt j}\neg P_t,\\[0pt]
U_{jh}&=x_{jh}\land\bigwedge_{j\lt t\lt h}\neg x_{jt},\qquad
V_{kh}=\neg x_{kh}\land\bigwedge_{a\lt k}x_{ah}.
\end{aligned}
```

The one-hot triangle bit is $`J_j U_{jh}V_{kh}`$. The winner bit at $j$ is its full star. For the binary version form $`H_h=\bigvee_{j\lt h}(J_j U_{jh})`$ and $`D_k=\bigvee_{h\gt k}(H_h V_{kh})`$. Return the three indices from $`J,H,D`$, using zero for each missing index. The last two fields are both zero exactly in the winner case. The three lists each have at most one set bit. For each binary digit OR the positions having that digit set. Encoding costs $`O(n\log(n+1))`$.

## Gate, output and copy costs

One pass over the columns of the triangular array gives all prefix conjunctions needed by $`P,V`$. One pass over rows of opposite literals gives those for $U$ and the winner tests. A suffix conjunction on $`\neg P_t`$ gives all $J$. Every table together with the ORs for $`H,D`$ costs $`O(n^2)`$ in total, including all complements. Outputting the triple indicators instead adds two ANDs per triangle. Every data bit is essential to any selector. Put its endpoints first in a transitive order and exchange those two. The unique winner changes and no other edge changes. If a binary DAG has $K$ gates and $b$ output wires then $`N\le 2K+b`$ by counting uses of distinct source bits. Also all $`n+2\binom n3`$ indicators are distinct. A transitive order realizes each winner alone. Put any specified directed triangle above a transitive tail to realize just that triangle. No indicator can be constant or a data wire, since asserting the indicator forces at least two comparisons. This proves both lower bounds.

Count separately the size obtained by **unfolding** the one-hot DAG just described, using the ordinary prefix and suffix implementation with single input NOTs. Each triangle unfolds to $`O(n^2)`$ gates, since its copy of $`J_j`$ uses one conjunction per later column, and the other two tests cost $`O(n)`$. A constant fraction of all triples have $j$ in the first third of the labels and $h$ in the last third. Each such expansion already contains $`\Omega(n^2)`$ gates from $`J_j`$. Hence this unfolding has $`\Theta(n^5)`$ gates. This counts repeated occurrences before Boolean simplification. Even paying for all of them gives a polynomial.

A separate simplification makes the role of repetition precise. For the indicated triangle define the cube $`C_{jhk}`$ by forcing $`P_j`$, the wins of $j$ over all $`j\lt t\lt h`$, the win of $h$ over $j$, the win of $k$ over $h$ and the wins of $h$ over $`a\lt k`$. Remove the possible duplicate win over $j$. Its forced comparisons include all three edges. This cube forces $`P_t=0`$ when $`j\lt t\lt h`$ and also when $`t=h`$. Therefore the selector bit is exactly

```math
F_{jhk}=C_{jhk}\prod_{t=h+1}^n(1-P_t). \qquad (1)
```

The cube only uses comparisons through column $h$. Later columns are pairwise disjoint. Equation (1) is a read-once formula for this indicator, with even its input negations charged. Balancing its conjunctions gives logarithmic depth. The star indicators are already conjunctions. The flag for each answer is computed by a separate formula, so an input can occur across **different** flags. In the corresponding branching program scan by increasing larger endpoint and then by increasing smaller endpoint. Reject forever on a failed cube literal. In each later column remember just whether a zero has been seen, rejecting permanently if none was seen at its end. Including rejection this needs only three states per position. The program size per flag is $`O(N)`$.

## Exact shared inversion cost of this map

Start from all zeros. Flip once each $`x_{it}`$, by increasing $i$ and, for that $i$, decreasing $t$ from $n$ to $`i+1`$. Before row $i$ starts, $i$ is the winner. Immediately after the flip at $`t\gt i+1`$, the choices are $`(j,h,k)=(i,t,i+1)`$. Every vertex above $`i+1`$ still loses to $`i+1`$ and all vertices smaller than $i$ lose to $t$. At $`t=i+1`$ the new winner is $`i+1`$. Consequently each of the $N$ steps changes the one-hot output and some answer bit falls.

With $q$ NOTs, record their inputs in topological order, earliest most significant. This word never decreases on an increasing chain. At the first difference the earlier complemented signals are unchanged, so the new input can only rise. At equal words the outputs are increasing between the two data. There are at most $`2^q-1`$ steps with any fall. This is the necessity argument of [Markov for systems](https://doi.org/10.1145/320941.320945). Here it forces $`q\ge\lceil\log_2(N+1)\rceil`$. It gives no such conclusion for a different choice at multiply violated inputs. The winner steps alone do force $`q\ge\lceil\log_2 n\rceil`$ for every exact one-hot selector by restricting to the $n$ transitive inputs at whole-row boundaries including the start.

For sufficiency use [Fischer's simultaneous inversion](https://doi.org/10.1007/3-540-07407-4_9). For explicit accounting sort the $N$ bits using a [Batcher network](https://doi.org/10.1145/1468075.1468121), padding with zeros to a power of two. This gives every weight threshold in $`O(N\log^2(N+1))`$ positive gates. Bisect the $`N+1`$ possible weights using a complete tree padded to the next power of two. At each level OR the split comparisons gated by their node flags. Complement only this one signal and use both polarities to split all flags. Starting with a true root, exactly one flag remains active at each level. From the resulting flags form all complementary thresholds by prefix ORs. All these steps cost $`O(N)`$ gates and exactly the stated number of NOTs.

Undo each comparator in reverse order. For inputs $`x,y`$ and outputs $`l=x\land y`$, $`u=x\lor y`$, use $`\neg x=\neg u\lor(y\land\neg l)`$ and its symmetric counterpart for $`\neg y`$. The original wires remain available. This costs a constant number of positive gates per comparator. Use these input complements and dual AND and OR gates to supply both signs of each subsequent wire with at most twice the original gate count, exchanging signs at NOTs. The overall one-hot size remains $`\Theta(n^3)`$. The binary version at this NOT cap costs $`O(N\log^2(N+1))`$. Its exact minimum NOT count is not asserted.
