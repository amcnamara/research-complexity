import Std

namespace Three.Eight

abbrev V := Fin 16

def f (a b c : Bool) (x : V) : V :=
  match x with
  | 0 => if a then 1 else 9
  | 1 => 2
  | 2 => if b then 3 else 10
  | 3 => 4
  | 4 => if c then 11 else 5
  | 5 => 6
  | 6 => if a then 8 else 0
  | 8 => if b then 7 else 0
  | 9 => 1
  | 10 => 3
  | 11 => 5
  | _ => 0

def g (a b c : Bool) (x : V) : V :=
  match x with
  | 1 => if a then 0 else 9
  | 2 => 1
  | 3 => if b then 2 else 10
  | 4 => 3
  | 5 => if c then 11 else 4
  | 6 => 5
  | 7 => if c then 0 else 8
  | 8 => if b then 6 else 0
  | 9 => 0
  | 10 => 2
  | 11 => 4
  | _ => 0

def path (a b c : Bool) : List V :=
  if !a then [0,9,1,2,3,4,11,5,6] else
  if !b then [0,1,2,10,3,4,11,5,6] else
  if !c then [0,1,2,3,4,5,6,8,7] else [0,1,2,3,4,11,5,6,8]

def one (a b c : Bool) := (a && b) || (a && c) || (b && c)

set_option maxRecDepth 32768 in
set_option maxHeartbeats 3000000 in
theorem paths (a b c : Bool) (h : one a b c = true) :
    g a b c 0 = 0 ∧ f a b c 0 ≠ 0 ∧ g a b c (f a b c 0) = 0 ∧
    (path a b c).Nodup ∧ (path a b c).length = 9 ∧
    (path a b c).head? = some 0 ∧
    ((path a b c).getLast? = some 8 ↔ (a && b && c) = true) ∧
    ((path a b c).getLast? = some 6 ∨ (path a b c).getLast? = some 7 ∨
      (path a b c).getLast? = some 8) ∧
    ∀ x y : V, (f a b c x = y ∧ g a b c y = x) ↔
      (x,y) ∈ (path a b c).zip (path a b c).tail := by
  revert a b c
  decide

theorem slice (t aligned marked pins a b c : Nat)
    (h1 : t ≤ 6 * aligned) (h2 : aligned ≤ 1024 * marked)
    (h3 : 12288 * pins ≤ t) (h4 : marked ≤ a + b + c + pins) :
    t ≤ 36864 * a ∨ t ≤ 36864 * b ∨ t ≤ 36864 * c := by
  omega

#print axioms paths
#print axioms slice
end Three.Eight
