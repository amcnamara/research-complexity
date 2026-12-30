import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.CharZero.Infinite
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Data.Fintype.Prod
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.Basic

namespace DownsetTest

open Finset

variable {T ι : Type} [Fintype T]

def relation (x : T → ι → ℝ) (w : T → ℝ) : Prop :=
  (∑ t, w t) = 0 ∧ ∀ j, (∑ t, w t * x t j) = 0

/-- A dependent set of distinct Boolean points has an affine dependence
    detected by a product of two *distinct* labels. -/
theorem pair_detects (x : T → ι → ℝ)
    (separates : Function.Injective x) (bits : ∀ t j, x t j = 0 ∨ x t j = 1)
    (dep : ∃ w, relation x w ∧ ∃ t, w t ≠ 0) :
    ∃ w, relation x w ∧ ∃ i j, i ≠ j ∧ (∑ t, w t * x t i * x t j) ≠ 0 := by
  classical
  let active (w : T → ℝ) := univ.filter fun t => w t ≠ 0
  let P (n : ℕ) := ∃ w, relation x w ∧ (∃ t, w t ≠ 0) ∧ (active w).card = n
  have ex : ∃ n, P n := by
    obtain ⟨w, hw, ne⟩ := dep
    exact ⟨_, w, hw, ne, rfl⟩
  obtain ⟨w, hw, ⟨a, ha⟩, eq⟩ := Nat.find_spec ex
  obtain ⟨b, hb, hba⟩ : ∃ b, w b ≠ 0 ∧ b ≠ a := by
    by_contra none
    apply ha
    rw [← hw.1]
    symm
    apply sum_eq_single a
    · intro b _ ne
      by_contra h
      exact none ⟨b, h, ne⟩
    · simp
  obtain ⟨i, hi⟩ : ∃ i, x a i ≠ x b i := by
    by_contra h
    apply hba
    apply separates
    funext i
    by_contra ne
    exact h ⟨i, Ne.symm ne⟩
  obtain ⟨u, v, hu, hv, h1, h0⟩ :
      ∃ u v, w u ≠ 0 ∧ w v ≠ 0 ∧ x u i = 1 ∧ x v i = 0 := by
    rcases bits a i with h | h
    · exact ⟨b, a, hb, ha, (bits b i).resolve_left (fun z => hi (h.trans z.symm)), h⟩
    · exact ⟨a, b, ha, hb, h, (bits b i).resolve_right (fun z => hi (h.trans z.symm))⟩
  refine ⟨w, hw, i, ?_⟩
  by_contra none
  let z (t : T) := w t * x t i
  have hz : relation x z := by
    refine ⟨hw.2 i, ?_⟩
    intro j
    by_cases same : i = j
    · subst j
      apply Eq.trans _ (hw.2 i)
      apply sum_congr rfl
      intro t _
      rcases bits t i with h | h <;> simp [z, h]
    · by_contra bad
      exact none ⟨j, same, bad⟩
  have sub : active z ⊂ active w := by
    constructor
    · intro t ht
      refine mem_filter.mpr ⟨mem_univ _, ?_⟩
      intro h
      exact (mem_filter.mp ht).2 (by simp [z, h])
    · intro back
      have e := back (show v ∈ active w from mem_filter.mpr ⟨mem_univ v, hv⟩)
      exact (mem_filter.mp e).2 (by simp [z, h0])
  have small : (active z).card < Nat.find ex := eq ▸ card_lt_card sub
  exact Nat.find_min ex small ⟨z, hz, ⟨u, by simpa [z, h1] using hu⟩, rfl⟩

#print axioms pair_detects


/-- One vector avoids all the prescribed hyperplanes. -/
theorem avoid {K J : Type} [Fintype K] [Fintype J]
    (M : K → J → ℝ) (nz : ∀ s, ∃ j, M s j ≠ 0) :
    ∃ q : J → ℝ, ∀ s, ∑ j, q j * M s j ≠ 0 := by
  classical
  suffices ∀ S : Finset K, ∃ q : J → ℝ, ∀ s ∈ S, ∑ j, q j * M s j ≠ 0 by
    simpa only [mem_univ, forall_true_left] using this univ
  intro S
  induction S using Finset.induction_on with
  | empty => exact ⟨fun _ => 0, by simp⟩
  | @insert s S _ ih =>
    obtain ⟨q, good⟩ := ih
    obtain ⟨p, hp⟩ := nz s
    let bad (r : K) := -(∑ j, q j * M r j) / M r p
    obtain ⟨a, ha⟩ := Infinite.exists_not_mem_finset ((insert s S).image bad)
    refine ⟨fun j => q j + if j = p then a else 0, ?_⟩
    intro r hr eq
    have zero : ∑ j, q j * M r j + a * M r p = 0 := by
      simpa [add_mul, sum_add_distrib, ite_mul] using eq
    by_cases h : M r p = 0
    · have he : r ≠ s := by intro e; exact hp (e ▸ h)
      exact good r ((mem_insert.mp hr).resolve_left he) (by simpa [h] using zero)
    · have root : a = bad r := (eq_div_iff h).mpr (eq_neg_of_add_eq_zero_left
        ((add_comm _ _).trans zero))
      exact ha (mem_image.mpr ⟨r, hr, root.symm⟩)

/-- For any finite list of dependent configurations, the same quadratic
    fails to be affine on each one. Both the slopes and constants may vary. -/
theorem common_lift {K : Type} [Fintype K] [Fintype ι]
    (U : K → Type) [∀ s, Fintype (U s)] (x : ∀ s, U s → ι → ℝ)
    (inj : ∀ s, Function.Injective (x s))
    (bits : ∀ s t j, x s t j = 0 ∨ x s t j = 1)
    (dep : ∀ s, ∃ w, relation (x s) w ∧ ∃ t, w t ≠ 0) :
    ∃ q : ι × ι → ℝ, ∀ s (c : ℝ) (a : ι → ℝ),
      ¬ ∀ t : U s, (∑ p, q p * (x s t p.1 * x s t p.2)) =
        c + ∑ j, a j * x s t j := by
  classical
  let w (s : K) := Classical.choose (pair_detects (x s) (inj s) (bits s) (dep s))
  have hw (s : K) : relation (x s) (w s) ∧
      ∃ i j, i ≠ j ∧ (∑ t, w s t * x s t i * x s t j) ≠ 0 :=
    Classical.choose_spec (pair_detects (x s) (inj s) (bits s) (dep s))
  let M (s : K) (p : ι × ι) := ∑ t, w s t * x s t p.1 * x s t p.2
  have nz (s : K) : ∃ p, M s p ≠ 0 := by
    obtain ⟨i, j, _, ok⟩ := (hw s).2
    exact ⟨(i,j), ok⟩
  obtain ⟨q, hq⟩ := avoid M nz
  refine ⟨q, ?_⟩
  intro s c a eq
  apply hq s
  calc
    _ = ∑ t, w s t * (∑ p, q p * (x s t p.1 * x s t p.2)) := by
      simp only [M, mul_sum]
      rw [sum_comm]
      apply sum_congr rfl
      intro t _
      apply sum_congr rfl
      intro p _
      ac_rfl
    _ = ∑ t, w s t * (c + ∑ j, a j * x s t j) := by simp only [eq]
    _ = (∑ t, w s t) * c + ∑ j, a j * ∑ t, w s t * x s t j := by
      simp only [mul_add, sum_add_distrib, mul_sum, sum_mul]
      congr 1
      rw [sum_comm]
      apply sum_congr rfl
      intro j _
      apply sum_congr rfl
      intro t _
      ac_rfl
    _ = 0 := by simp [(hw s).1.1, (hw s).1.2]

#print axioms avoid
#print axioms common_lift

end DownsetTest
