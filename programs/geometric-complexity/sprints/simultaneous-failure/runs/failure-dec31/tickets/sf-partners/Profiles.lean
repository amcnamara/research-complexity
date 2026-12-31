import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Local arithmetic of the simultaneous facet test.
Existence of the two preimages and the facet-neighborhood argument
are proved by hand. All losses below refer to the same price.
-/

namespace PartnerProfiles
open Finset

/-- Removing the scaled losing column leaves a zero gap in the
supporting affine hyperplane. -/
theorem residual (t e g r : ℝ) (hg : 0 < g) (small : t * e / g < 1)
    (affine : t * e = t * e / g * g + (1 - t * e / g) * r) :
    r = 0 := by
  rw [div_mul_cancel₀ _ hg.ne'] at affine
  exact (mul_eq_zero.mp (show (1 - t * e / g) * r = 0 by linarith)).resolve_left
    (sub_pos.mpr small).ne'

/-- The relative contributions in *both* lifts are unchanged.
The same t and e work for every losing column, possibly with different g. -/
theorem bothProfiles (t e g x y : ℝ) (ht : 0 < t) (he : 0 < e) (hg : 0 < g) :
    ((t * e / g) * x) / (t * e) = x / g ∧ (t * y) / (t * e) = y / e := by
  constructor <;> field_simp <;> ring

/-- At a column attaining the largest ratio of one slack to the loss,
its maximal coefficient leaves no payment for any other term. -/
theorem sole {I : Type} (A : Finset I) (a : I → ℝ) (g d M : ℝ)
    (hM : 0 < M) (attains : d = M*g) (ha : ∀ i ∈ A, 0 ≤ a i)
    (budget : g = d / M + ∑ i ∈ A, a i) :
    d / M = g ∧ ∀ i ∈ A, a i = 0 := by
  have full : d / M = g := by rw [attains, mul_div_cancel_left₀ _ hM.ne']
  refine ⟨full, ?_⟩
  intro i hi
  have h := single_le_sum ha hi
  exact le_antisymm (by linarith) (ha i hi)

/-- Equality of both normalized masses forces any feasible transport
to use every negative share in full. -/
theorem forced {I J : Type} (A : Finset I) (B : Finset J)
    (x : I → ℝ) (y : J → ℝ) (f : I → J → ℝ)
    (mass : ∑ i ∈ A, x i = ∑ j ∈ B, y j)
    (sent : ∀ i ∈ A, ∑ j ∈ B, f i j = x i)
    (recv : ∀ j ∈ B, ∑ i ∈ A, f i j ≤ y j) :
    ∀ j ∈ B, ∑ i ∈ A, f i j = y j := by
  have hz : ∑ j ∈ B, (y j - ∑ i ∈ A, f i j) = 0 := by
    rw [sum_sub_distrib, sum_comm (s := B), sum_congr rfl sent, mass, sub_self]
  have hn : ∀ j ∈ B, 0 ≤ y j - ∑ i ∈ A, f i j :=
    fun j hj => sub_nonneg.mpr (recv j hj)
  intro j hj
  exact le_antisymm (recv j hj) (by linarith [single_le_sum hn hj])

/-- The product of the two profiles attains these marginals for
arbitrary finite lists. -/
theorem product {I J : Type} (A : Finset I) (B : Finset J)
    (x : I → ℝ) (y : J → ℝ) (hx : ∑ i ∈ A, x i = 1)
    (hy : ∑ j ∈ B, y j = 1) :
    (∀ i, ∑ j ∈ B, x i * y j = x i) ∧
      ∀ j, ∑ i ∈ A, x i * y j = y j := by
  constructor
  · intro i
    rw [← mul_sum, hy, mul_one]
  · intro j
    rw [← sum_mul, hx, one_mul]

#print axioms residual
#print axioms bothProfiles
#print axioms sole
#print axioms forced
#print axioms product
end PartnerProfiles
