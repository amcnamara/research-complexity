import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace OverlapBlocks

/-- Symmetry for a true rank-one matrix, in pivot coordinates. -/
theorem eigenline {ι : Type*} (v w : ι → ℝ) (j : ι) (hj : v j ≠ 0)
    (symm : ∀ i k, w i * v k = v i * w k) :
    ∃ a : ℝ, ∀ i, w i = a*v i := by
  refine ⟨w j / v j, fun i => ?_⟩
  rw [div_mul_eq_mul_div, eq_div_iff hj, mul_comm (w j)]
  exact symm i j

/-- Pair and triple tests on different groups force the sum of three errors to vanish. -/
theorem triple (a b c ab ac bc : ℝ)
    (hab : a+b+2*ab = 0) (hac : a+c+2*ac = 0) (hbc : b+c+2*bc = 0)
    (hall : a+b+c+2*(ab+ac+bc) = 0) :
    a+b+c = 0 := by linarith

theorem fourth (a b c d : ℝ)
    (abc : a+b+c = 0) (abd : a+b+d = 0)
    (acd : a+c+d = 0) (bcd : b+c+d = 0) :
    a = 0 := by linarith

/-- Compare two coordinates of a parallelogram, with the first being constant. -/
theorem square (a b c d : ℝ)
    (mass : a+d = b+c) (first : b = d) (second : c = d) :
    a = d ∧ b = a ∧ c = a := by
  constructor
  · linarith
  · constructor <;> linarith

#print axioms eigenline
#print axioms triple
#print axioms fourth
#print axioms square
end OverlapBlocks
