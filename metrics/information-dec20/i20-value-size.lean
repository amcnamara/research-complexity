import Std

namespace ValueSize

/-- Net error in units of 1/(4 r^11). From left to right these
are parent error, leftover and replacement coupling, empirical law
and trial errors. The bound is exactly r^(-3). -/
theorem errorBudget (r : Nat) (large : 16 ≤ r) :
    4*r^7 + 4*(r+r^2) + r^8 + r^8 ≤ 4*r^8 := by
  have step (i : Nat) : r^i * 16 ≤ r^(i+1) := by
    rw [Nat.pow_succ]
    exact Nat.mul_le_mul_left _ large
  have h1 := step 1
  have h2 := step 2
  have h3 := step 3
  have h4 := step 4
  have h5 := step 5
  have h6 := step 6
  have h7 := step 7
  simp only [Nat.pow_one, Nat.reduceAdd] at h1 h2 h3 h4 h5 h6 h7
  omega

/-- Simultaneous word and trial sampling. Base-two log costs
including a factor eight are dominated by the tail exponent. -/
theorem unionCosts (r n : Nat) (large : 128 ≤ r) (hn : n ≤ r) :
    8*(r^2+r+2+3) ≤ r^3 ∧ 8*(1+11*n+r^2+3) ≤ r^3 := by
  have h1 : r*128 ≤ r^2 := by
    rw [Nat.pow_two]
    exact Nat.mul_le_mul_left _ large
  have h2 : r^2*128 ≤ r^3 := by
    rw [Nat.pow_succ r 2]
    exact Nat.mul_le_mul_left _ large
  omega

#print axioms errorBudget
#print axioms unionCosts
end ValueSize
