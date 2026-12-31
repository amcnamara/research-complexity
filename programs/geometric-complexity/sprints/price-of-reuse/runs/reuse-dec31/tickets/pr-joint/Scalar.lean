import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Trace to scalar reconstruction and an exact common reserve. -/
namespace JointScalar
open Finset
variable {I J K : Type*} [Fintype J] [DecidableEq J]

private theorem sumDiv {X : Type*} (T : Finset X) (g : X → ℝ) (r : ℝ) :
    ∑ a ∈ T, g a / r = (∑ a ∈ T, g a) / r := by
  simp_rw [div_eq_mul_inv, sum_mul]

theorem scalar [DecidableEq K] (S E : Finset K) (u : K → J → ℝ)
    (D : K → I → J → ℝ) (diff : I → ℝ) (P : J → J → ℝ)
    (h : ∀ i p j, ∑ k ∈ S, u k p * D k i j = if p = j then diff i else 0)
    (ker : ∀ k ∈ S, k ∈ E → ∀ j, ∑ p, P j p * u k p = 0)
    (hr : ∑ j, P j j ≠ 0) (i : I) :
    (∑ k ∈ S \ E, ∑ j, ((∑ p, P j p * u k p) / (∑ q, P q q)) * D k i j) =
      diff i := by
  let f : K → ℝ := fun k => ∑ j, (∑ p, P j p * u k p) * D k i j
  have eq : ∑ k ∈ S, f k = diff i * ∑ j, P j j := by
    unfold f
    rw [sum_comm, mul_sum]
    refine sum_congr rfl fun j _ => ?_
    simp_rw [sum_mul, mul_assoc]
    rw [sum_comm]
    simp_rw [← mul_sum, h]
    simp [mul_ite, mul_comm]
  have keep : ∑ k ∈ S \ E, f k = ∑ k ∈ S, f k := by
    apply sum_subset (sdiff_subset)
    intro k hk hk'
    have he : k ∈ E := by
      by_contra hn
      exact hk' (mem_sdiff.mpr ⟨hk,hn⟩)
    simp [f, ker k hk he]
  simp_rw [div_mul_eq_mul_div, sumDiv]
  exact (div_eq_iff hr).mpr (keep.trans eq)

omit [DecidableEq J] in
theorem reserve (w r : J → ℝ) (L b : ℝ) :
    (∑ j, w j * (L+r j+b)) + (∑ j, w j)*(L-b) =
        (∑ j, w j * r j) + 2*L*(∑ j, w j) := by
  rw [sum_mul, ← sum_add_distrib, mul_sum, ← sum_add_distrib]
  exact sum_congr rfl fun _ _ => by ring

/-- A threshold error costs at least one quarter in squared distance. -/
theorem threshold (a x : ℝ) (hb : a = 0 ∨ a = 1)
    (hne : (if x < 1/2 then (0 : ℝ) else 1) ≠ a) :
    1/4 ≤ (a-x)^2 := by
  rcases hb with rfl | rfl <;> split at hne <;> first | contradiction | nlinarith

#print axioms scalar
#print axioms reserve
#print axioms threshold
end JointScalar
