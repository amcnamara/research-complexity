import Std

namespace Tight

def bot (A : Bool) (c : Nat) := if A then c else 0
def mid (A B : Bool) (m r : Nat) := if A then m else if B then r else 0
def upper (B : Bool) (m c : Nat) := if B then m else c

theorem nested (A B : Bool) (m r c : Nat)
    (ab : A = true → B = true) (hr : r ≤ m) (hc : c ≤ m) :
    bot A c ≤ mid A B m r ∧ mid A B m r ≤ upper B m c := by
  cases A <;> cases B <;> simp_all [bot, mid, upper]

/-- The outside cells can give arbitrary off-cell outputs. -/
theorem combine (lower middle higher t : Nat) (late high lowWire highWire : Bool)
    (lh : lower ≤ middle) (mh : middle ≤ higher)
    (order : high = true → late = true)
    (lowOk : late = false → (lowWire = true ↔ t ≤ lower))
    (highOk : high = true → (highWire = true ↔ t ≤ higher)) :
    ((t ≤ middle ∧ (late = true ∨ lowWire = true)) ∨
      (high = true ∧ highWire = true)) ↔
    t ≤ (if high then higher else if late then middle else lower) := by
  cases late <;> cases high <;> simp_all <;> omega

theorem outerCuts (A B : Bool) (m c t f : Nat)
    (yes : A = true → f = 1) (no : B = false → f = 0)
    (bit : f ≤ 1) (hr : c ≤ m) (start : 1 ≤ t) (stop : t ≤ 2*m+1) :
    (t ≤ 2*bot A c + f ↔ (t = 1 ∧ f = 1) ∨ (A = true ∧ t ≤ 2*c+1)) ∧
    (t ≤ 2*upper B m c + f ↔
      (t ≤ 2*m ∧ (B = true ∨ t ≤ 2*c)) ∨ (t = 2*m+1 ∧ f = 1)) := by
  cases A <;> cases B <;> simp_all [bot, upper] <;> omega

theorem short (d h x a : Nat) (room : h ≤ d) (len : x ≤ d) (slack : d-x < h)
    (inside : a+x ≤ d) : a < h ∧ d-h < a+x := by omega

#print axioms nested
#print axioms combine
#print axioms outerCuts
#print axioms short
end Tight
