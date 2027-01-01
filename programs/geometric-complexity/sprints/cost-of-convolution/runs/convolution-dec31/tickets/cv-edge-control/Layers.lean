import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Module.Submodule.Basic
import Mathlib.Algebra.Module.LinearMap.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-! Two arithmetic facts for exposed joins. Coordinates are indexed from zero.
The size-indicator charge can have arbitrary exceptional values. -/
namespace Layers
open Finset

def weight (m i : ℕ) : ℤ := (m : ℤ) - 1 - 2 * i
def height (m k : ℕ) : ℤ := (k : ℤ) * ((m : ℤ) - k)

theorem prefix_value (m k : ℕ) :
    ∑ i ∈ range k, weight m i = height m k := by
  induction k with
  | zero => simp [height]
  | succ k ih =>
    rw [sum_range_succ, ih]
    simp only [height, weight, Nat.cast_succ]
    ring

/-- A non-prefix of the same cardinality loses at least two units per replacement. -/
theorem prefix_gap (m : ℕ) (s : Finset ℕ) :
    (∑ i ∈ s, weight m i) + 2 * ((s \ range s.card).card : ℤ) ≤ height m s.card := by
  let t := range s.card
  have hc : s.card = t.card := (card_range _).symm
  have h₁ := sum_le_card_nsmul (s \ t) (weight m) (weight m s.card) (by
    intro i hi
    have hi' : i ∉ range s.card := (mem_sdiff.mp hi).2
    simp only [mem_range] at hi'
    unfold weight
    omega)
  have h₂ := card_nsmul_le_sum (t \ s) (weight m) (weight m s.card + 2) (by
    intro i hi
    have hi' : i ∈ range s.card := (mem_sdiff.mp hi).1
    simp only [mem_range] at hi'
    unfold weight
    omega)
  rw [← card_sdiff_comm hc] at h₂
  simp only [nsmul_eq_mul] at h₁ h₂
  have diff : (∑ i ∈ s \ t, weight m i) - (∑ i ∈ t \ s, weight m i) =
      (∑ i ∈ s, weight m i) - (∑ i ∈ t, weight m i) := sum_sdiff_sub_sum_sdiff
  rw [← prefix_value]
  change (∑ i ∈ s, weight m i) + 2 * ((s \ t).card : ℤ) ≤ ∑ i ∈ t, weight m i
  linarith

theorem only_prefix (m : ℕ) (s : Finset ℕ) :
    (∑ i ∈ s, weight m i) = height m s.card ↔ s = range s.card := by
  constructor
  · intro h
    have b := prefix_gap m s
    rw [h] at b
    have hz : (s \ range s.card).card = 0 := by omega
    exact eq_of_subset_of_card_le (sdiff_eq_empty_iff_subset.mp (card_eq_zero.mp hz))
      (card_range _).le
  · intro h
    exact (congrArg (fun t : Finset ℕ => ∑ i ∈ t, weight m i) h).trans (prefix_value m s.card)

def third (f : ℕ → ℤ) (j : ℕ) := f j - 3 * f (j+1) + 3 * f (j+2) - f (j+3)

/-- Each exceptional size costs at most four segment directions in the whole block. -/
theorem affected (m : ℕ) (c : ℤ) (sizes starts : Finset ℕ) (f : ℕ → ℤ)
    (hf : ∀ i, i ∉ sizes → f i = c - height m i) :
    (starts.filter fun j => third f j ≠ 0).card ≤ sizes.card * 4 := by
  let near := fun i : ℕ => (range 4).image (fun d => i - d)
  apply le_trans _ (card_biUnion_le_card_mul sizes near 4 (by
    intro i _
    unfold near
    exact le_trans (card_image_le (s := range 4) (f := fun d : ℕ => i - d))
      (card_range 4).le))
  apply card_le_card
  intro j hj
  apply Classical.byContradiction
  intro nope
  have exact_at (d : ℕ) (hd : d < 4) : f (j+d) = c - height m (j+d) := by
    apply hf
    intro bad
    apply nope
    exact mem_biUnion.mpr ⟨j+d, bad, mem_image.mpr ⟨d, mem_range.mpr hd, by omega⟩⟩
  apply (mem_filter.mp hj).2
  unfold third
  have h₀ : f j = c - height m j := exact_at 0 (by decide)
  rw [h₀, exact_at 1 (by decide), exact_at 2 (by decide), exact_at 3 (by decide)]
  simp only [height, Nat.cast_add, Nat.cast_one, Nat.cast_ofNat]
  ring

/-- In the active zero-sum bit space, the facet contributes every direction
annihilated by the first price. A second price killing the observed directions
and agreeing on one strict comparison must agree on every strict comparison. -/
theorem recoverOrder {K V : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]
    [AddCommGroup V] [Module K V] (M : Submodule K V)
    (u v : V →ₗ[K] K) (a b : V) (hu : 0 < u a) (hv : 0 < v a)
    (inside : ∀ x, u x = 0 → x ∈ M)
    (killed : ∀ x ∈ M, v x = 0) : 0 < u b ↔ 0 < v b := by
  have h := killed (u a • b - u b • a) (inside _ (by
    simp only [map_sub, map_smul, smul_eq_mul]
    ring))
  simp only [map_sub, map_smul, smul_eq_mul, sub_eq_zero] at h
  constructor
  · intro hb
    have hpos : 0 < u a * v b := h.symm ▸ mul_pos hb hv
    exact pos_of_mul_pos_right hpos hu.le
  · intro hb
    have hpos : 0 < u b * v a := h ▸ mul_pos hu hb
    exact pos_of_mul_pos_left hpos hv.le

#print axioms recoverOrder
#print axioms prefix_value
#print axioms prefix_gap
#print axioms only_prefix
#print axioms affected

end Layers
