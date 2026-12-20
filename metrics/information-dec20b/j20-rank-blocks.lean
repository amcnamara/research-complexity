import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace ObservableBlock

theorem dominate (a x y p : ℝ) (ha : 0 < a) (hp : 0 ≤ p)
    (sup : a*x ≤ y) (mean : y^2 ≤ x*p) (hx : 0 ≤ x) :
    a^2*x ≤ p := by
  have h : (a*x)^2 ≤ y^2 := by nlinarith [mul_nonneg ha.le hx]
  rcases hx.eq_or_lt with he | hl
  · rw [← he, mul_zero]
    exact hp
  · apply le_of_mul_le_mul_right _ hl
    nlinarith

theorem separation (x y k z : ℝ) (hk : 0 < k)
    (h1 : 99*k/100 ≤ x) (h2 : y ≤ 101*k/100) (hy : 0 ≤ y)
    (budget : z ≤ k^2/10) : y^2 - 2*x^2 + z < 0 := by
  have h3 : (99*k/100)^2 ≤ x^2 := by nlinarith
  have h4 : y^2 ≤ (101*k/100)^2 := by nlinarith
  nlinarith

theorem progress (h p q k t : ℝ) (hh : 0 < h) (ht : 0 ≤ t)
    (hk : 0 ≤ k) (strong : k*h/2 ≤ p)
    (frame : q ≤ 2*h^2) (cs : p^2 ≤ t*(h^2+q)) : k^2/12 ≤ t := by
  have pos : 0 < h^2 := by positivity
  have lower : (k*h/2)^2 ≤ p^2 := by nlinarith [mul_nonneg hk hh.le]
  apply le_of_mul_le_mul_right _ pos
  nlinarith [mul_le_mul_of_nonneg_left frame ht]

#print axioms dominate
#print axioms separation
#print axioms progress
end ObservableBlock
