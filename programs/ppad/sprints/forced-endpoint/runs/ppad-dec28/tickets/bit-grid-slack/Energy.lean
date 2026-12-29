import Mathlib.Algebra.Order.Chebyshev
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Nat.Choose.Bounds
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith

/-! From nearby witnesses to a second moment, then from the aggregate
fifth-difference budget to an exact degree bound for the rounded function. -/

namespace SlackEnergy
open Finset
variable {X I : Type} [Fintype X] [Fintype I]

/-- The set chosen to reach a nonzero rounding can depend on the base point.
v is the change on the corresponding coordinate subset, including its sign. -/
theorem nearby (p : X → ℝ) (v : X → I → ℝ) (pick : X → Finset I)
    (a B H : ℝ) (ha : 0 ≤ a) (hB : 0 ≤ B) (hp : ∀ x, 0 ≤ p x)
    (unit : ∑ x, p x = 1) (size : ∀ x, ((pick x).card : ℝ) ≤ B)
    (hit : ∀ x, a ≤ |∑ i ∈ pick x, v x i|)
    (budget : ∑ x, p x * ∑ i, (v x i)^2 ≤ H) : a^2 ≤ B*H := by
  have step (x : X) : a^2 ≤ B * ∑ i, (v x i)^2 := by
    have s : a^2 ≤ (∑ i ∈ pick x, v x i)^2 := by
      rw [← sq_abs (∑ i ∈ pick x, v x i)]
      exact pow_le_pow_left₀ ha (hit x) 2
    have t : (∑ i ∈ pick x, v x i)^2 ≤
        ((pick x).card : ℝ) * ∑ i ∈ pick x, (v x i)^2 :=
      sq_sum_le_card_mul_sum_sq
    apply (s.trans t).trans
    apply mul_le_mul (size x) _ (by positivity) hB
    exact sum_le_sum_of_subset_of_nonneg (subset_univ _) (fun i _ _ => sq_nonneg _)
  have h := sum_le_sum (s := univ) fun x _ => mul_le_mul_of_nonneg_left (step x) (hp x)
  rw [← sum_mul, unit, one_mul] at h
  apply h.trans
  rw [← show B * ∑ x, p x * ∑ i, (v x i)^2 =
      ∑ x, p x * (B * ∑ i, (v x i)^2) from by
    rw [mul_sum]; exact sum_congr rfl fun _ _ => mul_left_comm _ _ _]
  exact mul_le_mul_of_nonneg_left budget hB

omit [Fintype I] in
/-- Rounding errors accumulate over all 32 rows of a fifth difference. -/
theorem errors (t e : I → ℝ) (s : Finset I) (hcard : s.card = 32) (u : ℝ)
    (herr : ∀ i ∈ s, |e i| ≤ u) (hsign : ∀ i ∈ s, |t i| = 1) :
    |∑ i ∈ s, t i * e i| ≤ 32*u := by
  apply (abs_sum_le_sum_abs _ _).trans
  have h : ∑ i ∈ s, |t i * e i| ≤ ∑ _ ∈ s, u := by
    refine sum_le_sum fun i hi => ?_
    rw [abs_mul, hsign i hi, one_mul]
    exact herr i hi
  simpa [sum_const, hcard, nsmul_eq_mul] using h

/-- Index the lower bounds by all five-subsets of a top monomial.
The upper bound comes from orthogonality for the approximating polynomial. -/
theorem degree (n : ℕ) (energy : I → ℝ) (c H : ℝ)
    (hc : 0 ≤ c) (count : Fintype.card I = n.choose 5)
    (low : ∀ i, c ≤ energy i) (high : ∑ i, energy i ≤ H) :
    (((n + 1 - 5 : ℕ) : ℝ)^5 / 120) * c ≤ H := by
  have b : ((n + 1 - 5 : ℕ) : ℝ)^5 / 120 ≤ (n.choose 5 : ℝ) := by
    have h := Nat.pow_le_choose (α := ℝ) 5 n
    norm_num [Nat.factorial] at h
    exact h
  have h := sum_le_sum (s := univ) (fun i _ => low i)
  rw [sum_const, card_univ, count, nsmul_eq_mul] at h
  exact ((mul_le_mul_of_nonneg_right b hc).trans h).trans high

#print axioms nearby
#print axioms errors
#print axioms degree
end SlackEnergy
