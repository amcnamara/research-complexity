import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith

/- All scores here are on the base with the apex normalized to zero.
   The midpoint hypothesis is the vertex-cone restriction. -/
namespace Star
open Finset

variable {V : Type}

theorem above (score : V → ℝ) (pairs : ∀ i j, i ≠ j → score i + score j ≤ 0)
    (i : V) (hi : 0 < score i) :
    ∀ j, j ≠ i → score j < 0 := by
  intro j ne
  linarith [pairs j i ne]

theorem strict (score : V → ℝ) (pairs : ∀ i j, i ≠ j → score i + score j < 0)
    (i : V) (hi : 0 ≤ score i) :
    ∀ j, j ≠ i → score j < 0 := by
  intro j ne
  linarith [pairs j i ne]

variable [Fintype V]

/-- At the apex level each tied base point contributes both a vertex
    and an edge. Above the apex there is just one vertex. -/
theorem jump (score : V → ℝ) (pairs : ∀ i j, i ≠ j → score i + score j ≤ 0)
    (H : ℝ) (apex : 0 ≤ H)
    (attained : H = 0 ∨ ∃ i, score i = H) :
    (if H = 0 then (1 : ℤ) else 0) +
      ∑ i, ((if score i = H then (1 : ℤ) else 0) -
            (if H = 0 ∧ score i = H then 1 else 0)) = 1 := by
  by_cases h : H = 0
  · simp [h]
  obtain ⟨i, hi⟩ := attained.resolve_left h
  have pos : 0 < score i := by rw [hi]; exact lt_of_le_of_ne apex (Ne.symm h)
  have eq (j) : score j = H ↔ j = i := by
    refine ⟨fun hj => ?_, by rintro rfl; exact hi⟩
    by_contra ne
    linarith [above score pairs i pos j ne]
  rw [sum_eq_single i]
  · simp [h, hi]
  · intro j _ ne
    simp [h, (eq j).not.mpr ne]
  · simp

end Star

#print axioms Star.above
#print axioms Star.strict
#print axioms Star.jump
