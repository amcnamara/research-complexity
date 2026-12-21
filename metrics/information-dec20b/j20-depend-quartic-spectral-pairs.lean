import Mathlib.MeasureTheory.Measure.Haar.NormedSpace

namespace SpectralQuartic

/-- A positive second-moment exponent forces a single surviving tree,
one strand to the live vertices per group, and maximal free-index count. -/
theorem leading (p q f a b c d : ℤ)
    (strands : f+b ≤ 3*(p+q)+a) (touch : a ≤ b)
    (components : c ≤ 1+b-a) (hc : 1 ≤ c) (hd : 0 ≤ d)
    (leadingPower : 0 < 2*(f-3*(p+q))+c-d) :
    a = b ∧ c = 1 ∧ d = 0 ∧ f = 3*(p+q) := by
  omega

theorem trim (k r groups j : ℤ) (hk : 1 ≤ k) (hr : 2 ≤ r)
    (links : groups ≤ r-1) (removed : r*k-j ≤ groups*(k-1)) :
    k < j := by
  have h := mul_le_mul_of_nonneg_right links (by omega : 0 ≤ k-1)
  nlinarith

theorem payAfterShift (L q t loss : ℤ) (cross : 1 ≤ loss) :
    L + 4*q - 2*loss + 4*t + 2 ≤ L + 4*(q+t) := by omega

theorem propagatedLoss (d e : ℝ) (r : ℕ) (hd : 0 ≤ d)
    (budget : 20*d ≤ e) (hr : r ≤ 20) :
    2-e ≤ (2-d)*r - 2*(r:ℝ) + 2 := by
  have h : (r:ℝ) ≤ 20 := by exact_mod_cast hr
  nlinarith

theorem gain (d : ℝ) (hd : 0 < d) (hu : d < 4) :
    15/16 - (1 - 2/(32-8*d)) = d/(16*(4-d)) ∧
      0 < d/(16*(4-d)) := by
  have h : 0 < 4-d := by linarith
  have h' : 0 < 32-8*d := by linarith
  constructor
  · field_simp
    ring
  · positivity

#print axioms leading
#print axioms trim
#print axioms payAfterShift
#print axioms propagatedLoss
#print axioms gain

end SpectralQuartic
