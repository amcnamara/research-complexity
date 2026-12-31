import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace ContactVariation

/-- Sampling one row in 2T and losing at most half its mass to rivals. -/
theorem thin (T good total cap : ℝ) (hT : 0 < T)
    (lower : total ≥ good / (4*T)) (upper : total ≤ cap) :
    good ≤ 4*T*cap := by
  have h := (div_le_iff₀ (by positivity : (0 : ℝ) < 4*T)).mp (lower.trans upper)
  linarith

/-- The surviving vector contradicts injectivity on a coordinate set. -/
theorem coordinates {I : Type} (J : Set I) (V : Set (I → ℝ))
    (reads : ∀ v ∈ V, (∀ i ∈ J, v i = 0) → v = 0)
    (v : I → ℝ) (hv : v ∈ V) (zero : ∀ i ∈ J, v i = 0)
    (f : (I → ℝ) → ℝ) (hf : f 0 = 0) (h1 : f v = 1) : False := by
  have h := reads v hv zero
  rw [h, hf] at h1
  exact zero_ne_one h1

/-- Lower and upper bound payments summed within the rising copy. -/
theorem rising (a p c : ℝ) (h : c = 0 ∨ c = 1) (hp : p ≠ 0) :
    max (-p) 0 * (a*c) + max p 0 * (a*(1-c)) =
      a * |p| * (if 0 < p then 1-c else c) := by
  rcases lt_or_gt_of_ne hp with neg | pos
  · rw [max_eq_left (by linarith : 0 ≤ -p), max_eq_right neg.le,
        abs_of_neg neg, if_neg (not_lt.mpr neg.le)]
    rcases h with rfl | rfl <;> ring
  · rw [max_eq_right (by linarith : -p ≤ 0), max_eq_left pos.le,
        abs_of_pos pos, if_pos pos]
    rcases h with rfl | rfl <;> ring

theorem erase (a lo hi c : ℝ) :
    lo*(a*c) + hi*(a*(1-c)) + (lo*(-a*c) + hi*(-a*(1-c))) = 0 := by ring

#print axioms thin
#print axioms coordinates
#print axioms rising
#print axioms erase
end ContactVariation
