import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Grouped
open Finset

/-- On the atypical set, four times joint mass is bounded by product mass.
    u is the reference mass, w and p the joint and product densities. -/
theorem split {ι : Type*} (S : Finset ι) (u w p : ι → ℝ) (D : ℝ)
    (hu : ∀ i ∈ S, 0 ≤ u i) (hw : ∀ i ∈ S, w i ≤ D)
    (hp : ∀ i ∈ S, 4 * D ≤ p i) (hm : ∑ i ∈ S, u i * p i ≤ 1) :
    ∑ i ∈ S, u i * w i ≤ 1 / 4 := by
  have h : 4 * ∑ i ∈ S, u i * w i ≤ ∑ i ∈ S, u i * p i := by
    rw [Finset.mul_sum]
    apply Finset.sum_le_sum
    intro i hi
    rw [mul_left_comm]
    exact mul_le_mul_of_nonneg_left (by linarith [hw i hi, hp i hi]) (hu i hi)
  linarith

/-- Two equal levels imply simultaneous mixed and unmixed constraints. -/
theorem masks {ι : Type*} (S : Finset ι) (a b c d : ι → ℝ) (t : ℝ)
    (plus : ∑ i ∈ S, (a i + b i) * (c i + d i) = t)
    (minus : ∑ i ∈ S, (a i - b i) * (c i - d i) = t) :
    (∑ i ∈ S, (a i * d i + b i * c i)) = 0 ∧
    (∑ i ∈ S, (a i * c i + b i * d i)) = t := by
  simp only [add_mul, mul_add, sub_mul, mul_sub, sum_add_distrib,
    sum_sub_distrib] at *
  constructor <;> linarith

/-- Two rank-one matrices whose sum is singular have a common direction. -/
theorem ruling (a b c d e f g h : ℝ)
    (sing : (a*c+e*g)*(b*d+f*h) - (a*d+e*h)*(b*c+f*g) = 0) :
    a*f-b*e = 0 ∨ c*h-d*g = 0 := by
  apply mul_eq_zero.mp
  calc
    _ = (a*c+e*g)*(b*d+f*h) - (a*d+e*h)*(b*c+f*g) := by ring
    _ = 0 := sing

#print axioms split
#print axioms masks
#print axioms ruling
end Grouped
