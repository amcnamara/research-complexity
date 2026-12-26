import Std

namespace FirstHit

/-- An injection on an initial interval cannot shrink the interval. -/
theorem slots (k m : Nat) (f : Nat → Nat)
    (inside : ∀ i, i < k → f i < m)
    (inj : ∀ i j, i < k → j < k → f i = f j → i = j) : k ≤ m := by
  induction k generalizing m f with
  | zero => omega
  | succ k ih =>
    have top := inside k (by omega)
    let g (i : Nat) := if f i < f k then f i else f i - 1
    have avoids : ∀ i, i < k → f i ≠ f k := by
      intro i hi eq
      have := inj i k (by omega) (by omega) eq
      omega
    have small : ∀ i, i < k → g i < m - 1 := by
      intro i hi
      have := inside i (by omega)
      have := avoids i hi
      unfold g
      split <;> omega
    have unique : ∀ i j, i < k → j < k → g i = g j → i = j := by
      intro i j hi hj eq
      have := avoids i hi
      have := avoids j hj
      apply inj i j (by omega) (by omega)
      unfold g at eq
      split at eq <;> split at eq <;> omega
    have := ih (m - 1) g small unique
    omega

/-- The first repeated index needs at least k earlier, distinct endpoints.
    Samples are indexed only up to k, so no finite-type library is needed. -/
theorem lower {X : Type} (k m : Nat) (first : X → Nat)
    (valid : ∀ x, first x < m)
    (many : ∃ w : Nat → X, ∀ i j, i < k → j < k → w i = w j → i = j)
    (earlier : ∀ x y, x ≠ y → first x = first y →
      ∃ w : Nat → X, (∀ i, i < k → first (w i) < first x) ∧
        (∀ i j, i < k → j < k → w i = w j → i = j)) : k ≤ m := by
  have separate : ∀ d, d < k → ∀ x y, first x = d → first y = d → x = y := by
    intro d
    induction d using Nat.strongRecOn with
    | ind d ih =>
      intro hd x y hx hy
      by_cases eq : x = y
      · exact eq
      obtain ⟨w, hw, inj⟩ := earlier x y eq (hx.trans hy.symm)
      rw [hx] at hw
      have enough := slots k d (fun i => first (w i)) hw (by
        intro i j hi hj he
        apply inj i j hi hj
        exact ih (first (w i)) (hw i hi) (by have := hw i hi; omega)
          (w i) (w j) rfl he.symm)
      omega
  by_cases h : k ≤ m
  · exact h
  obtain ⟨w, inj⟩ := many
  apply slots k m (fun i => first (w i)) (fun i _ => valid (w i))
  intro i j hi hj he
  apply inj i j hi hj
  exact separate (first (w i)) (by have := valid (w i); omega)
    (w i) (w j) rfl he.symm

#print axioms slots
#print axioms lower

end FirstHit
