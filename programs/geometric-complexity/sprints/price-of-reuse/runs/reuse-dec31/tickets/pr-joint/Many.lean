import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Mixed reconstruction and a trace estimate with arbitrary erased positions.
P is supplied by the geometric projection argument. -/
namespace JointMany
open Finset

variable {I J K : Type*} [Fintype I] [Fintype J] [DecidableEq J]

omit [Fintype J] in
theorem contract (S : Finset K) (u : K → J → ℝ) (D : K → I → J → ℝ)
    (diff ξ : I → ℝ)
    (h : ∀ i p j, ∑ k ∈ S, u k p * D k i j = if p = j then diff i else 0)
    (p j : J) :
    ∑ k ∈ S, u k p * (∑ i, D k i j * ξ i) =
      if p = j then ∑ i, diff i * ξ i else 0 := by
  simp_rw [mul_sum, ← mul_assoc]
  rw [sum_comm]
  simp_rw [← sum_mul, h]
  by_cases h' : p = j <;> simp [h']

theorem traceBound [DecidableEq K] (S E : Finset K)
    (u v : K → J → ℝ) (P : J → J → ℝ) (a : K → ℝ) (c z : ℝ)
    (h : ∀ p j, ∑ k ∈ S, u k p * v k j = if p = j then c else 0)
    (ker : ∀ k ∈ S, k ∈ E → ∀ j, ∑ p, P j p * u k p = 0)
    (control : ∀ k ∈ S \ E,
        (∑ j, (∑ p, P j p * u k p) * v k j) ≤ z * a k) :
    c * (∑ j, P j j) ≤ z * ∑ k ∈ S \ E, a k := by
  let f : K → ℝ := fun k => ∑ j, (∑ p, P j p * u k p) * v k j
  have eq : ∑ k ∈ S, f k = c * ∑ j, P j j := by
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
  rw [← eq, ← keep, mul_sum]
  exact sum_le_sum control

theorem shear (L r R w W q : ℝ) :
    (w+q*W)*(L+r) + W*(L+R-q*r) =
      (w+q*W+W)*L + w*r + W*R := by ring

#print axioms contract
#print axioms traceBound
#print axioms shear
end JointMany
