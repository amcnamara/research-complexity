import Std

/- Local obstruction for the projection problem. Each fixed mutual-pair
   contribution may have its own Boolean vector and arbitrary integer weights. -/
namespace SingleCopy

abbrev Point := Fin 3
abbrev Square := Point → Point → Int

def cycle (f : Square) : Int :=
  f 0 1 + f 1 2 + f 2 0 - f 1 0 - f 2 1 - f 0 2

structure Test where
  bit : Point → Bool
  pay : Bool → Bool → Int

def Test.val (e : Test) : Square := fun i j => e.pay (e.bit i) (e.bit j)

theorem cycle_one (e : Test) : cycle e.val = 0 := by
  unfold cycle Test.val
  cases e.bit 0 <;> cases e.bit 1 <;> cases e.bit 2 <;> omega

def total : List Test → Square
  | [] => fun _ _ => 0
  | e :: es => fun i j => e.val i j + total es i j

theorem cycle_all (es : List Test) : cycle (total es) = 0 := by
  induction es with
  | nil => decide
  | cons e es ih =>
    have h := cycle_one e
    simp only [cycle, total] at h ih ⊢
    omega

def selector (i j : Point) : Int := if ((i == 0) ^^ (j == 1)) then 1 else 0

theorem obstruction (es : List Test) :
    ¬ ∀ i j, i ≠ j → total es i j = selector i j := by
  intro h
  have z := cycle_all es
  unfold cycle at z
  rw [h 0 1 (by decide), h 1 2 (by decide), h 2 0 (by decide),
      h 1 0 (by decide), h 2 1 (by decide), h 0 2 (by decide)] at z
  exact (by decide : cycle selector ≠ 0) z

/- The same two array responses are b,c. In the detached test the version
   read backwards may be corrupted. A label outside the displayed edges is
   isolated. -/
def mid (a : Bool) : Fin 8 := if a then 3 else 2
def last (a : Bool) : Fin 8 := if a then 5 else 1

def f (b c : Bool) (x : Fin 8) : Fin 8 :=
  if x = 0 then mid b else
  if x = 2 then last c else if x = 3 then last (!c) else 0
def g (b : Bool) (x : Fin 8) : Fin 8 :=
  if x = 1 ∨ x = 5 then mid b else 0

set_option maxRecDepth 4096 in
theorem core (b c : Bool) (x : Fin 8) :
    g b 0 = 0 ∧ f b c 0 ≠ 0 ∧ g b (f b c 0) = 0 ∧
    (g b (f b c x) = x ↔ x = 0 ∨ x = mid b) ∧
    (f b c (g b x) = x ↔ x = mid b ∨ x = last (b ^^ c)) ∧
    ((last (b ^^ c)).val ≥ 4 ↔ (b ^^ c) = true) := by
  revert b c x
  decide

def dm (a : Bool) : Fin 16 := if a then 5 else 4
def dt (a : Bool) : Fin 16 := if a then 11 else 3

def ff (b c : Bool) (x : Fin 16) : Fin 16 :=
  if x = 0 then 1 else if x = 2 then dm b else
  if x = 4 then dt c else if x = 5 then dt (!c) else 0
def gg (r : Bool) (x : Fin 16) : Fin 16 :=
  if x = 4 ∨ x = 5 then 2 else if x = 3 ∨ x = 11 then dm r else 0

set_option maxRecDepth 8192 in
set_option maxHeartbeats 800000 in
theorem detached (b c r : Bool) (x : Fin 16) :
    gg r 0 = 0 ∧ ff b c 0 ≠ 0 ∧ gg r (ff b c 0) = 0 ∧
    (gg r (ff b c x) = x ↔ x = 0 ∨ x = 2 ∨ x = dm r) ∧
    (ff b c (gg r x) = x ↔ x = 1 ∨ x = dm b ∨ x = dt (r ^^ c)) := by
  revert b c r x
  decide

#print axioms obstruction
#print axioms core
#print axioms detached
end SingleCopy
