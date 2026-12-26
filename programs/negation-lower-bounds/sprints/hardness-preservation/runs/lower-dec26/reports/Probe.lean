import Std

/- Splitting the rows of a rectangle and paying for a complete score chain. -/
namespace Probe

def split : List Nat → Nat × Nat
  | [] => (0, 0)
  | x :: xs => (x + (split xs).2, (split xs).1)

/-- Alternate rows in decreasing order. Their capacity imbalance is at most h. -/
theorem balance {xs : List Nat} {h : Nat} (dec : xs.Pairwise (· ≥ ·))
    (cap : ∀ i ∈ xs, i ≤ h) :
    (split xs).1 + (split xs).2 = xs.sum ∧
    (split xs).2 ≤ (split xs).1 ∧ (split xs).1 ≤ (split xs).2 + h := by
  induction xs generalizing h with
  | nil => simp [split]
  | cons x xs ih =>
    obtain ⟨head, tail⟩ := List.pairwise_cons.mp dec
    have hx := cap x (by simp)
    obtain ⟨sum, lo, hi⟩ := ih (h := x) tail head
    rw [split, List.sum_cons]
    dsimp only
    omega

theorem counts (xs : List Nat) :
    (split (xs.map fun _ => 1)).1 = (xs.length+1)/2 ∧
    (split (xs.map fun _ => 1)).2 = xs.length/2 := by
  induction xs with
  | nil => decide
  | cons x xs ih =>
    rw [List.map_cons, split, List.length_cons]
    dsimp only
    omega

theorem rectangle {xs : List Nat} {h d : Nat} (dec : xs.Pairwise (· ≥ ·))
    (cap : ∀ i ∈ xs, i ≤ h) (size : xs.length = 2*h)
    (enough : 2*d+1+h ≤ xs.sum) :
    (split (xs.map fun _ => 1)).1 = h ∧
    (split (xs.map fun _ => 1)).2 = h ∧
    d ≤ (split xs).1 ∧ d+1 ≤ (split xs).2 := by
  have bal := balance dec cap
  have len := counts xs
  omega

/-- The pair orientations and the same fixed filler work throughout the chain. -/
theorem weight {base free b d t j f : Nat}
    (lo : base + d + 1 + b ≤ t) (hi : t + b ≤ base + free)
    (rank : j ≤ d) (bit : f ≤ 1) :
    let extra := t - (base + d + 1 + b)
    2*b + (d+1) + extra ≤ free ∧
    d+1-j-f ≤ d+1 ∧
    base + b + extra + j + f + (d+1-j-f) = t := by
  dsimp only
  omega

#print axioms rectangle
#print axioms weight
end Probe
