import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith

/-!
Fixed-history lemmas for the two Poisson lower bounds.
The history can have a countably supported law. Only the hidden
assignments and the shot occurrences on this path are finite here.
-/
namespace PoissonReview
open Real Finset

theorem divergence (u v : ℝ) (hu : 0 < u) (hv : 0 < v) :
    u * log (u / v) + v - u ≤ (u - v)^2 / v := by
  have h := mul_le_mul_of_nonneg_left (log_le_sub_one_of_pos (div_pos hu hv)) hu.le
  apply le_trans (b := u * (u / v - 1) + v - u) (by linarith)
  apply le_of_eq
  field_simp
  ring

variable {X I : Type*} [Fintype X] [Fintype I]

/-- On one observed transcript, p is the posterior of the hidden layout,
q its prior. An exponential moment bound only under q suffices. -/
theorem tilted (p q f : X → ℝ) (L : ℝ)
    (hp : ∀ x, 0 ≤ p x) (hq : ∀ x, 0 < q x) (mp : ∑ x, p x = 1)
    (moment : ∑ x, q x * exp (f x - L) ≤ 1) :
    ∑ x, p x * f x ≤ L + ∑ x, p x * log (p x / q x) := by
  have one (x : X) :
      p x * (f x - L - log (p x / q x) + 1) ≤ q x * exp (f x - L) := by
    rcases (hp x).eq_or_lt with z | pos
    · rw [← z, zero_mul]
      exact (mul_pos (hq x) (exp_pos _)).le
    have h := mul_le_mul_of_nonneg_left
      (add_one_le_exp (f x - L - log (p x / q x))) pos.le
    rw [exp_sub, exp_log (div_pos pos (hq x))] at h
    apply h.trans
    apply le_of_eq
    have qpos := hq x
    field_simp
    exact mul_comm _ _
  have h := (sum_le_sum (s := univ) fun x _ => one x).trans moment
  simp only [mul_add, mul_sub, mul_one, sum_add_distrib, sum_sub_distrib,
    ← sum_mul, mp] at h
  linarith

/-- z is the indicator of crossing a predictable information threshold.
The sum of charges can be arbitrary on this history. The estimate is
linear in that sum and in the posterior information separately. -/
theorem crossing (p q z : X → ℝ) (cost : I → ℝ) (f : I → X → ℝ) (L b : ℝ)
    (hp : ∀ x, 0 ≤ p x) (hq : ∀ x, 0 < q x)
    (mp : ∑ x, p x = 1) (mq : ∑ x, q x = 1)
    (hL : 0 ≤ L) (hb : 0 < b) (hc : ∀ i, 0 ≤ cost i)
    (cap : ∀ x, z x ≤ 1) (bill : ∀ x, z x ≤ ∑ i, cost i * f i x)
    (moment : ∀ i, ∑ x, q x * exp (f i x - L) ≤ 1) :
    (∑ x, p x * z x) ≤ (∑ i, cost i) / b +
      b * (L + ∑ x, p x * log (p x / q x)) := by
  let D := L + ∑ x, p x * log (p x / q x)
  have pos : 0 ≤ D := by
    have h := tilted p q (fun _ => 0) 0 hp hq mp (by simpa using mq.le)
    simp only [mul_zero, sum_const_zero, zero_add] at h
    exact add_nonneg hL h
  rcases le_total (∑ i, cost i) b with small | big
  · calc
      _ ≤ ∑ x, p x * ∑ i, cost i * f i x :=
        sum_le_sum fun x _ => mul_le_mul_of_nonneg_left (bill x) (hp x)
      _ = ∑ i, cost i * ∑ x, p x * f i x := by
        simp only [mul_sum]
        rw [sum_comm]
        exact sum_congr rfl fun i _ => sum_congr rfl fun x _ => mul_left_comm _ _ _
      _ ≤ ∑ i, cost i * D := sum_le_sum fun i _ =>
        mul_le_mul_of_nonneg_left (tilted p q _ L hp hq mp (moment i)) (hc i)
      _ ≤ b * D := by
        rw [← sum_mul]
        exact mul_le_mul_of_nonneg_right small pos
      _ ≤ _ := le_add_of_nonneg_left (div_nonneg (sum_nonneg fun i _ => hc i) hb.le)
  · calc
      _ ≤ ∑ x, p x * 1 := sum_le_sum fun x _ =>
        mul_le_mul_of_nonneg_left (cap x) (hp x)
      _ = 1 := by simpa using mp
      _ ≤ (∑ i, cost i) / b := (one_le_div hb).mpr big
      _ ≤ _ := le_add_of_nonneg_right (mul_nonneg hb.le pos)

#print axioms PoissonReview.divergence
#print axioms PoissonReview.tilted
#print axioms PoissonReview.crossing
end PoissonReview
