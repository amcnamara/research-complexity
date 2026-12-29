import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Chebyshev
import Mathlib.Data.Real.Basic
import Mathlib.Data.Nat.Factorial.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- The conditional energy argument in order.md, using counting measure.
   The transforms used to supply the hypotheses are external to this file. -/
namespace UnaryOrder
open Finset

variable {I J D : Type}

/-- There are k possible next indices. In an orthonormal suffix basis,
    a i j is the *already divided* live weight in slot j at frequency i.
    Each child therefore has energy at most B before division by k. -/
theorem disjoint_step (freq : Finset I) (slots : Finset J) (dead : Finset D)
    (a : I → J → ℝ) (b : I → D → ℝ) {k B : ℝ}
    (size : (slots.card : ℝ) = k) (hk : 0 < k)
    (child : ∀ j ∈ slots, k^2 * (∑ i ∈ freq, (a i j)^2) ≤ B)
    (op : ∀ i ∈ freq, (∑ d ∈ dead, (b i d)^2) ≤ 3 * ∑ j ∈ slots, (a i j)^2) :
    k * (∑ i ∈ freq, ((∑ j ∈ slots, (a i j)^2) + ∑ d ∈ dead, (b i d)^2)) ≤ 4*B := by
  have live : k * (∑ i ∈ freq, ∑ j ∈ slots, (a i j)^2) ≤ B := by
    apply le_of_mul_le_mul_left _ hk
    rw [← mul_assoc, ← sq, sum_comm, mul_sum]
    refine (sum_le_sum child).trans ?_
    simp [size]
  have e : (∑ i ∈ freq, ((∑ j ∈ slots, (a i j)^2) + ∑ d ∈ dead, (b i d)^2))
          ≤ 4 * ∑ i ∈ freq, ∑ j ∈ slots, (a i j)^2 := by
    rw [mul_sum]
    refine sum_le_sum fun i hi => ?_
    linarith only [op i hi]
  apply (mul_le_mul_of_nonneg_left e hk.le).trans
  rw [mul_left_comm]
  exact mul_le_mul_of_nonneg_left live (by norm_num)

/-- E k bounds the energy with k+1 rows left, one of which is fixed as start. -/
theorem factorial_decay (E : ℕ → ℝ) (init : E 0 ≤ 4)
    (step : ∀ k : ℕ, (k+1 : ℝ) * E (k+1) ≤ 4 * E k) (k : ℕ) :
    (k.factorial : ℝ) * E k ≤ 4^(k+1) := by
  induction k with
  | zero => simpa using init
  | succ k ih =>
    rw [Nat.factorial_succ, Nat.cast_mul, Nat.cast_succ, pow_succ _ (k+1)]
    calc
      _ = (k.factorial : ℝ) * ((k+1 : ℝ) * E (k+1)) := by ring
      _ ≤ (k.factorial : ℝ) * (4 * E k) :=
        mul_le_mul_of_nonneg_left (step k) (Nat.cast_nonneg _)
      _ = ((k.factorial : ℝ) * E k) * 4 := by ring
      _ ≤ _ := mul_le_mul_of_nonneg_right ih (by norm_num)

theorem variation (atoms : Finset I) (μ : I → ℝ) :
    (∑ i ∈ atoms, |μ i|)^2 ≤ (atoms.card : ℝ) * ∑ i ∈ atoms, (μ i)^2 := by
  have h : (∑ i ∈ atoms, |μ i|)^2 ≤ (atoms.card : ℝ) * ∑ i ∈ atoms, |μ i|^2 :=
    sq_sum_le_card_mul_sum_sq
  simpa only [sq_abs] using h

/-- Error is pointwise on the support of the test. No condition is imposed elsewhere. -/
theorem pointwise_loss (atoms : Finset I) (μ truth approx : I → ℝ) (η : ℝ)
    (unit : ∑ i ∈ atoms, μ i * truth i = 1)
    (err : ∀ i ∈ atoms, |approx i - truth i| ≤ η) :
    1 - (∑ i ∈ atoms, |μ i|) * η ≤ ∑ i ∈ atoms, μ i * approx i := by
  rw [← unit, sub_le_comm, ← sum_sub_distrib, sum_mul]
  refine sum_le_sum fun i hi => ?_
  rw [← mul_sub]
  apply (le_abs_self _).trans
  rw [abs_mul, abs_sub_comm]
  exact mul_le_mul_of_nonneg_left (err i hi) (abs_nonneg _)

#print axioms disjoint_step
#print axioms factorial_decay
#print axioms variation
#print axioms pointwise_loss
end UnaryOrder
