import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ScatteredCheck
open Finset

/-- Given the weight of the unread bits together with one extra bit,
b is the conditional probability that the extra bit is high.
The response with the extra bit high is the smaller one. -/
def row (p b u v : ℝ) : ℝ := p * (1 - b) * u - (1 - p) * b * v

theorem rowLower {p b u v : ℝ} (hp : p ≤ 1) (hb : 0 ≤ b)
    (hvu : v ≤ u) (hu : 0 ≤ u) (hu' : u ≤ 1) :
    |row p b u v| - row p b u v ≤ |p - b| - (p - b) := by
  have h : (p - b) * u ≤ row p b u v := by
    unfold row
    linarith only [mul_le_mul_of_nonneg_left hvu (mul_nonneg (sub_nonneg.mpr hp) hb)]
  rcases le_total b p with hbp | hbp
  · rw [abs_of_nonneg ((mul_nonneg (sub_nonneg.mpr hbp) hu).trans h),
        abs_of_nonneg (sub_nonneg.mpr hbp), sub_self, sub_self]
  · have h' := (mul_le_mul_of_nonpos_left hu' (sub_nonpos.mpr hbp)).trans h
    rw [abs_of_nonpos (sub_nonpos.mpr hbp)]
    rcases le_total (row p b u v) 0 with hr | hr
    · rw [abs_of_nonpos hr]
      linarith
    · rw [abs_of_nonneg hr]
      linarith

/-- The two zero means come from the extra bit being fresh and from
the tower rule. A bound on its conditional probability variance suffices
for any bounded multiplier on total weight. -/
theorem exchange {ι : Type*} (s : Finset ι) (w b u v f : ι → ℝ)
    (p h : ℝ) (hp : p ≤ 1) (hh : 0 < h)
    (hw : ∀ i ∈ s, 0 ≤ w i) (hb : ∀ i ∈ s, 0 ≤ b i)
    (hu : ∀ i ∈ s, 0 ≤ u i) (hu' : ∀ i ∈ s, u i ≤ 1)
    (hv : ∀ i ∈ s, v i ≤ u i) (hf : ∀ i ∈ s, |f i| ≤ 1)
    (mass : ∑ i ∈ s, w i = 1)
    (fresh : ∑ i ∈ s, w i * row p (b i) (u i) (v i) = 0)
    (center : ∑ i ∈ s, w i * (p - b i) = 0)
    (var : ∑ i ∈ s, w i * (p - b i)^2 ≤ h^2) :
    |∑ i ∈ s, w i * (f i * row p (b i) (u i) (v i))| ≤ h := by
  have lower := sum_le_sum (s := s) fun i hi =>
    mul_le_mul_of_nonneg_left
      (rowLower hp (hb i hi) (hv i hi) (hu i hi) (hu' i hi)) (hw i hi)
  simp only [mul_sub, sum_sub_distrib] at center
  simp only [mul_sub, sum_sub_distrib, fresh, center, sub_zero] at lower
  refine (abs_sum_le_sum_abs _ _).trans (le_trans ?_ (lower.trans ?_))
  · apply sum_le_sum
    intro i hi
    rw [abs_mul, abs_of_nonneg (hw i hi), abs_mul]
    exact mul_le_mul_of_nonneg_left
      (mul_le_of_le_one_left (abs_nonneg _) (hf i hi)) (hw i hi)
  · have point : ∀ i ∈ s, (2*h) * (w i * |p - b i|) ≤
        w i * (p - b i)^2 + w i * h^2 := by
      intro i hi
      have sq := sq_nonneg (|p - b i| - h)
      rw [sub_sq, sq_abs] at sq
      linarith only [mul_nonneg (hw i hi) sq]
    have bound := sum_le_sum point
    rw [← mul_sum, sum_add_distrib, ← sum_mul, mass] at bound
    apply le_of_mul_le_mul_left _ (show 0 < 2*h by linarith)
    linarith

/-- The signed read estimate is used twice, once with the sign of the
layer increments and once with the constant one. The unmarked
increments have nonnegative mass on all layers. -/
theorem dual {ι : Type*} (s : Finset ι) (marked rest f : ι → ℝ)
    (C V : ℝ) (pos : ∀ i ∈ s, 0 ≤ rest i) (unit : ∀ i ∈ s, f i ≤ 1)
    (net : ∑ i ∈ s, (marked i + rest i) ≤ 1)
    (test : ∑ i ∈ s, f i * marked i ≤ C)
    (ones : -C ≤ ∑ i ∈ s, marked i)
    (interior : V / 2 ≤ ∑ i ∈ s, f i * (marked i + rest i)) :
    V ≤ 2 + 4*C := by
  have h := sum_le_sum (s := s) fun i hi =>
    mul_le_of_le_one_left (pos i hi) (unit i hi)
  rw [sum_add_distrib] at net
  simp only [mul_add, sum_add_distrib] at interior
  linarith

#print axioms rowLower
#print axioms exchange
#print axioms dual
end ScatteredCheck
