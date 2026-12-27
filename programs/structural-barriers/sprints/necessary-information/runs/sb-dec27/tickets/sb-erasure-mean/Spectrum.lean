import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

/-! Reciprocal comparison for one exposure using the finite character table. -/
namespace MeanSpectrum
open Finset
variable {I X : Type} [Fintype I] [Fintype X] [Nonempty I]

/-- A finite minimum principle for a substochastic nonnegative convolution. -/
theorem minimum (a b : I → ℝ) (add : I → I → I) (ha : ∀ i, 0 ≤ a i)
    (small : ∑ i, a i < 1)
    (sup : ∀ i, ∑ j, a j * b (add i j) ≤ b i) (i : I) : 0 ≤ b i := by
  obtain ⟨k, _, hk⟩ := exists_min_image univ b univ_nonempty
  apply le_trans _ (hk i (mem_univ i))
  by_contra! h
  have hh : (∑ j, a j) * b k ≤ b k := by
    rw [sum_mul]
    exact (sum_le_sum fun j _ => mul_le_mul_of_nonneg_left
      (hk (add k j) (mem_univ _)) (ha j)).trans (sup k)
  have lt := mul_lt_mul_of_neg_right small h
  linarith

/-- It suffices to assume closure under products and nonnegative character sums.
The zero character can be included with weight zero. -/
theorem reciprocal (χ : I → X → ℝ) (add : I → I → I)
    (closed : ∀ i j x, χ (add i j) x = χ i x * χ j x)
    (chars : ∀ i, 0 ≤ ∑ x, χ i x)
    (a c : I → ℝ) (ha : ∀ i, 0 ≤ a i) (hac : ∀ i, a i ≤ c i)
    (small : ∑ i, a i < 1)
    (f g : X → ℝ) (pos : ∀ x, 0 < f x)
    (hf : ∀ x, f x = 1 - ∑ j, a j * χ j x)
    (hg : ∀ x, g x = 1 - ∑ j, c j * χ j x) :
    (∑ x, g x / f x) ≤ ∑ _ : X, (1:ℝ) := by
  let b (i : I) := ∑ x, χ i x / f x
  have sup (i : I) : ∑ j, a j * b (add i j) ≤ b i := by
    unfold b
    simp only [mul_sum, closed]
    rw [sum_comm]
    have point (x : X) :
        ∑ j, a j * (χ i x * χ j x / f x) = χ i x / f x - χ i x := by
      calc
        _ = (χ i x / f x) * ∑ j, a j * χ j x := by
          rw [mul_sum]
          apply sum_congr rfl
          intros
          ring
        _ = _ := by
          have H : ∑ j, a j * χ j x = 1 - f x := by linarith [hf x]
          rw [H]
          have h := pos x
          field_simp
          ring
    simp only [point, sum_sub_distrib]
    exact sub_le_self _ (chars i)
  have hab (j : I) := minimum a b add ha small sup j
  have hn : 0 ≤ ∑ j, (c j - a j)*b j :=
    sum_nonneg fun j _ => mul_nonneg (sub_nonneg.mpr (hac j)) (hab j)
  unfold b at hn
  simp only [mul_sum] at hn
  rw [sum_comm] at hn
  have point (x : X) :
      ∑ j, (c j - a j)*(χ j x / f x) = 1 - g x / f x := by
    calc
      _ = (∑ j, (c j * χ j x - a j * χ j x)) / f x := by
        rw [div_eq_mul_inv, sum_mul]
        apply sum_congr rfl
        intros
        ring
      _ = _ := by
        rw [sum_sub_distrib]
        have h : (∑ j, c j * χ j x) - (∑ j, a j * χ j x) = f x - g x := by
          linarith [hf x,hg x]
        rw [h, sub_div,div_self (pos x).ne']
  simp only [point,sum_sub_distrib] at hn
  exact sub_nonneg.mp hn

#print axioms minimum
#print axioms reciprocal
end MeanSpectrum
