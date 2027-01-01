import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.GroupTheory.CosetCover
import Mathlib.Algebra.CharZero.Infinite

namespace SharedLayer

open Module

variable {V I : Type*} [AddCommGroup V] [Module ℚ V] [FiniteDimensional ℚ V]

/-- Inside the coefficient space of one patch, few more patches cut out
    the full intersection. -/
theorem restrictFamily (K : I → Submodule ℚ V) (d : ℕ) (U : Submodule ℚ V)
    (dim : finrank ℚ U ≤ d) :
    ∃ s : Finset I, s.card ≤ d ∧
      ∀ v ∈ U, (∀ i ∈ s, v ∈ K i) → ∀ i, v ∈ K i := by
  classical
  induction d using Nat.strong_induction_on generalizing U with
  | h d ih =>
    by_cases h : ∀ i, U ≤ K i
    · exact ⟨∅, by simp, fun _ hv _ i => h i hv⟩
    push_neg at h
    obtain ⟨i, hi⟩ := h
    have hl : U ⊓ K i < U := lt_of_le_of_ne inf_le_left fun eq =>
      hi ((le_of_eq eq.symm).trans inf_le_right)
    have hd := lt_of_lt_of_le (Submodule.finrank_lt_finrank_of_lt hl) dim
    obtain ⟨s, hs, good⟩ := ih _ hd (U ⊓ K i) le_rfl
    refine ⟨insert i s, (Finset.card_insert_le i s).trans ?_, ?_⟩
    · omega
    · intro v hv hit
      exact good v ⟨hv, hit i (by simp)⟩ fun j hj => hit j (Finset.mem_insert_of_mem hj)

omit [FiniteDimensional ℚ V] in
/-- Nonvanishing at each patch separately on the common solution space
    implies simultaneous nonvanishing with a single rational vector. -/
theorem simultaneous [Finite I] (W : Submodule ℚ V) (a : I → V →ₗ[ℚ] ℚ)
    (h : ∀ i, ∃ v ∈ W, a i v ≠ 0) :
    ∃ v ∈ W, ∀ i, a i v ≠ 0 := by
  let p := fun i => LinearMap.ker ((a i).comp W.subtype)
  by_contra! he
  have cover : (⋃ i, (p i : Set W)) = Set.univ := by
    apply Set.eq_univ_of_forall
    intro v
    obtain ⟨i, hi⟩ := he v v.property
    exact Set.mem_iUnion.mpr ⟨i, LinearMap.mem_ker.mpr hi⟩
  obtain ⟨i, hi⟩ := Subspace.exists_eq_top_of_iUnion_eq_univ (p := p) cover
  obtain ⟨v, hv, hn⟩ := h i
  have mem : (⟨v, hv⟩ : W) ∈ p i := by rw [hi]; exact Submodule.mem_top
  exact hn (LinearMap.mem_ker.mp mem)

/-- Local-to-global bound with the height condition, d = r+1 in the note. -/
theorem localGlobal [Finite I] (K : I → Submodule ℚ V) (a : I → V →ₗ[ℚ] ℚ)
    (d : ℕ) (dim : ∀ i, finrank ℚ (K i) ≤ d)
    (small : ∀ s : Finset I, s.card ≤ d+1 →
      ∃ v : V, ∀ i ∈ s, v ∈ K i ∧ a i v ≠ 0) :
    ∃ v : V, ∀ i, v ∈ K i ∧ a i v ≠ 0 := by
  classical
  let W := ⨅ i, K i
  have h : ∀ i, ∃ v ∈ W, a i v ≠ 0 := by
    intro i
    obtain ⟨s, hs, hr⟩ := restrictFamily K d (K i) (dim i)
    obtain ⟨v, hv⟩ := small (insert i s)
      ((Finset.card_insert_le i s).trans (Nat.succ_le_succ hs))
    obtain ⟨vi, ne⟩ := hv i (by simp)
    exact ⟨v, (Submodule.mem_iInf K).mpr
      (hr v vi fun j hj => (hv j (Finset.mem_insert_of_mem hj)).1), ne⟩
  obtain ⟨v, hv, hn⟩ := simultaneous W a h
  exact ⟨v, fun i => ⟨(Submodule.mem_iInf K).mp hv i, hn i⟩⟩

/-- A nonzero height component determines at most one label. -/
theorem uniqueLabel {J : Type*} (u v : J → ℚ) (a : ℚ) (b : J → ℚ)
    (ha : a ≠ 0) (hu : ∀ j, b j = -a * u j) (hv : ∀ j, b j = -a * v j) :
    u = v := by
  funext j
  exact mul_left_cancel₀ (neg_ne_zero.mpr ha) ((hu j).symm.trans (hv j))

#print axioms restrictFamily
#print axioms simultaneous
#print axioms localGlobal
#print axioms uniqueLabel

end SharedLayer
