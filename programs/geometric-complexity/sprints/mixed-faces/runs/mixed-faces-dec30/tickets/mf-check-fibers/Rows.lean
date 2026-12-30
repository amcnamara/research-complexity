import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Analysis.Convex.Basic
import Mathlib.LinearAlgebra.AffineSpace.AffineSubspace.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Module

/-! Ranks with fresh rows, and the directions remaining over a specified point.
    No prescribed section or choice of slack supports occurs in these lemmas. -/
open Submodule LinearMap Module
namespace WinnerCheck

variable {V W : Type} [AddCommGroup V] [Module ℝ V] [AddCommGroup W] [Module ℝ W]

theorem dimensions [FiniteDimensional ℝ V] (P : Submodule ℝ V) (L : V →ₗ[ℝ] W) :
    finrank ℝ (P.map L) + finrank ℝ (P ⊓ ker L : Submodule ℝ V) = finrank ℝ P := by
  have h := finrank_range_add_finrank_ker (L.comp P.subtype)
  rw [range_comp, range_subtype, ker_comp, ← P.finrank_map_subtype_eq,
      map_comap_subtype] at h
  exact h

/-- Apply to spans of homogeneous lift columns in processing order.
    Each L i observes only coordinates zero on all earlier groups. -/
theorem triangular [FiniteDimensional ℝ V] (P : ℕ → Submodule ℝ V)
    (L : ℕ → V →ₗ[ℝ] W) (n : ℕ)
    (fresh : ∀ i < n, ∀ j < i, P j ≤ ker (L i)) :
    (∑ i ∈ Finset.range n, finrank ℝ ((P i).map (L i))) ≤
      finrank ℝ ((Finset.range n).sup P : Submodule ℝ V) := by
  induction n with
  | zero => simp
  | succ n ih =>
    have keep : (Finset.range n).sup P ≤ ker (L n) :=
      Finset.sup_le_iff.mpr fun j hj => fresh n (by omega) j (Finset.mem_range.mp hj)
    rw [Finset.sum_range_succ, Finset.range_add_one, Finset.sup_insert, add_comm]
    apply le_trans _ (dimensions _ (L n)).le
    exact add_le_add (finrank_mono (map_mono le_sup_left))
      ((ih (fun i hi => fresh i (by omega))).trans
        (finrank_mono (le_inf le_sup_right keep)))

/-- Each direction in a nonempty convex hull is a positive multiple of
    a difference of points. This includes the zero direction. -/
theorem chord {G : Set V} (ne : G.Nonempty) (cv : Convex ℝ G)
    {v : V} (hv : v ∈ vectorSpan ℝ G) :
    ∃ x ∈ G, ∃ y ∈ G, ∃ t : ℝ, 0 < t ∧ v = t • (x - y) := by
  unfold vectorSpan at hv
  induction hv using Submodule.span_induction with
  | mem v h =>
    obtain ⟨x, hx, y, hy, rfl⟩ := h
    exact ⟨x, hx, y, hy, 1, one_pos, by simp⟩
  | zero =>
    obtain ⟨x, hx⟩ := ne
    exact ⟨x, hx, x, hx, 1, one_pos, by simp⟩
  | add u v _ _ iu iv =>
    obtain ⟨x, hx, y, hy, s, hs, rfl⟩ := iu
    obtain ⟨a, ha, b, hb, t, ht, rfl⟩ := iv
    have h := add_pos hs ht
    have mix (x a : V) (hx : x ∈ G) (ha : a ∈ G) :
        (s / (s+t)) • x + (t / (s+t)) • a ∈ G :=
      cv hx ha (div_nonneg hs.le h.le) (div_nonneg ht.le h.le)
        (by rw [← add_div, div_self h.ne'])
    refine ⟨_, mix x a hx ha, _, mix y b hy hb, s+t, h, ?_⟩
    simp only [smul_sub, smul_add, smul_smul, mul_div_cancel₀ _ h.ne']
    abel
  | smul c v _ ih =>
    obtain ⟨x, hx, y, hy, t, ht, rfl⟩ := ih
    rcases lt_trichotomy c 0 with hc | rfl | hc
    · refine ⟨y, hy, x, hx, -(c*t), neg_pos.mpr (mul_neg_of_neg_of_pos hc ht), ?_⟩
      rw [smul_smul, neg_smul, ← smul_neg, neg_sub]
    · exact ⟨x, hx, x, hx, 1, one_pos, by simp⟩
    · exact ⟨x, hx, y, hy, c*t, mul_pos hc ht, smul_smul _ _ _⟩

/-- From each image point we can continue the segment through z.
    Translation of the affine output has been removed. -/
theorem directions {G : Set V} (ne : G.Nonempty) (cv : Convex ℝ G)
    (L : V →ₗ[ℝ] W) (z : W)
    (inside : ∀ x ∈ G, ∃ a ∈ G, ∃ t : ℝ, 0 < t ∧ t ≤ 1 ∧
      t • L x + (1-t) • L a = z) :
    vectorSpan ℝ {x ∈ G | L x = z} = vectorSpan ℝ G ⊓ ker L := by
  apply le_antisymm
  · unfold vectorSpan
    apply Submodule.span_le.mpr
    rintro _ ⟨x, ⟨hx, ex⟩, y, ⟨hy, ey⟩, rfl⟩
    refine ⟨vsub_mem_vectorSpan ℝ hx hy, mem_ker.mpr ?_⟩
    simp [ex, ey]
  · rintro v ⟨hv, h0⟩
    obtain ⟨x, hx, y, hy, s, hs, rfl⟩ := chord ne cv hv
    have eq : L x = L y := by
      change L (s • (x - y)) = 0 at h0
      rw [map_smul, map_sub] at h0
      exact sub_eq_zero.mp ((smul_eq_zero.mp h0).resolve_left hs.ne')
    obtain ⟨a, ha, t, ht, cap, atz⟩ := inside x hx
    let S := {x ∈ G | L x = z}
    have mix (b : V) (hb : b ∈ G) (eb : L b = L x) : t • b + (1-t) • a ∈ S := by
      refine ⟨cv hb ha ht.le (sub_nonneg.mpr cap) (by ring), ?_⟩
      rw [map_add, map_smul, map_smul, eb, atz]
    have h := vsub_mem_vectorSpan ℝ (mix x hx rfl) (mix y hy eq.symm)
    rw [vsub_eq_sub, add_sub_add_right_eq_sub, ← smul_sub] at h
    have h' := (vectorSpan ℝ S).smul_mem (t⁻¹) h
    rw [inv_smul_smul₀ ht.ne'] at h'
    exact (vectorSpan ℝ S).smul_mem s h'

#print axioms triangular
#print axioms directions
end WinnerCheck
