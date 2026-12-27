import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Prod
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-! Sparse replies and fractional covers on one fixed record. -/
noncomputable section
namespace TapeSparse
open Finset Classical

variable {X Y : Type}

/-- A row with any rare entry gets one representative, common to the row.
    Rows without an entry all use the same extra label. -/
def tag (rare : Set (X × Y)) (x : X) : Option rare :=
  if h : ∃ y, (x, y) ∈ rare then some ⟨(x, h.choose), h.choose_spec⟩ else none

theorem sparse_preserves (rare : Set (X × Y)) {x x' : X}
    (same : tag rare x = tag rare x') (y : Y) :
    (x, y) ∈ rare ↔ (x', y) ∈ rare := by
  unfold tag at same
  split_ifs at same with hx hx' hx'
  · have eq := congrArg (fun u : rare ↦ u.val.1) (Option.some.inj same)
    change x = x' at eq
    rw [eq]
  · exact iff_of_false (fun h ↦ hx ⟨y, h⟩) (fun h ↦ hx' ⟨y, h⟩)

variable {H Ω : Type} [Fintype H] [Fintype Ω]

/-- H contains one chosen joint history per distinct input of interest.
    Ω can be a product of draws over all the named submissions. -/
theorem capture (inp : H → X × Y) (hinj : Function.Injective inp)
    (F : X → Y → Prop) (B : ℕ)
    (rect : ∀ s : Finset X, ∀ t : Finset Y,
      (∀ x ∈ s, ∀ y ∈ t, F x y) → s.card * t.card ≤ B)
    (w : Ω → ℝ) (nonneg : ∀ o, 0 ≤ w o) (one : ∑ o, w o = 1)
    (hit : Ω → H → Prop) [∀ o h, Decidable (hit o h)]
    (paste : ∀ o h k, hit o h → hit o k → F (inp h).1 (inp k).2)
    (p : ℝ) (keep : ∀ h, p ≤ ∑ o, if hit o h then w o else 0) :
    (Fintype.card H : ℝ) * p ≤ (B : ℝ) := by
  have bound (o : Ω) : (univ.filter (hit o)).card ≤ B := by
    let s := univ.filter (hit o)
    let l := s.image (fun h ↦ (inp h).1)
    let r := s.image (fun h ↦ (inp h).2)
    have good : ∀ x ∈ l, ∀ y ∈ r, F x y := by
      intro x hx y hy
      obtain ⟨h, hh, rfl⟩ := mem_image.mp hx
      obtain ⟨k, hk, rfl⟩ := mem_image.mp hy
      exact paste o h k (mem_filter.mp hh).2 (mem_filter.mp hk).2
    have sub : s.image inp ⊆ l ×ˢ r := by
      intro z hz
      obtain ⟨h, hh, rfl⟩ := mem_image.mp hz
      exact mem_product.mpr ⟨mem_image_of_mem _ hh, mem_image_of_mem _ hh⟩
    calc
      s.card = (s.image inp).card := (card_image_of_injective s hinj).symm
      _ ≤ (l ×ˢ r).card := card_le_card sub
      _ = l.card * r.card := card_product l r
      _ ≤ B := rect l r good
  calc
    (Fintype.card H : ℝ) * p = ∑ _ : H, p := by simp
    _ ≤ ∑ h, ∑ o, if hit o h then w o else 0 := sum_le_sum fun h _ ↦ keep h
    _ = ∑ o, ∑ h, if hit o h then w o else 0 := sum_comm
    _ ≤ ∑ o, (B : ℝ) * w o := by
      refine sum_le_sum fun o _ ↦ ?_
      rw [← sum_filter, sum_const, nsmul_eq_mul]
      exact mul_le_mul_of_nonneg_right (Nat.cast_le.mpr (bound o)) (nonneg o)
    _ = (B : ℝ) := by rw [← mul_sum, one, mul_one]

#print axioms sparse_preserves
#print axioms capture
end TapeSparse
