import Mathlib.Tactic.Linarith

/- Normalize by multiplying probabilities by a common positive Q.
   Neither the local exhaustive search nor the graph claims are axioms
   of Lean here. The inequalities enter as explicit hypotheses. -/
namespace LinearMap

theorem ratio (p L Q d : ℕ) (deficit : d + 800*L = 528*p + 17*Q)
    (weak : 808*L ≤ 528*p + 17*Q) : 800*L ≤ 100*d := by omega

theorem almost (p L Q : ℕ) (cap : L ≤ p)
    (weak : 512*p ≤ 31*Q) : 808*L ≤ 528*p + 17*Q := by omega

theorem oneOther (p L Q : ℕ) (cap : 8*p ≤ Q)
    (loss : 11*L ≤ 9*p) : 808*L ≤ 528*p + 17*Q := by omega

theorem manyOthers (p L Q : ℕ) (loss : 11*L ≤ 7*p) :
    808*L ≤ 528*p + 17*Q := by omega

/-- A proper extension of a retained fiber loses at least seven tests
    at half the centers. T ≤ 176. The full-fiber budget is 35*T*(m/16). -/
theorem fiberLoss (T M total : ℕ) (size : T ≤ 176)
    (loss : 2*total + 7*M ≤ 2*T*M) :
    101*total ≤ 100*T*M := by
  linarith only [loss, Nat.mul_le_mul_right M size, Nat.zero_le M]

/-- A label missing among the almost complete fibers needs all Q/16
    units of demand to be covered by exceptional or weak ports. -/
theorem spoiled (v b missing Q loss weak : ℕ)
    (positive : 0 < Q)
    (coverage : missing*Q ≤ 16*(weak+loss))
    (small : weak ≤ 100*loss)
    (control : loss ≤ v*Q) (mark : b ≤ missing) :
    b ≤ 1616*v := by
  apply le_of_mul_le_mul_right _ positive
  linarith only [small, coverage, control, Nat.mul_le_mul_right Q mark]

/-- The factor multiplying k is the number of entering raw rows per gate
    at the cut between local and unrestricted producers. -/
theorem gateCut (b D u k : ℕ) (incident : D ≤ 7*b)
    (stable : b ≤ 1616*u) (cut : u ≤ 4*k) : D ≤ 45248*k := by omega

theorem advice (b D u a : ℕ) (incident : D ≤ 7*b)
    (stable : b ≤ 1616*u) (ball : u ≤ 17*a) : D ≤ 192304*a := by omega

/-- Gates have zero, one or two raw inputs counted with multiplicity.
    The gates with two raw inputs cannot serve a missing raw input alone. -/
theorem wires (r s t a b : ℕ)
    (singles : a ≤ s) (allPins : a + 2*b ≤ s+2*t) :
    a+b ≤ r+s+t := by omega

theorem trianglePrice (D b e t : ℕ) (rows : b ≤ t)
    (surplus : e ≤ 2*b) (loss : D ≤ 3*b + 2*e) : D ≤ 7*t := by omega

#print axioms ratio
#print axioms almost
#print axioms oneOther
#print axioms manyOthers
#print axioms fiberLoss
#print axioms spoiled
#print axioms gateCut
#print axioms advice
#print axioms wires
#print axioms trianglePrice
end LinearMap
