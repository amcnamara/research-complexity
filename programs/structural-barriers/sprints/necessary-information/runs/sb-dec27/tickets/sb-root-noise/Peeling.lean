import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! Common retained edges for all rows and column events in returns.md.
An edge can belong to arbitrarily many threshold groups. -/
namespace Peeling
open Finset
noncomputable section

variable {E I U : Type*} [DecidableEq E] [Fintype I] [Fintype U]

def used (s a : Finset E) (t : ℝ) : ℝ := if Disjoint s a then 0 else t

def potential (s : Finset E) (A : I → Finset E) (c : I → ℝ) : ℝ :=
  ∑ i, used s (A i) (c i)

theorem used_mono {s r a : Finset E} {t : ℝ} (h : r ⊆ s) (ht : 0 ≤ t) :
    used r a t ≤ used s a t := by
  unfold used
  by_cases hs : Disjoint s a
  · rw [if_pos hs, if_pos (hs.mono_left h)]
  · rw [if_neg hs]
    split <;> [exact ht; exact le_rfl]

theorem charge (s : Finset E) (A : I → Finset E) (c : I → ℝ)
    (hc : ∀ i, 0 ≤ c i) (i : I) (hi : ¬Disjoint s (A i)) :
    c i ≤ potential s A c - potential (s \ A i) A c := by
  unfold potential
  rw [← sum_sub_distrib]
  have d : Disjoint (s \ A i) (A i) := sdiff_disjoint
  refine le_trans ?_ (single_le_sum
    (f := fun j => used s (A j) (c j) - used (s \ A i) (A j) (c j))
    (fun j _ => sub_nonneg.mpr (used_mono sdiff_subset (hc j))) (mem_univ i))
  simp only [used, if_neg hi, if_pos d, sub_zero, le_refl]

/-- Remove low groups. The total mass lost is at most the sum of the
thresholds of groups that go from occupied to empty. -/
theorem peel (p : E → ℝ) (A : I → Finset E) (c : I → ℝ)
    (hc : ∀ i, 0 ≤ c i) (s : Finset E) :
    ∃ J ⊆ s, (∀ i, ¬Disjoint J (A i) → c i ≤ ∑ e ∈ J ∩ A i, p e) ∧
      (∑ e ∈ s, p e) - (∑ e ∈ J, p e) ≤ potential s A c - potential J A c := by
  induction s using Finset.strongInductionOn with
  | _ s ih =>
    by_cases ok : ∀ i, ¬Disjoint s (A i) → c i ≤ ∑ e ∈ s ∩ A i, p e
    · exact ⟨s, Subset.rfl, ok, by simp⟩
    push_neg at ok
    obtain ⟨i, hi, small⟩ := ok
    have step : s \ A i ⊂ s := by
      refine ⟨sdiff_subset, fun sub => hi ?_⟩
      exact (show Disjoint (s \ A i) (A i) from sdiff_disjoint).mono_left sub
    obtain ⟨J, sub, reg, bound⟩ := ih _ step
    refine ⟨J, sub.trans step.1, reg, ?_⟩
    have split := sum_sdiff (f := p) (show s ∩ A i ⊆ s from inter_subset_left)
    rw [sdiff_inter_self_left] at split
    linarith only [split, bound, small, charge s A c hc i hi]


variable [Fintype E] [DecidableEq U]

def row (r : E → U) (u : U) : Finset E := univ.filter fun e => r e = u

theorem row_sum (p : E → ℝ) (r : E → U) (s : Finset E) :
    ∑ u, ∑ e ∈ s ∩ row r u, p e = ∑ e ∈ s, p e := by
  have eq : ∀ u, s ∩ row r u = s.filter (fun e => r e = u) := by
    intro u
    ext e
    simp [row]
  simp_rw [eq]
  exact sum_fiberwise s r p

/-- The rows lost from the original law have mass at most twice
the sum of initial loss and column-event thresholds. -/
theorem retain (p : E → ℝ) (r : E → U) (μ : U → ℝ) (s : Finset E)
    (A : I → Finset E) (c : I → ℝ) (b : ℝ)
    (hp : ∀ e, 0 ≤ p e) (hμ : ∀ u, 0 ≤ μ u) (h1 : ∑ u, μ u = 1)
    (rows : ∀ u, ∑ e ∈ s ∩ row r u, p e ≤ μ u)
    (hc : ∀ i, 0 ≤ c i) (good : 1-b ≤ ∑ e ∈ s, p e) :
    ∃ J ⊆ s, (∀ u, ¬Disjoint J (row r u) → μ u / 2 ≤ ∑ e ∈ J ∩ row r u, p e) ∧
      (∀ i, ¬Disjoint J (A i) → c i ≤ ∑ e ∈ J ∩ A i, p e) ∧
      (∑ u, if Disjoint J (row r u) then μ u else 0) ≤ 2 * (b + ∑ i, c i) := by
  let B : U ⊕ I → Finset E := Sum.elim (row r) A
  let t : U ⊕ I → ℝ := Sum.elim (fun u => μ u / 2) c
  have ht : ∀ i, 0 ≤ t i := by
    rintro (u|i)
    · exact div_nonneg (hμ u) (by norm_num)
    · exact hc i
  obtain ⟨J, sub, reg, bd⟩ := peel p B t ht s
  refine ⟨J, sub, fun u => reg (.inl u), fun i => reg (.inr i), ?_⟩
  have start : potential s B t ≤ 1/2 + ∑ i, c i := by
    calc
      _ ≤ ∑ i, t i := by
        apply sum_le_sum
        intro i _
        unfold used
        split <;> [exact ht i; exact le_rfl]
      _ = _ := by
        rw [Fintype.sum_sum_type]
        change (∑ u, μ u / 2) + ∑ i, c i = _
        simp only [div_eq_mul_inv, ← sum_mul, h1]
  have stop : (∑ u, used J (row r u) (μ u / 2)) ≤ potential J B t := by
    unfold potential
    rw [Fintype.sum_sum_type]
    apply le_add_of_le_of_nonneg le_rfl
    apply sum_nonneg
    intro i _
    unfold used
    split <;> [exact le_rfl; exact ht (.inr i)]
  have rowbound : (∑ e ∈ J, p e) +
      (∑ u, if Disjoint J (row r u) then μ u else 0) ≤ 1 := by
    rw [← row_sum p r J, ← sum_add_distrib, ← h1]
    apply sum_le_sum
    intro u _
    split
    · rename_i h
      rw [disjoint_iff_inter_eq_empty.mp h, sum_empty, zero_add]
    · rw [add_zero]
      exact (sum_le_sum_of_subset_of_nonneg
        (inter_subset_inter sub Subset.rfl) (fun e _ _ => hp e)).trans (rows u)
  have identity : (∑ u, used J (row r u) (μ u / 2)) +
      (∑ u, if Disjoint J (row r u) then μ u else 0) / 2 = 1 / 2 := by
    simp only [div_eq_mul_inv, sum_mul]
    rw [← sum_add_distrib, ← h1, sum_mul]
    apply sum_congr rfl
    intro u _
    unfold used
    split <;> simp
  linarith only [rowbound, identity, good, bd, start, stop]

#print axioms peel
#print axioms retain
end
end Peeling
