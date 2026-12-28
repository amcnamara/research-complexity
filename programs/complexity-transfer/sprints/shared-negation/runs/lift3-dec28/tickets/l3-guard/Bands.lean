import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace GuardBands

-- d is the number of distinct endpoints available this round, t the
-- current transcript. At most load blocks can use any one endpoint.
theorem incidence (m load : ℕ) (t : ℕ → ℕ)
    (step : ∀ i < m, t (i+1) ≤ t i ∧ m-i ≤ (t i - t (i+1)) * load) :
    m * (m+1) ≤ 2 * (t 0 - t m) * load := by
  have aux (n : ℕ) (hn : n ≤ m) :
      t n ≤ t 0 ∧ n * (2*m+1-n) ≤ 2 * (t 0 - t n) * load := by
    induction n with
    | zero => simp
    | succ n ih =>
      obtain ⟨h, a⟩ := ih (by omega)
      obtain ⟨b, c⟩ := step n hn
      have e : t 0 - t (n+1) = t 0 - t n + (t n - t (n+1)) := by omega
      have j : 2*m+1-n = (m-n) + (m-n) + n + 1 := by omega
      have l : 2*m+1-(n+1) = (m-n) + (m-n) + n := by omega
      rw [j] at a
      rw [e, l]
      exact ⟨le_trans b h, by nlinarith⟩
  have r := (aux m le_rfl).2
  rwa [show 2*m+1-m=m+1 by omega] at r

-- A chosen split is the first integer on its high side. The two bands
-- cannot reuse it, even when they touch at a transcript.
theorem separate {a b c d r s : ℕ}
    (hr : a < r ∧ r ≤ b) (hs : c < s ∧ s ≤ d) (h : d ≤ a) : s < r := by
  omega

-- Every block selects one split in this round's interval. Count the load
-- of each split with arbitrary overlaps in the implementations of tests.
theorem loadBound (A : Finset ℕ) (r : ℕ → ℕ) (l u L : ℕ)
    (range : ∀ i ∈ A, l < r i ∧ r i ≤ u)
    (cap : ∀ j, (A.filter (fun i => r i = j)).card ≤ L) :
    A.card ≤ (u-l)*L := by
  let B := (Finset.range (u-l)).image (fun j => j+l+1)
  have sub : A ⊆ B.biUnion (fun j => A.filter (fun i => r i = j)) := by
    intro i hi
    obtain ⟨lo, up⟩ := range i hi
    refine Finset.mem_biUnion.mpr ⟨r i, ?_, Finset.mem_filter.mpr ⟨hi,rfl⟩⟩
    exact Finset.mem_image.mpr ⟨r i-l-1, Finset.mem_range.mpr (by omega), by omega⟩
  have small : B.card ≤ u-l := by
    exact Finset.card_image_le.trans (le_of_eq (Finset.card_range _))
  calc
    A.card ≤ _ := Finset.card_le_card sub
    _ ≤ _ := Finset.card_biUnion_le
    _ ≤ ∑ _j ∈ B, L := Finset.sum_le_sum (fun j _ => cap j)
    _ = B.card * L := by simp
    _ ≤ _ := Nat.mul_le_mul_right L small

-- Positive and negative specializations may request different pad losses.
-- More lost rank means fewer enabled ports. The single middle loss b
-- works for every word of both signs.
theorem commonPad {X : Type} (R D : X → Prop) (loss : X → ℕ)
    (H : X → ℕ → Bool) (a b L : ℕ)
    (bound : ∀ x, loss x ≤ L) (lower : L ≤ b) (gap : b + L ≤ a)
    (mono : ∀ x i j, i ≤ j → H x j ≤ H x i)
    (yes : ∀ x, R x → ∀ i ≤ a, loss x + i = a → H x i = true)
    (no : ∀ x, D x → ∀ i ≤ a, loss x + i = b → H x i = false) :
    (∀ x, R x → H x b = true) ∧ (∀ x, D x → H x b = false) := by
  constructor
  · intro x hx
    have h := bound x
    have e := mono x b (a-loss x) (by omega)
    rw [yes x hx _ (by omega) (by omega)] at e
    exact le_antisymm (by cases H x b <;> decide) e
  · intro x hx
    have h := bound x
    have e := mono x (b-loss x) b (by omega)
    rw [no x hx (b-loss x) (by omega) (by omega)] at e
    exact le_antisymm e (by cases H x b <;> decide)

#print axioms incidence
#print axioms separate
#print axioms loadBound
#print axioms commonPad
end GuardBands
