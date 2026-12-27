import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Finset.Prod
import Mathlib.Data.Set.Basic

namespace SupportOverlap.Charge
open Finset

variable {I A P X Z R : Type}

/-- An unordered pair of distinct symbols and a single direction bit
determine the ordered pair. -/
theorem orient [LinearOrder A] {a b c d : A}
    (diff : a ≠ b) (eq : ({a,b} : Set A) = {c,d})
    (dir : decide (a < b) = decide (c < d)) : a = c ∧ b = d := by
  have ha : a = c ∨ a = d := by
    change a ∈ ({c,d} : Set A)
    rw [← eq]
    exact Or.inl rfl
  have hb : b = c ∨ b = d := by
    change b ∈ ({c,d} : Set A)
    rw [← eq]
    exact Or.inr rfl
  rcases ha with ha | ha <;> rcases hb with hb | hb
  · exact False.elim (diff (ha.trans hb.symm))
  · exact ⟨ha, hb⟩
  · rw [← ha, ← hb] at dir
    rcases lt_or_gt_of_ne diff with h | h
    · simp [h, not_lt.mpr h.le] at dir
    · simp [h, not_lt.mpr h.le] at dir
  · exact False.elim (diff (ha.trans hb.symm))

/-- D indexes the odd pairs in the selected square. Each row and column
is determined by its string on I. H can include any additional supports. -/
theorem count [LinearOrder A] [Fintype I]
    (D : Finset X) (a b : X → I → A)
    (separate : ∀ x ∈ D, ∀ y ∈ D, a x = a y → b x = b y → x = y)
    (diff : ∀ x ∈ D, ∀ i, a x i ≠ b x i)
    (S : P → Z) (p : X → P) (L : P → Prop)
    (pair : ∀ x ∈ D, ∀ y ∈ D, S (p x) = S (p y) →
      ∀ i, ({a x i, b x i} : Set A) = {a y i, b y i})
    (required : ∀ x ∈ D, ∃ u, L u ∧ S u = S (p x))
    (H : Finset Z) (conflict : ∀ u v, L u → ¬L v → S u = S v → S v ∈ H)
    (C : Finset R) (rect : R → Finset X) (area : ℕ)
    (hit : ∀ x ∈ D, L (p x) → ∃ i ∈ C, x ∈ rect i)
    (cost : ∀ i ∈ C, (rect i).card ≤ area) :
    D.card ≤ C.card * area + H.card * 2 ^ Fintype.card I := by
  classical
  let bad := D.filter fun x => ¬ L (p x)
  have part : D ⊆ (C.biUnion rect) ∪ bad := by
    intro x hx
    by_cases h : L (p x)
    · exact mem_union_left _ (mem_biUnion.mpr (hit x hx h))
    · exact mem_union_right _ (mem_filter.mpr ⟨hx, h⟩)
  have good : (C.biUnion rect).card ≤ C.card * area := by
    apply le_trans card_biUnion_le
    exact sum_le_card_nsmul C (fun i => (rect i).card) area cost
  let pack (x : X) := (S (p x), fun i => decide (a x i < b x i))
  have bound : bad.card ≤ (H ×ˢ (univ : Finset (I → Bool))).card := by
    apply card_le_card_of_injOn pack
    · intro x hx
      obtain ⟨inD, off⟩ := mem_filter.mp hx
      obtain ⟨u, hu, eq⟩ := required x inD
      exact mem_product.mpr ⟨conflict u (p x) hu off eq, mem_univ _⟩
    · intro x hx y hy eq
      have ix := (mem_filter.mp hx).1
      have iy := (mem_filter.mp hy).1
      have same := pair x ix y iy (congrArg Prod.fst eq)
      have both (i : I) := orient (diff x ix i) (same i)
        (congrFun (congrArg Prod.snd eq) i)
      exact separate x ix y iy (funext fun i => (both i).1) (funext fun i => (both i).2)
  simp only [card_product, card_univ, Fintype.card_fun, Fintype.card_bool] at bound
  exact (card_le_card part).trans ((card_union_le _ _).trans (Nat.add_le_add good bound))

#print axioms orient
#print axioms count
end SupportOverlap.Charge
