import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace TiltPrice

/-- The seed dependence in the lifted law pays for the excess of the
auxiliary information difference over the wire budget. -/
theorem converse {G T d c r s L i : ℝ}
    (hi : 0 ≤ i) (wire : d ≤ r + i) (full : G + i ≤ L)
    (target : T ≤ L) (sum : c + max d 0 ≤ r + s) :
    max (G + max (d-r) 0) (T + max (c + max d 0 - r - s) 0) ≤ L := by
  rw [max_eq_right (show c + max d 0 - r - s ≤ 0 by linarith)]
  have h : max (d-r) 0 ≤ i := max_le (by linarith) hi
  exact max_le (by linarith) (by linarith)

/-- a is the paid table-index rate, r-a the race label rate.
The agreement loss is the same in the actual and target terms. -/
theorem split (d r c s : ℝ) (hr : 0 ≤ r) :
    let a := r - min r (max d 0)
    let g := max (d - (r-a)) 0
    0 ≤ a ∧ a ≤ r ∧ g = max (d-r) 0 ∧ c + g - (s+a) = c + max d 0 - r - s := by
  dsimp
  rcases le_total d 0 with h | h
  · rw [max_eq_right h, min_eq_right hr, max_eq_right (show d-r ≤ 0 by linarith),
        max_eq_right (show d - (r - (r - 0)) ≤ 0 by linarith)]
    refine ⟨?_, ?_, ?_, ?_⟩ <;> linarith
  · rw [max_eq_left h]
    rcases le_total d r with hd | hd
    · rw [min_eq_right hd, max_eq_right (show d-r ≤ 0 by linarith),
          max_eq_right (show d - (r - (r - d)) ≤ 0 by linarith)]
      refine ⟨?_, ?_, ?_, ?_⟩ <;> linarith
    · rw [min_eq_left hd, max_eq_left (show 0 ≤ d-r by linarith),
          max_eq_left (show 0 ≤ d - (r - (r - r)) by linarith)]
      refine ⟨?_, ?_, ?_, ?_⟩ <;> linarith

/-- Pointwise lower minorant of min(x,t) used for second moments. -/
theorem clip {x t : ℝ} (hx : 0 ≤ x) (ht : 0 < t) :
    x*t/(x+t) ≤ min x t := by
  have h : 0 < x+t := by linarith
  apply le_min
  · rw [div_le_iff₀ h]
    nlinarith [sq_nonneg x]
  · rw [div_le_iff₀ h]
    nlinarith [sq_nonneg t]

/-- With the upper bound v on the second moment divided by mean,
Cauchy and the minorant give mean times t/(v+t). -/
theorem moment {m t v a : ℝ} (hm : 0 < m) (ht : 0 < t) (hv : 0 ≤ v)
    (cs : m^2*t ≤ a*(m*v+m*t)) :
    m*t/(v+t) ≤ a := by
  rw [div_le_iff₀ (show 0 < v+t by linarith)]
  apply le_of_mul_le_mul_left _ hm
  nlinarith

#print axioms converse
#print axioms split
#print axioms clip
#print axioms moment
end TiltPrice
