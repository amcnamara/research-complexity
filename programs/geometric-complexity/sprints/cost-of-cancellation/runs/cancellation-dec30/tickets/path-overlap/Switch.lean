import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PathOverlap

/-- Comparison of two resolutions of one maximum. The first slot is the
    reference, and the second minus first is the oriented comparison. -/
theorem switch (l₁ r₁ l₂ r₂ a b : ℝ) :
    (l₁ + a*(r₁-l₁)) - (l₂ + b*(r₂-l₂)) =
      (a-b)*(r₁-l₁) + (1-b)*(l₁-l₂) + b*(r₁-r₂) := by
  ring

/-- After eliminating larger indices, the unmodified high rows vanish. -/
theorem tailZero (a b t : ℝ) (ht : 1 < t)
    (ha : a + t*b = 0) (hb : b + t*a = 0) : a = 0 ∧ b = 0 := by
  have hd : (t-1)*(a-b) = 0 := by linarith
  have hab : a = b := sub_eq_zero.mp
    ((mul_eq_zero.mp hd).resolve_left (ne_of_gt (sub_pos.mpr ht)))
  subst b
  have hs : (t+1)*a = 0 := by linarith
  have hz := (mul_eq_zero.mp hs).resolve_left (show t+1 ≠ 0 by linarith)
  exact ⟨hz, hz⟩

/-- Swapping the first two entries of the second tail breaks the residual
    antisymmetry. Without the swap h₁ would omit the term a₃-b₂. -/
theorem cornerZero (a₂ b₂ a₃ b₃ : ℝ)
    (h₁ : a₃ + 2*b₃ + (a₃-b₂) = 0) (h₂ : b₃ + 2*a₃ = 0)
    (h₃ : a₂ + b₂ + a₃ = 0) (h₄ : b₂ + a₂ + b₃ = 0) :
    a₂ = 0 ∧ b₂ = 0 ∧ a₃ = 0 ∧ b₃ = 0 := by
  exact ⟨by linarith, by linarith, by linarith, by linarith⟩

/-- Quantitative conclusion once the two face dimensions and the transfer
    rank bound have been supplied. u counts the union of the marked IDs. -/
theorem overlap (m r d u c h : ℕ) (hr : r + 1 = m*(m+1))
    (hd : d = m*(2*m+1)) (hu : u + c = 2*r) (ht : d ≤ u + h + 1) :
    c + 1 ≤ h + m := by
  have aux : 2*(m*(m+1)) = m*(2*m+1) + m := by ring
  omega

/-- Signed transmission with strict margins, for either orientation. -/
theorem send (v a : ℝ) (h : |v| < |a|) :
    max 0 (v+a) - max 0 a = if 0 < a then v else 0 := by
  split
  next ha =>
    rw [abs_of_pos ha] at h
    rw [max_eq_right (show 0 ≤ v+a by linarith [(abs_lt.mp h).1]),
        max_eq_right ha.le]
    ring
  next ha =>
    rw [abs_of_nonpos (le_of_not_gt ha)] at h
    rw [max_eq_left (show v+a ≤ 0 by linarith [(abs_lt.mp h).2]),
        max_eq_left (le_of_not_gt ha)]
    ring

/-- Distinct ranks of active labels in an aligned block cannot occupy
    the same residue. The ranks are written as quotient and remainder. -/
theorem uniqueSlot (x y a b r L : ℕ) (hx : x = L*a+r) (hy : y = L*b+r)
    (hxy : x < y+L) (hyx : y < x+L) : x = y := by
  rcases lt_trichotomy a b with hab | hab | hab
  · have h := Nat.mul_le_mul_left L (Nat.succ_le_of_lt hab)
    rw [Nat.mul_succ] at h
    omega
  · rw [hx, hy, hab]
  · have h := Nat.mul_le_mul_left L (Nat.succ_le_of_lt hab)
    rw [Nat.mul_succ] at h
    omega

#print axioms send
#print axioms uniqueSlot
#print axioms switch
#print axioms tailZero
#print axioms cornerZero
#print axioms overlap

end PathOverlap
