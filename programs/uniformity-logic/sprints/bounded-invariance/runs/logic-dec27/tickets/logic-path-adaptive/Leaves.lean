/- Exact efficiency of an invariant-consistent adaptive transcript. -/
import Std
namespace OrbitLeaves

/-- Weight is measured in the independent-entry experiment. -/
structure Leaf where
  extra : Nat
  calls : Nat
  weight : Nat
  count : extra = 0 ∨ extra + 1 ≤ calls

def mass (x : Leaf) := 2^x.extra * x.weight
def spent (x : Leaf) := x.calls * mass x

/-- Every extra entry after the first on its orbit loses one independent bit. -/
theorem per_leaf (x : Leaf) : 4 * mass x ≤ spent x + 4*x.weight := by
  have core : 4 * 2^x.extra ≤ x.calls * 2^x.extra + 4 := by
    by_cases h : x.extra = 0
    · simp [h]
    have s := x.count.resolve_left h
    by_cases h₁ : x.extra = 1
    · rw [h₁]
      simp
      omega
    by_cases h₂ : x.extra = 2
    · rw [h₂]
      simp
      omega
    have t : 4 ≤ x.calls := by omega
    exact Nat.le_trans (Nat.mul_le_mul_right _ t) (Nat.le_add_right _ _)
  have a := Nat.mul_le_mul_right x.weight core
  simpa only [spent, mass, Nat.add_mul, Nat.mul_assoc] using a

theorem sum_charge (xs : List Leaf) :
    4 * (xs.map mass).sum ≤
      (xs.map spent).sum + 4 * (xs.map Leaf.weight).sum := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    have t := per_leaf x
    simp only [List.map_cons, List.sum_cons, Nat.mul_add]
    omega

/-- M normalizes both experiments. Every changed output misses the consistent leaves. -/
theorem detection (xs : List Leaf) (M changed : Nat)
    (norm : (xs.map mass).sum = M)
    (reach : changed + (xs.map Leaf.weight).sum ≤ M) :
    4 * changed ≤ (xs.map spent).sum := by
  have a := sum_charge xs
  omega

#print axioms per_leaf
#print axioms sum_charge
#print axioms detection
end OrbitLeaves
