import Mathlib.MeasureTheory.Measure.Haar.NormedSpace

/-!
Finite clipping estimate from upper.md and deterministic budget implications.
The physical moment hypotheses, adaptive charges and smooth inverse are external.
-/

namespace PrefixDuration
open Finset

def clip (W z : ℝ) := max (-W) (min W z)

/-- Clip only the accumulated weight. The estimate needs no almost-sure bound on it. -/
theorem clipCost {W z m : ℝ} (hw : 0 < W) (hm : |m| ≤ W/2) :
    W * |z - clip W z| ≤ 2 * (z-m)^2 := by
  obtain ⟨hl, hr⟩ := abs_le.mp hm
  unfold clip
  by_cases h : z ≤ W
  · rw [min_eq_right h]
    by_cases g : -W ≤ z
    · rw [max_eq_right g, sub_self, abs_zero, mul_zero]
      positivity
    · rw [max_eq_left (le_of_not_ge g), abs_of_nonpos (by linarith)]
      have h₁ : W ≤ 2 * (m-z) := by linarith
      have h₂ : -(z - -W) ≤ m-z := by linarith
      calc
        _ ≤ (2 * (m-z)) * (m-z) := by
          exact mul_le_mul h₁ h₂ (by linarith) (by linarith)
        _ = _ := by ring
  · rw [min_eq_left (le_of_not_ge h), max_eq_right (by linarith),
        abs_of_nonneg (by linarith)]
    have h₁ : W ≤ 2 * (z-m) := by linarith
    have h₂ : z-W ≤ z-m := by linarith
    calc
      _ ≤ (2 * (z-m)) * (z-m) :=
        mul_le_mul h₁ h₂ (by linarith) (by linarith)
      _ = _ := by ring

/-- Finite weighted form of (8). The center may be any given mean. -/
theorem aggregate {Ω : Type*} [Fintype Ω] (mass Z : Ω → ℝ)
    (positive : ∀ a, 0 ≤ mass a) {W m D V : ℝ}
    (hw : 0 < W) (hm : |m| ≤ W/2)
    (variance : ∑ a, mass a * (Z a - m)^2 ≤ V) :
    |D| * (∑ a, mass a * |Z a - clip W (Z a)|) ≤ 2 * |D| * V / W := by
  apply (le_div_iff₀ hw).2
  calc
    _ = ∑ a, |D| * mass a * (W * |Z a - clip W (Z a)|) := by
      simp only [Finset.mul_sum, Finset.sum_mul]
      exact sum_congr rfl fun _ _ => by ring
    _ ≤ ∑ a, |D| * mass a * (2 * (Z a - m)^2) := by
      exact sum_le_sum fun a _ =>
        mul_le_mul_of_nonneg_left (clipCost hw hm) (mul_nonneg (abs_nonneg _) (positive a))
    _ = 2 * |D| * ∑ a, mass a * (Z a - m)^2 := by
      rw [Finset.mul_sum]
      exact sum_congr rfl fun _ _ => by ring
    _ ≤ _ := mul_le_mul_of_nonneg_left variance (by positivity)

/-- Removing physical constants, the last step of (8) is uniform even as p tends to zero. -/
theorem scale {p u M T R : ℝ}
    (hp : 0 ≤ p) (hu : 0 < u) (hm : 0 < M) (ht : 0 < T) (hr : 0 < R) :
    (p * T^2 * (p+u)) * (p / (M * T^4 * (p+u)^4)) /
       (R * (1+M*u)/(M*T^2*u^2)) ≤ u/R := by
  have hg : 0 < p+u := by positivity
  calc
    _ = (u/R) * (p^2 * u / ((p+u)^3 * (1+M*u))) := by field_simp; ring
    _ ≤ (u/R) * 1 := by
      apply mul_le_mul_of_nonneg_left _ (by positivity)
      apply (div_le_iff₀ (by positivity)).2
      calc
        _ ≤ (p+u)^2 * (p+u) := by gcongr <;> linarith
        _ = 1 * ((p+u)^3 * 1) := by ring
        _ ≤ _ := by gcongr; nlinarith
    _ = _ := mul_one _

/-- Lower tradeoff after absorbing absolute testing constants into the right side. -/
theorem budget {x y H U c : ℝ}
    (hx : 0 ≤ x) (hy : 0 ≤ y) (hh : 0 < H) (hU : U ≤ H) (hc : c ≤ 1)
    (charge : c * H^2 ≤ y * (U+x+y)) :
    c * H^2 / (2 * (H+x)) ≤ y := by
  apply (div_le_iff₀ (by positivity)).2
  by_cases h : y ≤ H
  · exact charge.trans (mul_le_mul_of_nonneg_left (by linarith) hy)
  · calc
      _ ≤ 1 * H^2 := mul_le_mul_of_nonneg_right hc (sq_nonneg _)
      _ = H * H := by ring
      _ ≤ _ := mul_le_mul (by linarith) (by linarith) hh.le hy

#print axioms PrefixDuration.clipCost
#print axioms PrefixDuration.aggregate
#print axioms PrefixDuration.scale
#print axioms PrefixDuration.budget

end PrefixDuration
