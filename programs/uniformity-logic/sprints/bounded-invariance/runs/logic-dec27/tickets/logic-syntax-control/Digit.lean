import Std

/- The two head observations are lists of the same positive length.
   Every recursive step inspects and advances one pair of current bits. -/
namespace AlignedDigit

inductive Mode where
  | G | W | P | E | C

inductive Exit where
  | plus | copy | grow | reject
  deriving DecidableEq, Repr

open Mode Exit

def value : List Bool → Nat
  | [] => 0
  | b :: x => (if b then 1 else 0) + 2 * value x

def finish : Mode → Exit
  | G => grow
  | W | C => plus
  | E => copy
  | P => reject

def rest : Mode → List Bool → List Bool → Exit
  | m, [], [] => finish m
  | m, b :: x, c :: y =>
      match m, b, c with
      | G, false, false => rest G x y
      | C, false, false => rest C x y
      | E, false, false => rest E x y
      | G, true, true | C, true, true | E, true, true => rest E x y
      | W, true, false => rest W x y
      | P, true, false => rest P x y
      | P, false, true => rest E x y
      | _, _, _ => reject
  | _, _, _ => reject

def digit : Bool → List Bool → List Bool → Exit
  | true, false :: x, true :: y => rest G x y
  | true, true :: x, true :: y => rest W x y
  | true, true :: x, false :: y => rest P x y
  | false, false :: x, false :: y => rest C x y
  | false, true :: x, true :: y => rest E x y
  | _, _, _ => reject

def suffixSpec (m : Mode) (a b pow : Nat) : Exit :=
  match m with
  | G => if a = b then (if a = 0 then grow else copy) else reject
  | C => if a = b then (if a = 0 then plus else copy) else reject
  | E => if a = b then copy else reject
  | W => if a + 1 = pow ∧ b = 0 then plus else reject
  | P => if a + 1 = b then copy else reject

theorem suffix_correct (x y : List Bool) (hlen : x.length = y.length) (m : Mode) :
    rest m x y = suffixSpec m (value x) (value y) (2 ^ x.length) := by
  induction x generalizing m y with
  | nil =>
    cases y with
    | nil => cases m <;> decide
    | cons => simp at hlen
  | cons b x ih =>
    cases y with
    | nil => simp at hlen
    | cons c y =>
      have len : x.length = y.length := by simpa using hlen
      cases m <;> cases b <;> cases c <;>
        simp only [rest, ih y len, suffixSpec, value, List.length_cons, Nat.pow_succ,
                   Bool.false_eq_true, ↓reduceIte] <;>
        repeat' first | rfl | omega | split

def spec (carry : Bool) (a b pow : Nat) : Exit :=
  if carry then
    if a + 1 = pow then (if b = 1 then plus else reject)
    else if b = a + 1 then (if a = 0 then grow else copy)
    else reject
  else if b = a then (if a = 0 then plus else copy)
  else reject

theorem fits (x : List Bool) : value x < 2 ^ x.length := by
  induction x with
  | nil => decide
  | cons b x ih =>
    cases b <;> simp [value, Nat.pow_succ] <;> omega

theorem digit_correct (x y : List Bool) (hlen : x.length = y.length)
    (pos : 0 < x.length) (carry : Bool) :
    digit carry x y = spec carry (value x) (value y) (2 ^ x.length) := by
  cases x with
  | nil => simp at pos
  | cons b x =>
    cases y with
    | nil => simp at hlen
    | cons c y =>
      have len : x.length = y.length := by simpa using hlen
      have fy := fits y
      rw [← len] at fy
      have fx := fits x
      cases carry <;> cases b <;> cases c <;>
        simp only [digit, suffix_correct x y len, suffixSpec, value, spec,
                   List.length_cons, Nat.pow_succ, Bool.false_eq_true, ↓reduceIte] <;>
        repeat' first | rfl | omega | split

#print axioms suffix_correct
#print axioms digit_correct

end AlignedDigit
