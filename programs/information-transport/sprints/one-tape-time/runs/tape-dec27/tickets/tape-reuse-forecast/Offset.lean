import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Algebra.GeomSum
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace GridForecast
open Finset

/-- A signed mass z may already be restricted to a movement budget.
    q is the fraction of unusable offsets, n the fraction usable with
    near forecast. The remaining fraction f may have either sign of
    correlation. Each far term after j failures must be bounded separately. -/
theorem firstGood {ι : Type} (s : Finset ι) (z q n f : ι → ℝ) (L : ℕ)
    (G err γ : ℝ) (γ0 : 0 ≤ γ)
    (q0 : ∀ i ∈ s, 0 ≤ q i) (q1 : ∀ i ∈ s, q i ≤ γ)
    (n0 : ∀ i ∈ s, 0 ≤ n i)
    (part : ∀ i ∈ s, n i + f i = 1 - q i)
    (mass : (∑ i ∈ s, |z i|) ≤ 1)
    (near : (∑ i ∈ s, |z i| * n i) ≤ G)
    (far : ∀ j ∈ range L, |∑ i ∈ s, z i * f i * q i ^ j| ≤ err) :
    |∑ i ∈ s, z i| ≤ G * (∑ j ∈ range L, γ ^ j) + L * err + γ ^ L := by
  have decomp : (∑ i ∈ s, z i) =
      (∑ i ∈ s, z i * n i * (∑ j ∈ range L, q i ^ j)) +
      (∑ j ∈ range L, ∑ i ∈ s, z i * f i * q i ^ j) +
      (∑ i ∈ s, z i * q i ^ L) := by
    rw [sum_comm (s := range L) (t := s), ← sum_add_distrib, ← sum_add_distrib]
    apply sum_congr rfl
    intro i hi
    rw [← mul_sum, ← add_mul, ← mul_add, part i hi, mul_assoc, mul_neg_geom_sum]
    ring
  have bnear : |∑ i ∈ s, z i * n i * (∑ j ∈ range L, q i ^ j)| ≤
      G * (∑ j ∈ range L, γ ^ j) := by
    refine (abs_sum_le_sum_abs _ _).trans ?_
    refine le_trans ?_ (mul_le_mul_of_nonneg_right near
      (show 0 ≤ ∑ j ∈ range L, γ ^ j from sum_nonneg fun j _ => pow_nonneg γ0 j))
    rw [sum_mul]
    apply sum_le_sum
    intro i hi
    have nq := q0 i hi
    have nn := n0 i hi
    have ps : 0 ≤ ∑ j ∈ range L, q i ^ j := sum_nonneg fun j _ => pow_nonneg nq j
    rw [abs_mul, abs_mul, abs_of_nonneg nn, abs_of_nonneg ps]
    exact mul_le_mul_of_nonneg_left (sum_le_sum fun j _ => pow_le_pow_left₀ nq (q1 i hi) j)
      (mul_nonneg (abs_nonneg _) nn)
  have bfar : |∑ j ∈ range L, ∑ i ∈ s, z i * f i * q i ^ j| ≤ L * err := by
    refine (abs_sum_le_sum_abs _ _).trans ?_
    simpa only [card_range, nsmul_eq_mul] using
      sum_le_card_nsmul (range L) (fun j => |∑ i ∈ s, z i * f i * q i ^ j|) err far
  have blast : |∑ i ∈ s, z i * q i ^ L| ≤ γ ^ L := by
    refine (abs_sum_le_sum_abs _ _).trans ?_
    calc
      _ ≤ ∑ i ∈ s, |z i| * γ ^ L := by
        apply sum_le_sum
        intro i hi
        rw [abs_mul, abs_of_nonneg (pow_nonneg (q0 i hi) L)]
        exact mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (q0 i hi) (q1 i hi) L)
          (abs_nonneg _)
      _ = (∑ i ∈ s, |z i|) * γ ^ L := (sum_mul ..).symm
      _ ≤ γ ^ L := by simpa only [one_mul] using
          mul_le_mul_of_nonneg_right mass (pow_nonneg γ0 L)
  rw [decomp]
  exact (abs_add_le _ _).trans
    (add_le_add ((abs_add_le _ _).trans (add_le_add bnear bfar)) blast)

#print axioms firstGood
end GridForecast
