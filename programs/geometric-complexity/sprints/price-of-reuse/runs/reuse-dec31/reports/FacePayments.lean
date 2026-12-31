import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Logic.Relation

/-! The common set of rows is paid once, even on an entire rectangle of reachable pairs. -/
namespace FacePayments
open Relation Finset

variable {F I : Type} (edge : F → F → Prop) (tight : F → I → Prop)
    (H : Finset I)

/-- Outside the retained rows, a tight position stays tight along the path. -/
theorem persists
    (cover : ∀ f g, edge f g → ∀ i, i ∉ H → tight f i → tight g i)
    {f g} (path : ReflTransGen edge f g) {i} (off : i ∉ H) :
    tight f i → tight g i := by
  induction path with
  | refl => exact id
  | tail _ step ih => exact fun hf => cover _ _ step i off (ih hf)

/-- The full loss, with any compatible choices of factors, uses the same H. -/
theorem restricted [Fintype I] (u v : F → I → ℝ)
    (left : ∀ f i, u f i ≠ 0 → tight f i)
    (right : ∀ g i, tight g i → v g i = 0)
    (cover : ∀ f g, edge f g → ∀ i, i ∉ H → tight f i → tight g i)
    {f g} (path : ReflTransGen edge f g) :
    ∑ i ∈ H, u f i * v g i = ∑ i, u f i * v g i := by
  apply sum_subset (subset_univ H)
  intro i _ off
  by_cases h : u f i = 0
  · rw [h, zero_mul]
  have ht := persists edge tight H cover path off (left f i h)
  rw [right g i ht, mul_zero]

#print axioms persists
#print axioms restricted
end FacePayments
