import Mathlib.Data.Fintype.Basic

namespace VertexTurn
def join (u v z : Int) : Int :=
  min (max u (min v (z-4))) (max v (4-z))

theorem ends (u v : Int) (h : -4 ≤ u ∧ u ≤ 4) (k : -4 ≤ v ∧ v ≤ 4) :
    join u v 0 = u ∧ join u v 8 = v := by
  unfold join
  omega

theorem fixed (u z : Int) : join u u z = u := by
  unfold join
  omega

theorem edge (u v z r s w : Int)
    (a : u ≤ r+1 ∧ r ≤ u+1) (b : v ≤ s+1 ∧ s ≤ v+1)
    (c : z ≤ w+1 ∧ w ≤ z+1) :
    join u v z ≤ join r s w + 1 ∧ join r s w ≤ join u v z + 1 := by
  unfold join
  omega

def base (y : Nat) : Int := if y%4 = 1 ∨ y%4 = 2 then 1 else 0
def pos (y : Nat) : Prop := y%4 ≤ 1
def plus (i y : Nat) : Int :=
  if y < i then base y else if y = i then -1 else base y - 3
def minus (j y : Nat) : Int :=
  if y < j then base y else if y = j then 2 else base y + 3
def both (i j y : Nat) := plus i y + minus j y - base y

theorem limits (i j y : Nat) :
    -4 ≤ both i j y ∧ both i j y ≤ 4 := by
  unfold both plus minus base
  split_ifs <;> omega

-- A local edge is entirely determined by its starting residue and
-- which of its two sites carry the positive or negative switch.
def delta (a : Fin 4) (p q : Bool) : Int :=
  let b : Int := if a.val = 1 ∨ a.val = 2 then 1 else 0
  let bp : Int := if a.val = 0 ∨ a.val = 1 then 1 else 0
  let s : Int := if a.val ≤ 1 then 1 else -1
  let t : Int := if a.val = 0 ∨ a.val = 3 then 1 else -1
  let v := if p then (if s = 1 then -1 else 2) else b
  let w := if q then (if t = 1 then -1 else 2) else bp
  w - v - (if p then 3*s else 0)

theorem steps : ∀ (a : Fin 4) (p q : Bool),
    (p = true → q = true → a.val % 2 = 1) →
    -1 ≤ delta a p q ∧ delta a p q ≤ 1 := by decide

theorem capacity (W q : Nat) (hq : 25*q + 24 ≤ W) :
    9+16*q+8 ≤ W-1 ∧ 6+9*(q+1)+16*q+8 ≤ W-1 ∧ q+1 < W-1 := by omega

#print axioms ends
#print axioms fixed
#print axioms edge
#print axioms limits
#print axioms steps
#print axioms capacity
end VertexTurn
