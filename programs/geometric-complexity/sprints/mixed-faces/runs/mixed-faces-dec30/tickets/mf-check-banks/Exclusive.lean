import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.Pi
import Mathlib.Tactic.Linarith

/-! Two checks on a lift preserving whole minimizing faces. -/
namespace MixedFaces

open Finset

section Motion
variable {V I : Type} [AddCommGroup V] [Module ℝ V] [Fintype I]
variable (a : I → ℝ) (row : I → V →ₗ[ℝ] ℝ)

/-- Work in the equation space translated to a winning preimage. -/
def feasible (v : V) := ∀ i, 0 ≤ a i + row i v

/-- A direction annihilated by the tight rows can be followed for a positive time. -/
theorem step (ha : ∀ i, 0 ≤ a i) (v : V) (hv : ∀ i, a i = 0 → row i v = 0) :
    ∃ r : ℝ, 0 < r ∧ feasible a row (r • v) := by
  classical
  let bad := univ.filter fun i => row i v < 0
  by_cases h : bad.Nonempty
  · obtain ⟨i, hi, hmin⟩ := bad.exists_min_image (fun j => a j / (-row j v)) h
    have hi' : row i v < 0 := (mem_filter.mp hi).2
    have hp : 0 < a i := (ha i).lt_of_ne fun e => hi'.ne (hv i e.symm)
    have hr := div_pos hp (neg_pos.mpr hi')
    refine ⟨_, hr, fun j => ?_⟩
    rw [map_smul, smul_eq_mul]
    by_cases hj : row j v < 0
    · have ht := (le_div_iff₀ (neg_pos.mpr hj)).mp
        (hmin j (mem_filter.mpr ⟨mem_univ _, hj⟩))
      rw [mul_neg] at ht
      exact neg_le_iff_add_nonneg.mp ht
    · exact add_nonneg (ha j) (mul_nonneg hr.le (le_of_not_gt hj))
  · refine ⟨1, one_pos, fun i => ?_⟩
    rw [one_smul]
    exact add_nonneg (ha i) (le_of_not_gt fun hi =>
      h ⟨i, mem_filter.mpr ⟨mem_univ _, hi⟩⟩)

/-- An entire face identity is in the span of the rows tight at the chosen origin.
    Neither boundedness nor pointedness is assumed. -/
theorem tight_span (ha : ∀ i, 0 ≤ a i) (loss read : V →ₗ[ℝ] ℝ)
    (minimum : ∀ v, feasible a row v → 0 ≤ loss v)
    (identity : ∀ v, feasible a row v → loss v = 0 → read v = 0) :
    read ∈ Submodule.span ℝ (Set.range fun i : {i // a i = 0} => row i.val) := by
  apply mem_span_of_iInf_ker_le_ker
  intro v hv
  have z : ∀ i, a i = 0 → row i v = 0 := fun i hi =>
    LinearMap.mem_ker.mp (((Submodule.mem_iInf _).mp hv) ⟨i, hi⟩)
  obtain ⟨r, hr, pos⟩ := step a row ha v z
  obtain ⟨s, hs, neg⟩ := step a row ha (-v) fun i hi => by rw [map_neg, z i hi, neg_zero]
  have hp := minimum _ pos
  have hn := minimum _ neg
  rw [map_smul, smul_eq_mul] at hp
  rw [map_smul, smul_eq_mul, map_neg] at hn
  have zero : loss v = 0 :=
    le_antisymm (neg_nonneg.mp (nonneg_of_mul_nonneg_right hn hs))
      (nonneg_of_mul_nonneg_right hp hr)
  have eq := identity _ pos (by rw [map_smul, zero, smul_zero])
  rw [map_smul, smul_eq_mul] at eq
  exact LinearMap.mem_ker.mpr ((mul_eq_zero.mp eq).resolve_left hr.ne')

end Motion

section Sharing
variable {I J Q : Type} [Fintype I] [Fintype J] [Fintype Q]
  [Nonempty J] [Nonempty Q] [DecidableEq I] [DecidableEq J]
variable (hit : J → Q → Finset I)

def others (f : J → Q) (j : J) : Finset I :=
  (univ.erase j).biUnion fun k => hit k (f k)

def covered (f : J → Q) : Finset I := univ.biUnion fun k => hit k (f k)

omit [Fintype I] [Fintype Q] [Nonempty J] [Nonempty Q] in
theorem replace_card (f : J → Q) (j : J) (q : Q) :
    (covered hit (Function.update f j q)).card =
    (others hit f j).card + (hit j q \ others hit f j).card := by
  rw [← card_union_of_disjoint disjoint_sdiff, union_sdiff_self_eq_union]
  congr 1
  ext i
  simp only [covered, others, mem_biUnion, mem_univ, mem_erase, and_true, true_and, mem_union]
  constructor
  · rintro ⟨k, hk⟩
    by_cases he : k = j
    · subst k
      exact Or.inr (by simpa using hk)
    · rw [Function.update_of_ne he] at hk
      exact Or.inl ⟨k, he, hk⟩
  · rintro (⟨k, he, hk⟩ | h)
    · exact ⟨k, by rwa [Function.update_of_ne he]⟩
    · exact ⟨j, by simpa using h⟩

/-- Each possible replacement is compared at a single maximizer of total coverage.
    Overlap between the labels' original sets is unrestricted. -/
theorem exclusive_charge (T : ℝ)
    (cost : ∀ (f : J → Q) (j : J), ∃ q, T < ((hit j q \ others hit f j).card : ℝ)) :
    (Fintype.card J : ℝ) * T < Fintype.card I := by
  classical
  obtain ⟨f, _, hmax⟩ := univ.exists_max_image (fun g => (covered hit g).card) univ_nonempty
  let own := fun j => hit j (f j) \ others hit f j
  have large (j : J) : T < ((own j).card : ℝ) := by
    obtain ⟨q, hq⟩ := cost f j
    have h := hmax (Function.update f j q) (mem_univ _)
    have self := replace_card hit f j (f j)
    rw [Function.update_eq_self] at self
    rw [replace_card, self] at h
    exact hq.trans_le (Nat.cast_le.mpr (Nat.le_of_add_le_add_left h))
  have hd : (↑(univ : Finset J) : Set J).PairwiseDisjoint own := by
    intro j _ k _ hne
    apply disjoint_left.mpr
    intro i hi hk
    exact (mem_sdiff.mp hi).2 (mem_biUnion.mpr
      ⟨k, mem_erase.mpr ⟨hne.symm, mem_univ _⟩, (mem_sdiff.mp hk).1⟩)
  have hs := sum_lt_sum_of_nonempty (s := (univ : Finset J)) univ_nonempty
    (f := fun _ => T) (g := fun j => ((own j).card : ℝ)) (fun j _ => large j)
  rw [sum_const, nsmul_eq_mul, card_univ, ← Nat.cast_sum, ← card_biUnion hd] at hs
  exact hs.trans_le (Nat.cast_le.mpr (card_le_univ _))

end Sharing

#print axioms tight_span
#print axioms exclusive_charge
end MixedFaces
