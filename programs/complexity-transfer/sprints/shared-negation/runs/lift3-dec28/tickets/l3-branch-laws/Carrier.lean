import Mathlib.Tactic

namespace LiftThree.Guard.Carrier

/-- A coordinate face in a binary list makes the product of its unary
    projections available in its affine hull, using only three points. -/
theorem face {ι : Type} (S : Set (ι → Bool)) (i : ι) (b : Bool)
    (full : ∀ x, x i = b → x ∈ S)
    (t : ι → Bool) (possible : ∃ y ∈ S, y i = t i) :
    ∃ x ∈ S, ∃ y ∈ S, ∃ z ∈ S, ∀ j, xor (xor (x j) (y j)) (z j) = t j := by
  classical
  obtain ⟨y, hy, hyt⟩ := possible
  let x := fun j => if j = i then b else t j
  let z := fun j => if j = i then b else y j
  refine ⟨x, full x (by simp [x]), y, hy, z, full z (by simp [z]), ?_⟩
  intro j
  by_cases h : j = i
  · subst j
    simp only [x, z, if_true, hyt]
    cases b <;> cases t i <;> rfl
  · simp only [x, z, if_neg h]
    cases t j <;> cases y j <;> rfl

/-- On either side a complete gap bank retaining Q cannot turn its
    empty score into a positive advantage. -/
theorem gap (pos neg alpha eta listed t : ℝ)
    (viable : alpha ≤ pos) (test : pos ≤ neg + t)
    (budget : neg ≤ listed + eta) (error : eta ≤ alpha / 4) :
    3 * alpha ≤ 4 * (listed + t) := by
  linarith

/-- Conditional positive advantage after an arbitrary sequence
    wrapped into a single pair of sound removal bits. -/
theorem wrapped (p q a b : ℝ) (hp : p ≤ 1) (hq : 0 ≤ q)
    (ha : 0 ≤ a) (hb : 0 ≤ b) :
    p - q ≤ a + (1-a)*p - (1-b)*q := by
  nlinarith [mul_nonneg ha (sub_nonneg.mpr hp), mul_nonneg hb hq]

#print axioms face
#print axioms gap
#print axioms wrapped

end LiftThree.Guard.Carrier
