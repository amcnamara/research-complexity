# When every total reduction is easy and a total separator still fails

[Alternative obligation](../../../../../../OBLIGATIONS.md) · [Board and five-face construction](data.md#test-two-knowing-the-exact-count)

Write $`\Pi`$ for the printed decision with $`F=5`$, $`d\in\{-1,2\}`$, $`t=2`$, $`R=0`$ and one supplied positive full face. Allow at most three ports per box, counting the exterior. Box side can be exponential. The given face is an input. The answer must be correct for every permitted choice of that face.

1. For each total language with a polynomial-time map landing in $`\Pi`$ on **every** input, the language belongs to $`\mathrm{UP}\cap\mathrm{coUP}`$. The converse holds. Guessing the five sorted addresses gives a gap equal to the answer on $`\Pi`$ itself.
2. Relative to one total Boolean oracle $A$, the total languages reducible in this way are **exactly** $`\mathrm P^A`$. Yet **no total** $`\mathrm{AWPP}^A`$ **language separates** the yes and no instances of $`\Pi^A`$.
3. A total $`\mathrm{PP}^A`$ separator exists for every $A$, by strict positivity of the difference of the two right face counts.

Item 2 is a relativized deduction. It refutes exchanging these quantifiers by a relativizing argument. It leaves existence of an ordinary total SPP separator open. A total separator must be in its language class on **all strings**, including prints violating the count or sign promise. Its values on such strings may be freely chosen subject to that requirement.

## The same print with different oracle answers

Allow the label circuit to have ordinary oracle gates. Print all input pins in order and charge for them. The reduction, the verifier and any proposed separator may query the same total oracle, with query length charged. These are printed circuits with oracle gates. No succinct simulation of an arbitrary oracle by plain binary gates is assumed.

For width $`n\ge1`$, use the [two-slot construction](data.md#test-two-knowing-the-exact-count) with word $`x\in\{0,1\}^n`$ active just when the bit at $`1^n0x`$ is one. Tag by the first bit of $x$. A fixed one-bit prefix can select the oracle component. There are $`2^n`$ independent bits in this block. The print $`I_n`$ includes the same known positive face, width and gate description for **every** block filling. Its length is $`O(n\log(n+2))`$. A single marked word gives the promised five faces and the first bit of that word as the answer. Zero marks give one face and at least two marks give at least nine.

The sorted-list argument works unchanged with oracle gates. On a promised input the number of sorted lists voting yes is zero or one, hence gives the desired gap. It can exceed one off the promise. After composition with any total reduction as above the gap is Boolean everywhere. For the converse unroll both oracle verifiers with the input fixed, using one accepting word per accepting path including canonical padding. Variable query lengths can be handled by a separate gate for each possible length and a selector. This costs only polynomial overhead. Thus item 1 relativizes. In particular its preimages lie in $`\mathrm{SPP}^A`$.

## A direct obstruction for SPP

Fix the print $`I_n`$, and all oracle bits outside its block. A clocked gap machine taking at most $T$ steps per path has a real polynomial of degree at most $T$ in the block bits as its gap. Expand each accepting or rejecting transcript with coefficient $`+1`$ or $`-1`$, multiplying its queried bits or their complements according to the recorded answers. The transcript fixes even adaptive addresses. Sum and multilinearize on the Boolean cube.

Suppose this polynomial is Boolean on the entire block cube and correct at every singleton. On the blank block it has some Boolean value. All $`2^{n-1}`$ singletons of the opposite tag disagree with that value. Fix the other half of the block to zero and complement the output if necessary. This gives a Boolean function vanishing at zero and equal to one at every singleton. [Nisan and Szegedy, Lemma 3.5, p. 308](https://web.vu.lt/mif/s.jukna/boolean/Nisan-Szegedy.pdf#page=8) imply

```math
T\ \ge\ \sqrt{2^{n-1}/2}=2^{(n-2)/2}.
```

Enumerate polynomially clocked gap machines. At each stage choose a fresh $n$ beyond all previously fixed lengths and large enough that this lower bound exceeds the clock on $`I_n`$. Set unspecified bits outside the block to zero through the maximum possible query length. Some filling gives either a wrong answer at a singleton or a non-Boolean gap on this print. Freeze that block and those other answers. Complete unset bits by zero at the end. The resulting oracle defeats every total SPP separator. The non-Boolean case suffices even on an invalid print. A promise-only gap machine is allowed to fail exactly that test.

## A stronger conclusion from an earlier collapse

For item 2 use a different construction. Let $B$ be a PSPACE-complete language and $G$ Cohen generic relative to $B$. Form $`A=B\oplus G`$, using prefix zero for $B$ and one for $G$. By [Fenner, Fortnow, Kurtz and Li, Theorem 6.18(2) and the following paragraph, pp. 33–34](https://lance.fortnow.com/papers/files/obt.pdf#page=33), the theorem applies relative to $B$, where polynomial time equals polynomial space. Thus

```math
\mathrm P^A=\mathrm{SPP}^A=\mathrm{AWPP}^A.
```

For the exact genericity convention see [Miloschewsky, Podder and Rudolph, v1, Definitions 2.16–2.17, Lemma 2.18 and Theorem 2.19, pp. 7–8](https://arxiv.org/pdf/2609.07945v1#page=7). Their [§4, pp. 12–15](https://arxiv.org/pdf/2609.07945v1#page=12) already uses a generic collapse to distinguish language and promise behaviour. The following application uses the single marked word only.

Fix a deterministic polynomially clocked oracle machine. Consider finite partial assignments to $G$ which fix some entire singleton block and fix the machine's computation on the corresponding $`I_n`$ to a wrong answer, with $B$ available. This set is arithmetically definable relative to $B$. Its test quantifies over an integer width, finite strings and a finite computation, requiring every queried bit of $G$ to be specified. It is closed under extension.

It is dense. From any finite assignment choose a disjoint fresh block so large that the clock allows fewer than $`2^{n-1}`$ queries. Run on $`I_n`$ answering new $G$ queries by zero. Preserve these answers and plant a single one at an unqueried word of the opposite tag from the output. Fix the rest of the block to zero. This finite extension preserves the whole transcript and forces a promised error. Genericity meets this dense set for every machine. There is no total $`\mathrm P^A`$ separator, hence no total $`\mathrm{AWPP}^A`$ separator. Meanwhile every total preimage is in $`\mathrm P^A`$ by item 1 and the collapse. Both answers have constant valid examples, so every $`\mathrm P^A`$ language also maps into the promise.

The failure of separation passes to any larger promise containing these prints with the same answers, including merely bounded net charge or a growing cap on actual faces. It also passes when the supplied face is dropped, by ignoring that field. In the bounded-net case the total preimages still collapse to $`\mathrm P^A`$ by the [bounded-gap argument](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/maps.md#a-restriction-on-the-count). The binomial counting closure used there relativizes, since lists of distinct accepting or rejecting paths can still be checked with $A$. This particular construction uses three ports and long sides. The [separate path argument](paths.md) treats two ports and polynomial sides under an additional layout premise.

[Inventory.lean](Inventory.lean) checks the blank-versus-singletons observation and the finite list criterion. Both oracle arguments, the degree application and the use of the published generic collapse are hand arguments.
