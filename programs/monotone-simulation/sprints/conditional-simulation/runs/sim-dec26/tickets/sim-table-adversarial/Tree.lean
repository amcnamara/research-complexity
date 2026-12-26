import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace Adversarial
open Finset
variable {I : Type} [DecidableEq I]

/-- Sum of weights of all paths of length n inside E, starting after S.
    The next weights may depend on the whole current challenged set. -/
noncomputable def paths (w : Finset I → I → ℝ) (E : Finset I) :
    ℕ → Finset I → ℝ
  | 0, _ => 1
  | n+1, S => ∑ i ∈ E \ S, w S i * paths w E n (insert i S)

theorem total {w : Finset I → I → ℝ} {E : Finset I} {W : ℝ}
    (nonneg : ∀ S i, 0 ≤ w S i) (pos : 0 ≤ W)
    (cap : ∀ S, ∑ i ∈ E \ S, w S i ≤ W) (n : ℕ) (S : Finset I) :
    paths w E n S ≤ W^n := by
  induction n generalizing S with
  | zero => simp [paths]
  | succ n ih =>
    rw [paths, pow_succ']
    calc
      _ ≤ ∑ i ∈ E \ S, w S i * W^n := sum_le_sum fun i _ =>
        mul_le_mul_of_nonneg_left (ih _) (nonneg S i)
      _ ≤ _ := by
        rw [← sum_mul]
        exact mul_le_mul_of_nonneg_right (cap S) (pow_nonneg pos n)

/-- At a failing erasure E, every admissible prefix leaves unit
    outgoing weight among unused indices of E. -/
theorem inside {w : Finset I → I → ℝ} {E : Finset I} {m : ℕ}
    (nonneg : ∀ S i, 0 ≤ w S i)
    (step : ∀ S ⊆ E, S.card < m → 1 ≤ ∑ i ∈ E \ S, w S i)
    (n : ℕ) (S : Finset I) (sub : S ⊆ E) (room : S.card + n ≤ m) :
    1 ≤ paths w E n S := by
  induction n generalizing S with
  | zero => simp [paths]
  | succ n ih =>
    rw [paths]
    apply (step S sub (by omega)).trans
    apply sum_le_sum
    intro i hi
    obtain ⟨mem, fresh⟩ := mem_sdiff.mp hi
    have slots : (insert i S).card + n ≤ m := by
      rw [card_insert_of_not_mem fresh]
      omega
    simpa using mul_le_mul_of_nonneg_left
      (ih (insert i S) (insert_subset mem sub) slots) (nonneg S i)

/-- A newly exposed set with total blocked fraction below half cannot
    destroy more than half of the previous success probability. -/
theorem retained (U : Finset I) (z : I → ℝ)
    (bounds : ∀ i ∈ U, 0 ≤ z i ∧ z i ≤ 1) :
    1 - ∑ i ∈ U, z i ≤ ∏ i ∈ U, (1-z i) := by
  induction U using Finset.induction_on with
  | empty => simp
  | @insert i U fresh ih =>
    have sub := fun j (h : j ∈ U) => bounds j (mem_insert_of_mem h)
    obtain ⟨lo, hi⟩ := bounds i (mem_insert_self _ _)
    have s : 0 ≤ ∑ j ∈ U, z j := sum_nonneg (fun j h => (sub j h).1)
    rw [sum_insert fresh, prod_insert fresh]
    apply le_trans _ (mul_le_mul_of_nonneg_left (ih sub) (sub_nonneg.mpr hi))
    nlinarith [mul_nonneg lo s]

#print axioms total
#print axioms inside
#print axioms retained
end Adversarial
