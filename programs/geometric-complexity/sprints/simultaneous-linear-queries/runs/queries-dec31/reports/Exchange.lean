import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! The determinant exchange inequality for a family of common bases.
The interpolation identity and its application to cofactors are separate. -/
namespace BasisExchange
open Finset

/-- A doubling test at all square offsets gives a pointwise bound on
    the contribution of one Lagrange term. All inputs are magnitudes. -/
theorem term (i H a b c F : ℝ)
    (hi : 1 ≤ i) (hH : 0 < H) (hA : a ≤ H)
    (hb : 0 ≤ b) (hB : b ≤ 2) (hc : 0 ≤ c)
    (limit : (16*H*i^2-a)*c ≤ 2*F) :
    a*b*c ≤ (4*F/15) * (1/i^2) := by
  have hp : 0 < i := by linarith
  have ht : H ≤ H*i^2 := by
    have h : 1 ≤ i^2 := by nlinarith
    simpa only [mul_one] using mul_le_mul_of_nonneg_left h hH.le
  have h₁ : 15*H*i^2*c ≤ 2*F := by
    apply le_trans _ limit
    exact mul_le_mul_of_nonneg_right (by linarith) hc
  have h₂ : a*b*c ≤ H*2*c :=
    mul_le_mul_of_nonneg_right (mul_le_mul hA hB hb hH.le) hc
  rw [← mul_div_assoc, mul_one, le_div_iff₀ (by positivity), le_div_iff₀ (by norm_num)]
  nlinarith [mul_le_mul_of_nonneg_right h₂ (sq_nonneg i)]

/-- A finite telescoping bound starting with i=1. -/
theorem squares (n : ℕ) :
    ∑ k ∈ range n, (1 / ((k:ℝ)+1)^2) ≤ 2 - 2 / ((n:ℝ)+1) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, Nat.cast_succ]
    have h : 1 / ((n:ℝ)+1)^2 ≤ 2 / ((n:ℝ)+1) - 2 / ((n:ℝ)+1+1) := by
      rw [div_sub_div _ _ (by positivity) (by positivity),
          div_le_div_iff₀ (by positivity) (by positivity)]
      nlinarith [(show 0 ≤ (n:ℝ) by positivity)]
    linarith

/-- An interpolated value of size F cannot be reconstructed from terms
    bounded as above. Thus a small root forces a doubling move. -/
theorem exchange (n : ℕ) (H a F : ℝ) (b c : ℕ → ℝ)
    (hH : 0 < H) (hA : a ≤ H) (hF : 0 < F)
    (hb : ∀ k < n, 0 ≤ b k) (hB : ∀ k < n, b k ≤ 2)
    (hc : ∀ k < n, 0 ≤ c k)
    (interp : F ≤ ∑ k ∈ range n, a*b k*c k) :
    ∃ k < n, 2*F < (16*H*((k:ℝ)+1)^2-a)*c k := by
  by_contra h
  have ht : ∑ k ∈ range n, a*b k*c k ≤
      ∑ k ∈ range n, (4*F/15)*(1 / ((k:ℝ)+1)^2) := by
    refine sum_le_sum ?_
    intro k hk
    have hi := mem_range.mp hk
    apply term _ H _ _ _ _ (by simp) hH hA (hb k hi) (hB k hi) (hc k hi)
    exact le_of_not_gt fun hh => h ⟨k,hi,hh⟩
  rw [← mul_sum] at ht
  have hm : ∑ k ∈ range n, (1 / ((k:ℝ)+1)^2) ≤ 2 :=
    (squares n).trans (sub_le_self _ (by positivity))
  have := mul_le_mul_of_nonneg_left hm (show 0 ≤ 4*F/15 by positivity)
  linarith

#print axioms term
#print axioms squares
#print axioms exchange
end BasisExchange
