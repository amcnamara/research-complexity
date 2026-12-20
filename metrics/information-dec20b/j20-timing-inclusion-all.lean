import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace AllOverlap

/-- With k at least c times the original integrand denominator y,
    mixing towards k saves a strict fraction in the integral formula. -/
theorem strict (l t c k y : ℝ) (hl : 1/2 ≤ l) (ht : 0 ≤ t)
    (hs : l+t=1) (hc : 0 ≤ c) (hu : c ≤ 1)
    (hy : 0 ≤ y) (hk : c*y ≤ k) :
    l^2*y ≤ (l-c*t/2)*(l*y+t*k) := by
  have hlt : 0 ≤ l-c*t/2 := by
    nlinarith only [hs, hl, mul_le_mul_of_nonneg_right hu ht]
  have h : c*t ≤ l := by
    nlinarith only [hs, hl, mul_le_mul_of_nonneg_right hu ht]
  have he : l^2 ≤ (l-c*t/2)*(l+t*c) := by
    nlinarith only [mul_nonneg (mul_nonneg hc ht) (sub_nonneg.mpr h)]
  nlinarith only [mul_le_mul_of_nonneg_right he hy,
    mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left hk ht) hlt]

/-- The two remainder allowances cancel before the forward budget comparison. -/
theorem transfer (j p e b v l a f F : ℝ) (hl : 0 ≤ l)
    (h : F-f-a ≤ j-p) (lin : l*j-e*p-a ≤ v)
    (quad : b ≤ (l-e)*p + a) : l*(F-f)-(l+2)*a ≤ v-b := by
  nlinarith only [lin,quad,mul_le_mul_of_nonneg_left h hl]

/-- Repair the excess using the neighboring common experiment. -/
theorem mixture (x y f t d : ℝ) (ht : 0 ≤ t) (hu : t ≤ 1)
    (hd : 0 ≤ d) (hx : x ≤ f+t*d) (hy : y ≤ f-d) :
    (1-t)*x+t*y ≤ f := by
  nlinarith only [mul_le_mul_of_nonneg_left hx (sub_nonneg.mpr hu),
    mul_le_mul_of_nonneg_left hy ht, mul_nonneg (sq_nonneg t) hd]

/-- At most seventy-four factors of square root x. -/
theorem power (x y d : ℝ) (hs : y^2=x) (hd : x^33 ≤ d) :
    y^74 ≤ x^4*d := by
  calc
    _ = (y^2)^37 := by ring
    _ = x^4*x^33 := by rw [hs]; ring
    _ ≤ _ := mul_le_mul_of_nonneg_left hd (sq_nonneg (x^2) |>.trans_eq (by ring))

#print axioms strict
#print axioms transfer
#print axioms mixture
#print axioms power
end AllOverlap
