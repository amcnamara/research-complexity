import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ShiftsReview

/-- Two factorizations bound the norm by a geometric mean. -/
theorem pair (a b c x : ℝ) (hx : 0 ≤ x) (hc : 0 ≤ c)
    (h₁ : x ≤ a) (h₂ : x ≤ b) (h₃ : a*b = c^2) : x ≤ c := by
  have h : x*x ≤ a*b := mul_le_mul h₁ h₂ hx (hx.trans h₁)
  nlinarith

/-- The geometric series of a single device is well conditioned after
    multiplication by a first difference, uniformly at the boundary. -/
theorem device (u r s : ℝ) (hu : 0 ≤ u) (hr : r ≤ 1) (hs : 0 ≤ s)
    (heq : s * (1-r*u) = 1) :
    u + u*(1-u)*r*s ≤ 2*u := by
  have h := mul_nonneg (mul_nonneg hu hs) (sub_nonneg.mpr hr)
  linarith [congrArg (fun z => u*z) heq]

/-- After summing all ordered tuples, single steps and double steps cost
    at most 1/6 and 1/18 respectively. -/
theorem recurrence (j : ℕ) (x y z : ℝ)
    (hx : x ≤ (1/3 : ℝ)^j)
    (hy : y ≤ (1/3 : ℝ)^(j+1))
    (hz : z ≤ y/6+x/18) :
    z ≤ (1/3 : ℝ)^(j+2) := by
  rw [pow_succ _ (j+1), pow_succ _ j]
  rw [pow_succ] at hy
  linarith

/-- Two identical defective sites give a genuine pole risk. -/
theorem two (n u z : ℝ) :
    (n-1)*(1-2*u*z) + u^2*z*(n*z-1) - (n-1)*(1-u*z)^2 =
    -u^2*z*(1-z) := by ring

#print axioms pair
#print axioms device
#print axioms recurrence
#print axioms two
end ShiftsReview
