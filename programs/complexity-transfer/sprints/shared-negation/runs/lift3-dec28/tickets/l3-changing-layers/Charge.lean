import Mathlib.Data.Nat.Basic

/-! Two disjointness steps for arbitrary binary layouts between the
new inversions. The arrays and gate ordering are hypotheses. -/
namespace ChangeCharge

/-- A fixed horizontal boundary of an increasing array crosses the same
threshold on several rows. Each of these jumps pays for the full row span. -/
theorem pay (low high left right first last middle threshold : ℕ)
    (a : first ≤ middle) (b : middle ≤ last)
    (up : low + (middle - first) ≤ right)
    (down : left + (last - middle) ≤ high)
    (lo : high < threshold) (hi : threshold ≤ low) :
    left + (last - first + 1) ≤ right := by omega

/-- Equal inputs through the previous inversions force the same
substitutions up to an arbitrary binary gate that feeds this query. -/
theorem common {W : Type} (word : W → ℕ → Bool) (key : ℕ → Bool)
    (u v : W) (j k : ℕ)
    (jle : j ≤ k) (left : ∀ i, i < j → word u i = key i)
    (right : ∀ i, i < k → word v i = key i) :
    ∀ i, i < j → (!word u i) = (!word v i) := by
  intro i hi
  rw [left i hi, right i (by omega)]

/-- A positive function on the intervening ordered pair cannot be
nonconstant on both ordered faces. -/
theorem disjoint (f g : Bool → Bool)
    (order : f true ≤ g false)
    (left : f false ≠ f true) (right : g false ≠ g true)
    (asc : f false ≤ f true) (asc' : g false ≤ g true) : False := by
  generalize f true = a at *
  generalize f false = b at *
  generalize g true = c at *
  generalize g false = d at *
  revert order left right asc asc'
  cases a <;> cases b <;> cases c <;> cases d <;> decide

/-- A descent inside each child when requesting just a single parity bit
forces strict growth between the even endpoints. -/
theorem strict (x y z : ℕ) (lo : x ≤ y) (hi : y ≤ z)
    (cannot : x = y → False) : x < z := by
  have ne : x ≠ y := cannot
  omega

#print axioms pay
#print axioms common
#print axioms disjoint
#print axioms strict
end ChangeCharge
