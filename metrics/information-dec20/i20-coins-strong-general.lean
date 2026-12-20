import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace StrongConversion

/-- The entropy telescope after division by block length. a is the
block source entropy per site, xy is the difference of the two
conditional block entropies, and post is the residual uncertainty. -/
theorem transfer {rate k cross a xy post x xu yu xyz : ℝ}
    (budget : cross-a+xy-post ≤ k)
    (ent : a ≤ x) (chain : post ≤ xyz) (tel : xy = xu-yu)
    (target : rate = cross-x+xu-yu-xyz) :
    rate ≤ k := by
  linarith

/-- With all forbidden outputs removed, the same mixing probability
L can be used on every row, preserving the encoder convexity bound. -/
theorem repair {actual wanted L floor : ℝ}
    (ha : 0 ≤ actual) (hl : 0 ≤ L)
    (support : actual = 0 ∧ wanted = 0 ∨ floor ≤ wanted)
    (diff : actual-wanted ≤ L*floor) :
    (1-L)*actual ≤ wanted := by
  rcases support with h | h
  · rcases h with ⟨rfl, rfl⟩
    simp
  rcases le_total actual wanted with hw|hw
  · nlinarith [mul_nonneg hl ha]
  · nlinarith [mul_le_mul_of_nonneg_left (h.trans hw) hl]

/-- Substitute the cost of the repairs in the information bound. -/
theorem square {gap K d : ℝ} (hg : 0 ≤ gap) (estimate : gap ≤ K*d) :
    gap^2 ≤ K^2*d^2 := by
  rw [← mul_pow]
  exact pow_le_pow_left₀ hg estimate 2

#print axioms transfer
#print axioms repair
#print axioms square
end StrongConversion
