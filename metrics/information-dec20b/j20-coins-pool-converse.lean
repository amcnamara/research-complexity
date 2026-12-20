import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PoolConverse
open Finset

/-- A weighted triangular estimate after per-output Cauchy.
f and g store squares, t includes the weights on both sides. -/
theorem transport {ι : Type} [Fintype ι] (f g : ι → ℝ) (t : ι → ι → ℝ)
    (K : ℝ) (pos : ∀ i, 0 ≤ f i)
    (rows : ∀ j, g j ≤ ∑ i, t i j * f i)
    (cols : ∀ i, ∑ j, t i j ≤ K) :
    ∑ j, g j ≤ K * ∑ i, f i := by
  calc
    _ ≤ ∑ j, ∑ i, t i j * f i := sum_le_sum fun j _ => rows j
    _ = ∑ i, ∑ j, t i j * f i := sum_comm
    _ ≤ ∑ i, K * f i := by
      refine sum_le_sum fun i _ => ?_
      rw [← sum_mul]
      exact mul_le_mul_of_nonneg_right (cols i) (pos i)
    _ = _ := (mul_sum _ _ _).symm

/-- Complementary memberships give equal half-averaged derivative ratios.
D and F are evaluations after setting the singleton record to zero. -/
theorem complement (D F d₁ d₂ f₁ f₂ m : ℝ)
    (hd : d₁ + d₂ = m * D) (hf : f₁ + f₂ = m * F) :
    (d₁ * F - D * f₁) + (d₂ * F - D * f₂) = 0 := by
  calc
    _ = (d₁ + d₂) * F - D * (f₁ + f₂) := by ring
    _ = 0 := by rw [hd,hf]; ring

/-- Combining two blocks in (3) keeps both first-order terms under
one common convolution, retaining each remainder exactly. -/
theorem combine (f g df dg j k r s : ℝ)
    (hf : df = f * j + r) (hg : dg = g * k + s) :
    df * g + f * dg = f * g * (j + k) + r * g + f * s := by
  rw [hf,hg]
  ring

/-- Mean-zero cross terms leave only diagonal contributions to the
second moment of the sum of the block coefficients. -/
theorem diagonal {ι : Type} [Fintype ι] (e : ι → ι → ℝ) (K : ℝ)
    (cross : ∀ i j, i ≠ j → e i j = 0) (diag : ∀ i, e i i ≤ K) :
    (∑ i, ∑ j, e i j) ≤ ∑ _i : ι, K := by
  classical
  refine sum_le_sum fun i _ => ?_
  rw [sum_eq_single i]
  · exact diag i
  · exact fun j _ h => cross i j (Ne.symm h)
  · simp

#print axioms transport
#print axioms complement
#print axioms combine
#print axioms diagonal
end PoolConverse
