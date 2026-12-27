import Std

/- Local steps for the modified trigger, in increment coordinates.
   The whole trajectory and the counting argument are in pair.md. -/
namespace PairClock

abbrev Digit := Fin 4
def val (b : Bool) : Nat := if b then 1 else 0
def lo (x : Digit) : Bool := x.val % 2 == 1
def hi (x : Digit) : Bool := x.val ≥ 2
def out (x : Digit) (c : Bool) : Digit :=
  ⟨(x.val + val c) % 4, Nat.mod_lt _ (by decide)⟩
def carry (x : Digit) (c : Bool) : Bool :=
  if (out x c).val == 0 then c else (out x c).val == 1
def phi (p : Bool) (x : Digit) : Bool := hi x || (p && lo x)
def live (x : Digit) (p c : Bool) : Prop := c = true → lo x = p
instance (x : Digit) (p c : Bool) : Decidable (live x p c) :=
  inferInstanceAs (Decidable (c = true → lo x = p))

set_option maxRecDepth 8192
set_option maxHeartbeats 3000000

/-- A carry arriving at the next cell has its phase. One row later
    the same adjacent relation holds, also across the boundary s. -/
theorem link : ∀ (x y : Digit) (p s c : Bool),
    live x p c → lo y = (phi p x ^^ s) →
    live y (p ^^ s) (carry x c) ∧
    lo (out y (carry x c)) = (phi (!p) (out x c) ^^ s) := by decide

/-- Last digit x, next row first digit z. -/
theorem edge : ∀ (x z : Digit) (p c : Bool),
    live x p c → lo z = !(phi p x) → (x.val = 0 → c = true) →
    (lo z = true → carry x c = true) ∧
    carry x c = !(hi (out x c)) := by decide

def left (h : Bool) (x : Digit) : Digit :=
  ⟨(val h + 2 * val (lo x)) % 4, Nat.mod_lt _ (by decide)⟩
def first (h : Bool) (x : Digit) (c : Bool) : Bool :=
  !h && (lo x || c)
def right (x : Digit) (c : Bool) : Bool :=
  x.val == 1 || (x.val == 0 && c)

def row (u x : Digit) (a : Bool) : Digit × Digit × Bool :=
  (out u a, out x (carry u a), carry x (carry u a))

/-- Two successive passes across the pair. -/
def tile (h : Bool) (x : Digit) (c : Bool) : Digit × Digit × Bool × Bool :=
  let (v, y, e) := row (left h x) x (first h x c)
  let (w, z, f) := row v y c
  (w, z, e, f)

theorem tile_step : ∀ (h : Bool) (x : Digit) (c : Bool),
    (h = true → lo x = true) →
    tile h x c = (left (lo x && !c) (out x c), out x c, right x c, carry x c) := by
  decide

/-- Join adjacent pairs horizontally and recover the next high bit
    for the following pair in the new row. -/
theorem join : ∀ (x y : Digit) (p c : Bool),
    live x p c → lo y = phi p x →
    (hi x = true → lo y = true) ∧
    right x c = first (hi x) y (carry x c) ∧
    hi (out x c) = (lo y && !(carry x c)) := by decide

theorem seam : ∀ (x z : Digit) (a b : Bool),
    (lo z = true → a = true) → a = !(hi x) → (x.val = 0 → b = true) →
    first false z a = a ∧ (lo z && !a) = false ∧ right x b = a := by decide

#print axioms link
#print axioms edge
#print axioms tile_step
#print axioms join
#print axioms seam
end PairClock
