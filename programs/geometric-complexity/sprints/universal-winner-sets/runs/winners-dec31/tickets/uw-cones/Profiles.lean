import Rectangles

/- The imported valid_size is the project's Kaibel–Weltge lemma.
   See cones.md for the pinned source and compilation commands. -/
namespace WinnerCones
open Finset ConditionalRectangles

/-- A witness can be chosen afresh at every entry. Only the names of
positive supports are shared, and only on tests billing the given row.
The diagonal enumerates disjoint pairs as ternary words. -/
theorem profiles {m b : ℕ} {L : Type} [Fintype L]
    (live : Word m → Fin b → Prop)
    (canPay : Word m → Fin b → Word m → Prop)
    (label : Word m → Fin b → L)
    (diag : ∀ x, ∃ i, live x i ∧ canPay x i x)
    (reuse : ∀ x y i j, live x i → live y j → label x i = label y j →
      canPay y j y → canPay x i y)
    (zero : ∀ x y i, live x i → canPay x i y → hit x y ≠ 1) :
    3^m ≤ Fintype.card L * 2^m := by
  classical
  let cells (l : L) := univ.filter fun x => ∃ i, live x i ∧ canPay x i x ∧ label x i = l
  have valid (l : L) : Valid (cells l) := by
    intro x hx y hy
    obtain ⟨i, hxi, _, hi⟩ := (mem_filter.mp hx).2
    obtain ⟨j, hyj, hjy, hj⟩ := (mem_filter.mp hy).2
    exact zero x y i hxi (reuse x y i j hxi hyj (hi.trans hj.symm) hjy)
  have cover : (univ : Finset (Word m)) ⊆ univ.biUnion cells := by
    intro x _
    obtain ⟨i, hl, hp⟩ := diag x
    exact mem_biUnion.mpr ⟨label x i, mem_univ _, mem_filter.mpr
      ⟨mem_univ _, i, hl, hp, rfl⟩⟩
  calc
    3^m = #(univ : Finset (Word m)) := by simp [Word]
    _ ≤ #(univ.biUnion cells) := card_le_card cover
    _ ≤ ∑ l, #(cells l) := card_biUnion_le
    _ ≤ ∑ _l : L, 2^m := sum_le_sum fun l _ => valid_size _ (valid l)
    _ = _ := by simp

/-- A positive slack sum always has a paying multiplier and a paying
column. No common maximizing point across different tests is required. -/
theorem payer {b : ℕ} (w s : Fin b → ℝ)
    (hw : ∀ i, 0 ≤ w i) (hs : ∀ i, 0 ≤ s i)
    (pos : 0 < ∑ i, w i * s i) : ∃ i, 0 < w i ∧ 0 < s i := by
  by_contra bad
  apply (ne_of_gt pos)
  apply sum_eq_zero
  intro i _
  by_cases hp : 0 < w i
  · have h := le_of_not_gt (fun h => bad ⟨i,hp,h⟩)
    rw [le_antisymm h (hs i), mul_zero]
  · rw [le_antisymm (le_of_not_gt hp) (hw i), zero_mul]

theorem singleton {b : ℕ} (w s : Fin b → ℝ)
    (hw : ∀ i, 0 ≤ w i) (hs : ∀ i, 0 ≤ s i)
    (hitZero : ∑ i, w i * s i = 0)
    (i : Fin b) (hi : 0 < w i) : s i = 0 := by
  have h := single_le_sum (f := fun j => w j * s j)
    (fun j _ => mul_nonneg (hw j) (hs j)) (mem_univ i)
  rw [hitZero] at h
  exact le_antisymm (le_of_not_gt fun g => (not_lt_of_ge h) (mul_pos hi g)) (hs i)

/-- Integer slack of the pinned price is nonnegative even at zero.
Multiplication by two avoids fractions. -/
theorem baseGap (t : ℤ) : 0 ≤ (t - 1) * (t - 2) := by
  rcases (show t ≤ 1 ∨ 2 ≤ t by omega) with h|h
  · exact mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
  · exact mul_nonneg (by omega) (by omega)

#print axioms profiles
#print axioms payer
#print axioms singleton
#print axioms baseGap
end WinnerCones
