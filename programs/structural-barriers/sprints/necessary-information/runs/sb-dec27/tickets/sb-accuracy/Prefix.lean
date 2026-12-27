import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Max
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! The product estimate with earlier addresses visible to the observer. -/
namespace TableThreshold

open Finset Function

variable {I A M : Type*} [LinearOrder I] [Fintype I] [Fintype A]

/-- Averaging over replacements of one coordinate preserves uniform counting. -/
private theorem replace (i : I) (f : (I → A) → ℝ) :
    (∑ x, f x) * Fintype.card A = ∑ x, ∑ a, f (update x i a) := by
  let swap : (I → A) × A → (I → A) × A := fun p => (update p.1 i p.2, p.1 i)
  have inv : Involutive swap := by
    rintro ⟨x,a⟩
    simp [swap, update_idem, update_eq_self]
  have t := Fintype.sum_equiv (Equiv.mk swap swap inv inv)
    (fun p => f p.1) (fun p => f (update p.1 i p.2))
    (by intro p; change f p.1 = f (swap (swap p)).1; rw [inv p])
  rw [Fintype.sum_prod_type, Fintype.sum_prod_type] at t
  rw [mul_comm]
  simpa only [sum_const, card_univ, nsmul_eq_mul, ← Finset.mul_sum] using t

/-- A score may depend on the entire prefix through the address being scored. -/
private theorem fixedPrefix (T : Finset I) (g : I → (I → A) → ℝ) (E : ℝ)
    (nn : 0 ≤ E)
    (early : ∀ i j, i < j → ∀ x a, g i (update x j a) = g i x)
    (cost : ∀ i x, ∑ a, g i (update x i a)^2 ≤ E) :
    (∑ x, (∏ i ∈ T, g i x)^2) * (Fintype.card A : ℝ)^T.card ≤
      Fintype.card (I → A) * E^T.card := by
  induction T using Finset.induction_on_max with
  | h0 => simp
  | step j S last ih =>
    have off : j ∉ S := fun hj => lt_irrefl j (last j hj)
    let f := fun x => (∏ i ∈ insert j S, g i x)^2
    have one : (∑ x, f x) * Fintype.card A ≤ (∑ x, (∏ i ∈ S, g i x)^2) * E := by
      rw [replace j, Finset.sum_mul]
      refine sum_le_sum fun x _ => ?_
      calc
        _ = (∏ i ∈ S, g i x)^2 * ∑ a, g j (update x j a)^2 := by
          rw [Finset.mul_sum]
          refine sum_congr rfl fun a _ => ?_
          have e : (∏ i ∈ S, g i (update x j a)) = ∏ i ∈ S, g i x :=
            prod_congr rfl fun i hi => early i j (last i hi) x a
          dsimp [f]
          rw [prod_insert off, e, mul_pow, mul_comm]
        _ ≤ _ := mul_le_mul_of_nonneg_left (cost j x) (sq_nonneg _)
    rw [card_insert_of_not_mem off, pow_succ, pow_succ]
    calc
      _ = ((∑ x, f x) * Fintype.card A) * (Fintype.card A : ℝ)^S.card := by ring
      _ ≤ _ := mul_le_mul_of_nonneg_right one (by positivity)
      _ = ((∑ x, (∏ i ∈ S, g i x)^2) * (Fintype.card A : ℝ)^S.card) * E := by ring
      _ ≤ _ := by rw [← mul_assoc]; exact mul_le_mul_of_nonneg_right ih nn

variable [Fintype M]

/-- The prefix version of the second moment bound (5), with no division. -/
theorem jointPrefix (T : Finset I) (hint : (I → A) → M) (g : M → I → (I → A) → ℝ)
    (E : ℝ) (nn : 0 ≤ E)
    (early : ∀ m i j, i < j → ∀ x a, g m i (update x j a) = g m i x)
    (cost : ∀ m i x, ∑ a, g m i (update x i a)^2 ≤ E) :
    (∑ x, (∏ i ∈ T, g (hint x) i x)^2) * (Fintype.card A : ℝ)^T.card ≤
      Fintype.card M * (Fintype.card (I → A) * E^T.card) := by
  calc
    _ ≤ (∑ x : I → A, ∑ m, (∏ i ∈ T, g m i x)^2) * (Fintype.card A : ℝ)^T.card := by
      refine mul_le_mul_of_nonneg_right (sum_le_sum fun x _ => ?_) (by positivity)
      exact single_le_sum (f := fun m => (∏ i ∈ T, g m i x)^2)
        (fun _ _ => sq_nonneg _) (mem_univ (hint x))
    _ ≤ ∑ _m : M, Fintype.card (I → A) * E^T.card := by
      rw [sum_comm, Finset.sum_mul]
      exact sum_le_sum fun m _ => fixedPrefix T (g m) E nn (early m) (cost m)
    _ = _ := by rw [sum_const, card_univ, nsmul_eq_mul]

#print axioms jointPrefix
end TableThreshold
