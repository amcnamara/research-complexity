import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.LinearAlgebra.FiniteDimensional.Basic

open Submodule
noncomputable section
namespace EmptySupport

variable {F I X Y : Type*} [Field F] [AddCommGroup X] [Module F X]
  [AddCommGroup Y] [Module F Y]

def earlier (F : Type*) [Field F] {X : Type*} [AddCommGroup X] [Module F X]
    (rank : I → ℕ) (x : I → X) (i : I) : Submodule F X :=
  span F {v | ∃ j, rank j < rank i ∧ x j = v}

/-- A normalized functional that kills each new direction after the first. -/
def Greedy (rank : I → ℕ) (x : I → X) (base : I) (L : X →ₗ[F] F) : Prop :=
  L (x base) = 1 ∧ ∀ i, 0 < rank i → x i ∉ earlier F rank x i → L (x i) = 0

lemma normalized (S : Submodule F X) (v : X) (h : v ∉ S) :
    ∃ g : X →ₗ[F] F, g v = 1 ∧ ∀ w ∈ S, g w = 0 := by
  obtain ⟨f,hf,he⟩ := Submodule.exists_dual_map_eq_bot_of_nmem h inferInstance
  refine ⟨(f v)⁻¹ • f, ?_, ?_⟩
  · simp [hf]
  · intro w hw
    have hz : f w ∈ S.map f := ⟨w,hw,rfl⟩
    rw [he, mem_bot] at hz
    simp [hz]

theorem exists_greedy (F : Type*) [Field F] [Module F X] [Fintype I]
    (rank : I → ℕ) (hr : Function.Injective rank)
    (x : I → X) (base : I) (first : rank base = 0) (hon : x base ≠ 0) :
    ∃ L : X →ₗ[F] F, Greedy rank x base L := by
  have step (k : ℕ) :
      ∃ L : X →ₗ[F] F, L (x base) = 1 ∧
        ∀ i, 0 < rank i → rank i ≤ k → x i ∉ earlier F rank x i → L (x i) = 0 := by
    induction k with
    | zero =>
      obtain ⟨f,hf,_⟩ := normalized (⊥ : Submodule F X) (x base) (by simpa using hon)
      exact ⟨f,hf,fun i hp hu => by omega⟩
    | succ k ih =>
      obtain ⟨f,hf,hprev⟩ := ih
      by_cases new : ∃ i, rank i = k + 1 ∧ x i ∉ earlier F rank x i
      · obtain ⟨i,hi,hout⟩ := new
        obtain ⟨g,hg,hzero⟩ := normalized _ _ hout
        let L := f - f (x i) • g
        have old (j : I) (hj : rank j ≤ k) : L (x j) = f (x j) := by
          have h : g (x j) = 0 := hzero _ (subset_span ⟨j,by omega,rfl⟩)
          simp [L,h]
        refine ⟨L,(old base (by omega)).trans hf,?_⟩
        intro j hp hu hj
        by_cases eq : rank j = k + 1
        · have he := hr (eq.trans hi.symm)
          subst j
          simp [L,hg]
        exact (old j (by omega)).trans (hprev j hp (by omega) hj)
      · refine ⟨f,hf,?_⟩
        intro j hp hu hj
        have he : rank j ≠ k + 1 := fun hc => new ⟨j,hc,hj⟩
        exact hprev j hp (by omega) hj
  obtain ⟨L,hL,h⟩ := step (Finset.univ.sup rank)
  exact ⟨L,hL,fun i hp => h i hp (Finset.le_sup (f := rank) (Finset.mem_univ i))⟩

/-- Restrict a large evaluation space to the small one by adjoining fixed marks.
    Pull small functions back by forgetting these marks. New large monomials
    must specialize into earlier small ones or zero when compared to a retained
    small monomial. -/
theorem compatible (rank : I → ℕ) (hr : Function.Injective rank) (base : I)
    (first : rank base = 0) (x : I → X) (y : I → Y)
    (pull : X →ₗ[F] Y) (specialize : Y →ₗ[F] X)
    (sectionEq : ∀ v, specialize (pull v) = v)
    (lift : ∀ i, x i ≠ 0 → pull (x i) = y i)
    (drop : ∀ i, x i ≠ 0 → ∀ j, rank j < rank i →
      specialize (y j) ∈ earlier F rank x i)
    (A : X →ₗ[F] F) (B : Y →ₗ[F] F) (ha : Greedy rank x base A)
    (hb : Greedy rank y base B) (i : I) : A (x i) = B (pull (x i)) := by
  suffices ∀ k, ∀ j, rank j = k → A (x j) = B (pull (x j)) from this _ _ rfl
  intro k
  induction k using Nat.strong_induction_on with
  | h k ih =>
    intro j hj
    by_cases hz : x j = 0
    · simp [hz]
    by_cases hk : k = 0
    · have eq := hr ((hj.trans hk).trans first.symm)
      subst j
      rw [lift _ hz, ha.1, hb.1]
    by_cases old : x j ∈ earlier F rank x j
    · have kle : earlier F rank x j ≤ LinearMap.ker (A - B.comp pull) := by
        apply span_le.mpr
        rintro _ ⟨a,hlt,rfl⟩
        rw [SetLike.mem_coe, LinearMap.mem_ker, LinearMap.sub_apply,
          LinearMap.comp_apply, sub_eq_zero]
        exact ih _ (hlt.trans_eq hj) _ rfl
      have h := LinearMap.mem_ker.mp (kle old)
      rw [LinearMap.sub_apply, LinearMap.comp_apply, sub_eq_zero] at h
      exact h
    have later : y j ∉ earlier F rank y j := by
      intro hh
      have le : earlier F rank y j ≤ (earlier F rank x j).comap specialize := by
        apply span_le.mpr
        rintro _ ⟨a,hlt,rfl⟩
        exact drop j hz a hlt
      have ret : specialize (y j) ∈ earlier F rank x j := le hh
      rw [← lift _ hz, sectionEq] at ret
      exact old ret
    have hp : 0 < rank j := by omega
    rw [ha.2 _ hp old, lift _ hz, hb.2 _ hp later]

#print axioms exists_greedy
#print axioms compatible

end EmptySupport
