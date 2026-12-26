import Std

namespace Redesign

def threshold (rank t : Nat) (y : Bool) : Prop := t ≤ 2*rank+y.toNat

theorem forceEnds (r m t : Nat) (pos : 1 ≤ t) (top : t ≤ 2*m+1)
    (A B y : Bool) (a : A = true → y = true) (b : B = false → y = false) :
    (A = true ∨ B = true ∧ threshold r t y) ↔
    threshold (if A then m else if B then r else 0) t y := by
  unfold threshold
  cases A <;> cases B <;> cases y <;> simp_all <;> omega

/- At a covered no, only V can move the zero up.
   At a covered yes, only D can move the maximum down. -/
def clip (r c : Nat) (raise lower : Bool) : Nat :=
  if raise then (if lower then c else max r c)
  else (if lower then min r c else r)

theorem noKept (c : Nat) (lower : Bool) : clip 0 c false lower = 0 := by
  cases lower <;> simp [clip]

theorem yesKept (m c : Nat) (ok : c ≤ m) (raise : Bool) :
    clip m c raise false = m := by
  cases raise <;> simp [clip] <;> omega

theorem both (r c : Nat) : clip r c true true = c := by simp [clip]

/- If at least one mask is nested, test the small clique.
   Otherwise use the full graph. The two masks need not use the same layout. -/
theorem cross (a b x y p q z : Prop) (one : a ∨ b) (two : x ∨ y)
    (direct : a → x → ¬z)
    (small1 : a ∨ b → p) (small2 : x ∨ y → q)
    (nested : b ∨ y → p → q → ¬z) : ¬z := by
  have h := fun e => nested e (small1 one) (small2 two)
  rcases one with ha|hb
  · rcases two with hx|hy
    · exact direct ha hx
    exact h (Or.inr hy)
  exact h (Or.inl hb)

def miss (a b : Fin 4) : Prop := a.val = 0 ∨ b.val = 0 ∨ (a.val + b.val = 3)
def sw (i : Fin 4) : Fin 4 := ⟨3-i.val, by omega⟩

theorem forbidden (a b : Fin 4) (diff : a ≠ b) :
    miss a b ∨ miss (sw a) (sw b) := by
  unfold miss sw
  simp only
  omega

def pairSwap (i : Fin 4) : Fin 4 :=
  ⟨2*(i.val%2)+i.val/2, by omega⟩

theorem holes (a b : Fin 4) (diff : a ≠ b) :
    a.val/2 ≠ b.val/2 ∨ (pairSwap a).val/2 ≠ (pairSwap b).val/2 := by
  unfold pairSwap
  simp only
  omega

theorem room (u b : Nat) (half : b = (u+1)/2) (h : u ≥ 10) :
    u/2+2 ≤ 2*u-3*b+3 ∧ (u-4+1)/2 + 1 = b-1 := by omega

#print axioms forceEnds
#print axioms noKept
#print axioms yesKept
#print axioms both
#print axioms cross
#print axioms forbidden
#print axioms holes
#print axioms room

end Redesign
