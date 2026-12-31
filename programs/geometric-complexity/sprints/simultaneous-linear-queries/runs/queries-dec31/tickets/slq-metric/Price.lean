import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
The finite trace estimates (2), (8) and (16).
K indexes eigenvectors, J test directions, I the correcting functions.
The orthonormal frames and exceptional set are inputs. No invertibility of
the covariance in the original label space is required.
-/

open Finset
namespace SLQMetric

variable {K J I : Type*} [Fintype K] [Fintype J] [Fintype I]

/-- A floor except on a specified finite set, charged by diagonal mass. -/
theorem floorMass (bad : Finset K) (e m : K → ℝ) (b total cap : ℝ)
    (he : ∀ k, 0 ≤ e k) (hm : ∀ k, 0 ≤ m k) (hb : 0 ≤ b)
    (floor : ∀ k, k ∉ bad → b ≤ e k)
    (mass : total ≤ ∑ k, m k) (limited : ∀ k ∈ bad, m k ≤ cap) :
    b * (total - bad.card * cap) ≤ ∑ k, e k * m k := by
  classical
  have hbad : ∑ k ∈ bad, m k ≤ bad.card * cap := by
    calc
      _ ≤ ∑ _k ∈ bad, cap := sum_le_sum limited
      _ = _ := by rw [sum_const, nsmul_eq_mul]
  have split := sum_add_sum_compl bad m
  calc
    _ ≤ b * ∑ k ∈ badᶜ, m k := mul_le_mul_of_nonneg_left (by linarith) hb
    _ = ∑ k ∈ badᶜ, b * m k := by rw [mul_sum]
    _ ≤ ∑ k ∈ badᶜ, e k * m k := sum_le_sum fun k hk =>
      mul_le_mul_of_nonneg_right (floor k (mem_compl.mp hk)) (hm k)
    _ ≤ _ := sum_le_sum_of_subset_of_nonneg (subset_univ _)
      (fun k _ _ => mul_nonneg (he k) (hm k))

/-- In the eigenbasis each row has a preimage of squared norm at most A2.
This is the restriction estimate (16) multiplied by A2. -/
theorem transfer (bad : Finset K) (e : K → ℝ) (p lift : J → K → ℝ)
    (b A2 C2 : ℝ) (hb : 0 ≤ b) (ha : 0 < A2)
    (he : ∀ k, 0 ≤ e k) (floor : ∀ k, k ∉ bad → b ≤ e k)
    (pre : ∀ j, ∑ k, lift j k * p j k = 1)
    (size : ∀ j, ∑ k, (lift j k)^2 ≤ A2)
    (bound : ∀ k ∈ bad, ∑ j, (p j k)^2 ≤ C2) :
    b * ((Fintype.card J : ℝ) - bad.card * (A2 * C2)) ≤
      A2 * ∑ k, e k * ∑ j, (p j k)^2 := by
  have row (j : J) : (1 : ℝ) ≤ A2 * ∑ k, (p j k)^2 := by
    have h := sum_mul_sq_le_sq_mul_sq (univ : Finset K) (lift j) (p j)
    rw [pre j, one_pow] at h
    exact h.trans (mul_le_mul_of_nonneg_right (size j)
      (sum_nonneg fun _ _ => sq_nonneg _))
  let m := fun k => A2 * ∑ j, (p j k)^2
  have mass : (Fintype.card J : ℝ) ≤ ∑ k, m k := by
    calc
      _ = ∑ _j : J, (1 : ℝ) := by simp
      _ ≤ ∑ j, A2 * ∑ k, (p j k)^2 := sum_le_sum fun j _ => row j
      _ = _ := by simp only [m, ← mul_sum]; rw [sum_comm]
  have cap : ∀ k ∈ bad, m k ≤ A2 * C2 := fun k hk =>
    mul_le_mul_of_nonneg_left (bound k hk) ha.le
  have pos : ∀ k, 0 ≤ m k := fun _ => mul_nonneg ha.le
    (sum_nonneg fun _ _ => sq_nonneg _)
  refine (floorMass bad e m b _ _ he pos hb floor mass cap).trans_eq ?_
  rw [mul_sum]
  exact sum_congr rfl fun k _ => by dsimp [m]; ring

/-- Combining the functional projection bound for cheap directions with
the trivial contraction bound elsewhere, allowing arbitrary repetitions. -/
theorem price (t normSq cost : I → ℝ) (cheap : I → Prop)
    (cut base : ℝ) (hc : 0 ≤ cut) (h1 : cut ≤ 1)
    (mass : base ≤ ∑ i, t i)
    (small : ∀ i, cheap i → t i ≤ cost i * normSq i)
    (expensive : ∀ i, ¬ cheap i → cut ≤ cost i)
    (proj : ∀ i, t i ≤ normSq i) (tpos : ∀ i, 0 ≤ t i) :
    cut * base ≤ ∑ i, cost i * normSq i := by
  refine (mul_le_mul_of_nonneg_left mass hc).trans ?_
  rw [mul_sum]
  refine sum_le_sum fun i _ => ?_
  by_cases h : cheap i
  · exact (mul_le_of_le_one_left (tpos i) h1).trans (small i h)
  · exact mul_le_mul (expensive i h) (proj i) (tpos i) (hc.trans (expensive i h))

#print axioms floorMass
#print axioms transfer
#print axioms price
end SLQMetric
