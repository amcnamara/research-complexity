import Mathlib.Data.Nat.Basic
import Mathlib.Data.Nat.Log

namespace PrefixSwitch

/-- A two-unit rank loss can attain the maximum possible negative word.
    A four-unit loss on a positive then attains the largest strict predecessor. -/
theorem choose (r b a : ℕ) (phase : r % 4 = 2) (room : 4 ≤ r)
    (neg : (r - 2)/4 ≤ b) (top : b ≤ r/4)
    (pos : (r - 4)/4 < b → (r - 4)/4 ≤ a) (below : a < b) :
    b = r/4 ∧ a + 1 = b ∧ (r-4)%4 = 2 ∧ a = (r-4)/4 := by
  omega

/-- Any sequence starting at the last word of one nonempty bin and
    descending one per step stays there through all m+1 visits. -/
theorem together (p : ℕ → ℕ) (u w m : ℕ) (room : m < w)
    (start : p 0 + 1 = (u + 1) * w)
    (step : ∀ i, i < m → p (i+1) + 1 = p i) :
    ∀ i, i ≤ m → p i / w = u := by
  have hp : ∀ i, i ≤ m → p i + i + 1 = (u + 1) * w := by
    intro i
    induction i with
    | zero => simpa using fun (_ : 0 ≤ m) => start
    | succ i ih =>
      intro hi
      have a := ih (by omega)
      have b := step i hi
      omega
  intro i hi
  have h := hp i hi
  rw [Nat.add_mul, Nat.one_mul] at h
  apply Nat.le_antisymm
  · apply (Nat.div_le_iff_le_mul (by omega : 0 < w)).mpr
    omega
  · apply (Nat.le_div_iff_mul_le (by omega : 0 < w)).mpr
    omega

/-- An exact accounting test for gaps along a different separator's
    largest-predecessor walk. -/
theorem spent (top b a : ℕ) (h : a < b) (bound : b ≤ top) :
    top - a = (top - b) + 1 + (b - a - 1) := by omega

#print axioms choose
#print axioms together
#print axioms spent

end PrefixSwitch
