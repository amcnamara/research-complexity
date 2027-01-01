import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.StdBasis
import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.Sigma
import Mathlib.Tactic.Linarith

/- V is the span of the surviving columns modulo linear inputs.
   Observation i returns a vector with one entry per ratio.  Observations
   may use the same wall or sample. No independence between them is assumed. -/

namespace ProjectionReview
open Module Submodule

/-- Test the ratio column i at the j-th positive multiple of the step.
    The raw affine part has zero centered difference. -/
theorem ratio_test (i j : ℕ) (s ε : ℝ) (he : 0 < ε) (hs : ε < s) :
    2 * min (j * s) (i * s) - min (j * s - ε) (i * s) -
      min (j * s + ε) (i * s) = if i = j then ε else 0 := by
  have pos := he.trans hs
  rcases lt_trichotomy i j with h | h | h
  · have h1 := mul_le_mul_of_nonneg_right
      (Nat.cast_le (α := ℝ) |>.mpr (Nat.succ_le_of_lt h)) pos.le
    rw [Nat.cast_succ, add_mul, one_mul] at h1
    rw [if_neg h.ne, min_eq_right (by linarith), min_eq_right (by linarith),
      min_eq_right (by linarith)]
    linarith
  · subst i
    rw [if_pos rfl, min_self, min_eq_left (by linarith), min_eq_right (by linarith)]
    linarith
  · have h1 := mul_le_mul_of_nonneg_right
      (Nat.cast_le (α := ℝ) |>.mpr (Nat.succ_le_of_lt h)) pos.le
    rw [Nat.cast_succ, add_mul, one_mul] at h1
    rw [if_neg h.ne.symm, min_eq_left (by linarith), min_eq_left (by linarith),
      min_eq_left (by linarith)]
    linarith

variable {I J V : Type} [Fintype I] [Fintype J] [DecidableEq I] [DecidableEq J]
    [AddCommGroup V] [Module ℝ V] [FiniteDimensional ℝ V]

/-- At another group's test, each column looks like one of three vectors
    up to scaling. The three vectors may vary with the ordered pair. -/
theorem probe_rank (v : I → J → V) (test : I → V →ₗ[ℝ] (J → ℝ))
    (diagonal : ∀ i j, test i (v i j) = Pi.single j 1)
    (other : ∀ i l, l ≠ i → ∃ b : Fin 3 → J → ℝ, ∀ j, ∃ t c,
      test i (v l j) = (c : ℝ) • b t) :
    Fintype.card I * Fintype.card J ≤
      finrank ℝ V + Fintype.card I * ((Fintype.card I - 1) * 3) := by
  classical
  let T := LinearMap.pi test
  choose b hb using fun i (l : {l : I // l ≠ i}) => other i l l.property
  let K := Σ i : I, {l : I // l ≠ i} × Fin 3
  let e : K → I → J → ℝ := fun p => Pi.single p.1 (b p.1 p.2.1 p.2.2)
  let E := span ℝ (Set.range e)
  let S := LinearMap.range T ⊔ E
  have split (x : I → J → ℝ) : (∑ i, Pi.single i (x i) : I → J → ℝ) = x := by
    funext l
    simp [Finset.sum_apply, Pi.single_apply]
  have basis (l : I) (j : J) :
      (Pi.single l (Pi.single j 1) : I → J → ℝ) ∈ S := by
    let u : I → J → ℝ := Pi.single l (Pi.single j 1)
    have diff : T (v l j) - u ∈ E := by
      rw [← split (T (v l j) - u)]
      apply E.sum_mem
      intro i _
      by_cases h : l = i
      · subst l
        have eq : T (v i j) i = Pi.single j 1 := diagonal i j
        simp [u, eq]
      · obtain ⟨t, c, eq⟩ := hb i ⟨l,h⟩ j
        have eq' : T (v l j) i = c • b i ⟨l,h⟩ t := eq
        have m : e ⟨i,⟨l,h⟩,t⟩ ∈ E := subset_span (Set.mem_range_self _)
        simpa only [Pi.sub_apply, u, Pi.single_eq_of_ne (Ne.symm h), sub_zero,
          eq', Pi.single_smul, e] using E.smul_mem c m
    have a : T (v l j) ∈ S := mem_sup_left ⟨v l j, rfl⟩
    simpa only [sub_sub_cancel, u] using S.sub_mem a (mem_sup_right diff)
  have full : S = ⊤ := by
    apply eq_top_iff.mpr
    intro f _
    refine Pi.single_induction (fun x => x ∈ S) f S.zero_mem
      (fun _ _ => S.add_mem) ?_
    intro i x
    refine Pi.single_induction (fun y => Pi.single i y ∈ S) x (by simp) ?_ ?_
    · intro a b ha hb'
      rw [Pi.single_add]
      exact S.add_mem ha hb'
    · intro j c
      simpa [← Pi.single_smul] using S.smul_mem c (basis i j)
  have size : Fintype.card K = Fintype.card I * ((Fintype.card I - 1) * 3) := by
    have count (i : I) : Fintype.card {l : I // l ≠ i} = Fintype.card I - 1 := by
      simp
    simp [K, Fintype.card_sigma, count]
  have dim : finrank ℝ S = Fintype.card I * Fintype.card J := by
    rw [full, finrank_top, Module.finrank_pi_fintype]
    simp [Module.finrank_pi]
  rw [← dim, ← size]
  exact (Submodule.finrank_add_le_finrank_add_finrank _ _).trans
    (Nat.add_le_add (LinearMap.finrank_range_le T) (finrank_range_le_card e))

#print axioms ratio_test
#print axioms probe_rank
end ProjectionReview
