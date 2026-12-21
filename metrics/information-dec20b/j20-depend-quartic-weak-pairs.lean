import Mathlib.MeasureTheory.Measure.Haar.NormedSpace

namespace WeakQuartic
open Finset

theorem response (a b c r x y z : ℝ)
    (ha : 0 ≤ a) (hb : 0 ≤ b)
    (ha' : a ≤ 2) (hb' : b ≤ 4) (hc : c ≤ 40)
    (hr : 0 ≤ r) (hr' : r ≤ 1/4)
    (hx : x ≤ 1+r*a) (hy : y ≤ r*(b+2*a^2))
    (hz : z ≤ r*(c+6*a*b+6*a^3)) :
    x ≤ 2 ∧ y ≤ 4 ∧ z ≤ 40 := by
  have ab : a*b ≤ 2*4 := mul_le_mul ha' hb' hb (by norm_num)
  have aa := pow_le_pow_left₀ ha ha' 2
  have aaa := pow_le_pow_left₀ ha ha' 3
  have h2 : b+2*a^2 ≤ 12 := by linarith
  have h3 : c+6*a*b+6*a^3 ≤ 136 := by linarith
  exact ⟨by nlinarith, by nlinarith, by nlinarith⟩

theorem signedRows {ι : Type} [Fintype ι]
    (M C : ι → ι → ℝ) (radius : ℝ) (r : ∀ i, ∑ j, |C i j| ≤ radius)
    (peak : ι → ι) (h : ∀ i j, |M i j| ≤ |M i (peak i)|) :
    |∑ i, ∑ j, C i j * M i j| ≤ radius * ∑ i, |M i (peak i)| := by
  rw [mul_sum]
  apply (abs_sum_le_sum_abs _ _).trans
  apply sum_le_sum
  intro i _
  apply (abs_sum_le_sum_abs _ _).trans
  apply le_trans _ (mul_le_mul_of_nonneg_right (r i) (abs_nonneg _))
  rw [sum_mul]
  apply sum_le_sum
  intro j _
  rw [abs_mul]
  exact mul_le_mul_of_nonneg_left (h i j) (abs_nonneg _)

theorem bias (q a b c d e : ℝ) (h : q = 6*a+4*b+3*c+d)
    (ha : |a| ≤ e) (hb : |b| ≤ e) (hc : |c| ≤ e) (hd : |d| ≤ e) :
    |q| ≤ 14*e := by
  simp only [abs_le] at *
  constructor <;> linarith

theorem meanSeparation (a b t : ℝ) (h : a ≤ t/4)
    (hb : |b-a| ≤ t/8) : t/8 ≤ t/2-b := by
  linarith [(abs_le.mp hb).2]

#print axioms response
#print axioms signedRows
#print axioms bias
#print axioms meanSeparation

end WeakQuartic
