import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SharedPayment
open Finset

/-- Each column of a is the signed multiplicity of the two input
ports minus the output port of one gate. No restriction on fan-out. -/
theorem collect {I J : Type*} (w : Finset I) (g : Finset J)
    (a : I → J → ℝ) (load : J → ℝ) (s t z : I → ℝ)
    (h : ∀ i ∈ w, ∑ j ∈ g, a i j * load j = s i - t i) :
    ∑ j ∈ g, load j * ∑ i ∈ w, a i j * z i =
      (∑ i ∈ w, s i * z i) - ∑ i ∈ w, t i * z i := by
  simp_rw [mul_sum]
  rw [sum_comm, ← sum_sub_distrib]
  apply sum_congr rfl
  intro i hi
  rw [← sub_mul, ← h i hi, sum_mul]
  exact sum_congr rfl fun j _ => by ring

/-- The two terms left on each directed mismatch are nonnegative
when the scaled linear readings F and G each lie in [-1/2,1/2]. -/
theorem oriented (F G : ℝ) (a : |F| ≤ 1/2) (b : |G| ≤ 1/2)
    (x y : ℝ) (hx : x = 1 ∨ x = -1) (hy : y = -x) :
    0 ≤ 1 - 2*x*F ∧ 0 ≤ 1 + 2*y*G ∧
      1-x*y-(x-y)*(F+G) = (1-2*x*F)+(1+2*y*G) := by
  obtain ⟨h₁,h₂⟩ := abs_le.mp a
  obtain ⟨h₃,h₄⟩ := abs_le.mp b
  subst y
  rcases hx with rfl | rfl <;>
    exact ⟨by linarith, by linarith, by ring⟩

/-- Aggregate all quadratic differences using one scalar from
each endpoint per sign. The coefficient table need not be symmetric. -/
theorem quadratic {I : Type*} (s : Finset I) (x y : I → ℝ) (a : I → I → ℝ) :
    (∑ i ∈ s, (x i - y i) * ((∑ j ∈ s, a i j * x j) + ∑ j ∈ s, a j i * y j)) =
    (∑ i ∈ s, ∑ j ∈ s, a i j * x i * x j) -
    (∑ i ∈ s, ∑ j ∈ s, a i j * y i * y j) := by
  simp_rw [mul_add, mul_sum]
  rw [sum_add_distrib, sum_comm (f := fun i j => (x i - y i) * (a j i * y j))]
  rw [← sum_add_distrib, ← sum_sub_distrib]
  apply sum_congr rfl
  intro i _
  rw [← sum_add_distrib, ← sum_sub_distrib]
  exact sum_congr rfl fun j _ => by ring

theorem restore (D e weight α q x y : ℝ) :
    D - e*q + e*(q - weight*α*(x-y)) +
      e*weight*α*(x-1) + e*weight*α*(-1-y) = D - 2*e*weight*α := by ring

#print axioms collect
#print axioms oriented
#print axioms quadratic
#print axioms restore
end SharedPayment
