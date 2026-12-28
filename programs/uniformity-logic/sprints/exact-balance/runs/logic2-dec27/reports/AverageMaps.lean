import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace AverageMaps
open Finset
variable {ι : Type}

/-- p is the probability of staying under a cap, and c is the cap plus one.
The sampling and fresh-pair arguments give occ and cover respectively. -/
theorem price (I : Finset ι) (p c B : ι → ℚ) (d : ℚ) (hd : 0 < d)
    (hc : ∀ i ∈ I, 0 < c i)
    (hp : ∀ i ∈ I, 0 ≤ p i)
    (cap : ∀ i ∈ I, p i ≤ 1)
    (occ : ∀ i ∈ I, d^2 * p i ≤ 256 * B i * c i)
    (cover : d ≤ 4 * ∑ i ∈ I, p i * c i) :
    d^5 ≤ 16384 * (∑ i ∈ I, B i) * (∑ i ∈ I, (c i)^2)^2 := by
  let W := ∑ i ∈ I, p i * c i
  let U := ∑ i ∈ I, p i
  let Q := ∑ i ∈ I, (c i)^2
  let P := ∑ i ∈ I, B i
  let R := ∑ i ∈ I, p i / c i
  have hW : 0 < W := by change d ≤ 4 * W at cover; linarith
  have hU : 0 ≤ U := sum_nonneg hp
  have hQ : 0 ≤ Q := sum_nonneg fun _ _ => sq_nonneg _
  have first : W^2 ≤ U * Q := by
    refine (sum_sq_le_sum_mul_sum_of_sq_eq_mul I (r := fun i => p i * c i)
      (f := p) (g := fun i => p i * (c i)^2) hp
      (fun i hi => mul_nonneg (hp i hi) (sq_nonneg _)) (fun _ _ => by ring)).trans ?_
    apply mul_le_mul_of_nonneg_left _ hU
    exact sum_le_sum fun i hi => mul_le_of_le_one_left (sq_nonneg _) (cap i hi)
  have second : U^2 ≤ R * W := by
    refine sum_sq_le_sum_mul_sum_of_sq_eq_mul I
      (fun i hi => div_nonneg (hp i hi) (hc i hi).le)
      (fun i hi => mul_nonneg (hp i hi) (hc i hi).le) ?_
    intro i hi
    rw [← mul_assoc, mul_right_comm, div_mul_cancel₀ _ (hc i hi).ne', sq]
  have charge : d^2 * R ≤ 256 * P := by
    unfold R P
    rw [mul_sum, mul_sum]
    refine sum_le_sum fun i hi => ?_
    rw [← mul_div_assoc]
    exact (div_le_iff₀ (hc i hi)).mpr (occ i hi)
  have total : d^2 * W^3 ≤ 256 * P * Q^2 := by
    apply le_of_mul_le_mul_right _ hW
    calc
      _ = d^2 * (W^2)^2 := by ring
      _ ≤ d^2 * (U * Q)^2 :=
        mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (sq_nonneg _) first 2) (sq_nonneg _)
      _ = d^2 * U^2 * Q^2 := by ring
      _ ≤ d^2 * (R * W) * Q^2 := mul_le_mul_of_nonneg_right
        (mul_le_mul_of_nonneg_left second (sq_nonneg _)) (sq_nonneg _)
      _ = d^2 * R * (Q^2 * W) := by ring
      _ ≤ 256 * P * (Q^2 * W) :=
        mul_le_mul_of_nonneg_right charge (mul_nonneg (sq_nonneg _) hW.le)
      _ = _ := by ring
  calc
    _ = d^2 * d^3 := by ring
    _ ≤ d^2 * (4*W)^3 :=
      mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hd.le cover 3) (sq_nonneg _)
    _ = 64 * (d^2 * W^3) := by ring
    _ ≤ 64 * (256 * P * Q^2) := mul_le_mul_of_nonneg_left total (by norm_num)
    _ = 16384 * P * Q^2 := by ring

#print axioms price
end AverageMaps
