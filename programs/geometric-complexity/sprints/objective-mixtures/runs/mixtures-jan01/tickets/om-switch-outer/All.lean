import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace SwitchAll
open Finset

/-- Mass is strictly positive when the touching normal is nonzero
    and the pair-word shifts have already been imposed. -/
theorem mass {d : ℕ} (y : Fin d → ℝ) (h : ∀ i, 0 ≤ y i)
    (nz : ∃ i, y i ≠ 0) : 0 < ∑ i, y i := by
  obtain ⟨i,hi⟩ := nz
  exact lt_of_lt_of_le ((h i).lt_of_ne (Ne.symm hi))
    (single_le_sum (f := y) (fun i _ => h i) (mem_univ i))

/-- Two conditional shifts force an actual binary decision on the whole
    facet. No assertion of integrality away from contact is needed. -/
theorem flag (p x m a b : ℝ) (hp : 0 ≤ p) (ht : p ≤ 1) (hm : 0 < m)
    (gap : a < b) (hi : 0 ≤ p*(x-b*m))
    (lo : 0 ≤ (1-p)*(a*m-x)) : p = 0 ∨ p = 1 := by
  rcases hp.eq_or_lt with h|h
  · exact Or.inl h.symm
  right
  by_contra hn
  have small := sub_pos.mpr (ht.lt_of_ne hn)
  have one : 0 ≤ x - b*m := nonneg_of_mul_nonneg_right hi h
  have two : 0 ≤ a*m - x := nonneg_of_mul_nonneg_right lo small
  linarith [mul_lt_mul_of_pos_right gap hm]

/-- Margin transfer after normalizing by the scale of the true witness. -/
theorem margin (f h a e : ℝ) (he : 0 < e) (ha : 0 < a) (ht : a ≤ 1)
    (hf : e ≤ f) (close : |h-f/a| ≤ e) : 0 ≤ h := by
  have h₁ : e ≤ f/a := by
    apply (le_div_iff₀ ha).mpr
    nlinarith
  linarith [(abs_le.mp close).1]

/-- The pair-minus-single gap for any selector of mean at least four. -/
theorem gap (u v : ℝ) (h : 4 ≤ u) (hv : u*u ≤ v) :
    2 ≤ (v-u)/2 - u := by
  nlinarith

/-- Each removal is safe, even when several bins have to go. -/
theorem remove (p w cross rest total : ℝ) (hw : p ≤ w) (hc : 0 ≤ cross)
    (hr : 0 ≤ rest) (he : total = rest + (w-p) + cross) :
    0 ≤ total := by linarith

/-- Scalar estimate giving the strict counting discount for a large bin. -/
theorem discount (m N Z : ℕ) (h : 8*m ≤ N)
    (hz : Z*8^N ≤ 8^m * 9^N) : Z^8 ≤ 2^(5*N) := by
  have a := Nat.pow_le_pow_left hz 8
  rw [mul_pow, mul_pow] at a
  have h1 : (8^m)^8 ≤ 8^N := by
    rw [← pow_mul, Nat.mul_comm m]
    exact Nat.pow_le_pow_right (by decide) h
  have h2 : (9^N)^8 ≤ (4*8^8)^N := by
    rw [← pow_mul, Nat.mul_comm N, pow_mul]
    exact Nat.pow_le_pow_left (by norm_num) N
  apply Nat.le_of_mul_le_mul_right _ (show 0 < (8^N)^8 by positivity)
  refine a.trans ((Nat.mul_le_mul h1 h2).trans ?_)
  rw [← mul_pow, ← pow_mul, Nat.mul_comm N, pow_mul, pow_mul, ← mul_pow]
  norm_num

#print axioms mass
#print axioms flag
#print axioms margin
#print axioms gap
#print axioms remove
#print axioms discount
end SwitchAll
