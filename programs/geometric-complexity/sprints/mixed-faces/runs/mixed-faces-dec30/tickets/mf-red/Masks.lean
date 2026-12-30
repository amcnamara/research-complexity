import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-! Mask comparison. The three column masses belong to the two matching
    configurations and their complementary parity. -/

namespace Masks
open Finset

theorem block (p n a d c : ℝ)
    (hp : 0 ≤ p) (hn : 0 ≤ n) (ha : 0 ≤ a) (hd : 0 ≤ d) (hc : 0 ≤ c) :
    2 * (p*a + n*d) - (p+n)*(a+d+c) ≤ |p-n| * max 0 (a+d-c) := by
  have h : |p-n| ≤ p+n := abs_le.mpr ⟨by linarith, by linarith⟩
  calc
    _ = (p-n)*a + (-(p-n))*d - (p+n)*c := by ring
    _ ≤ |p-n| * a + |p-n| * d - |p-n| * c := by
      exact sub_le_sub (add_le_add
        (mul_le_mul_of_nonneg_right (le_abs_self _) ha)
        (mul_le_mul_of_nonneg_right (neg_le_abs _) hd))
        (mul_le_mul_of_nonneg_right h hc)
    _ = |p-n| * (a+d-c) := by ring
    _ ≤ _ := mul_le_mul_of_nonneg_left (le_max_right _ _) (abs_nonneg _)

theorem splitParity (x : ℝ) :
    (max 0 x)^2 + (max 0 (-x))^2 = x^2 := by
  rcases le_total 0 x with h | h
  · rw [max_eq_right h, max_eq_left (neg_nonpos.mpr h)]
    ring
  · rw [max_eq_left h, max_eq_right (neg_nonneg.mpr h)]
    ring

/-- Cauchy step assuming the two Bessel estimates. -/
theorem rankOne {ι : Type*} (s : Finset ι) (ex f g : ι → ℝ) (A B : ℝ)
    (hex : ∀ i ∈ s, ex i ≤ |f i| * max 0 (g i))
    (hf : ∑ i ∈ s, (f i)^2 ≤ A)
    (hg : ∑ i ∈ s, (max 0 (g i))^2 ≤ B) :
    (max 0 (∑ i ∈ s, ex i))^2 ≤ A*B := by
  have h0 : 0 ≤ ∑ i ∈ s, |f i| * max 0 (g i) :=
    sum_nonneg fun _ _ => mul_nonneg (abs_nonneg _) (le_max_left _ _)
  have bound := sum_mul_sq_le_sq_mul_sq s (fun i => |f i|) (fun i => max 0 (g i))
  simp only [sq_abs] at bound
  exact (pow_le_pow_left₀ (le_max_left _ _)
    (max_le h0 (sum_le_sum hex)) 2).trans (bound.trans
      (mul_le_mul hf hg (sum_nonneg fun i _ => sq_nonneg _)
        ((sum_nonneg fun i _ => sq_nonneg (f i)).trans hf)))

/-- Each shift supplies one ratio of squared excess to second moment. -/
theorem deficit (d : ℝ) (hd : 0 ≤ d) (h : d ≤ 1/2) :
    (1/2-d)^2 ≤ 3 * ((1-2*d)/4)^2 / ((1+2*d+4*d^2)/4) := by
  have hpos : 0 < (1+2*d+4*d^2)/4 := by nlinarith [sq_nonneg d]
  apply (le_div_iff₀ hpos).mpr
  have hsmall : (1+2*d+4*d^2)/4 ≤ 3/4 := by nlinarith
  nlinarith only [mul_le_mul_of_nonneg_left hsmall (sq_nonneg (1/2-d))]

theorem largePenalty :
    (2:ℚ) < (264/257)^32 ∧ 12*(33/64:ℚ)^7 < 1/8 := by
  norm_num

#print axioms block
#print axioms splitParity
#print axioms rankOne
#print axioms deficit
#print axioms largePenalty
end Masks
