import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PrivateFolds
open Finset Real

/-- Centered Laplace bound from comparison with one translate of a maximizer. -/
theorem translated {ι : Type*} [Fintype ι] (a b : ι → ℝ) (z c d : ℝ)
    (hz : 0 < z)
    (h : ∑ i, exp (a i + b i) ≤ z * exp (c + d)) :
    ∑ i, exp (a i) / z * exp (b i - c) ≤ exp d := by
  calc
    _ = (∑ i, exp (a i + b i)) / (z * exp c) := by
      rw [div_eq_mul_inv (∑ i, exp (a i + b i)), sum_mul]
      apply sum_congr rfl
      intro i _
      rw [exp_sub, exp_add]
      ring
    _ ≤ exp d := by
      apply (div_le_iff₀ (mul_pos hz (exp_pos c))).2
      rw [exp_add] at h
      convert h using 1
      ring

/-- Compute a local inner product with the reference density changed to m. -/
theorem reference {ι : Type*} [Fintype ι] (w x y m : ι → ℝ)
    (hm : ∀ i, 0 < m i)
    (hx : ∑ i, w i * x i = 1) (hy : ∑ i, w i * y i = 1)
    (hn : ∑ i, w i * m i = 1) :
    ∑ i, w i * x i * y i / m i =
      1 + ∑ i, w i * ((x i - m i) / m i) * (y i - m i) := by
  have he : ∑ i, w i * x i * y i / m i =
      ∑ i, (w i * x i + w i * y i - w i * m i +
        w i * ((x i - m i) / m i) * (y i - m i)) := by
    refine sum_congr rfl fun i _ => ?_
    have hi := hm i
    field_simp
    ring
  rw [he, sum_add_distrib, sum_sub_distrib, sum_add_distrib, hx, hy, hn]
  ring

/-- Product of local overlaps is controlled by the exponential of the sum. -/
theorem tensor {ι : Type*} (s : Finset ι) (g : ι → ℝ)
    (h : ∀ i ∈ s, 0 ≤ 1 + g i) :
    ∏ i ∈ s, (1 + g i) ≤ exp (∑ i ∈ s, g i) := by
  rw [exp_sum]
  apply prod_le_prod h
  intro i _
  rw [add_comm]
  exact add_one_le_exp _

#print axioms translated
#print axioms reference
#print axioms tensor
end PrivateFolds
