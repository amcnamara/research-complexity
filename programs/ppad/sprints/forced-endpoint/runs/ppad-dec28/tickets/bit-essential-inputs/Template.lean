import Std

namespace EssentialTemplate

abbrev Table := Bool → Bool → Bool
def essential (f : Table) : Prop :=
  (∃ b, f false b ≠ f true b) ∧ (∃ a, f a false ≠ f a true)

theorem menu :
    essential (fun x y => x ^^ y) ∧ essential (fun x y => x && y) ∧
    essential (fun x y => x || y) ∧ essential (fun x y => !(x || y)) ∧
    essential (fun x y => x && !y) ∧ essential (fun x y => !x || y) := by
  unfold essential
  decide

theorem ordered (f : Table) (h : essential f) : essential (fun x y => f y x) :=
  ⟨h.2,h.1⟩

-- Two distinguished coordinates updated by XOR in both maps.
theorem anchors (x z y w : Bool) :
    (y = (x ^^ z) ∧ w = (x ^^ z) ∧ x = (y ^^ w) ∧ z = (y ^^ w)) ↔
    (x = false ∧ z = false ∧ y = false ∧ w = false) := by
  cases x <;> cases z <;> cases y <;> cases w <;> decide

-- t is copied by the successor. g is the returned permission flag.
-- (q,b) are the tail colour and path bit, (c,d) their head values.
theorem spine (t g q b c d : Bool) :
    (t = (t && g) ∧ c = (t && !q) ∧ d = (!t || q) ∧ q = (t && d) ∧ b = false) ↔
    ((t = false ∧ (q,b,c,d) = (false,false,false,true)) ∨
      (t = true ∧ g = true ∧
        ((q,b,c,d) = (false,false,true,false) ∨ (q,b,c,d) = (true,false,false,true)))) := by
  cases t <;> cases g <;> cases q <;> cases b <;> cases c <;> cases d <;> decide

-- The bank signals use the colour of the OTHER end of a mutual edge.
def sBit (t c parity : Bool) := if parity then t else t && c
def pBit (t c parity : Bool) := if parity then t && !c else false
def fwd (t c a b : Bool) := !(sBit t c a || sBit t c b)
def rev (t c a b : Bool) := pBit t c a && pBit t c b

theorem boundary (a b : Bool) :
    fwd false false a b = true ∧ rev false false a b = false ∧
    fwd true true a b = false ∧ rev true true a b = false ∧
    fwd true false a b = !(a || b) ∧ rev true false a b = (a && b) := by
  cases a <;> cases b <;> decide

theorem pivot :
    fwd true false false false ≠ fwd true false true false ∧
    fwd true false false false ≠ fwd true false false true ∧
    rev true false true true ≠ rev true false false true ∧
    rev true false true true ≠ rev true false true false := by decide

-- Store a chosen value or its complement at a selected row.
-- The relay produces a second negation for a predecessor read.
def readS (t h x y : Bool) : Prop := y = !h ∧ x = (t && y)
def readP (t h x y u v : Bool) : Prop :=
  x = (t && h) ∧ v = !x ∧ u = (t && v) ∧ y = !u

theorem selectedS (t a x y : Bool) :
    readS t (t && !a) x y ↔ x = (t && a) ∧ y = (!t || a) := by
  unfold readS
  cases t <;> cases a <;> cases x <;> cases y <;> decide

theorem selectedP (t a x y u v : Bool) :
    readP t (t && a) x y u v ↔
      x = (t && a) ∧ y = (!t || a) ∧ u = (t && !a) ∧ v = (!t || !a) := by
  unfold readP
  cases t <;> cases a <;> cases x <;> cases y <;> cases u <;> cases v <;> decide

#print axioms menu
#print axioms ordered
#print axioms anchors
#print axioms spine
#print axioms boundary
#print axioms pivot
#print axioms selectedS
#print axioms selectedP
end EssentialTemplate
