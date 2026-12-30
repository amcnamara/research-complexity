import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.RankNullity

/-! Subspace inequalities used for the parity obstruction. The minimization
argument is the finite dimensional case of Polishchuk–Ryan, Theorem 3.1. -/

namespace HammingParity

open Module Submodule

variable {K E F : Type} [Field K] [AddCommGroup E] [Module K E]
  [FiniteDimensional K E] [AddCommGroup F] [Module K F] [FiniteDimensional K F]

noncomputable def dist (A B : Submodule K E) : ℕ :=
  finrank K ↥(A ⊔ B) - finrank K ↥(A ⊓ B)

theorem formula (A B : Submodule K E) :
    dist A B + 2 * finrank K ↥(A ⊓ B) = finrank K A + finrank K B := by
  have := finrank_sup_add_finrank_inf_eq A B
  have h := finrank_mono (show A ⊓ B ≤ A ⊔ B from inf_le_left.trans le_sup_left)
  unfold dist
  omega

theorem submodular (A B Z : Submodule K E) :
    dist (A ⊔ B) Z + dist (A ⊓ B) Z ≤ dist A Z + dist B Z := by
  have h : (A ⊓ Z) ⊔ (B ⊓ Z) ≤ (A ⊔ B) ⊓ Z :=
    sup_le (inf_le_inf_right _ le_sup_left) (inf_le_inf_right _ le_sup_right)
  have h' : (A ⊓ Z) ⊓ (B ⊓ Z) = (A ⊓ B) ⊓ Z := by
    simp only [inf_assoc, inf_left_comm, inf_comm, inf_idem]
  have h₁ := finrank_sup_add_finrank_inf_eq (A ⊓ Z) (B ⊓ Z)
  rw [h'] at h₁
  have h₂ := finrank_mono h
  have h₃ := finrank_sup_add_finrank_inf_eq A B
  have h₄ := formula (A ⊔ B) Z
  have h₅ := formula (A ⊓ B) Z
  have h₆ := formula A Z
  have h₇ := formula B Z
  omega

/-- The greatest minimizer is fixed by every dimension and cost preserving map. -/
theorem stableMinimum {J : Type} [Fintype J] (Y : J → Submodule K E) :
    let cost (P : Submodule K E) := ∑ j, dist P (Y j)
    ∃ P, (∀ Q, cost P ≤ cost Q) ∧
      ∀ g : Submodule K E → Submodule K E, cost (g P) = cost P →
        finrank K (g P) = finrank K P → g P = P := by
  classical
  intro cost
  let m := sInf (Set.range cost)
  have low (Q : Submodule K E) : m ≤ cost Q := Nat.sInf_le ⟨Q, rfl⟩
  obtain ⟨A, ha⟩ : ∃ A, cost A = m :=
    Nat.sInf_mem (show (Set.range cost).Nonempty from ⟨_, ⊥, rfl⟩)
  let dims := {n : ℕ | ∃ Q : Submodule K E, cost Q = m ∧ finrank K Q = n}
  have bound : BddAbove dims := by
    refine ⟨finrank K E, ?_⟩
    rintro _ ⟨Q, _, rfl⟩
    exact Q.finrank_le
  obtain ⟨P, hp, hmax⟩ := Nat.sSup_mem (show dims.Nonempty from
    ⟨_, A, ha, rfl⟩) bound
  refine ⟨P, fun Q => hp.le.trans (low Q), ?_⟩
  intro g hc hd
  have h : cost (P ⊔ g P) + cost (P ⊓ g P) ≤ cost P + cost (g P) := by
    unfold cost
    rw [← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
    exact Finset.sum_le_sum fun j _ => submodular P (g P) (Y j)
  have hj : cost (P ⊔ g P) = m := by
    have := low (P ⊓ g P)
    have h' := low (P ⊔ g P)
    omega
  have hdim : finrank K ↥(P ⊔ g P) ≤ finrank K P := by
    rw [hmax]
    exact le_csSup bound ⟨_, hj, rfl⟩
  have he : P = P ⊔ g P := eq_of_le_of_finrank_le le_sup_left hdim
  exact eq_of_le_of_finrank_le (le_sup_right.trans he.ge) hd.ge

/-- Dimension of the image of A modulo D, bounded by two directed defects
when f sends B into C. The common dimension of D is kept on both sides. -/
theorem transport (f : E →ₗ[K] F) (A B : Submodule K E) (C D : Submodule K F)
    (maps : B.map f ≤ C) :
    finrank K ↥(A.map f ⊔ D) + finrank K B ≤
      finrank K ↥(A ⊔ B) + finrank K ↥(C ⊔ D) := by
  obtain ⟨N, hn⟩ := (A ⊓ B).exists_isCompl
  have dec : A ⊓ B ⊔ N ⊓ A = A := by
    rw [← sup_inf_assoc_of_le N (show A ⊓ B ≤ A from inf_le_left),
      hn.sup_eq_top, top_inf_eq]
  have dis : (A ⊓ B) ⊓ (N ⊓ A) = ⊥ :=
    disjoint_iff.mp (hn.disjoint.mono_right inf_le_left)
  have h₁ := finrank_sup_add_finrank_inf_eq (A ⊓ B) (N ⊓ A)
  rw [dec, dis] at h₁
  simp at h₁
  have h₂ := finrank_sup_add_finrank_inf_eq A B
  have cover : A.map f ⊔ D ≤ (C ⊔ D) ⊔ (N ⊓ A).map f := by
    refine sup_le ?_ (le_sup_right.trans le_sup_left)
    calc
      A.map f = (A ⊓ B ⊔ N ⊓ A).map f := congrArg (Submodule.map f) dec.symm
      _ ≤ _ := by
        rw [Submodule.map_sup]
        exact sup_le_sup ((map_mono inf_le_right).trans (maps.trans le_sup_left)) le_rfl
  have h₃ := finrank_mono cover
  have h₄ := finrank_sup_add_finrank_inf_eq (C ⊔ D) ((N ⊓ A).map f)
  have h₅ := finrank_map_le f (N ⊓ A)
  omega

/-- The cost of a new mismatch bit equals the change of parity plus a carry. -/
theorem carry (a b : Bool) :
    a.toNat + b.toNat = (xor a b).toNat + 2 * (a && b).toNat := by
  cases a <;> cases b <;> decide

#print axioms stableMinimum
#print axioms transport
#print axioms carry

end HammingParity
