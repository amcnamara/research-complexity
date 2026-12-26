import Mathlib.Algebra.BigOperators.Group.List.Defs
import Mathlib.Algebra.Field.Basic
import Mathlib.Tactic.Ring

/-! The subset expansion, occupancy correction and ordered branch tests. -/
namespace ShortPrice

def ones : List Bool → ℕ
  | [] => 0
  | b :: xs => ones xs + if b then 1 else 0

variable {R : Type*} [CommRing R]
def diff (f : ℕ → R) (j : ℕ) := f (j+1) - f j

/-- Excluding the head preserves the coefficient function.
Including it takes one forward difference, with the tested bit as guard. -/
def expand : List Bool → (ℕ → R) → R
  | [], f => f 0
  | b :: xs, f => expand xs f + if b then expand xs (diff f) else 0

theorem evaluation (xs : List Bool) (f : ℕ → R) :
    expand xs f = f (ones xs) := by
  induction xs generalizing f with
  | nil => rfl
  | cons b xs ih =>
    cases b <;> simp [expand, ones, ih, diff]

theorem reciprocal {K : Type*} [Field K] (m : K) (xs : List Bool)
    (h : m - (ones xs : K) ≠ 0) :
    (m - (ones xs : K)) * expand xs (fun j => (m - (j : K))⁻¹) = 1 := by
  rw [evaluation]
  exact mul_inv_cancel₀ h

theorem count (m marks rows occupied reported : R) :
    (marks - occupied) + (m - rows) - (marks - rows) +
      (occupied - reported) = m - reported := by ring

/-- Successive child tests when the parent is true, with the
bad third clause first, followed by left and guarded right. -/
theorem split (left right : R) :
    (1-left)*(1-right) + left + (1-left)*right = 1 := by ring

def spikes : List R → R
  | [] => 0
  | b :: xs => b + (1-b)*spikes xs

theorem partition (xs : List R) :
    spikes xs + (xs.map (fun x => 1-x)).prod = 1 := by
  induction xs with
  | nil => simp [spikes]
  | cons y ys ih =>
    simp only [spikes, List.map_cons, List.prod_cons]
    rw [add_assoc, ← mul_add, ih]
    ring

#print axioms evaluation
#print axioms reciprocal
#print axioms count
#print axioms split
#print axioms partition
end ShortPrice
