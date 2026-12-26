import Std

namespace RectangleCuts

/-- With one missing cell, any set of selected terms avoiding that cell
    survives. Only monotonicity of the final answer is needed. -/
theorem cover {Cell Edge : Type} (x : Cell)
    (plant missing : Cell → Prop) (terms : Edge → Cell → Prop)
    (P Q : Edge → Prop) (F : (Edge → Prop) → Prop)
    (mono : ∀ U V, (∀ i, U i → V i) → F U → F V)
    (yes : F P) (no : ¬ F Q)
    (unique : ∀ y, plant y → missing y → y = x)
    (inside : ∀ i, P i → ∀ y, terms i y → plant y)
    (cert : ∀ i, P i → (∀ y, terms i y → ¬ missing y) → Q i) :
    ∃ i, P i ∧ terms i x := by
  apply Classical.byContradiction
  intro h
  apply no
  refine mono P Q ?_ yes
  intro i hi
  apply cert i hi
  intro y hy hm
  have eq := unique y (inside i hi y hy) hm
  exact h ⟨i, hi, eq ▸ hy⟩

/-- Sum over equiprobable pairs. At most one quarter have a removed
    active term, and the expected charge on each other plant is at least
    W. All variables are integer counts, including the scaled edge sums. -/
theorem total (D W M bad cost yes no yes' no' : Nat)
    (hW : D ≤ W) (small : 4 * bad ≤ M)
    (coverCost : (M - bad) * W ≤ cost)
    (lower : D * yes' + cost ≤ D * no')
    (restoreYes : yes ≤ yes' + bad) (restoreNo : no' ≤ no) :
    2 * D * yes + M * W ≤ 2 * D * no := by
  have h1 := Nat.mul_le_mul_left D restoreYes
  have h2 := Nat.mul_le_mul_left D restoreNo
  have h3 := Nat.mul_le_mul_right bad hW
  have h4 := Nat.mul_le_mul_right W small
  rw [Nat.mul_add] at h1
  rw [Nat.sub_mul] at coverCost
  rw [Nat.mul_comm D bad, Nat.mul_comm W bad] at h3
  rw [Nat.mul_assoc] at h4
  rw [Nat.mul_assoc, Nat.mul_assoc 2 D no]
  rw [Nat.mul_comm D bad] at h1
  omega

end RectangleCuts

#print axioms RectangleCuts.cover
#print axioms RectangleCuts.total
