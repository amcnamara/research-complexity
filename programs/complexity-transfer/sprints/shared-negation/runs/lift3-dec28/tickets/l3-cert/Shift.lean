import Std

/-! Finite lemmas for the comparison with a suffix and for charging
top-to-positive changes. All divisions here are natural divisions. -/
namespace Shift

/-- First passing pivot at a known sum. -/
theorem pivot (B i q d : Nat) (wi : i < B) (w : Nat → Nat)
    (ordered : ∀ j l, j ≤ l → l < B → w j ≤ w l) :
    (∃ j < B, w j ≤ d ∧ i + q ≤ j + q) ↔ w i ≤ d := by
  constructor
  · rintro ⟨j, hj, hd, he⟩
    exact Nat.le_trans (ordered _ _ (by omega) hj) hd
  · exact fun hd => ⟨i, wi, hd, Nat.le_refl _⟩

/-- A sign-compatible pivot gives the correct output on strict comparisons
even if the supplied suffix bit is wrong. -/
theorem replay (p w : Nat) (sign tail : Bool)
    (yes : sign = true → w ≤ p) (no : sign = false → p ≤ w)
    (tie : p = w → tail = sign) :
    (if p < w then false else if w < p then true else tail) = sign := by
  split
  · cases sign <;> simp_all
    omega
  · split
    · cases sign <;> simp_all
      omega
    · exact tie (by omega)

/-- A low positive and a higher negative cannot use the same segment.
The actual minimizing choice may be different. -/
theorem crossing (p n ip ineg w : Nat)
    (strict : p < n) (mono : ip ≤ ineg)
    (same : ip = ineg → n ≤ w ∧ w ≤ p) : ip + 1 ≤ ineg := by
  by_cases eq : ip = ineg
  · have := same eq
    omega
  omega

theorem coarse (top far h w : Nat) (pos : 0 < w)
    (loss : far + h ≤ top) : far / w + h / w ≤ top / w := by
  have a := Nat.div_add_mod far w
  have b := Nat.div_add_mod h w
  have c := Nat.div_add_mod top w
  have d := Nat.mod_lt top pos
  apply Nat.le_of_not_gt
  intro bad
  have e := Nat.mul_le_mul_left w (show top / w + 1 ≤ far / w + h / w by omega)
  rw [Nat.mul_add, Nat.mul_one, Nat.mul_add] at e
  omega

/-- Two alternative witnesses suffice. One loses a segment, the other
loses weight. Neither needs to minimize the new sum. -/
theorem drop (j k r s x y z h w : Nat) (pos : 0 < w)
    (cross : k + 1 ≤ j) (low : y ≤ x) (le : r ≤ j) (loss : z + h ≤ x)
    (price : s ≤ k + y / w) (price' : s ≤ r + z / w) :
    s + max 1 (h / w) ≤ j + x / w := by
  have a := coarse x y 0 w pos (by omega)
  rw [Nat.zero_div, Nat.add_zero] at a
  have b := coarse x z h w pos loss
  omega

/-- Initial-segment version: the charge is on the total weight change,
so even a much coarser register works for a common prefix. -/
theorem common (first last weightLoss w u v size : Nat) (pos : 0 < w)
    (loss : last + weightLoss ≤ first) (ord : v ≤ u)
    (inside : u + first / w < v + last / w + size) :
    weightLoss < size * w := by
  have a := coarse first last weightLoss w pos loss
  exact (Nat.div_lt_iff_lt_mul pos).mp (by omega)

/-- Headroom controls the loss in the spacing estimate. -/
theorem spread (h w R : Nat) (pos : 0 < w) :
    R * h ≤ 2 * (R * w) * max 1 (h / w) := by
  have : h ≤ 2 * (w * max 1 (h / w)) := by
    have a := Nat.div_add_mod h w
    have b := Nat.mod_lt h pos
    have c := Nat.mul_le_mul_left w (show h / w + 1 ≤ max 1 (h / w) + max 1 (h / w) by omega)
    rw [Nat.mul_add, Nat.mul_one, Nat.mul_add] at c
    omega
  have scaled := Nat.mul_le_mul_left R this
  rw [← Nat.mul_assoc, Nat.mul_comm R 2, Nat.mul_assoc 2, ← Nat.mul_assoc R w,
      ← Nat.mul_assoc 2] at scaled
  exact scaled

#print axioms pivot
#print axioms replay
#print axioms crossing
#print axioms coarse
#print axioms drop
#print axioms common
#print axioms spread
end Shift
