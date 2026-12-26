import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Coordinatewise arithmetic for weighted star pairs. -/
namespace PairPayment
open Finset

variable {I : Type}

/-- Each expansion coefficient is shared by every coordinate of a vector.
The same adjustment is made in two separate bases. -/
theorem adjust (B : Finset I) (w c : I → ℝ) (a x : ℝ)
    (ha : 0 ≤ a) (ha' : a ≤ 1)
    (bounded : ∀ i ∈ B, -1 ≤ c i ∧ c i ≤ 1)
    (expansion : ∑ i ∈ B, c i * w i = x) :
    (∀ i ∈ B, 0 ≤ (1 - a * c i) / 2 ∧ (1 - a * c i) / 2 ≤ 1) ∧
    (∑ i ∈ B, ((1 - a * c i) / 2) * w i) =
      (∑ i ∈ B, w i) / 2 - a * x / 2 := by
  constructor
  · intro i hi
    have lo := mul_le_mul_of_nonneg_left (bounded i hi).1 ha
    have up := mul_le_mul_of_nonneg_left (bounded i hi).2 ha
    constructor <;> linarith
  · rw [← expansion, mul_sum, div_eq_mul_inv, div_eq_mul_inv, sum_mul, sum_mul,
      ← sum_sub_distrib]
    exact sum_congr rfl fun i _ => by ring

/-- Inserting one full basis pays for the temporary deletion. -/
theorem dominates (B : Finset I) (w c : I → ℝ)
    (nonneg : ∀ i ∈ B, 0 ≤ w i) (upper : ∀ i ∈ B, c i ≤ 1) :
    ∑ i ∈ B, c i * w i ≤ ∑ i ∈ B, w i := by
  apply sum_le_sum
  intro i hi
  simpa using mul_le_mul_of_nonneg_right (upper i hi) (nonneg i hi)

/-- D and T are the old integral value and target. P is the full pending
sum, A the whole basis, x the extra data bit contribution, e the loss.
B is the sum of the new balancing bases, y their integral contribution
after reduction, z the part still pending. -/
theorem bracket (D T P A x e B y z : ℝ)
    (old : D ≤ T) (pending : T ≤ D + P) (full : e ≤ A)
    (pos : 0 ≤ x) (hy : 0 ≤ y) (hz : 0 ≤ z)
    (offset : y + z = B / 2 - (D + P - T + x)) :
    let next := D + P + A + x + y
    D ≤ T ∧ T ≤ next - e ∧ next ≤ T + A + B / 2 ∧ next + z = T + A + B / 2 := by
  dsimp only
  exact ⟨old, by linarith, by linarith, by linarith⟩

/-- A loss upper bound and a gain lower bound at two possibly different
pairs of vector targets combine into a nondecrease of the full score. -/
theorem simultaneous (s : Finset I) (old new : I → ℝ) (e z : I)
    (he : e ∈ s) (hz : z ∈ s) (hne : e ≠ z)
    (e0 e1 z0 z1 : ℝ)
    (delBefore : old e ≤ e1) (delAfter : e0 ≤ new e)
    (addBefore : old z ≤ z0) (addAfter : z1 ≤ new z)
    (order : e1 - e0 ≤ z1 - z0)
    (elsewhere : ∀ i ∈ s, i ≠ e → i ≠ z → old i ≤ new i) :
    ∑ i ∈ s, old i ≤ ∑ i ∈ s, new i := by
  classical
  have hm := mem_erase.mpr ⟨Ne.symm hne, hz⟩
  have rest : ∑ i ∈ (s.erase e).erase z, old i ≤
      ∑ i ∈ (s.erase e).erase z, new i := by
    apply sum_le_sum
    intro i hi
    obtain ⟨a,b⟩ := mem_erase.mp hi
    obtain ⟨c,d⟩ := mem_erase.mp b
    exact elsewhere i d c a
  rw [← add_sum_erase _ _ he, ← add_sum_erase _ new he,
    ← add_sum_erase _ old hm, ← add_sum_erase _ new hm]
  linarith

#print axioms adjust
#print axioms dominates
#print axioms bracket
#print axioms simultaneous
end PairPayment
