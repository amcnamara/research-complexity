import Mathlib.Data.Nat.ModEq
import Mathlib.Tactic.Ring

/-! Arithmetic only. A hit records an admissible count and shape at the
upper cell count. Its interpretation uses the separate mixed-sums lemma. -/
namespace FixedShifts

def hit (g f t p x : ℕ) : Prop :=
  ∃ s a w : ℕ, a ≤ 2 ∧ 2*p ≤ s ∧
    s + (if a = 2 then 1 else 0) + (if s = 2*p+1 then 1 else 0) ≤ x+p ∧
    s*f+(w^2+a*w) ≡ t*f+1 [MOD g]

def covered (g f t c x : ℕ) : Prop :=
  ∀ h : ℕ, h < c → x+2 ≤ h+t → hit g f t (c-h) x

variable {g f B c x : ℕ}

/-- Moving from two scheduled terms to one, decrease s by one,
increase h by one, hold the tolerance fixed. -/
theorem down (hc : c = 2*B+1) (hx : B+2 ≤ x)
    (h : covered g f 2 c x) : covered g f 1 c x := by
  intro n nc high
  obtain ⟨s, a, w, ha, hs, budget, eq⟩ := h (n-1) (by omega) (by omega)
  refine ⟨s-1,a,w,ha, by omega, ?_, ?_⟩
  · split_ifs at budget ⊢ <;> omega
  · apply Nat.ModEq.add_left_cancel' f
    rw [show f+((s-1)*f+(w^2+a*w)) = s*f+(w^2+a*w) by
      conv => rhs; lhs; lhs; rw [show s = (s-1)+1 by omega]
      ring, show f+(1*f+1) = 2*f+1 by ring]
    exact eq

/-- Moving from one scheduled term to two, increase s by one,
hold h fixed and allow one more missing vote. -/
theorem up (hc : c = 2*B+1) (hx : B+2 ≤ x)
    (h : covered g f 1 c (x-1)) : covered g f 2 c x := by
  intro n nc high
  obtain ⟨s, a, w, ha, hs, budget, eq⟩ := h n nc (by omega)
  refine ⟨s+1,a,w,ha,by omega, ?_, ?_⟩
  · split_ifs at budget ⊢ <;> omega
  · rw [show (s+1)*f+(w^2+a*w) = f+(s*f+(w^2+a*w)) by ring,
        show 2*f+1 = f+(1*f+1) by ring]
    exact eq.add_left f

/-- At the next higher remainder and tolerance the spare-two penalty
rules out the very last count. The three shapes can all use c-1. -/
theorem next (hc : c = 2*B+1) :
    hit g f 2 B (B+1) ↔ ∃ a w : ℕ, a ≤ 2 ∧
      (c-1)*f+(w^2+a*w) ≡ 2*f+1 [MOD g] := by
  constructor
  · rintro ⟨s,a,w,ha,hs,budget,eq⟩
    have exactCount : s = c-1 := by split_ifs at budget <;> omega
    exact ⟨a,w,ha,exactCount ▸ eq⟩
  · rintro ⟨a,w,ha,eq⟩
    exact ⟨c-1,a,w,ha,by omega,by split_ifs <;> omega,eq⟩

#print axioms down
#print axioms up
#print axioms next
end FixedShifts
