import Std

namespace AllVotes

/-- The first two moments of the number of marked sites in closed
one-balls, after removing the contribution at the marks themselves.
The sum of twice the marked valence and the distance-two count is t. -/
theorem density (n a b c t : Nat)
    (pairBounds : t ≤ 4*a + 3*b + 5*c)
    (injection : c ≤ b)
    (moments : 12*(a+b+c) + a + c ≤ 4*n + t) :
    17*(a+b+c) ≤ 8*n := by omega

/-- Above the layer threshold, m is the sum of orders of the large
components, w their negative votes, and k the number of exceptional
degree-two sites. The other live components have nonnegative scores. -/
theorem componentSum (m w k r : Nat)
    (packing : 17*r ≤ 8*m)
    (localization : w ≤ r + 31*k)
    (balanced : m ≤ 2*w + 2) :
    m ≤ 17*(2+62*k) := by omega

/-- A near-balance on a single component forces the sharp sign
for the alternative with a bounded number of degree-two sites. -/
theorem single (n w k r : Nat)
    (packing : 17*r ≤ 8*n)
    (localization : w ≤ r + 31*k)
    (large : 17*(2+62*k) < n) :
    2*w+2 < n := by omega

#print axioms density
#print axioms componentSum
#print axioms single
end AllVotes
