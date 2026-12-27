import Std

namespace TwoBuffers

structure View where
  x : Nat
  y : Nat
  a : Nat
  b : Nat

def step (k : Nat) (v : View) (i j : Bool) : View :=
  match i, j with
  | false, false => v
  | true, true => ⟨v.x+1, v.y+1, v.a, v.b⟩
  | true, false =>
    if v.b < k then ⟨v.x+1, v.y, v.a, v.b+1⟩
    else ⟨v.x+1, v.y, v.a-1, v.b⟩
  | false, true =>
    if v.a < k then ⟨v.x, v.y+1, v.a+1, v.b⟩
    else ⟨v.x, v.y+1, v.a, v.b-1⟩

def inv (k h : Nat) (v : View) : Prop :=
  v.a ≤ k ∧ v.b ≤ k ∧
  v.x + v.a ≤ v.y + v.b + (h-k) ∧
  v.y + v.b ≤ v.x + v.a + (h-k)

theorem start (k h : Nat) : inv k h ⟨0,0,0,0⟩ := by
  simp [inv]

theorem tick (k h : Nat) (v : View) (i j : Bool)
    (prior : inv k h v)
    (xy : (step k v i j).x ≤ (step k v i j).y + h)
    (yx : (step k v i j).y ≤ (step k v i j).x + h) :
    inv k h (step k v i j) ∧
    v.x+v.a ≤ (step k v i j).x + (step k v i j).a ∧
    (step k v i j).x + (step k v i j).a ≤ v.x+v.a+1 ∧
    v.y+v.b ≤ (step k v i j).y + (step k v i j).b ∧
    (step k v i j).y + (step k v i j).b ≤ v.y+v.b+1 := by
  cases i <;> cases j <;> by_cases ha : v.a < k <;> by_cases hb : v.b < k <;>
    simp only [inv, step, ha, hb, ↓reduceIte] at prior xy yx ⊢ <;> omega

def dist (x y : Nat) := x-y + (y-x)

theorem clip (e k h : Nat) (v : View) (ok : inv k h v)
    (l : v.x ≤ e) (r : v.y ≤ e) :
    dist v.x v.y - k ≤ dist (min e (v.x+v.a)) (min e (v.y+v.b)) ∧
    dist (min e (v.x+v.a)) (min e (v.y+v.b)) ≤ h-k := by
  unfold dist
  unfold inv at ok
  omega

theorem test (d k cap : Nat) : d-k ≤ cap ↔ d ≤ cap+k := by omega

#print axioms start
#print axioms tick
#print axioms clip
#print axioms test
end TwoBuffers
