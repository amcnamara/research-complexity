import Std

namespace Three.Banks

inductive Bank where
  | prev | curr | next
  deriving DecidableEq

inductive Tag where
  | empty | left | right | dupL | dupR
  deriving DecidableEq

open Tag

abbrev Triple := Tag × Tag × Tag

def stages : Fin 7 → Triple
  | 0 => (empty,left,right)
  | 1 => (dupL,left,right)
  | 2 => (left,dupL,right)
  | 3 => (left,empty,right)
  | 4 => (left,dupR,right)
  | 5 => (left,right,dupR)
  | 6 => (left,right,empty)

def atBank (b : Bank) (t : Triple) : Tag :=
  match b with
  | .prev => t.1
  | .curr => t.2.1
  | .next => t.2.2

def checked (t : Tag) := t == left || t == right

def mask (t : Tag) := t != empty

def payload : Tag → Nat
  | empty => 0
  | left | dupL => 1
  | right | dupR => 2

def old (b : Bank) (x y : Tag) := if b == .prev then y else x

def audit (b : Bank) (x y : Tag) :=
  if mask x = mask y then decide (payload x = payload y)
  else !checked x && !checked y &&
    (old b x y == empty || old b x y == dupL || old b x y == dupR)

theorem moves (b : Bank) (i : Fin 6) :
    audit b (atBank b (stages i.castSucc)) (atBank b (stages i.succ)) = true := by
  cases b <;> revert i <;> decide

def copies (tr : Triple) (t : Tag) : Nat :=
  [tr.1,tr.2.1,tr.2.2].count t

theorem anchors (i : Fin 7) :
    copies (stages i) left = 1 ∧ copies (stages i) right = 1 := by
  revert i
  decide

/-- No correctness of the inserted or removed value is required. -/
theorem stable (old new : Nat → Bool) (idx gate changed : Nat)
    (same : ∀ j, j ≠ changed → old j = new j)
    (earlier : idx < gate) (maskBit : Bool)
    (active : maskBit = true → gate ≤ changed) :
    (maskBit && old idx) = (maskBit && new idx) := by
  cases maskBit
  · rfl
  · have h := active rfl
    rw [same idx (by omega)]

/-- Guarding the two traces at a mask change suffices even when one
    side is computed with access to the other side's physical reads. -/
theorem guards (x y u v : Bool)
    (bad : x ≠ y → u = false ∧ v = false) :
    (u && x) = (u && y) ∧ (v && x) = (v && y) := by
  by_cases h : x = y
  · simp [h]
  · simp [(bad h).1, (bad h).2]

#print axioms moves
#print axioms anchors
#print axioms stable
#print axioms guards
end Three.Banks
