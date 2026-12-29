import Mathlib.Data.Nat.Basic

/-! Interval search for a producer word with an integer increasing score. -/
namespace Residual

/-- We query an underestimate with known additive error. The next upper
radius is independent of the answer, even when the interval has shrunk to zero. -/
theorem narrow (lo w y q e : ℕ) (low : lo ≤ y) (high : y ≤ lo+w)
    (under : q ≤ y) (err : y ≤ q+e) :
    let m := lo + w/2 + 1
    let next := if m ≤ q then m else lo
    next ≤ y ∧ y ≤ next + (w/2 + e) := by
  dsimp
  split <;> omega

/-- Scaled error accounting for one update. -/
theorem account (scale w e bound price : ℕ)
    (old : scale*w ≤ bound) (fee : 2*scale*e ≤ price) :
    2*scale*(w/2 + e) ≤ bound + price := by
  have half : 2*scale*(w/2) ≤ scale*w := by
    rw [Nat.mul_comm 2 scale, Nat.mul_assoc]
    exact Nat.mul_le_mul_left scale (by omega)
  rw [Nat.mul_add]
  exact Nat.add_le_add (Nat.le_trans half old) fee

/-- Given a valid prefix, the current producer decides which side of
the split contains the word. A large jump makes the positive test at
the left endpoint a permanent complement of this producer. -/
theorem recover (x z lo w r : ℕ) (a : ℕ → ℕ)
    (mono : ∀ i j, i ≤ j → a i ≤ a j)
    (jump : a z + w < a (z+1))
    (low : lo ≤ a x + r) (high : a x + r ≤ lo + w) :
    lo ≤ a z + r ↔ x ≤ z := by
  constructor
  · intro lower
    by_contra bad
    have hc := mono (z+1) x (by omega)
    omega
  · intro left
    have hx := mono x z left
    omega

/-- Order of the truncated score at a surviving prefix.
The two nonforcing cases need just the suffix decision. -/
def cell (c s tail : Prop) : Prop := (c ∧ s) ∨ ((c ∨ s) ∧ tail)

theorem compareAt (x z t r : ℕ) (a : ℕ → ℕ)
    (mono : ∀ i j, i ≤ j → a i ≤ a j) (tail : Prop)
    (later : (z < x ↔ ¬ (t ≤ a z + r)) → (tail ↔ t ≤ a x + r)) :
    cell (z < x) (t ≤ a z + r) tail ↔ t ≤ a x + r := by
  unfold cell
  by_cases hx : z < x
  · by_cases hz : t ≤ a z + r
    · have h := mono z x (by omega)
      have ok : t ≤ a x + r := by omega
      simp [hx, hz, ok]
    · have h := later (by simp [hx, hz])
      simp [hx, hz, h]
  · by_cases hz : t ≤ a z + r
    · have h := later (by simp [hx, hz])
      simp [hx, hz, h]
    · have h := mono x z (by omega)
      have no : ¬ t ≤ a x + r := by omega
      simp [hx, hz, no]

/-- Each copied gate sits in a short interval of rounds, with a further
discount if its first use is far after its last dependency. -/
theorem copied (d j i f : ℕ)
    (live : j - (d+3) < i) (used : f ≤ j+d) :
    f ≤ j+d ∧ j+d < i+2*d+3 := by omega

#print axioms narrow
#print axioms account
#print axioms recover
#print axioms compareAt
#print axioms copied
end Residual
