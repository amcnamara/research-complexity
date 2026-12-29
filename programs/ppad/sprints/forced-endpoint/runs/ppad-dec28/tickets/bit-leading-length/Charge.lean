import Std

/- Twice the truncated price on source argument positions.
   Tail positions contribute no slots in the layout estimate. -/
namespace Leading.Charge

structure Item where
  uses : Nat
  separate : Bool

def price (b : Nat) (p : Item) := max 7 (2 * min b p.uses)
def actual (d : Nat) (p : Item) := if p.uses ≤ d then p.uses else 0
def good (p : Item) := if p.uses = 3 ∧ p.separate = true then 1 else 0
def bad (p : Item) := if p.uses ≤ 3 ∧ good p = 0 then 1 else 0
def tail (d : Nat) (p : Item) := if d < p.uses then 1 else 0

theorem charge {b d : Nat} (hb : 4 ≤ b) (p : Item) :
    price b p ≤ 2 * actual d p + good p + 7 * bad p + 2*b * tail d p := by
  by_cases h : p.uses ≤ d
  · simp only [tail, Nat.not_lt.mpr h, ↓reduceIte, actual, h, Nat.mul_zero,
      Nat.add_zero, price, bad, good]
    split <;> split <;> omega
  · simp only [price, tail, Nat.lt_of_not_ge h, ↓reduceIte, Nat.mul_one]
    omega

def total (f : Item → Nat) : List Item → Nat
  | [] => 0
  | p :: ps => f p + total f ps

theorem sumCharge {b d : Nat} (hb : 4 ≤ b) (ps : List Item) :
    total (price b) ps ≤ 2 * total (actual d) ps + total good ps +
      7 * total bad ps + 2*b * total (tail d) ps := by
  induction ps with
  | nil => simp [total]
  | cons x xs ih =>
    have h := charge (d := d) hb x
    simp only [total, Nat.mul_add]
    omega

theorem bound {b d : Nat} (hb : 4 ≤ b) (ps : List Item)
    (n u loss err : Nat)
    (disjoint : total (actual d) ps + u ≤ n + loss)
    (capacity : total good ps ≤ 2 * u + err) :
    total (price b) ps ≤ 2*n + 2*loss + err + 7 * total bad ps +
      2*b * total (tail d) ps := by
  have := sumCharge (d := d) hb ps
  omega

#print axioms charge
#print axioms sumCharge
#print axioms bound
end Leading.Charge
