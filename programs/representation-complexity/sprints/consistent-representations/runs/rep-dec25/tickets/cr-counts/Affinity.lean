import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Two finite inequalities for the fair-cell test. The vectors u and w are
probability square roots. No assumption that their supports coincide.
The second inequality averages a conditional squared affinity deficit.
-/

namespace CountAffinity
open Finset
variable {I : Type*} [Fintype I]

private theorem residual (u w : I → ℝ) (r : ℝ)
    (hu : ∑ i, u i ^ 2 = 1) (hw : ∑ i, w i ^ 2 = 1)
    (hr : ∑ i, u i * w i = r) :
    ∑ i, (w i - r * u i)^2 = 1 - r^2 := by
  calc
    _ = ∑ i, (w i ^ 2 - (2 * r) * (u i * w i) + r ^ 2 * u i ^ 2) := by
      apply sum_congr rfl
      intro i _
      ring
    _ = _ := by rw [sum_add_distrib, sum_sub_distrib, ← mul_sum, ← mul_sum, hu, hw, hr]; ring

private theorem centered (u w z : I → ℝ) (r a V : ℝ)
    (hu : ∑ i, u i ^ 2 = 1) (hw : ∑ i, w i ^ 2 = 1)
    (hr : ∑ i, u i * w i = r) (ha : ∑ i, z i * u i ^ 2 = a)
    (hV : ∑ i, ((z i - a) * u i)^2 ≤ V) :
    ((∑ i, z i * (u i * w i)) - a * r)^2 ≤ V * (1 - r^2) := by
  have identity :
      ∑ i, (z i - a) * u i * (w i - r * u i) = (∑ i, z i * (u i * w i)) - a * r := by
    calc
      _ = ∑ i, (z i * (u i * w i) - a * (u i * w i) -
           r * (z i * u i ^ 2) + (a * r) * u i ^ 2) := by
        apply sum_congr rfl
        intro i _
        ring
      _ = _ := by
        rw [sum_add_distrib, sum_sub_distrib, sum_sub_distrib,
          ← mul_sum, ← mul_sum, ← mul_sum, hu, hr, ha]
        ring
  rw [← identity, ← residual u w r hu hw hr]
  exact (sum_mul_sq_le_sq_mul_sq univ _ _).trans
    (mul_le_mul_of_nonneg_right hV (sum_nonneg fun _ _ => sq_nonneg _))

/-- Finite common variance cap specialization of Nishiyama's affinity bound. -/
theorem separation (u w z : I → ℝ) (r a b V : ℝ)
    (hu : ∑ i, u i ^ 2 = 1) (hw : ∑ i, w i ^ 2 = 1)
    (hr : ∑ i, u i * w i = r)
    (ha : ∑ i, z i * u i ^ 2 = a) (hb : ∑ i, z i * w i ^ 2 = b)
    (hU : ∑ i, ((z i - a) * u i)^2 ≤ V)
    (hW : ∑ i, ((z i - b) * w i)^2 ≤ V) :
    (a - b)^2 * r^2 ≤ 4 * V * (1 - r^2) := by
  have hs : ∑ i, w i * u i = r := by simpa only [mul_comm] using hr
  have h₁ := centered u w z r a V hu hw hr ha hU
  have h₂ := centered w u z r b V hw hu hs hb hW
  simp_rw [show ∀ i, w i * u i = u i * w i from fun _ => mul_comm _ _] at h₂
  nlinarith only [h₁, h₂,
    sq_nonneg (2 * (∑ i, z i * (u i * w i)) - a * r - b * r)]

/-- Average over designs using z = squared occupancy difference, with
E z = μ and E z² ≤ 3 μ². The conclusion is valid even for μ zero. -/
theorem average (w z r : I → ℝ) (A μ : ℝ) (hA : 0 < A)
    (hw : ∀ i, 0 ≤ w i) (hz : ∀ i, 0 ≤ z i)
    (h1 : ∑ i, w i = 1) (hm : ∑ i, w i * z i = μ)
    (hfour : ∑ i, w i * z i ^ 2 ≤ 3 * μ ^ 2)
    (hgap : ∀ i, z i / (A + z i) ≤ 1 - r i ^ 2) :
    μ ≤ (A + 3 * μ) * (1 - ∑ i, w i * r i ^ 2) := by
  have hm0 : 0 ≤ μ := hm ▸ sum_nonneg (fun i _ => mul_nonneg (hw i) (hz i))
  have hp : 0 < A + 3 * μ := by linarith
  have step (i : I) :
      (A + 6 * μ) * (w i * z i) - w i * z i ^ 2 ≤
        (A + 3 * μ)^2 * (w i - w i * r i ^ 2) := by
    have minor : (A + 6 * μ) * z i - z i ^ 2 ≤
        (A + 3 * μ)^2 * (z i / (A + z i)) := by
      rw [← mul_div_assoc, le_div_iff₀ (add_pos_of_pos_of_nonneg hA (hz i))]
      nlinarith only [mul_nonneg (hz i) (sq_nonneg (z i - 3 * μ))]
    have bound := minor.trans (mul_le_mul_of_nonneg_left (hgap i) (sq_nonneg _))
    convert mul_le_mul_of_nonneg_left bound (hw i) using 1 <;> ring
  have h := sum_le_sum (s := univ) fun i _ => step i
  rw [sum_sub_distrib, ← mul_sum, ← mul_sum, sum_sub_distrib, hm, h1] at h
  apply le_of_mul_le_mul_left _ hp
  nlinarith only [h, hfour]

#print axioms separation
#print axioms average
end CountAffinity
