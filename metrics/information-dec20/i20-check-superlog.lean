import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace TwoPathReview

/-- a and b are the parallel and perpendicular squared norms at one
transformation. For λ positive take x = λ c and y = v/(2λ). -/
theorem cap (a b x y p e : ℝ)
    (hx : 0 ≤ x) (hy : 0 ≤ y) (he : 0 ≤ e)
    (parallel : a ≤ 2*x*y) (total : a+b ≤ 2*p+2*e) :
    a+b ≤ max b 0 + x + y + 2*max (p-1) 0 + 2*e := by
  rcases le_total 2 (x+y) with h | h
  · linarith only [h, total, le_max_left (p-1) 0, le_max_right b 0]
  · have hxy : 2*x*y ≤ x+y := by
      nlinarith only [sq_nonneg (x-y), mul_nonneg (add_nonneg hx hy) (sub_nonneg.mpr h)]
    linarith only [parallel, hxy, he, le_max_right (p-1) 0, le_max_left b 0]

#print axioms cap
end TwoPathReview
