import Std

namespace Three.Channel

/- Read oriented from left to right. a and b indicate a mark on
   the left and right, respectively. Only raw reads an address. -/
abbrev Bits := Bool × Bool × Bool

def enc (r mark : Bool) : Bits := (r, !r && !mark, r && !mark)

abbrev clean (x : Bits) : Prop :=
  (x.2.1 = true → x.1 = false) ∧ (x.2.2 = true → x.1 = true)

def send (raw b : Bool) (x : Bits) : Bits :=
  (raw, !x.1 && !b, x.1 && !b)

def back (a c : Bool) (y : Bits) : Bits :=
  (y.2.2 || c, !y.1 && !a, y.1 && !a)

theorem change (x y : Bits) (raw a b c : Bool) (hx : clean x) (hy : clean y)
    (f : send raw b x = y) (g : back a c y = x) :
    y.1 = raw ∧ (x.1 ≠ y.1 → a = true ∧ b = true) ∧
    (b = true → x.1 = c) ∧ x = enc x.1 a ∧ y = enc y.1 b := by
  subst y
  rcases x with ⟨r,l,h⟩
  revert hx hy g
  revert r l h raw a b c
  decide

theorem exact (r s raw a b c : Bool) :
    clean (enc r a) ∧ clean (enc s b) ∧
    ((send raw b (enc r a) = enc s b ∧ back a c (enc s b) = enc r a) ↔
     (s = raw ∧ (r ≠ s → a = true ∧ b = true) ∧
      (b = true → r = c) ∧ (b = false → c = true → r = true))) := by
  cases a <;> cases b <;> cases c <;> cases r <;> cases s <;> cases raw <;>
    simp [clean, enc, send, back]

/-- The independent three-bit veto used to enforce each implication. -/
def veto (bad : Bool) (x : Bits) : Bits :=
  (bad, x.1 && !x.2.2, x.2.1)

theorem restore (x : Bits) (b c : Bool) :
    veto c (veto b x) = x ↔ b = false ∧ c = false ∧ x = (false,false,false) := by
  rcases x with ⟨u,v,w⟩
  revert u v w b c
  decide

#print axioms change
#print axioms exact
#print axioms restore
end Three.Channel
