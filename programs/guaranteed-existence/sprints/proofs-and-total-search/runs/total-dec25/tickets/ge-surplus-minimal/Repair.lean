import Mathlib.Algebra.Field.Basic
import Mathlib.Tactic.Ring

/-! Mixed positive-root and all-negative vacancy tests. Use step -1
for reported occupancy and +1 for an actual vacant hole. -/
namespace ShortRepair

def shift : List (ℤ × Bool) → ℤ
  | [] => 0
  | (s, b) :: xs => shift xs + if b then s else 0

variable {R : Type*} [CommRing R]

def masks : List (ℤ × Bool) → (ℤ → R) → R
  | [], f => f 0
  | (s, b) :: xs, f =>
    masks xs f + if b then masks xs (fun z => f (z+s) - f z) else 0

theorem evaluate (xs : List (ℤ × Bool)) (f : ℤ → R) :
    masks xs f = f (shift xs) := by
  induction xs generalizing f with
  | nil => rfl
  | cons a xs ih =>
    rcases a with ⟨s, b⟩
    cases b <;> simp [masks, shift, ih]

theorem repair {K : Type*} [Field K] (base : K) (xs : List (ℤ × Bool))
    (pos : base + (shift xs : K) ≠ 0) :
    (base + (shift xs : K)) * masks xs (fun j => (base + (j : K))⁻¹) = 1 := by
  rw [evaluate]
  exact mul_inv_cancel₀ pos

theorem numerator (m d marks busy reported ordinary vacant : R) :
    (marks - (ordinary + (d - vacant))) + (m - busy) - (marks - busy)
      + (ordinary - reported) = m - d - reported + vacant := by ring

/-- r neighbors of k rows before deletion, u remaining unique neighbors.
With two removed holes the two-row case also needs the three-row inequality.
The parity of 2r-3k is retained in the integer estimate. -/
theorem boundary (k r u : ℕ) (hk : 0 < k) (simple : 3 ≤ r)
    (many : 7*k < 4*r)
    (count : 2*r ≤ 3*k + u + 2)
    (pair : k = 2 → u = 0 → 21 < 4*(r+1)) :
    k ≤ 6*u := by
  by_cases h : k = 2
  · by_cases z : u = 0
    · have := pair h z
      omega
    · omega
  · by_cases h3 : k = 3
    · have : 6 ≤ r := by omega
      omega
    · by_cases z : u = 0
      · have : k ≤ 3 := by omega
        have : k = 1 := by omega
        omega
      · omega

#print axioms evaluate
#print axioms repair
#print axioms numerator
#print axioms boundary
end ShortRepair
