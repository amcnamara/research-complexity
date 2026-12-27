import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Data.Nat.Factorial.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/- Selected finite parts of spectral.md. Inputs to 'tail' include the
   pointwise character estimate and the Fourier norm budget. -/
open Finset

namespace FiberSpectral

/-- Uniform injection of l words in 2l slots hits prescribed j slots
with probability at most 2^(-j), in cleared form. -/
theorem placement (l j : ℕ) :
    2^j * l.descFactorial j ≤ (2*l).descFactorial j := by
  induction j with
  | zero => simp
  | succ j ih =>
    rw [pow_succ, Nat.descFactorial_succ, Nat.descFactorial_succ]
    calc
      _ = (2 * (l - j)) * (2^j * l.descFactorial j) := by ac_rfl
      _ ≤ _ := Nat.mul_le_mul (by omega) ih

/-- Remove the terms of large original word support after averaging. -/
theorem tail {ι : Type*} (terms : Finset ι)
    (a t : ι → ℝ) (support : ι → ℕ) (L : ℕ)
    {B δ : ℝ} (hB : 0 < B) (hδ : 0 ≤ δ)
    (budget : ∑ i ∈ terms, |a i| ≤ B)
    (damping : ∀ i ∈ terms, L < support i → |t i| * B ≤ δ) :
    |∑ i ∈ terms, a i * t i -
      ∑ i ∈ terms with support i ≤ L, a i * t i| ≤ δ := by
  have part := sum_filter_add_sum_filter_not terms (fun i => support i ≤ L)
    (fun i => a i * t i)
  rw [← part, add_sub_cancel_left]
  let s := terms.filter fun i => ¬ support i ≤ L
  apply le_of_mul_le_mul_right _ hB
  calc
    |∑ i ∈ s, a i * t i| * B
      ≤ (∑ i ∈ s, |a i * t i|) * B :=
        mul_le_mul_of_nonneg_right (abs_sum_le_sum_abs _ _) hB.le
    _ ≤ (∑ i ∈ s, |a i|) * δ := by
      rw [sum_mul, sum_mul]
      apply sum_le_sum
      intro i hi
      obtain ⟨hmem, hlarge⟩ := mem_filter.mp hi
      rw [abs_mul, mul_assoc]
      exact mul_le_mul_of_nonneg_left (damping i hmem (lt_of_not_ge hlarge))
        (abs_nonneg _)
    _ ≤ B * δ := mul_le_mul_of_nonneg_right
      ((sum_le_sum_of_subset_of_nonneg (filter_subset _ _)
        (fun _ _ _ => abs_nonneg _)).trans budget) hδ
    _ = δ * B := mul_comm _ _

/-- The scaled error after the two approximations in (17). -/
theorem scaled {r f y c δ ε : ℝ} (hc : 0 < c)
    (fit : |r - f| ≤ δ) (trueMean : |f - c*y| ≤ δ)
    (margin : 2 * δ ≤ ε * c) : |r/c - y| ≤ ε := by
  rw [div_sub' hc.ne', abs_div, abs_of_pos hc, div_le_iff₀ hc]
  rw [abs_le] at fit trueMean ⊢
  constructor <;> linarith

#print axioms placement
#print axioms tail
#print axioms scaled
end FiberSpectral
