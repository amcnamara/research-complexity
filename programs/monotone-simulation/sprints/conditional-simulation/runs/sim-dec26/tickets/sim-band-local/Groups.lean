import Std

namespace BandGroups

/-- r j counts preceding drops at the first row of group j.
    r g counts all drops. A maximal pair forces an advance by B. -/
theorem pairs {B g D : Nat} (r : Nat → Nat)
    (cap : ∀ i, i ≤ g → r i ≤ D)
    (advance : ∀ i, i+2 ≤ g → r i + B ≤ r (i+2)) :
    g / 2 * B ≤ D := by
  have h : ∀ j, 2*j ≤ g → j * B ≤ r (2*j) := by
    intro j
    induction j with
    | zero => simp
    | succ j ih =>
      intro ok
      have prev := ih (by omega)
      have step := advance (2*j) (by omega)
      rw [Nat.succ_mul, Nat.mul_succ]
      omega
  exact Nat.le_trans (h (g/2) (by omega)) (cap _ (by omega))

/-- w j is the total number of selected weights before group j, k j its
    own run count. The bound includes boundary drops without counting twice. -/
theorem findGroup {B g D ell : Nat} (r w k : Nat → Nat) (pos : 0 < B)
    (groups : 0 < g) (start : w 0 = 0) (cap : ∀ i, i ≤ g → r i ≤ D)
    (advance : ∀ i, i+2 ≤ g → r i + B ≤ r (i+2))
    (charge : ∀ i, i < g → r i + k i ≤ r (i+1) + 1)
    (budget : ell * (D + 2*(D/B) + 1) ≤ w g) :
    ∃ i, i < g ∧ w i + ell * k i ≤ w (i+1) := by
  have halves := (Nat.le_div_iff_mul_le pos).mpr (pairs r cap advance)
  apply Classical.byContradiction
  intro impossible
  have short : ∀ i, i < g → w (i+1) < w i + ell * k i := by
    intro i hi
    exact Nat.lt_of_not_ge (fun h => impossible ⟨i, hi, h⟩)
  have h : ∀ j, j ≤ g → w j + j ≤ ell * (r j + j) := by
    intro j
    induction j with
    | zero => simp [start]
    | succ j ih =>
      intro hj
      have prev := ih (by omega)
      have hj' : j < g := by omega
      have step := short j hj'
      have c := charge j hj'
      have flow := Nat.mul_le_mul_left ell
        (show r j + j + k j ≤ r (j+1) + (j+1) by omega)
      rw [Nat.mul_add ell (r j + j)] at flow
      omega
  have hi := cap g (Nat.le_refl _)
  have extra := Nat.mul_le_mul_left ell
    (show r g + g ≤ D + 2 * (D / B) + 1 by omega)
  have endBound := h g (Nat.le_refl _)
  omega

/-- Fixing a prefix at the lower requested weight and adding nondecreasing
    gaps preserves the required weight and the adjacent enable relation. -/
theorem gap {a b offset c p : Nat}
    (next : a < b) (base : c + offset ≤ a) (room : b ≤ p) :
    a - (c+offset) ≤ b - (c+(offset+1)) ∧
    b - (c+(offset+1)) ≤ p ∧ c + (offset+1) + (b - (c+(offset+1))) = b := by
  omega

#print axioms pairs
#print axioms findGroup
#print axioms gap

end BandGroups
