import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! A path with one extra step from its final vertex to a reference value.
Use the law on (mask, path), and keep the mask as part of the edge label. -/
namespace LiftComparison

noncomputable section
open Finset

variable {P I A : Type} [Fintype P] [Fintype I] [Fintype A] [DecidableEq A]

/-- Use weights on labels that dominate their actual probabilities. -/
theorem push (p : P → ℝ) (e : P → A) (d q : A → ℝ)
    (cap : ∀ a, (∑ z, if e z = a then p z else 0) ≤ q a) :
    ∑ z, p z * (d (e z)) ^ 2 ≤ ∑ a, q a * (d a) ^ 2 := by
  calc
    _ = ∑ a, (∑ z, if e z = a then p z else 0) * (d a) ^ 2 := by
      simp_rw [sum_mul, ite_mul, zero_mul]
      rw [sum_comm]
      simp
    _ ≤ _ := sum_le_sum fun a _ => mul_le_mul_of_nonneg_right (cap a) (sq_nonneg _)

/-- The last label can be an endpoint with difference to its mask mean.
The telescoping sum may use either orientation at each of the other steps. -/
theorem bridge (p : P → ℝ) (e : I → P → A) (d q : I → A → ℝ)
    (jump : I → P → ℝ) (gap : P → ℝ)
    (hp : ∀ z, 0 ≤ p z)
    (tel : ∀ z, gap z = ∑ i, jump i z)
    (orient : ∀ i z, (jump i z)^2 = (d i (e i z))^2)
    (cap : ∀ i a, (∑ z, if e i z = a then p z else 0) ≤ q i a) :
    ∑ z, p z * (gap z)^2 ≤
      (Fintype.card I : ℝ) * ∑ i, ∑ a, q i a * (d i a)^2 := by
  have single (z : P) : (gap z)^2 ≤ (Fintype.card I : ℝ) * ∑ i, (jump i z)^2 := by
    rw [tel]
    simpa using sum_mul_sq_le_sq_mul_sq univ (fun _ : I => (1 : ℝ)) (fun i => jump i z)
  calc
    _ ≤ ∑ z, p z * ((Fintype.card I : ℝ) * ∑ i, (jump i z)^2) :=
      sum_le_sum fun z _ => mul_le_mul_of_nonneg_left (single z) (hp z)
    _ = (Fintype.card I : ℝ) * ∑ i, ∑ z, p z * (d i (e i z))^2 := by
      simp_rw [orient, mul_left_comm (p _ ) (Fintype.card I : ℝ), ← mul_sum]
      congr 1
      simp_rw [mul_sum]
      rw [sum_comm]
    _ ≤ _ := mul_le_mul_of_nonneg_left
      (sum_le_sum fun i _ => push p (e i) (d i) (q i) (cap i)) (Nat.cast_nonneg _)

/-- One may cancel a columnwise constant agreement kernel on rejection.
Ordinary acceptance and the signed contribution are separate terms. -/
theorem signed_remainder (allColumns badColumns rareColumns t v : ℝ)
    (split : allColumns = badColumns + rareColumns)
    (h : allColumns ^ 2 ≤ t) (k : rareColumns ^ 2 ≤ v) :
    badColumns ^ 2 ≤ 2 * (t + v) := by
  rw [split] at h
  nlinarith [sq_nonneg (badColumns + 2 * rareColumns)]

#print axioms push
#print axioms bridge
#print axioms signed_remainder
end
end LiftComparison
