import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SuffixCopies

/-- Pair-linear exposing polynomial. -/
noncomputable def face (j r a : ℝ) : ℝ :=
  j^2+((2*r-1)*a-2*r)*j+r^2*((a-1)*(a-2)/2)

/-- Its three possible values. -/
theorem casesPin (j r : ℝ) :
    face j r 0 = (j-r)^2 ∧ face j r 1 = j*(j-1) ∧
    face j r 2 = j*(j+2*r-2) := by
  unfold face
  constructor
  · ring
  constructor <;> ring

/-- At integral hit counts the functional is nonnegative, and at zero
the old pair array comes from a genuine mask or has no edges. -/
theorem supported (j r a : ℝ) (hj : j = 0 ∨ j = 1 ∨ 2 ≤ j) (hr : 3 ≤ r)
    (ha : a = 0 ∨ a = 1 ∨ a = 2) :
    0 ≤ face j r a ∧ (face j r a = 0 → j = r ∨ j = 0 ∨ j = 1) := by
  rcases casesPin j r with ⟨h₀,h₁,h₂⟩
  rcases ha with h|h|h
  · rw [h,h₀]
    refine ⟨sq_nonneg _, fun z => Or.inl ?_⟩
    exact sub_eq_zero.mp (sq_eq_zero_iff.mp z)
  · rw [h,h₁]
    rcases hj with h'|h'|h'
    · simp [h']
    · simp [h']
    · have pos : 0 < j*(j-1) := mul_pos (by linarith) (by linarith)
      exact ⟨pos.le, fun z => False.elim (pos.ne' z)⟩
  · rw [h,h₂]
    rcases hj with h'|h'|h'
    · simp [h']
    all_goals
      have pos : 0 < j*(j+2*r-2) := mul_pos (by linarith) (by linarith)
      exact ⟨pos.le, fun z => False.elim (pos.ne' z)⟩

/-- The annihilator has constant potential on the neutral vertices. -/
theorem neutral (R x y c : ℝ) (hR : 3 ≤ R)
    (hx : (R-3)*x - 2*(R-2)*x + c = 0)
    (hy : (R-3)*y - 2*(R-2)*y + c = 0) : x = y := by
  have h : (1-R)*(x-y) = 0 := by linarith
  exact sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_left (by linarith))

/-- Below the support threshold, the independent copy count exceeds
the maximum number of basis rows. -/
theorem enough (K S h n : ℝ) (hK : 0 < K) (hS : 0 ≤ S)
    (indep : K^2 ≤ n*(K+2*S)) (few : h*(K+2*S) < K^2) : h < n := by
  exact lt_of_mul_lt_mul_right (lt_of_lt_of_le few indep) (by linarith)

#print axioms casesPin
#print axioms supported
#print axioms neutral
#print axioms enough
end SuffixCopies
