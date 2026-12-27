import Std

/- Digit coordinates. The source presented to one cut is w followed
   by a trigger g. At its last position the completed edge copies g. -/
namespace TriggerCut

abbrev Digit := Fin 4
def bit (b : Bool) : Nat := if b then 1 else 0
def emit (x : Digit) (b : Bool) : Digit :=
  ⟨(x.val + bit b) % 4, Nat.mod_lt _ (by decide)⟩
def more (x : Digit) (b : Bool) : Bool := b && (x.val == 3)

def add (b : Bool) : List Digit → List Digit
  | [] => []
  | x :: w => emit x b :: add (more x b) w

def ov (b : Bool) : List Digit → Bool
  | [] => b
  | x :: w => ov (more x b) w

def wraps (b : Bool) : List Digit → Nat
  | [] => 0
  | x :: w => bit (more x b) + wraps (more x b) w

/-- Return the emissions strictly before the first g and the unread
    part of the old queue after that emission. -/
def segment (g : Digit) (b : Bool) : List Digit → List Digit × List Digit
  | [] => ([], [])
  | x :: w =>
    let y := emit x b
    if y = g then ([], w ++ [g]) else
      let t := segment g (b && (y.val == 0)) w
      (y :: t.1, t.2)

theorem idle (w : List Digit) : add false w = w := by
  induction w with
  | nil => rfl
  | cons x w ih =>
    have dx : emit x false = x := by
      apply Fin.ext
      exact Nat.mod_eq_of_lt x.isLt
    simp [add, dx, more, ih]

theorem follow : ∀ (x : Digit) (b : Bool),
    more x b = (b && ((emit x b).val == 0)) := by decide

theorem segment_eq (g : Digit) (hg : g.val ≠ 0) (b : Bool) (w : List Digit) :
    (segment g b w).1 ++ [g] ++ (segment g b w).2 = add b w ++ [g] ∧
    g ∉ (segment g b w).1 := by
  induction w generalizing b with
  | nil => simp [segment, add]
  | cons x w ih =>
    by_cases hit : emit x b = g
    · have done : more x b = false := by simp [follow, hit, hg]
      simp [segment, add, hit, done, idle]
    · have h := ih (more x b)
      simp only [follow] at h
      simp [segment, add, follow, hit, Ne.symm hit, h.1, h.2, List.append_assoc] at *

def mass : List Digit → Nat
  | [] => 0
  | x :: w => x.val + mass w

theorem digit : ∀ (x : Digit) (b : Bool),
    (emit x b).val + 4 * bit (more x b) = x.val + bit b := by decide

theorem balance (b : Bool) (w : List Digit) :
    mass (add b w) + 3 * wraps b w + bit (ov b w) = mass w + bit b := by
  induction w generalizing b with
  | nil => simp [mass, wraps, ov, add]
  | cons x w ih =>
    have h := ih (more x b)
    have d := digit x b
    simp only [add, mass, wraps, ov]
    omega

#print axioms segment_eq
#print axioms balance
end TriggerCut
