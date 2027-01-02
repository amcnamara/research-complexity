import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace HiddenCells

def Bit (x : ℝ) : Prop := x = 0 ∨ x = 1

/-- A difference of binary values is either an admissible shift candidate
    or excludes any binary-to-binary interpolation with that shift. -/
def Step (d : ℝ) : Prop := d = -1 ∨ d = 0 ∨ d = 1

theorem diff {x d : ℝ} (hx : Bit x) (hy : Bit (x+d)) : Step d := by
  unfold Bit at hx hy
  unfold Step
  rcases hx with h | h <;> rcases hy with g | g
  · right; left; linarith
  · right; right; linarith
  · left; linarith
  · right; left; linarith

theorem gap {x y d : ℝ} (hx : Bit x) (hy : Bit y) (hd : Step d) :
    0 ≤ d * (d - (y-x)) := by
  rcases hx with h | h <;> rcases hy with g | g <;> rcases hd with k | k | k <;>
    rw [h, g, k] <;> norm_num

/-- A vanishing weighted gap certifies a simultaneous move at all atoms. -/
theorem move {ι : Type*} (s : Finset ι) (w x y d : ι → ℝ)
    (hw : ∀ i ∈ s, 0 < w i)
    (hx : ∀ i ∈ s, Bit (x i)) (hy : ∀ i ∈ s, Bit (y i))
    (hd : ∀ i ∈ s, Step (d i))
    (hz : ∑ i ∈ s, w i * (d i * (d i - (y i-x i))) = 0) :
    ∀ i ∈ s, Bit (x i + d i) := by
  have hnonneg : ∀ i ∈ s, 0 ≤ w i * (d i * (d i - (y i-x i))) := by
    intro i hi
    exact mul_nonneg (hw i hi).le (gap (hx i hi) (hy i hi) (hd i hi))
  intro i hi
  have h := (Finset.sum_eq_zero_iff_of_nonneg hnonneg).mp hz i hi
  have h' := (mul_eq_zero.mp h).resolve_left (hw i hi).ne'
  rcases mul_eq_zero.mp h' with a | a
  · rw [a, add_zero]; exact hx i hi
  · rw [show x i + d i = y i by linarith]
    exact hy i hi

#print axioms diff
#print axioms gap
#print axioms move

end HiddenCells
