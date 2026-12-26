import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace DenseHall

/-- Weighted bounds below the median force an intersection with the
    upper half. Mass here can count atoms in the whole source class. -/
theorem medianHit {X : Type} (P keep : X → Prop) (cost : X → ℝ)
    (mass : (X → Prop) → ℝ) (mid bound : ℝ)
    (mono : ∀ A B, (∀ x, A x → B x) → mass A ≤ mass B)
    (hit : mass (fun x => P x ∧ ¬keep x) < mass (fun x => P x ∧ mid ≤ cost x))
    (small : ∀ x, P x → keep x → cost x ≤ bound) :
    mid ≤ bound := by
  by_contra h
  apply (not_le.mpr hit)
  apply mono
  intro x hx
  exact ⟨hx.1, fun ok => h (le_trans hx.2 (small x hx.1 ok))⟩

/-- The relevant unweighted mass on a low half is bounded by its cap.
    The mass of the half is at most one under the original full law. -/
theorem lowHalf (total cap mass : ℝ) (cap0 : 0 ≤ cap) (mass1 : mass ≤ 1)
    (mean : total ≤ cap * mass) : total ≤ cap := by
  exact le_trans mean (by simpa using mul_le_mul_of_nonneg_left mass1 cap0)

/-- One cap controls the opposite median. Both caps must use the same
    split size k. L lower bounds the combined log of pattern counts. -/
theorem combine (Y Z k a b U V w L p q err : ℝ)
    (small : 0 ≤ w) (rate : w ≤ 1/2)
    (pos : 0 ≤ U + V)
    (left : U ≤ Z - k + b) (right : V ≤ k - Y + a)
    (ma : a ≤ w * U) (mb : b ≤ w * V)
    (pc : p ≤ 2*w*U + err) (qc : q ≤ 2*w*V + err)
    (hard : L ≤ p + q) :
    L - 2*err ≤ 4*w*(Z-Y) := by
  have sum : U + V ≤ 2*(Z-Y) := by
    linarith [mul_le_mul_of_nonneg_right rate pos]
  linarith [mul_le_mul_of_nonneg_left sum small]

#print axioms medianHit
#print axioms lowHalf
#print axioms combine
end DenseHall
