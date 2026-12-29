import Std

/- Every label can use only one of the three flag values in its two proposals. -/
namespace Leading.Six

abbrev Label := Fin 8
abbrev Role := Fin 3

def role (x : Label) : Role :=
  match x.val with
  | 1 => 0
  | 0 | 3 | 4 => 1
  | _ => 2

def localPair (x : Label) (pass : Bool) : Label × Label :=
  match x.val with
  | 0 => (if pass then 3 else 4, 0)
  | 1 => (if pass then 4 else 2, 7)
  | 2 => (0, if pass then 1 else 4)
  | 3 => (5, if pass then 0 else 4)
  | 4 => (if pass then 2 else 3, if pass then 1 else 0)
  | 5 => (if pass then 6 else 7, 3)
  | 6 => (7, 5)
  | _ => (1, if pass then 6 else 5)

def flag (a b c : Bool) (r : Role) :=
  if r = 0 then a else if r = 1 then b else c

def pair (a b c : Bool) (x : Label) := localPair x (flag a b c (role x))

def valid (p : Label → Label × Label) : Prop :=
  (p 0).2 = 0 ∧ (p 0).1 ≠ 0 ∧ (p (p 0).1).2 = 0

theorem alwaysValid : ∀ a b c : Bool, valid (pair a b c) := by
  unfold valid
  decide

def path (p : Label → Label × Label) (xs : List Label) (red : Bool) : Prop :=
  xs.Nodup ∧ xs.head? = some 0 ∧ xs.length = 7 ∧
  (decide (4 ≤ (xs.getLast?.getD 0).val) = red) ∧
  ∀ x y : Label, ((p x).1 = y ∧ (p y).2 = x) ↔ (x, y) ∈ xs.zip xs.tail

set_option maxRecDepth 4096
set_option maxHeartbeats 1000000

theorem casesUsed :
    path (pair true true true) [0,3,5,6,7,1,4] true ∧
    path (pair false true true) [0,3,5,6,7,1,2] false ∧
    path (pair true false true) [0,4,3,5,6,7,1] false ∧
    path (pair true true false) [0,3,5,7,1,4,2] false := by
  unfold path
  decide

theorem offset (x y d : Bool) : (x ^^ y = d ^^ y) ↔ x = d := by
  cases x <;> cases y <;> cases d <;> decide

#print axioms alwaysValid
#print axioms casesUsed
#print axioms offset

end Leading.Six
