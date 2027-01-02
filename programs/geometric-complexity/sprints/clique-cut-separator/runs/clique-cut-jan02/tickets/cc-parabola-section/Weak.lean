import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace LiteralSection

/-- Local change on a word. The chosen sign contributes -A, all other
incident terms at that sign sum to u. Reversing the sign negates both. -/
theorem at_word (v A u : ℝ) (hu : u ≤ A) :
    v - A + u ≤ v + A - u ∧ (v - A + u = v + A - u ↔ A = u) := by
  constructor
  · linarith
  · constructor <;> intro he <;> linarith

/-- The correction above the clipping threshold marks both large positions
at the same size. In particular the difference A-B may vanish. -/
theorem correction (A B : ℝ) (h : B ≤ A) (hb : 0 ≤ B) :
    let d := A - B
    let e := max 0 (B-d)
    min A d = d ∧
    min B d + e = B ∧
    min e (max 0 (A-d)) = e ∧
    min e (max 0 (B-d)) = e ∧
    (A = B → d = 0 ∧ e = B) := by
  dsimp
  refine ⟨min_eq_right (by linarith), ?_, ?_, min_self _, ?_⟩
  · rcases le_total B (A-B) with h' | h'
    · rw [min_eq_left h', max_eq_left (by linarith : B-(A-B) ≤ 0)]
      ring
    · rw [min_eq_right h', max_eq_right (by linarith : 0 ≤ B-(A-B))]
      ring
  · exact min_eq_left (max_le_max le_rfl (by linarith))
  · intro he
    simp [he, max_eq_right hb]

/-- After the two largest terms, the sum bound leaves at most the gap. -/
theorem rest (total a b t : ℝ) (h : total ≤ a) (ht : b+t ≤ total) :
    t ≤ a-b := by linarith

#print axioms at_word
#print axioms correction
#print axioms rest

end LiteralSection
