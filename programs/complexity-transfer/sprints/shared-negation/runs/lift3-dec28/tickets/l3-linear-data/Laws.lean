import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Range
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! The weight term, the conversion to a count table, and the two cuts
of a bounded randomly shifted score. Probabilistic existence is external. -/
namespace LinearData
open Finset

theorem adverse {n W D t : ℝ} (nonneg : 0 ≤ t) :
    (D+n*t)/(1+t) < W*(1-t)/(1+t) ↔ D+(n+W)*t < W := by
  rw [div_lt_div_iff_of_pos_right (show 0 < 1+t by linarith)]
  constructor <;> intro h <;> linarith

theorem empirical_margin {M W w p q p' q' x y : ℝ}
    (mp : 0 < M) (gap : W ≤ M*(p-q)+y-x)
    (left : (W-w)/(4*M) ≥ p-p') (right : (W-w)/(4*M) ≥ q'-q) :
    (W+w)/2 ≤ (M*p'-x) - (M*q'-y) := by
  have h4 : 0 < 4*M := by linarith
  have lo := (le_div_iff₀ h4).mp left
  have hi := (le_div_iff₀ h4).mp right
  linarith

/-- Index the shifts from 0, so the shift itself is i+1-w. -/
theorem positive_count {w W B : ℕ} (hw : 1 ≤ w) (hb : B ≤ W) :
    ((range (W+w-1)).filter fun i => i+1 ≤ B).card = B := by
  have eq : ((range (W+w-1)).filter fun i => i+1 ≤ B) = range B := by
    ext i
    simp only [mem_filter, mem_range]
    omega
  rw [eq, card_range]

theorem negative_count {w W B : ℕ} (hw : 1 ≤ w) (hb : B ≤ W) :
    ((range (W+w-1)).filter fun i => i+2 ≤ B+w).card = B+w-1 := by
  have eq : ((range (W+w-1)).filter fun i => i+2 ≤ B+w) = range (B+w-1) := by
    ext i
    simp only [mem_filter, mem_range]
    omega
  rw [eq, card_range]

theorem clamped_cut (z u n w t : ℤ) (ht : 1 ≤ t) (upper : t ≤ n+w) :
    (min (n+w) (max 0 (z-u)) ≥ t) ↔ z ≥ t+u := by
  omega

#print axioms adverse
#print axioms empirical_margin
#print axioms positive_count
#print axioms negative_count
#print axioms clamped_cut

end LinearData
