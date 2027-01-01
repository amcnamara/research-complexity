import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace MixtureSimplex
open Finset

abbrev Triple := ℕ × ℕ × ℕ
def near (u v : Triple) : Prop :=
  u.1 = v.1 ∨ u.2.1 = v.2.1 ∨ u.2.2 = v.2.2

instance (u v : Triple) : Decidable (near u v) := by
  unfold near
  infer_instance

def matching (I : Finset Triple) : Prop :=
  ∀ a ∈ I, ∀ b ∈ I, near a b → a = b

theorem fiber (I : Finset Triple) (h : matching I) (f : Triple → ℕ)
    (hf : ∀ a b, f a = f b → near a b) (y : Triple) :
    (I.filter (fun x => f x = f y)).card ≤ 1 := by
  apply card_le_one.mpr
  intro a ha b hb
  rw [mem_filter] at ha hb
  exact h _ ha.1 _ hb.1 (hf _ _ (ha.2.trans hb.2.symm))

theorem at_most_three (I : Finset Triple) (h : matching I) (y : Triple) :
    (I.filter (fun x => near x y)).card ≤ 3 := by
  have h1 := fiber I h (fun a => a.1) (fun _ _ he => Or.inl he) y
  have h2 := fiber I h (fun a => a.2.1) (fun _ _ he => Or.inr (Or.inl he)) y
  have h3 := fiber I h (fun a => a.2.2) (fun _ _ he => Or.inr (Or.inr he)) y
  let A := I.filter (fun x => x.1 = y.1)
  let B := I.filter (fun x => x.2.1 = y.2.1)
  let C := I.filter (fun x => x.2.2 = y.2.2)
  have sub : I.filter (fun x => near x y) ⊆ A ∪ (B ∪ C) := by
    intro x hx
    rcases mem_filter.mp hx with ⟨hi, hu | hv | hw⟩
    · exact mem_union.mpr (.inl (mem_filter.mpr ⟨hi,hu⟩))
    · exact mem_union.mpr (.inr (mem_union.mpr (.inl (mem_filter.mpr ⟨hi,hv⟩))))
    · exact mem_union.mpr (.inr (mem_union.mpr (.inr (mem_filter.mpr ⟨hi,hw⟩))))
  exact (card_le_card sub).trans ((card_union_le A _).trans (by
    have ht : (B ∪ C).card ≤ 1+1 := (card_union_le B C).trans (Nat.add_le_add h2 h3)
    exact Nat.add_le_add h1 ht))

theorem choose_next (I F bad : Finset Triple) (h : matching I)
    (hf : 8*F.card < I.card) (hb : 2*bad.card < I.card) :
    ∃ x ∈ I, x ∉ bad ∧ ∀ y ∈ F, ¬near x y := by
  let used := fun y => I.filter (fun x => near x y)
  have hu : (F.biUnion used).card ≤ F.card * 3 := by
    calc
      _ ≤ ∑ y ∈ F, (used y).card := card_biUnion_le
      _ ≤ ∑ _y ∈ F, 3 := sum_le_sum fun y _ => at_most_three I h y
      _ = _ := by simp
  have notsub : ¬ I ⊆ bad ∪ F.biUnion used := by
    intro hsub
    have nz := (card_le_card hsub).trans (card_union_le bad (F.biUnion used))
    omega
  obtain ⟨x, hx, nx⟩ := not_subset.mp notsub
  exact ⟨x, hx, fun hh => nx (mem_union.mpr (.inl hh)), fun y hy hxy =>
    nx (mem_union.mpr (.inr (mem_biUnion.mpr ⟨y, hy, mem_filter.mpr ⟨hx,hxy⟩⟩)))⟩

/-- A positive row cannot use only coordinates covered by rows
    which vanish at one common nonnegative column. -/
theorem column {ι ρ : Type} [Fintype ι] (C : ρ → ι → ℝ) (z : ι → ℝ)
    (hC : ∀ r i, 0 ≤ C r i) (hz : ∀ i, 0 ≤ z i)
    (a : ρ) (pos : 0 < ∑ i, C a i * z i)
    (cover : ∀ i, 0 < C a i → ∃ r, 0 < C r i ∧ ∑ j, C r j * z j = 0) :
    False := by
  apply (not_le.mpr pos)
  apply sum_nonpos
  intro i _
  by_cases hi : 0 < C a i
  · obtain ⟨r, hr, hrz⟩ := cover i hi
    have h := single_le_sum (f := fun j => C r j * z j)
      (fun j _ => mul_nonneg (hC r j) (hz j)) (mem_univ i)
    rw [hrz] at h
    have hz' : z i ≤ 0 := by
      by_contra! hh
      exact (not_le.mpr (mul_pos hr hh)) h
    exact mul_nonpos_of_nonneg_of_nonpos hi.le hz'
  · exact mul_nonpos_of_nonpos_of_nonneg (le_of_not_gt hi) (hz i)

#print axioms fiber
#print axioms at_most_three
#print axioms choose_next
#print axioms column
end MixtureSimplex
