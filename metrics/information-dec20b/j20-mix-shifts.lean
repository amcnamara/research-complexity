import Mathlib.Data.Complex.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ShiftTest
open scoped ComplexConjugate

/-- The mask has both signs unless all three entries agree.
    The three mixed products use the other copy at two positions. -/
theorem triple (x y z a b c : ℝ) (ha : a = 1 ∨ a = -1)
    (hb : b = 1 ∨ b = -1) (hc : c = 1 ∨ c = -1) :
    4 * (if a=b ∧ b=c then 0 else x*y*z) =
      3*x*y*z - (x*(b*y)*(c*z)+(a*x)*y*(c*z)+(a*x)*(b*y)*z) := by
  rcases ha with h|h <;> rcases hb with g|g <;> rcases hc with k|k <;>
    norm_num [h,g,k] <;> ring

theorem variance (b e : ℝ) :
    b*(b-1)-(b-1-e)=(b-1)^2+e := by ring

/-- For a>1, tightness of both ordered pair tests implies marginal tightness. -/
theorem recover (a x y : ℝ) :
    (a^2-1)*x = a*(a*x-y)+(a*y-x) := by ring

/-- Recover phase as well as absolute value for the even-order test. -/
theorem phase (x y z : ℂ) (h₁ : y*conj x = 1) (h₂ : z*conj y = 1) :
    z = x := by
  have h₃ : x*conj y = 1 := by
    simpa [mul_comm] using congrArg (fun t : ℂ => conj t) h₁
  have h : conj y ≠ 0 := by
    intro hy
    simp [hy] at h₂
  exact mul_right_cancel₀ h (h₂.trans h₃.symm)

#print axioms triple
#print axioms variance
#print axioms recover
#print axioms phase
end ShiftTest
