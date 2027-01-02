import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Closeout check for cc-marginal-diagonal/circle.md, equation (3).
   The two filler slopes give the linear forms x and x - d*y
   on the doubled angle. The hypotheses of the last lemma keep the
   geometric realization and nonnegativity assumptions explicit. -/
namespace CliqueCutCloseout

theorem angle (b c : ℝ) (h : b^2 + c^2 = 1) :
    (c^2-b^2)^2 + (2*b*c)^2 = 1 := by
  calc
    _ = (b^2 + c^2)^2 := by ring
    _ = 1 := by rw [h]; norm_num

theorem separated (x y d : ℝ) (hu : x^2 + y^2 = 1) (hd : 0 ≤ d) (ht : d ≤ 1) :
    d/2 ≤ |x| + |x-d*y| := by
  by_cases hx : 1/2 ≤ |x|
  · linarith [abs_nonneg (x-d*y)]
  have hy : 1/2 ≤ |y| := by
    by_contra! hl
    have h1 : |x|^2 < (1/2:ℝ)^2 := by nlinarith [abs_nonneg x]
    have h2 : |y|^2 < (1/2:ℝ)^2 := by nlinarith [abs_nonneg y]
    rw [sq_abs] at h1 h2
    linarith
  have h := abs_sub x (x-d*y)
  rw [sub_sub_cancel, abs_mul, abs_of_nonneg hd] at h
  linarith [mul_le_mul_of_nonneg_left hy hd]

theorem robust (x y d e a η u v : ℝ) (hu : x^2 + y^2 = 1)
    (hd : 0 ≤ d) (ht : d ≤ 1) (he : 0 ≤ e) (ha : 4/25 ≤ a)
    (h₁ : |e*(1/4)*x-u| ≤ η) (h₂ : |e*a*(x-d*y)-v| ≤ η) :
    e*(2/25)*d - 2*η ≤ |u| + |v| := by
  have gap (z t : ℝ) (h : |z-t| ≤ η) : |z| ≤ η + |t| := by
    have g := abs_add_le (z-t) t
    rw [sub_add_cancel] at g
    linarith
  have h₃ := gap _ _ h₁
  have h₄ := gap _ _ h₂
  rw [abs_mul, abs_of_nonneg (show 0 ≤ e*(1/4) by linarith)] at h₃
  rw [abs_mul, abs_of_nonneg (mul_nonneg he (show 0 ≤ a by linarith))] at h₄
  have low : e*(4/25) ≤ e*a := mul_le_mul_of_nonneg_left ha he
  have high : e*(4/25) ≤ e*(1/4) := by linarith
  linarith [mul_le_mul_of_nonneg_left (separated x y d hu hd ht) he,
    mul_le_mul_of_nonneg_right low (abs_nonneg (x-d*y)),
    mul_le_mul_of_nonneg_right high (abs_nonneg x)]

theorem obstruction {ι : Type} (s : Finset ι) (mass base first second : ι → ℝ)
    (δ ε : ℝ) (trace : ∑ i ∈ s, mass i = 2)
    (needed : ∀ i ∈ s, δ * mass i ≤ |first i - base i| + |second i - base i|)
    (pos : ∀ i ∈ s, 0 ≤ base i ∧ 0 ≤ first i ∧ 0 ≤ second i)
    (h₀ : ∑ i ∈ s, base i ≤ 12*ε) (h₁ : ∑ i ∈ s, first i ≤ 12*ε)
    (h₂ : ∑ i ∈ s, second i ≤ 12*ε) (small : 48*ε < 2*δ) : False := by
  have bound : ∀ i ∈ s, δ * mass i ≤ first i + base i + (second i + base i) := by
    intro i hi
    obtain ⟨hb, hf, hs⟩ := pos i hi
    have ab := abs_sub (first i) (base i)
    have ac := abs_sub (second i) (base i)
    rw [abs_of_nonneg hf, abs_of_nonneg hb] at ab
    rw [abs_of_nonneg hs, abs_of_nonneg hb] at ac
    exact (needed i hi).trans (add_le_add ab ac)
  have total := Finset.sum_le_sum bound
  rw [← Finset.mul_sum, trace, Finset.sum_add_distrib, Finset.sum_add_distrib,
      Finset.sum_add_distrib] at total
  linarith

#print axioms angle
#print axioms separated
#print axioms robust
#print axioms obstruction

end CliqueCutCloseout
