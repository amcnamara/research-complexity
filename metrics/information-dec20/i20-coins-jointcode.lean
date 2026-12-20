import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace JointCode

/-- Fill a demand a, then b. Both bins see a prefix of total length t. -/
theorem fill (a b t : ℝ) (hb : 0 ≤ b) :
    max (a - min a t) 0 + max (b - (t - min a t)) 0 = max (a + b - t) 0 := by
  rcases le_total a t with h | h
  · rw [min_eq_left h, sub_self, max_self, zero_add]
    congr 1
    ring
  · rw [min_eq_right h, sub_self, sub_zero, max_eq_left (sub_nonneg.mpr h)]
    -- a was filled only in part, and b is a nonnegative demand.
    rw [max_eq_left hb, max_eq_left (show 0 ≤ a+b-t by linarith)]
    ring

/-- The signed d prices allow removing negative d auxiliaries, then
thinning the others. The variables g', c', d' refer to the new totals. -/
theorem prune {g g' c c' d d' r s : ℝ} (hr : 0 ≤ r) (hs : 0 ≤ s)
    (pr : (d' = d ∧ g' ≤ g ∧ c' ≤ c) ∨ (d ≤ 0 ∧ d' = 0 ∧ c' = 0 ∧ g' ≤ g + d)) :
    g' + max (d'-r) 0 ≤ g + max (d-r) 0 ∧
    max (d'+c'-r-s) 0 ≤ max (d+c-r-s) 0 := by
  rcases pr with ⟨eq, ig, ic⟩ | ⟨hd, hz, hc, ig⟩
  · rw [eq]
    constructor
    · linarith
    · exact max_le_max (by linarith) (le_refl _)
  · rw [hz, hc, max_eq_right (show (0:ℝ)-r ≤ 0 by linarith),
        max_eq_right (show (0:ℝ)+0-r-s ≤ 0 by linarith)]
    exact ⟨by linarith [le_max_right (d-r) (0:ℝ)], le_max_right _ _⟩

/-- Four entries after a mixed-history extraction. -/
theorem extract {g t c d g' t' c' d' x y p l loss r s b : ℝ}
    (hx : 0 ≤ x) (hy : 0 ≤ y) (hp : 0 ≤ p) (hl : 0 ≤ l)
    (eg : g'-g = -x-l) (ed : d'-d = x-y)
    (et : t'-t = -p) (ec : c'-c = p-x+loss+y)
    (bg : g ≤ b) (bgd : g+d-r ≤ b) (bt : t ≤ b) :
    max (max g' (g'+d'-r)) (max t' (t'+c'+d'-r-s)) ≤
      b + max (loss - (b - (t+c+d-r-s))) 0 := by
  have u := le_max_right (loss - (b - (t+c+d-r-s))) (0:ℝ)
  have v := le_max_left (loss - (b - (t+c+d-r-s))) (0:ℝ)
  exact max_le (max_le (by linarith) (by linarith)) (max_le (by linarith) (by linarith))

#print axioms fill
#print axioms prune
#print axioms extract

end JointCode
