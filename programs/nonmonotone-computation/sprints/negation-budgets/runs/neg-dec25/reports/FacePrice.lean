import Std

/- Finite steps for the guard product and its fractional cover charge. -/
namespace FacePrice

/-- At one word, c and j are the two guards. The four inequalities
    summarize the effects of forcing a clause or a term. -/
theorem mixed (a b c j down up : Prop)
    (ord : a → b) (low : b → ¬c → down)
    (sound : down → a ∨ (b ∧ ¬(c ∧ j)))
    (extend : a ∨ (b ∧ ¬(c ∧ j)) → c → up)
    (unchanged : j → up → a) :
    (a ∨ (b ∧ ¬(c ∧ j))) ↔ (down ∨ (b ∧ up)) := by
  constructor
  · intro h
    have hb : b := h.elim ord And.left
    by_cases hc : c
    · exact Or.inr ⟨hb, extend h hc⟩
    · exact Or.inl (low hb hc)
  · rintro (hd | ⟨hb, hu⟩)
    · exact sound hd
    · by_cases hj : j
      · exact Or.inl (unchanged hj hu)
      · exact Or.inr ⟨hb, fun h => hj h.2⟩

/-- The integer charge pays for the orientations incident on one face.
    k counts the untouched pairs common to both sides, as a lower bound. -/
theorem charge (r c k price : Nat)
    (untouched : r ≤ c + k) (localBound : 2^k ≤ price) :
    2^r ≤ 2^c * price := by
  have h : 2^r ≤ (2:Nat)^(c+k) := Nat.pow_le_pow_right (by decide) untouched
  rw [Nat.pow_add] at h
  exact Nat.le_trans h (Nat.mul_le_mul_left _ localBound)

#print axioms mixed
#print axioms charge
end FacePrice
