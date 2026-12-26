import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring

namespace Prune
open Finset

variable {V : Type*} (x : V → V → ℝ)
def star (S : Finset V) (i : V) := ∏ j ∈ S, x i j
def deficit (S : Finset V) := 1 - ∑ i ∈ S, star x S i

/-- The local graft, with the unchanged forest multiplier outside the block.
The element i is the parent and all diagonal entries used as self edges equal one. -/
theorem graft [DecidableEq V] (B : Finset V) (i : V) (hi : i ∉ B)
    (diag : x i i = 1) (flip : ∀ j ∈ B, x j i = 1 - x i j) (r : ℝ) :
    (∑ j ∈ B, r * (x i j * star x B j)) =
    r * star x B i + r * (deficit x (insert i B) - deficit x B) := by
  unfold deficit star
  rw [sum_insert hi, prod_insert hi, diag, one_mul]
  have eq : (∑ j ∈ B, ∏ a ∈ insert i B, x j a) =
      (∑ j ∈ B, ∏ a ∈ B, x j a) - (∑ j ∈ B, x i j * ∏ a ∈ B, x j a) := by
    rw [← sum_sub_distrib]
    refine sum_congr rfl fun j hj => ?_
    rw [prod_insert hi, flip j hj, sub_mul, one_mul]
  rw [eq, ← mul_sum]
  ring

theorem root (B : Finset V) (r : ℝ) :
    (∑ j ∈ B, r * star x B j) = r - r * deficit x B := by
  unfold deficit
  rw [← mul_sum]
  ring

/-- Use the same symmetric average on every term. Equal averages of the
    different rooted versions are the symmetry input. -/
theorem collect {Ω : Type*} [Fintype Ω] (B : Finset V)
    (g : V → Ω → ℝ) (f : Ω → ℝ) (j : V)
    (equal : ∀ b ∈ B, ∑ ω, g b ω = ∑ ω, g j ω)
    (localSum : ∀ ω, ∑ b ∈ B, g b ω = f ω) :
    (B.card : ℝ) * (∑ ω, g j ω) = ∑ ω, f ω := by
  calc
    _ = ∑ _b ∈ B, ∑ ω, g j ω := by simp
    _ = ∑ b ∈ B, ∑ ω, g b ω := sum_congr rfl fun b hb => (equal b hb).symm
    _ = _ := by rw [sum_comm]; exact sum_congr rfl fun w _ => localSum w

#print axioms graft
#print axioms root
#print axioms collect
end Prune
