import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SharedSources

/-- One strict continuous transfer on a bounded payload. -/
theorem wire (b s x : ℝ) (hs : 0 < s) (hb : b = 0 ∨ b = s)
    (hx : |x| ≤ 3*s) :
    let u := 4*(2*b-s)
    x+u ≠ 0 ∧ u ≠ 0 ∧ max (x+u) 0 - max u 0 = if b = s then x else 0 := by
  obtain ⟨lo,hi⟩ := abs_le.mp hx
  intro u
  dsimp [u]
  rcases hb with rfl | rfl
  · refine ⟨by linarith, by linarith, ?_⟩
    rw [if_neg hs.ne, max_eq_right (by linarith), max_eq_right (by linarith), sub_zero]
  · refine ⟨by linarith, by linarith, ?_⟩
    rw [if_pos rfl, max_eq_left (by linarith), max_eq_left (by linarith)]
    ring

/-- A bit on a separated sum. The two hypotheses correspond to adjacent
integer levels, allowing the threshold itself to be a variable multiple of s. -/
theorem bit (s y : ℝ) (hs : 0 < s) (gap : y ≤ -s ∨ 0 ≤ y) :
    let z := 2*(y+3*s/4)
    z ≠ 0 ∧ max z 0 ≠ s ∧ min s (max z 0) = if 0 ≤ y then s else 0 := by
  intro z
  dsimp [z]
  rcases gap with h | h
  · rw [max_eq_right (by linarith), min_eq_right hs.le, if_neg (by linarith)]
    exact ⟨by linarith, hs.ne, rfl⟩
  · rw [max_eq_left (by linarith), min_eq_left (by linarith), if_pos h]
    exact ⟨by linarith, by linarith, rfl⟩

/-- The two copies of the permutation at the array interface agree
on every independent price increment, not just on the center values. -/
theorem bothIndices {I : Type} (p : Equiv.Perm I) (W X : I → I → ℝ) (t : ℝ) :
    let move := fun (v : I → ℝ) i => v (p i)
    let rows := fun i => move (fun j => W i j + t * X i j)
    ∀ i j, move (fun k => rows k j) i = W (p i) (p j) + t * X (p i) (p j) := by
  intros
  rfl

#print axioms wire
#print axioms bit
#print axioms bothIndices
end SharedSources
