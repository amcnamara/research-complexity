import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace OpenPairWidth
open Finset

/-- Two independent unbiased grids. The second moments are specified,
    with v and w their respective excesses over the squared means. -/
theorem productError {ι κ : Type*} (I : Finset ι) (J : Finset κ)
    (p x : ι → ℝ) (q y : κ → ℝ) (a b v w : ℝ)
    (hp : ∑ i ∈ I, p i = 1) (hq : ∑ j ∈ J, q j = 1)
    (hx : ∑ i ∈ I, p i * x i = a) (hy : ∑ j ∈ J, q j * y j = b)
    (hxx : ∑ i ∈ I, p i * (x i)^2 = a^2 + v)
    (hyy : ∑ j ∈ J, q j * (y j)^2 = b^2 + w) :
    ∑ i ∈ I, ∑ j ∈ J, p i * q j * (x i * y j - a*b)^2 =
      a^2 * w + b^2 * v + v*w := by
  calc
    _ = (∑ i ∈ I, p i * (x i)^2) * (∑ j ∈ J, q j * (y j)^2)
        - 2*(a*b)*((∑ i ∈ I, p i * x i) * (∑ j ∈ J, q j * y j))
        + (a*b)^2*((∑ i ∈ I, p i) * (∑ j ∈ J, q j)) := by
          simp only [sum_mul_sum]
          simp only [mul_sum, ← sum_sub_distrib, ← sum_add_distrib]
          apply sum_congr rfl
          intro i _
          apply sum_congr rfl
          intro j _
          ring
    _ = _ := by rw [hxx, hyy, hx, hy, hp, hq]; ring

/-- Normalization at a state with positive continuation weight. -/
theorem normalize {ι : Type*} (I : Finset ι) (p h : ι → ℝ) (z : ℝ)
    (hz : z ≠ 0) (mass : ∑ i ∈ I, p i * h i = z) :
    ∑ i ∈ I, p i * h i / z = 1 := by
  simp only [div_eq_mul_inv, ← sum_mul, mass, mul_inv_cancel₀ hz]

/-- Backwards reweighting on an entire productive path. -/
theorem telescope (h p : ℕ → ℝ) (n : ℕ) (hn : ∀ i ≤ n, h i ≠ 0) :
    ∏ i ∈ range n, (p i * h (i+1) / h i) =
      (∏ i ∈ range n, p i) * h n / h 0 := by
  induction n with
  | zero => simp [hn 0 le_rfl]
  | succ n ih =>
    have ih' := ih (fun i hi => hn i (Nat.le_succ_of_le hi))
    have hh := hn n (Nat.le_succ n)
    rw [prod_range_succ, prod_range_succ, ih']
    calc
      _ = ((∏ i ∈ range n, p i) * p n * h (n+1) / h 0) * (h n / h n) := by
        simp only [div_eq_mul_inv]
        ring
      _ = _ := by rw [div_self hh, mul_one]

#print axioms productError
#print axioms normalize
#print axioms telescope
end OpenPairWidth
