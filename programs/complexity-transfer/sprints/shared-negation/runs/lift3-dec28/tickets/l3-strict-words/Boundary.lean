import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace StrictBoundary

/-- Read the remaining places with the actual prefix value p, even if wrong. -/
def follow (q p : ℕ) : ℕ → ℕ
  | 0 => p
  | k + 1 =>
    if p + 2 ^ k ≤ q then follow q (p + 2 ^ k) k else follow q p k

theorem interval (k q p : ℕ) :
    follow q p k = max p (min q (p + 2^k - 1)) := by
  induction k generalizing p with
  | zero => simp [follow]
  | succ k ih =>
    have hk : 0 < (2:ℕ)^k := Nat.pow_pos (by omega)
    rw [follow, Nat.pow_succ]
    split <;> rw [ih] <;> omega

theorem honest {k q : ℕ} (hq : q < 2^k) : follow q 0 k = q := by
  rw [interval]
  omega

/-- Set the complement to one on an actual one, forcing the opposite block. -/
theorem high {q p k : ℕ} (h : p + 2^k ≤ q) :
    follow q p k = p + 2^k - 1 := by
  have hk : 0 < (2:ℕ)^k := Nat.pow_pos (by omega)
  rw [interval]
  omega

/-- Set the complement to zero on an actual zero. -/
theorem low {q p k : ℕ} (h : q < p + 2^k) :
    follow q (p + 2^k) k = p + 2^k := by
  rw [interval]
  omega

def value (s : Finset ℕ) := ∑ i ∈ s, (2:ℕ)^i

/-- For a predecessor with all low bits set, or a successor with all
low bits clear, a strict inclusion costs at least the separating place. -/
theorem gap {s t : Finset ℕ} {h : ℕ} (hs : s ⊆ t)
    (lo : ∀ i ∈ t, i ∉ s → h ≤ 2^i) (near : value t < value s + h) :
    s = t := by
  apply Finset.Subset.antisymm hs
  intro i hi
  by_contra miss
  have sub : insert i s ⊆ t := Finset.insert_subset hi hs
  have hle : value (insert i s) ≤ value t :=
    Finset.sum_le_sum_of_subset_of_nonneg sub (fun _ _ _ => Nat.zero_le _)
  have hv : value (insert i s) = 2^i + value s := Finset.sum_insert miss
  have := lo i hi miss
  omega

/-- A reversal correction needs a genuine gap in the ordered cut points.
The second coordinate is the *complement* word, ordered bitwise. -/
theorem forced {X : Type} [Preorder X] (f : X → Prop) (mono : Monotone f)
    (a z b : X) (ha : f a) (hb : ¬ f b) :
    (a ≤ z → f z) ∧ (z ≤ b → ¬ f z) :=
  ⟨fun h => mono h ha, fun h fz => hb (mono h fz)⟩

#print axioms interval
#print axioms honest
#print axioms high
#print axioms low
#print axioms gap
#print axioms forced

end StrictBoundary
