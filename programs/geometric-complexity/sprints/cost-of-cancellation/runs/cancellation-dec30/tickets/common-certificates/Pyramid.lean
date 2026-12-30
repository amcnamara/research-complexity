import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CommonCertificates

/-- Every column point has the same deficit under every allowed
choice of the feature, including columns from the losing faces. -/
theorem pyramid (a c M f s x y : ℝ) (ha : 0 ≤ a) (hc : 0 ≤ c)
    (hf : 0 ≤ f) (hm : f ≤ M)
    (xp : s + x ≤ 1) (xm : s - x ≤ 1)
    (yp : s + y ≤ 1) (ym : s - y ≤ 1) :
    let loss := 2*M+a+c - ((2*M+a+c)*s + a*x + c*y)
    0 ≤ loss ∧
    loss = (a+f)*(1-(s+x)) + f*(1-(s-x)) +
           (c+M-f)*(1-(s+y)) + (M-f)*(1-(s-y)) := by
  dsimp
  have eq : 2*M+a+c - ((2*M+a+c)*s + a*x + c*y) =
      (a+f)*(1-(s+x)) + f*(1-(s-x)) +
      (c+M-f)*(1-(s+y)) + (M-f)*(1-(s-y)) := by ring
  refine ⟨?_, eq⟩
  rw [eq]
  have coeff : 0 ≤ c+M-f := by linarith
  exact add_nonneg (add_nonneg (add_nonneg
    (mul_nonneg (add_nonneg ha hf) (sub_nonneg.mpr xp))
    (mul_nonneg hf (sub_nonneg.mpr xm)))
    (mul_nonneg coeff (sub_nonneg.mpr yp)))
    (mul_nonneg (sub_nonneg.mpr hm) (sub_nonneg.mpr ym))

#print axioms pyramid

end CommonCertificates
