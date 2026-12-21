import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Fintype.Perm
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring

namespace PanelOR

/-- The first-part flip is a permutation interchanging the two parity classes.
    Sum over four equally likely control choices, three requesting good parity. -/
theorem simulate {α : Type*} [Fintype α] (good : α → Bool) (flip : Equiv.Perm α)
    (opposite : ∀ x, good (flip x) = !(good x)) (f : α → ℝ) :
    (∑ x, (3 * f (if good x then x else flip x) +
           f (if good x then flip x else x))) =
      ∑ x, ((if good x then (6 : ℝ) else 2) * f x) := by
  let g : α → ℝ := fun x => (if good x then 3 else 1) * f x
  calc
    _ = ∑ x, (g x + g (flip x)) := by
      refine Finset.sum_congr rfl ?_
      intro x _
      cases hx : good x <;> simp [g, opposite, hx]
      ring
    _ = (∑ x, g x) + (∑ x, g x) := by
      rw [Finset.sum_add_distrib]
      exact congrArg ((∑ x, g x) + ·) (Fintype.sum_equiv flip _ _ fun _ => rfl)
    _ = _ := by
      rw [← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl ?_
      intro x _
      cases hx : good x <;> simp [g, hx] <;> ring

#print axioms simulate
end PanelOR
