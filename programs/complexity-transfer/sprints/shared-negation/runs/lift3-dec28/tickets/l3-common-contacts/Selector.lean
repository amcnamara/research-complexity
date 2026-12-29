import Mathlib.Data.Nat.Basic

namespace Selector

/-- Rank room in exactly the reference selector's word. -/
theorem gap (P g m t : ℕ) (cap : 1+P/g ≤ 8*m) (thin : 72*t+7 ≤ P/g) :
    1+P/(9*g)+t ≤ m := by
  rw [Nat.mul_comm 9, ← Nat.div_div_eq_div_mul]
  omega

theorem recover (x y a b : ℕ) (rank : a=x+y) :
    (b ≤ x ∧ a-b ≤ y) ↔ b=x := by omega

def high (a l u b F j : ℕ) : ℕ :=
  if a < l then a else if a ≤ u then b+j else b+2*F+(a-u-1)

theorem room (a l u b F j : ℕ) (order : l ≤ u) (fit : b < l+2*F)
    (rank : a < 4*F) (box : j < 2*F) : high a l u b F j < 8*F := by
  unfold high
  split_ifs <;> omega

theorem strict (a c l u b F j h : ℕ) (lt : a < c)
    (lo : l ≤ b) (box : j < 2*F)
    (inbox : l ≤ a → c ≤ u → j < h) :
    high a l u b F j < high c l u b F h := by
  unfold high
  split_ifs <;> omega

theorem inside (j f g F : ℕ) (small : f < F) (small' : g < F) :
    f < F+g ∧ F+g < 2*F ∧ j+f < j+F+g := by omega

/-- Tags 00, 01, 11 in increasing order are monotone in each bit. -/
def tag (a : ℕ) (i : ℕ) := if i=0 then 2 ≤ a else 1 ≤ a

theorem tags (a b i : ℕ) (le : a ≤ b) :
    tag a i → tag b i := by
  unfold tag
  split <;> omega

theorem other_gain (a b : ℕ) (le : a < b) (top : b ≤ 2) :
    ∃ i, i < 2 ∧ ¬tag a i ∧ tag b i := by
  by_cases m : a = 0
  · exact ⟨1,by decide,by simp [tag,m],by simp [tag]; omega⟩
  · exact ⟨0,by decide,by simp [tag]; omega,by simp [tag]; omega⟩

/-- When the selected middle bit is zero it cannot drop into
the high phase, and a rise from the low phase gains at tag two. -/
theorem first (a b : ℕ) (top : b ≤ 2)
    (x y : Prop) (middle : a=1 → ¬x)
    (gain : ¬tag a 0 ∧ tag b 0) (only : ¬tag a 1 → ¬ tag b 1) :
    ¬(x ∧ ¬y) := by
  simp [tag] at gain only
  exact fun h => middle (by omega) h.1

theorem second (a b : ℕ) (top : b ≤ 2)
    (x y : Prop) (middle : b=1 → y)
    (gain : ¬tag a 1 ∧ tag b 1) (only : ¬tag a 0 → ¬tag b 0) :
    ¬(x ∧ ¬y) := by
  simp [tag] at gain only
  exact fun h => h.2 (middle (by omega))

/-- A digit fixed to one in the upper two phases neither drops
nor gains alone before another payload digit. -/
theorem isolated (a b : ℕ) (le : a ≤ b) (top : b ≤ 2)
    (x y : Prop) (on : 1 ≤ b → y) (start : a=0 → b=0 → (x ↔ y))
    (left : 1 ≤ a → x) :
    (x → y) ∧ (¬x → y → ∃ i, i < 2 ∧ ¬tag a i ∧ tag b i) := by
  constructor
  · intro h
    by_cases u : b=0
    · exact (start (by omega) u).mp h
    · exact on (by omega)
  · intro hx hy
    by_cases t : a=0
    · have n : b ≠ 0 := fun e => hx ((start t e).mpr hy)
      exact other_gain a b (by omega) top
    · exact False.elim (hx (left (by omega)))

#print axioms gap
#print axioms recover
#print axioms room
#print axioms strict
#print axioms inside
#print axioms tags
#print axioms other_gain
#print axioms first
#print axioms second
#print axioms isolated
end Selector
