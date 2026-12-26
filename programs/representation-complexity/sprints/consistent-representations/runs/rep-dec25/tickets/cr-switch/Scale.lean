import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

open Finset

namespace StretchScale

/-- The reference product has local factors E, the subtracted one F.
    q is F/E on this edge, so all the ratios below are local. -/
noncomputable def part (b : ℝ) (q m : ℕ → ℝ) (j : ℕ) : ℝ :=
  b * (∏ i ∈ range j, q i) * (m j - q j * m (j+1))

/-- The suffix bound is chosen at each vertex of the accepting DAG. -/
theorem split (a b : ℝ) (q m : ℕ → ℝ) (n : ℕ)
    (hb : 0 ≤ b) (hq : ∀ i, 0 ≤ q i)
    (upper : b*m 0 ≤ a) (last : m n = 1)
    (step : ∀ j < n, q j * m (j+1) ≤ m j) :
    0 ≤ a-b*m 0 ∧ (∀ j < n, 0 ≤ part b q m j) ∧
    a - b * (∏ i ∈ range n, q i) =
      a - b*m 0 + ∑ j ∈ range n, part b q m j := by
  refine ⟨sub_nonneg.mpr upper, ?_, ?_⟩
  · intro j hj
    exact mul_nonneg (mul_nonneg hb (prod_nonneg fun i _ => hq i))
      (sub_nonneg.mpr (step j hj))
  let g := fun j => -(b * (∏ i ∈ range j, q i) * m j)
  have eq : ∀ j, part b q m j = g (j+1) - g j := by
    intro j
    unfold part g
    rw [prod_range_succ]
    ring
  simp_rw [eq]
  rw [sum_range_sub]
  simp [g, last]
  ring

/-- Relative error of replacing the small product by an upper bin.
    The coefficient of the large product is at least one, the other
    coefficient is at most nine. -/
theorem envelope (a b t u e : ℝ)
    (ha : 1 ≤ a) (hb : 0 ≤ b) (hb' : b ≤ 9) (ht : 0 ≤ t)
    (he : 0 ≤ e) (lo : t ≤ u) (hi : u ≤ t+e) :
    a+t*b ≤ a+u*b ∧ a+u*b ≤ (1+9*e)*(a+t*b) := by
  constructor
  · exact add_le_add_left (mul_le_mul_of_nonneg_right lo hb) a
  have h₁ : a+u*b ≤ a+(t+e)*b :=
    add_le_add_left (mul_le_mul_of_nonneg_right hi hb) a
  have h₂ : 1 ≤ a+t*b := le_trans ha (le_add_of_nonneg_right (mul_nonneg ht hb))
  nlinarith only [h₁, mul_le_mul_of_nonneg_left hb' he,
    mul_le_mul_of_nonneg_left h₂ he]

theorem both_roundings (e : ℝ) (he : 0 ≤ e) (small : e ≤ 1/128) :
    (1+9*e)*(1+9*e) ≤ 1+64*e := by
  nlinarith only [he, mul_le_mul_of_nonneg_left small he]

/-- Divide the total local slack by the common monomial. -/
theorem slack (J D C a b e : ℝ)
    (nn : 0 ≤ J) (ha : 0 ≤ a) (hb : b ≤ 1)
    (dif : b-a = e) (he : 0 ≤ e)
    (fd : D ≤ (e/2)*J) (bc : C ≤ (e/2)*J) :
    0 ≤ b*(J+D) - a*(J+C) - D := by
  have f := mul_le_mul_of_nonneg_left fd (sub_nonneg.mpr hb)
  have c := mul_le_mul_of_nonneg_left bc ha
  have h : b = a+e := by linarith
  rw [h] at f ⊢
  nlinarith only [f, c, mul_nonneg he nn, mul_nonneg (sq_nonneg e) nn]

#print axioms split
#print axioms envelope
#print axioms both_roundings
#print axioms slack

end StretchScale
