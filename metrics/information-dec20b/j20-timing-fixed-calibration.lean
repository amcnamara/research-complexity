import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset
namespace FixedCalibration

/-- A latent mixture of a positive and a negative amplitude. -/
theorem center (a b : ℝ) (ha : 0 < a) (hb : b < 0) :
    let p := a/(a-b)
    0 < p ∧ p < 1 ∧ (1-p)*a+p*b = 0 := by
  have hd : 0 < a-b := by linarith
  dsimp
  refine ⟨div_pos ha hd, (div_lt_one hd).2 (by linarith), ?_⟩
  have e := div_mul_cancel₀ a (ne_of_gt hd)
  linarith only [e]

/-- Conditional marked signs have the same noisy mean as unmarked signs. -/
theorem sameMean (w q : ℝ) :
    (1-q)*w + q*(-w) = (1-2*q)*w := by ring

/-- At least one quarter of the groups survive two sets of edits. -/
theorem survives (k bad₁ bad₂ dist : ℝ) (h₁ : bad₁ ≤ k/8) (h₂ : bad₂ ≤ k/8)
    (hd : k/2 ≤ dist) : k/4 ≤ dist-bad₁-bad₂ := by linarith

/-- Each pair of real scores with a small off-diagonal inner
product pays its two quadratic shares. -/
theorem cross (x y r t : ℝ) (h : |r| ≤ t) :
    x*y*r ≤ (x^2+y^2)*t/2 := by
  have hr := le_trans (abs_nonneg r) h
  calc
    _ ≤ |x*y*r| := le_abs_self _
    _ ≤ |x*y| * t := by
      rw [abs_mul]
      exact mul_le_mul_of_nonneg_left h (abs_nonneg _)
    _ ≤ _ := by
      have ht : |x*y| ≤ (x^2+y^2)/2 := by
        apply abs_le.mpr
        constructor <;> nlinarith [sq_nonneg (x-y), sq_nonneg (x+y)]
      linarith only [mul_le_mul_of_nonneg_right ht hr]

/-- The weighted quadratic form when diagonal entries are at most
one and off-diagonal entries are bounded by an inverse family size. -/
theorem gram {I : Type*} [DecidableEq I] (s : Finset I) (g : I → I → ℝ)
    (b : I → ℝ) (t : ℝ) (ht : 0 ≤ t) (hc : (s.card:ℝ)*t ≤ 1)
    (hd : ∀ i ∈ s, g i i ≤ 1)
    (ho : ∀ i ∈ s, ∀ j ∈ s, i ≠ j → |g i j| ≤ t) :
    ∑ i ∈ s, ∑ j ∈ s, b i * b j * g i j ≤ 2 * ∑ i ∈ s, (b i)^2 := by
  calc
    _ ≤ ∑ i ∈ s, ∑ j ∈ s, ((if i = j then (b i)^2 else 0) +
                ((b i)^2*t/2 + (b j)^2*t/2)) := by
      refine sum_le_sum (fun i hi => sum_le_sum (fun j hj => ?_))
      by_cases e : i = j
      · subst j
        rw [if_pos rfl]
        nlinarith only [mul_le_mul_of_nonneg_left (hd i hi) (sq_nonneg (b i)),
                         mul_nonneg (sq_nonneg (b i)) ht]
      · rw [if_neg e]
        linarith only [cross (b i) (b j) _ _ (ho i hi j hj e)]
    _ = (1+(s.card:ℝ)*t) * ∑ i ∈ s, (b i)^2 := by
      simp only [sum_add_distrib, sum_ite_eq, sum_const, nsmul_eq_mul]
      rw [sum_congr rfl (g := fun i => (b i)^2) (fun i hi => if_pos hi)]
      simp only [← mul_sum, div_eq_mul_inv, ← sum_mul]
      ring
    _ ≤ _ := mul_le_mul_of_nonneg_right (by linarith) (sum_nonneg (fun i _ => sq_nonneg _))

/-- Integrated square of the residual score sum minus twice a cell
indicator is nonnegative. Insert the quadratic form estimate above. -/
theorem cell (energy gramValue mass : ℝ)
    (h : 0 ≤ gramValue - 4*energy + 4*mass)
    (hg : gramValue ≤ 2*energy) :
    energy ≤ 2*mass := by linarith

#print axioms center
#print axioms sameMean
#print axioms survives
#print axioms cross
#print axioms gram
#print axioms cell
end FixedCalibration
