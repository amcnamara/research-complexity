import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.NormNum

/-!
Algebra used in (35) and (36). The function spaces may already be
quotiented by the affine functions. Exhaustion of the available cells
and the two existence arguments for the changes are separate premises.
-/

namespace Pooled.Intersection

open Module

variable {V W : Type} [AddCommGroup V] [Module ℝ V] [FiniteDimensional ℝ V]
  [AddCommGroup W] [Module ℝ W]

/-- In the application f is restriction to the next slice and S is the
    space of the removed group's row functions on the current slice. -/
theorem drop (f : V →ₗ[ℝ] W) (onto : Function.Surjective f)
    (S : Submodule ℝ V) (kill : ∀ x ∈ S, f x = 0) :
    finrank ℝ W + finrank ℝ S ≤ finrank ℝ V := by
  have le : S ≤ LinearMap.ker f := fun x hx ↦ LinearMap.mem_ker.mpr (kill x hx)
  have eq := f.finrank_range_add_finrank_ker
  rw [LinearMap.range_eq_top.mpr onto, finrank_top] at eq
  exact (Nat.add_le_add_left (Submodule.finrank_mono le) _).trans_eq eq

/-- A linear test which vanishes on the affine rows has at most the rank
    paid for in their quotient. -/
theorem test_bound (f : V →ₗ[ℝ] W) (A : Submodule ℝ V)
    (kill : ∀ x ∈ A, f x = 0) :
    finrank ℝ (LinearMap.range f) ≤ finrank ℝ (V ⧸ A) := by
  have le : A ≤ LinearMap.ker f := fun x hx ↦ LinearMap.mem_ker.mpr (kill x hx)
  have small := Submodule.finrank_mono le
  have total := f.finrank_range_add_finrank_ker
  have dim := Submodule.finrank_quotient_add_finrank A
  omega

def bit : Bool → ℝ
  | true => 1
  | false => 0

theorem overlap (base x y : Bool) :
    (bit (xor base x) - bit base) + (bit (xor base y) - bit base) -
      (bit (xor base (xor x y)) - bit base) =
    2 * (1 - 2 * bit base) * bit (x && y) := by
  cases base <;> cases x <;> cases y <;> norm_num [bit, xor]

theorem outside (x y : Bool) (h : (x && y) = false) (a : ℝ) :
    bit x * a + bit y * a - bit (xor x y) * a = 0 := by
  cases x <;> cases y <;> simp_all [bit, xor]

#print axioms drop
#print axioms test_bound
#print axioms overlap
#print axioms outside

end Pooled.Intersection
