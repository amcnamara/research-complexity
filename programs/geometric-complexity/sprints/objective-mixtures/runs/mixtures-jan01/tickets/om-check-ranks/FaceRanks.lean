import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.Ring

/- Local checks of the two rank tests on a single mask layer. -/
namespace FaceRanks
open Module LinearMap

variable {M U V L : Type*} [AddCommGroup M] [Module ℝ M]
    [AddCommGroup U] [Module ℝ U] [AddCommGroup V] [Module ℝ V]
    [AddCommGroup L] [Module ℝ L]

/-- S is the span of the old winning differences, K the kernel of
    restriction to the record. On S the old mixture is zero, so avoiding
    the single exceptional section for each record still suffices. -/
theorem separate (P : M →ₗ[ℝ] U) (S K : Submodule ℝ M) (G : Submodule ℝ U)
    (old fresh : U →ₗ[ℝ] ℝ) (row : M →ₗ[ℝ] ℝ) (t : ℝ) (ht : 0 < t)
    (base : ∀ x ∈ S, old (P x) = 0)
    (mix : ∀ x ∈ S, row x = (1-t) * old (P x) + t * fresh (P x))
    (record : ∀ x ∈ S, x ∈ K → P x ∈ G → row x = 0)
    (generic : ¬ Disjoint G ((S ⊓ K).map P) →
        ∃ y ∈ G, y ∈ (S ⊓ K).map P ∧ fresh y ≠ 0) :
    Disjoint G ((S ⊓ K).map P) := by
  by_contra bad
  obtain ⟨y, hy, ⟨x, hx, rfl⟩, nz⟩ := generic bad
  have h := mix x hx.1
  rw [base x hx.1, mul_zero, zero_add, record x hx.1 hx.2 hy] at h
  exact nz ((mul_eq_zero.mp h.symm).resolve_left ht.ne')

/-- A second projection of the old invisible differences gives a lower
    bound on the retained rank. The first projection and the retained
    rank are charged inside the same space H. -/
theorem nested [FiniteDimensional ℝ M] (H S : Submodule ℝ M)
    (active : M →ₗ[ℝ] V) (later : M →ₗ[ℝ] L) (vanish : S ≤ ker active) :
    finrank ℝ ((H ⊓ S).map later) ≤ finrank ℝ (H ⊓ S : Submodule ℝ M) ∧
    finrank ℝ (H.map active) + finrank ℝ (H ⊓ S : Submodule ℝ M) ≤ finrank ℝ H := by
  refine ⟨Submodule.finrank_map_le _ _, ?_⟩
  let f := active.domRestrict H
  have im : range f = H.map active := by
    ext y
    change (∃ x : H, active x = y) ↔ ∃ x ∈ H, active x = y
    exact ⟨fun ⟨x, h⟩ => ⟨x, x.property, h⟩, fun ⟨x,h,k⟩ => ⟨⟨x,h⟩, k⟩⟩
  have sub : H ⊓ S ≤ (ker f).map H.subtype := by
    intro x hx
    exact ⟨⟨x,hx.1⟩, mem_ker.mpr (mem_ker.mp (vanish hx.2)), rfl⟩
  have le := Submodule.finrank_mono sub
  rw [Submodule.finrank_map_subtype_eq] at le
  rw [← im]
  exact (Nat.add_le_add_left le _).trans f.finrank_range_add_finrank_ker.le

variable {B : Type*} [FiniteDimensional ℝ U]

theorem gather (e : ℕ) (K : B → Submodule ℝ U)
    (small : ∀ b, finrank ℝ (K b) ≤ e) (s : Finset B) :
    ∃ S : Submodule ℝ U, finrank ℝ S ≤ s.card * e ∧ ∀ b ∈ s, K b ≤ S := by
  classical
  induction s using Finset.induction_on with
  | empty => exact ⟨⊥, by simp, by simp⟩
  | @insert b s hb ih =>
    obtain ⟨S, hS, sub⟩ := ih
    refine ⟨K b ⊔ S, ?_, ?_⟩
    · rw [Finset.card_insert_of_not_mem hb, Nat.succ_mul]
      have h := Submodule.finrank_add_le_finrank_add_finrank (K b) S
      have h' := small b
      omega
    · intro i hi
      rcases Finset.mem_insert.mp hi with rfl | hi
      · exact le_sup_left
      · exact (sub i hi).trans le_sup_right

/-- The vectors are already in the common quotient. On every changed item
    the difference of prefixes is independent of all the other changes. -/
theorem distance {ι : Type*} [Fintype ι] [Fintype B] [DecidableEq B]
    (e : ℕ) (v : ι → B → U) (s t : ι → B)
    (K L : B → Submodule ℝ U)
    (hk : ∀ b, finrank ℝ (K b) ≤ e) (hl : ∀ b, finrank ℝ (L b) ≤ e)
    (hs : ∀ i, v i (s i) ∈ K (s i)) (ht : ∀ i, v i (t i) ∈ L (t i))
    (R : Finset ι) (diff : ∀ i, i ∈ R ↔ s i ≠ t i)
    (li : LinearIndependent ℝ (fun i : R => v i (s i) - v i (t i))) :
    (Finset.univ.filter fun i => s i ≠ t i).card ≤ 2 * (Fintype.card B * e) := by
  obtain ⟨A, hA, incA⟩ := gather e K hk Finset.univ
  obtain ⟨C, hC, incC⟩ := gather e L hl Finset.univ
  let T := A ⊔ C
  have hmem (i : R) : v i (s i) - v i (t i) ∈ T := by
    exact T.sub_mem
      (Submodule.mem_sup_left (incA _ (Finset.mem_univ _) (hs i)))
      (Submodule.mem_sup_right (incC _ (Finset.mem_univ _) (ht i)))
  let w : R → T := fun i => ⟨_, hmem i⟩
  have hw : LinearIndependent ℝ w := LinearIndependent.of_comp T.subtype li
  have card := hw.fintype_card_le_finrank
  rw [Fintype.card_coe] at card
  have eq : (Finset.univ.filter fun i => s i ≠ t i) = R := by
    ext i
    simp [diff]
  rw [eq, two_mul]
  exact card.trans ((Submodule.finrank_add_le_finrank_add_finrank A C).trans
    (Nat.add_le_add hA hC))

#print axioms separate
#print axioms nested
#print axioms gather
#print axioms distance
end FaceRanks
