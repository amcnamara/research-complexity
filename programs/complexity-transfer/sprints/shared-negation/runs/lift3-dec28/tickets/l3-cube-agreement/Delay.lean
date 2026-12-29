import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.Ring.Nat
import Mathlib.Data.Finset.Image

/-! Charge a boundary where earlier history must already distinguish the
two neighboring columns. Also check the asymmetric update and the comparison
used in permanent recovery in interval.md. -/

namespace CubeAgreement
open Finset

theorem shrink (L W e y x : ℕ) (small : W/2 + e < W)
    (low : L ≤ y) (high : y ≤ L+W) (under : x ≤ y) (err : y ≤ x+e) :
    let w := W/2 + e
    let m := W - w
    let a := if L+m ≤ x then L+m else L
    0 < m ∧ a ≤ y ∧ y ≤ a+w ∧ a+w ≤ L+W := by
  dsimp
  split <;> omega

/-- When the first separating jump exceeds the uncertainty width, a
threshold of the current history is a permanent substitute. -/
theorem permanent (A G : ℕ → ℕ) (W x z : ℕ)
    (mono : Monotone G)
    (width : G x = G z → A z ≤ A x + W)
    (jump : x < z → A x + W < A z) :
    G z ≤ G x ↔ z ≤ x := by
  refine ⟨fun h => ?_, fun h => mono h⟩
  by_contra h'
  have xz : x < z := by omega
  exact Nat.not_lt.mpr (width (le_antisymm (mono xz.le) h)) (jump xz)

/-- A lower flagged parent can supply every positive lookup under the true
history. Its right child also stays strictly below the genuine child. -/
theorem lowerParent (r s next : ℕ) (live : r < s) (child : 2*s ≤ next) :
    (∀ threshold : ℕ, s ≤ threshold → r ≤ threshold) ∧ 2*r+1 < next := by
  refine ⟨fun _ h => Nat.le_trans live.le h, ?_⟩
  omega

/-- For each ordered pair of ranks in one left prefix bin, inject the
second rank into the first rank's horizontal gap using one of its two
codes. B counts only usable left bins. -/
theorem boundary {m B : ℕ} (X Y : Fin m → ℕ) (bin : Fin m → Fin B)
    (left : StrictMono X) (right : StrictMono Y)
    (cross : ∀ i j, bin j = bin i → X j < Y i) :
    m^2 ≤ B * ∑ i, (Y i - X i) := by
  let n := fun b => #{i | bin i = b}
  have bound (i) : n (bin i) ≤ Y i - X i := by
    let f := fun j => if j < i then Y j else X j
    have limits (j) (h : bin j = bin i) : X i ≤ f j ∧ f j < Y i := by
      unfold f
      split
      · next hji => exact ⟨(cross j i h.symm).le, right hji⟩
      · next hji => exact ⟨left.monotone (le_of_not_gt hji), cross i j h⟩
    rw [← card_range (Y i - X i)]
    apply card_le_card_of_injOn (fun j => f j - X i)
    · intro j hj
      have := limits j (mem_filter.mp hj).2
      exact mem_range.mpr (by omega)
    · intro j hj k hk e
      have ej := (mem_filter.mp hj).2
      have ek := (mem_filter.mp hk).2
      have lj := (limits j ej).1
      have lk := (limits k ek).1
      have same : f j = f k := by dsimp at e; omega
      unfold f at same
      split at same <;> split at same
      · exact right.injective same
      · exact False.elim ((cross j k (ek.trans ej.symm)).ne same.symm)
      · exact False.elim ((cross k j (ej.trans ek.symm)).ne same)
      · exact left.injective same
  have mass : ∑ b, n b = m := by
    have e := card_eq_sum_card_fiberwise (s := univ) (t := univ)
      (f := bin) (fun _ _ => mem_univ _)
    simpa [n] using e.symm
  have pairs : ∑ b, n b ^ 2 = ∑ i, n (bin i) := by
    rw [← sum_fiberwise univ bin (fun i => n (bin i))]
    apply sum_congr rfl
    intro b _
    calc
      n b ^ 2 = ∑ _i ∈ {i | bin i = b}, n b := by simp [n, sq]
      _ = ∑ i ∈ {i | bin i = b}, n (bin i) := by
        apply sum_congr rfl
        intro i hi
        rw [(mem_filter.mp hi).2]
  have cs := sum_mul_sq_le_sq_mul_sq univ (fun _ : Fin B => 1) n
  simp [mass] at cs
  rw [pairs] at cs
  exact cs.trans (Nat.mul_le_mul_left B (sum_le_sum fun i _ => bound i))

#print axioms shrink
#print axioms permanent
#print axioms lowerParent
#print axioms boundary
end CubeAgreement
