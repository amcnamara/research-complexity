import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic

/-! A finite orbit of subspaces fills half the ambient dimension at bounded cost.
The symmetry premise says that any proper nonzero subspace can be moved
by a linear change that permutes the copies. No metric is needed. -/

namespace QueryGrowth
open Module Finset
variable {V ι : Type*} [AddCommGroup V] [Module ℝ V] [FiniteDimensional ℝ V]
  [Fintype ι]

def Moves (E : ι → Submodule ℝ V) : Prop :=
  ∀ W : Submodule ℝ V, W ≠ ⊥ → W ≠ ⊤ →
    ∃ (g : V ≃ₗ[ℝ] V) (π : Equiv.Perm ι),
      W.map (g : V →ₗ[ℝ] V) ≠ W ∧ ∀ i, (E i).map (g : V →ₗ[ℝ] V) = E (π i)

private noncomputable def score (E : ι → Submodule ℝ V) (d : ℕ)
    (W : Submodule ℝ V) : ℤ :=
  ∑ i, ((finrank ℝ V : ℤ) * finrank ℝ ↥(W ⊓ E i) - (d : ℤ) * finrank ℝ W)

private theorem supermodular (E : ι → Submodule ℝ V) (d : ℕ) (U W : Submodule ℝ V) :
    score E d U + score E d W ≤ score E d (U ⊔ W) + score E d (U ⊓ W) := by
  unfold score
  rw [← sum_add_distrib, ← sum_add_distrib]
  refine sum_le_sum fun i _ => ?_
  have le : (U ⊓ E i) ⊔ (W ⊓ E i) ≤ (U ⊔ W) ⊓ E i := by
    exact sup_le (inf_le_inf_right _ le_sup_left) (inf_le_inf_right _ le_sup_right)
  have hi : (U ⊓ E i) ⊓ (W ⊓ E i) = (U ⊓ W) ⊓ E i := by
    rw [inf_inf_inf_comm, inf_idem]
  have r := Submodule.finrank_sup_add_finrank_inf_eq (U ⊓ E i) (W ⊓ E i)
  rw [hi] at r
  have a := Submodule.finrank_mono le
  have b : (finrank ℝ ↥(U ⊓ E i) : ℤ) + finrank ℝ ↥(W ⊓ E i) ≤
      finrank ℝ ↥((U ⊔ W) ⊓ E i) + (finrank ℝ ↥((U ⊓ W) ⊓ E i) : ℤ) := by omega
  have t := Submodule.finrank_sup_add_finrank_inf_eq U W
  have e : (finrank ℝ ↥(U ⊔ W) : ℤ) + finrank ℝ ↥(U ⊓ W) = finrank ℝ U + (finrank ℝ W : ℤ) :=
    by exact_mod_cast t
  linarith only [mul_le_mul_of_nonneg_left b (Int.natCast_nonneg (finrank ℝ V)),
    congrArg (fun z : ℤ => (d : ℤ) * z) e]

omit [FiniteDimensional ℝ V] in
private theorem dimMap (g : V ≃ₗ[ℝ] V) (W : Submodule ℝ V) :
    finrank ℝ ↥(W.map (g : V →ₗ[ℝ] V)) = finrank ℝ W :=
  (Submodule.equivMapOfInjective (g : V →ₗ[ℝ] V) g.injective W).finrank_eq.symm

private theorem maximum (E : ι → Submodule ℝ V) (d : ℕ) :
    ∃ W, (∀ U, score E d U ≤ score E d W) ∧
      ∀ U, score E d U = score E d W → finrank ℝ U ≤ finrank ℝ W := by
  have hb : ∃ b, ∀ z : ℤ, (∃ W, score E d W = z) → z ≤ b := by
    refine ⟨∑ _ : ι, (finrank ℝ V : ℤ) * finrank ℝ V, ?_⟩
    rintro z ⟨W, rfl⟩
    refine sum_le_sum fun i _ => le_trans (sub_le_self _ (by positivity)) ?_
    exact mul_le_mul_of_nonneg_left (by exact_mod_cast (W ⊓ E i).finrank_le)
      (by positivity)
  obtain ⟨z, ⟨U, hu⟩, hm⟩ := Int.exists_greatest_of_bdd hb ⟨_, ⊥, rfl⟩
  let s : Set ℕ := {w | ∃ W, score E d W = z ∧ finrank ℝ W = w}
  have bdd : BddAbove s := by
    refine ⟨finrank ℝ V, ?_⟩
    rintro _ ⟨W, _, rfl⟩
    exact W.finrank_le
  obtain ⟨W, hw, hd⟩ := Nat.sSup_mem (s := s) ⟨_, U, hu, rfl⟩ bdd
  refine ⟨W, ?_, ?_⟩
  · intro R
    rw [hw]
    exact hm _ ⟨R, rfl⟩
  · intro R hr
    rw [hd]
    exact le_csSup bdd ⟨R, hr.trans hw, rfl⟩

/-- Average intersection is bounded by dimension density. -/
theorem average (E : ι → Submodule ℝ V) (d : ℕ)
    (rank : ∀ i, finrank ℝ ↥(E i) = d) (move : Moves E) (X : Submodule ℝ V) :
    (∑ i, finrank ℝ V * finrank ℝ ↥(X ⊓ E i)) ≤ ∑ _ : ι, d * finrank ℝ X := by
  obtain ⟨W, hW, largest⟩ := maximum E d
  have hzero : score E d W = 0 := by
    by_cases h0 : W = ⊥
    · subst W
      unfold score
      apply sum_eq_zero
      intro i _
      rw [bot_inf_eq]
      simp
    by_cases h1 : W = ⊤
    · subst W
      unfold score
      apply sum_eq_zero
      intro i _
      rw [top_inf_eq, rank]
      simp [mul_comm]
    obtain ⟨g, π, ne, perm⟩ := move W h0 h1
    let U := W.map (g : V →ₗ[ℝ] V)
    have eq : score E d U = score E d W := by
      unfold score
      rw [← Equiv.sum_comp π (fun i => (finrank ℝ V : ℤ) *
        finrank ℝ ↥(U ⊓ E i) - (d : ℤ) * finrank ℝ U)]
      apply sum_congr rfl
      intro i _
      dsimp [U]
      rw [← perm, ← Submodule.map_inf (g : V →ₗ[ℝ] V) g.injective, dimMap, dimMap]
    have grow := supermodular E d W U
    have eq' : score E d (W ⊔ U) = score E d W := by
      linarith [hW (W ⊔ U), hW (W ⊓ U)]
    have same : W = W ⊔ U := Submodule.eq_of_le_of_finrank_le le_sup_left
      (largest _ eq')
    have le : U ≤ W := le_trans le_sup_right same.ge
    exact (ne (Submodule.eq_of_le_of_finrank_le le (dimMap g W).ge)).elim
  have h := (hW X).trans_eq hzero
  unfold score at h
  rw [sum_sub_distrib, sub_nonpos] at h
  exact_mod_cast h

/-- At most p copies suffice when p times their dimension covers the ambient count. -/
theorem half [Nonempty ι] (E : ι → Submodule ℝ V) (d : ℕ)
    (rank : ∀ i, finrank ℝ ↥(E i) = d) (move : Moves E) (p : ℕ)
    (enough : finrank ℝ V ≤ p * d) :
    ∃ s : Finset ι, s.card ≤ p ∧ finrank ℝ V ≤ 2 * finrank ℝ ↥(s.sup E) := by
  classical
  suffices ∀ k : ℕ, ∃ s : Finset ι, s.card ≤ k ∧
      min (k*d) (finrank ℝ V) ≤ 2 * finrank ℝ ↥(s.sup E) by
    simpa only [min_eq_right enough] using this p
  intro k
  induction k with
  | zero => exact ⟨∅, by simp⟩
  | succ k ih =>
    obtain ⟨s, hs, dim⟩ := ih
    by_cases h : finrank ℝ V ≤ 2 * finrank ℝ ↥(s.sup E)
    · exact ⟨s, by omega, (min_le_right _ _).trans h⟩
    obtain ⟨i, _, hi⟩ := exists_le_of_sum_le univ_nonempty (average E d rank move (s.sup E))
    have bound : 2 * finrank ℝ ↥(s.sup E ⊓ E i) ≤ d := by
      by_contra! bad
      have t := Nat.mul_lt_mul_of_pos_left bad (show 0 < finrank ℝ V by omega)
      have u := Nat.mul_le_mul_left d (show 2 * finrank ℝ ↥(s.sup E) ≤ finrank ℝ V by omega)
      nlinarith only [hi, t, u]
    have r := Submodule.finrank_sup_add_finrank_inf_eq (s.sup E) (E i)
    rw [rank] at r
    refine ⟨insert i s, (card_insert_le _ _).trans (Nat.succ_le_succ hs), ?_⟩
    rw [sup_insert, sup_comm, Nat.succ_mul]
    omega

#print axioms average
#print axioms half
end QueryGrowth
