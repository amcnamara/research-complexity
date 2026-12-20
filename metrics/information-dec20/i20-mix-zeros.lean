import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ZeroMix
open Finset

/-- On a projection fiber, the diagonal masked by the allowed edge terms. -/
theorem onFiber {I : Type*} [Fintype I] [DecidableEq I]
    (G : I → I → ℝ) (f g t : I → ℝ) (diag : ∀ i, G i i = 1)
    (label : ∀ i, ∑ j, G i j * g j = t i) :
    (∑ i, f i * g i) =
    (∑ i, f i * t i) - ∑ i, ∑ j ∈ univ.erase i, f i * (G i j * g j) := by
  rw [← sum_sub_distrib]
  apply sum_congr rfl
  intro i _
  rw [← label i, mul_sum,
    ← add_sum_erase _ (fun j => f i * (G i j * g j)) (mem_univ i), diag]
  ring

/-- The parity-specific feature is zero on an odd letter. -/
theorem tetra (x y z : ℝ) (hx : x^2 = 1) :
    (x + y*z)/2 = x * ((1+x*y*z)/2) := by
  nlinarith [congrArg (fun a : ℝ => a*y*z) hx]

/-- One strictly suboptimal alternative forces the uniform average below
the maximum. This is applied after fixing the other completed coordinates. -/
theorem strict {I : Type*} [Fintype I] (u : I → ℝ) (a : ℝ)
    (bound : ∀ i, u i ≤ a) (j : I) (miss : u j < a) :
    ∑ i, u i < (Fintype.card I : ℝ)*a := by
  have h := sum_lt_sum (s := (univ : Finset I)) (g := fun _ => a)
    (fun i _ => bound i) ⟨j, mem_univ _, miss⟩
  simpa [nsmul_eq_mul] using h

#print axioms onFiber
#print axioms tetra
#print axioms strict
end ZeroMix
