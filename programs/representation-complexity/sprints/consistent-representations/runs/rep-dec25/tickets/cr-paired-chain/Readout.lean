import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith

open scoped RealInnerProductSpace
namespace LocalReadout

variable {V : Type} [NormedAddCommGroup V] [InnerProductSpace ℝ V]

/-- Polarization of the exchange constraint in the readout input. -/
theorem polar (F G : ℕ → V) (z w a b : ℕ)
    (hF : ⟪F z, F w⟫ = ⟪F a, F b⟫) (hG : ⟪G z, G w⟫ = ⟪G a, G b⟫)
    (h : ⟪F z + G z, F w + G w⟫ = ⟪F a + G a, F b + G b⟫) :
    ⟪F z, G w⟫ + ⟪G z, F w⟫ = ⟪F a, G b⟫ + ⟪G a, F b⟫ := by
  simp only [inner_add_left, inner_add_right] at h
  linarith

/-- Both products from an actual exchange vanish on two chosen pivots.
The swapped words have the same sum as the old ones in positional notation. -/
theorem pivots (F G : ℕ → V) {z w a b : ℕ}
    (hz : ∀ i, i < z → F i = 0) (hw : ∀ i, i < w → G i = 0)
    (lt : z < w) (he : a+b = z+w) (az : a ≠ z) (aw : a ≠ w)
    (h : ⟪F z, G w⟫ + ⟪G z, F w⟫ = ⟪F a, G b⟫ + ⟪G a, F b⟫) :
    ⟪F z, G w⟫ = 0 := by
  have h1 : ⟪F a, G b⟫ = 0 := by
    rcases lt_or_ge a z with ha|ha
    · simp [hz a ha]
    · simp [hw b (by omega)]
  have h2 : ⟪G a, F b⟫ = 0 := by
    rcases lt_or_ge a w with ha|ha
    · simp [hw a ha]
    · simp [hz b (by omega)]
  simpa [hw z lt, h1, h2] using h

/-- A swap probe of nonzero magnitude detects equality of the two
readout inner products from the two output norms. -/
theorem probe (common x y e : ℝ) (he : e ≠ 0)
    (h : common + 2*e*x - 2*e*y = common) : x = y := by
  have h0 : e*(x-y) = 0 := by linarith
  exact sub_eq_zero.mp ((mul_eq_zero.mp h0).resolve_left he)

#print axioms polar
#print axioms pivots
#print axioms probe
end LocalReadout
