import Std

/-! Local identities for the two positive leads i < j and the shifted
    negative disjunction at i+h, j+h. -/
namespace FourInterlace

def gate (u v w z : Bool) := (u || v) && !(w || z)

def between (b x y : Bool) := x = y → b = x

def dist (x y : Bool) := (x ^^ y).toNat

def only (x y : Bool) := (x && !y).toNat

theorem front :
    ∀ x y w z : Bool, (x = true → w = false) → (y = true → z = false) →
      between (gate x y w z) x y := by
  unfold between
  decide

theorem separation :
    ∀ x y w z e f : Bool, gate x y w z = true → gate w z e f = false := by
  decide

-- For k = i or j, a one at t and a missing one at t-k force
-- a one at t+h+other-k with a missing k-successor there.
theorem translate :
    ∀ x y w z u : Bool, x = true → w = false →
      gate x y w z = false → u = false → only z u = 1 := by
  decide

theorem triangle :
    ∀ b x y : Bool, dist x y ≤ dist b x + dist b y := by decide

theorem sat :
    ∀ b x y : Bool, between b x y ↔ dist x y = dist b x + dist b y := by
  unfold between
  decide

theorem forks :
    ∀ b x y : Bool, between b x y →
      only b x + only b y + (x && y).toNat = b.toNat := by
  unfold between
  decide

theorem balance :
    ∀ x y : Bool, only x y + y.toNat = only y x + x.toNat := by decide

#print axioms front
#print axioms separation
#print axioms translate
#print axioms triangle
#print axioms sat
#print axioms forks
#print axioms balance
end FourInterlace
