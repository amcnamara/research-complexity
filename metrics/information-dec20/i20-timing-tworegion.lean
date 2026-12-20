import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

namespace TwoWordRegion

/-- Shared and reverse spare bits form the pool for turn one.
The remaining final demand fits into the last sender's spare bits. -/
theorem allocate (s r f c d : ℝ)
    (hr : 0 ≤ r) (hf : 0 ≤ f) (hd : 0 ≤ d)
    (first : c ≤ s+r) (total : c+d ≤ s+r+f) :
    ∃ b a : ℝ, 0 ≤ b ∧ b ≤ r ∧ 0 ≤ a ∧ a ≤ f ∧
      c ≤ s+b ∧ c+d ≤ s+b+a ∧ a ≤ d := by
  refine ⟨r, max 0 (c+d-(s+r)), hr, le_rfl, le_max_left _ _, ?_, first, ?_, ?_⟩
  · exact max_le hf (by linarith)
  · linarith [le_max_right (0:ℝ) (c+d-(s+r))]
  · exact max_le hd (by linarith)

/-- Tangent of the quartic entropy bound as a function of squared bias. -/
theorem tangent (a t : ℝ) :
    (1+t/3)*a^2/2 - t^2/12 ≤ a^2/2 + a^4/12 := by
  nlinarith [sq_nonneg (a^2-t)]

/-- Weighted quadratic terms control the correlation conditional on Q. -/
theorem correlation (a b u v q : ℝ) :
    (u*v)*q*(a*b) ≤ (u^2*a^2 + q^2*(v^2*b^2))/2 := by
  nlinarith [sq_nonneg (u*a-q*v*b)]

/-- r is sqrt density, x is the mean sqrt posterior, w is the
correlation times the product of the tangent coefficients' roots. -/
theorem posterior (r x w d : ℝ) (hr : x ≤ r) (hw : w ≤ 2*r)
    (hd : 2*r*(r-x) ≤ d) :
    w*r ≤ d + w*x := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hw) (sub_nonneg.mpr hr)]

/-- At k=6/(1+p) the asymptotic cost gap is strictly positive. -/
theorem coefficient (p k : ℝ) (hp : 0 < p) (h : p < 1/5)
    (hk : k*(1+p)=6) :
    0 < k/4 - (1+p)*k^2/48 - 1/(2*(1-p)) := by
  have aux : (1+p)*k^2 = 6*k := by
    linear_combination k*hk
  rw [aux]
  have h1 : 0 < 1+p := by linarith
  have h2 : 0 < 1-p := by linarith
  have h3 : 4 < k*(1-p) := by
    apply lt_of_mul_lt_mul_right _ h1.le
    nlinarith [congrArg (fun z => z*(1-p)) hk]
  field_simp
  linarith

#print axioms allocate
#print axioms tangent
#print axioms correlation
#print axioms posterior
#print axioms coefficient
end TwoWordRegion
