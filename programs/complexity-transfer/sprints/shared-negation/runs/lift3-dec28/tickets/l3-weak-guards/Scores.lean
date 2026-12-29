import Mathlib.Tactic

namespace LiftThree.Guard.Scores

/-- Inside a selected bin removing an observation of weight w
    leaves the score above the lower boundary exactly when it was zero. -/
theorem omitted (w j base : ℕ) (z : Bool)
    (lo : j*w ≤ base + (if z then w else 0))
    (hi : base + (if z then w else 0) < j*w + w) :
    j*w ≤ base ↔ z = false := by
  cases z <;> simp at * <;> omega

theorem shift (w j score : ℕ) (z : Bool)
    (lo : j*w ≤ score) (hi : score < j*w + w) :
    j*w + w ≤ score + (if z then w else 0) ↔ z = true := by
  cases z <;> simp at * <;> omega

/-- Keep one chosen hit and no veto, and pay twice for a union of mistakes. -/
theorem thin (p α x y : ℝ)
    (pass : p*α/2 ≤ x) (fail : y ≤ p * (α/8)) :
    p*α/4 ≤ x - 2*y := by
  linarith

/-- A positive envelope for the hit. -/
theorem leakage (x y hx hy loss extra ε : ℝ)
    (pos : x ≤ hx + loss) (neg : hy ≤ y + extra)
    (dom : hx - hy ≤ ε) :
    x - 2*y ≤ loss + extra - y + ε := by
  linarith

/-- Edge-wise agreement and a single chosen tuple at each endpoint. -/
theorem agree {α : Type} (p q : α → Prop) (a b : α)
    (ha : ∀ z, p z → z = a) (hb : ∀ z, q z → z = b)
    (meet : ∃ z, p z ∧ q z) : a = b := by
  obtain ⟨z, h, k⟩ := meet
  exact (ha z h).symm.trans (hb z k)

#print axioms omitted
#print axioms shift
#print axioms thin
#print axioms leakage
#print axioms agree

end LiftThree.Guard.Scores
