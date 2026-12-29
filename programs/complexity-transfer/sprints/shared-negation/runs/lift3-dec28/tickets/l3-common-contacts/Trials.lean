import Mathlib.Data.Nat.Basic

namespace Trials

/-- A missed set cannot cover a directed difference. -/
theorem unique {α : Type} (A B skipped top : α → Prop)
    (diff : ∃ x, A x ∧ ¬B x ∧ ¬skipped x)
    (moved : ∀ x, A x → ¬skipped x → ¬top x) :
    ¬(∀ x, ¬B x → top x) := by
  obtain ⟨x,a,b,d⟩ := diff
  exact fun live => moved x a d (live x b)

/-- Two offset choices align the short end ranges inside the rank word. -/
theorem offset (x Q : ℕ) (h : 0 < Q) :
    ∃ b l, b < Q ∧ x+b=l*Q := by
  by_cases z : x % Q = 0
  · refine ⟨0,x/Q,h,?_⟩
    have u := Nat.mod_add_div x Q
    rw [Nat.mul_comm (x/Q)]
    omega
  · refine ⟨Q-(x%Q),x/Q+1,by omega,?_⟩
    have u := Nat.mod_add_div x Q
    have v := Nat.mod_lt x h
    rw [Nat.add_mul, Nat.one_mul, Nat.mul_comm (x/Q)]
    omega

theorem ends (a l u b c Q p q T : ℕ) (low : l+b=p*Q)
    (high : u+1+c=q*Q) (short : l ≤ a) (stop : a ≤ u) :
    (a-l < T → p*Q ≤ a+b ∧ a+b < p*Q+T) ∧
    (u-a < T → q*Q-T ≤ a+c ∧ a+c < q*Q) := by omega

/-- A gate matching the complement of the second tag on the whole
union of trials cannot fall at its input even in a pooled comparison. -/
theorem wire (s t : ℕ) (x y : Prop) (le : s ≤ t)
    (hx : x ↔ 1 ≤ s) (hy : y ↔ 1 ≤ t) :
    (¬x ↔ s=0) ∧ (x → y) := by
  rw [hx, hy]
  omega

/-- A positive change of coarse index over a short interval is by one. -/
theorem change (a b u v T : ℕ) (short : b < a+T)
    (endA : a < (u+1)*T) (startB : v*T ≤ b) (gain : u < v) :
    v = u+1 := by
  by_contra no
  have h : u+1+1 ≤ v := by omega
  have z := Nat.mul_le_mul_right T h
  rw [Nat.add_mul (u+1) 1 T, Nat.one_mul] at z
  omega

theorem extra (u v : ℕ) (move : v = u+1) :
    (u%2=0 ∧ v%2=1) ∨ (u%2=1 ∧ v%2=0) := by omega

#print axioms unique
#print axioms offset
#print axioms ends
#print axioms wire
#print axioms change
#print axioms extra
end Trials
