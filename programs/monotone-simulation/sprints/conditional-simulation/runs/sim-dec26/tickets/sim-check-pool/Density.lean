import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- The density is chosen for the whole law. A draw below includes the
   circuit and an independently completed pool graph, before conditioning. -/
namespace PoolDensity
open Finset

variable {E : Type} [DecidableEq E]

-- Support is defined by existence of a pivotal completion, not by
-- a change at just the given assignment x.
open Classical in
noncomputable def relevant (g : Finset E → Bool) (x U : Finset E) : Finset E :=
  U.filter fun e => ∃ y : Finset E, y \ U = x \ U ∧ g (insert e y) ≠ g (y.erase e)

theorem addDead (g : Finset E → Bool) (x U y D : Finset E)
    (same : y \ U = x \ U) (sub : D ⊆ U) (dead : ∀ e ∈ D, e ∉ relevant g x U) :
    g (y ∪ D) = g y := by
  classical
  induction D using Finset.induction_on with
  | empty => simp
  | @insert e D fresh ih =>
    have eu : e ∈ U := sub (mem_insert_self _ _)
    have small : D ⊆ U := (subset_insert _ _).trans sub
    have off : (y ∪ D) \ U = x \ U := by
      rw [← same]
      ext f
      simp only [mem_sdiff, mem_union]
      by_cases h : f ∈ D
      · simp [small h]
      · simp [h]
    have eq : g (insert e (y ∪ D)) = g ((y ∪ D).erase e) := by
      by_contra ne
      exact dead e (mem_insert_self _ _) (mem_filter.mpr ⟨eu, y ∪ D, off, ne⟩)
    have old := ih small (fun i hi => dead i (mem_insert_of_mem hi))
    rw [union_insert]
    by_cases h : e ∈ y ∪ D
    · rwa [insert_eq_of_mem h]
    · rwa [eq, erase_eq_of_not_mem h]

-- A singleton support forces a pivot at *every* completion.
theorem singleton (g : Finset E → Bool) (x U : Finset E) (e : E)
    (one : relevant g x U = {e}) :
    e ∈ U ∧ g (insert e x) ≠ g (x.erase e) := by
  classical
  have he : e ∈ relevant g x U := one.symm ▸ mem_singleton_self e
  obtain ⟨eu, y, same, change⟩ := mem_filter.mp he
  let B := x \ U
  have clean (w : Finset E) (hw : w \ U = B) :
      g (insert e w) = g (insert e B) ∧ g (w.erase e) = g B := by
    let D := (w ∩ U).erase e
    have sub : D ⊆ U := (erase_subset _ _).trans inter_subset_right
    have dead (i) (hi : i ∈ D) : i ∉ relevant g x U := by
      rw [one, mem_singleton]
      exact (mem_erase.mp hi).1
    have bits : B ∪ D = w.erase e := by
      rw [← hw]
      ext i
      by_cases ie : i = e
      · subst i
        simp [D, eu]
      · simp only [D, mem_union, mem_sdiff, mem_erase, mem_inter]
        tauto
    constructor
    · have off : insert e B \ U = x \ U := by
        rw [insert_sdiff_of_mem B eu]
        exact sdiff_eq_self_of_disjoint sdiff_disjoint
      have z := addDead g x U (insert e B) D off sub dead
      have eq : insert e (w.erase e) = insert e w := by
        ext i
        simp only [mem_insert, mem_erase]
        tauto
      rwa [insert_union, bits, eq] at z
    · have z := addDead g x U B D (sdiff_eq_self_of_disjoint sdiff_disjoint) sub dead
      rwa [bits] at z
  obtain ⟨h₁, h₂⟩ := clean x rfl
  obtain ⟨h₃, h₄⟩ := clean y same
  rw [h₁, h₂]
  rw [h₃, h₄] at change
  exact ⟨eu, change⟩

variable [Fintype E]

def pivots (g : Finset E → Bool) (x : Finset E) :=
  univ.filter fun e => g (insert e x) ≠ g (x.erase e)

-- Inclusion of a fixed edge has probability at most rho. The live set
-- can be a random induced clique of edge positions.
theorem liveCharge (g : Finset E → Bool) (x : Finset E)
    (sets : Finset (Finset E)) (law : Finset E → ℝ) (nn : ∀ U, 0 ≤ law U)
    (rho : ℝ) (cover : ∀ e, (∑ U ∈ sets, if e ∈ U then law U else 0) ≤ rho) :
    (∑ U ∈ sets, if (relevant g x U).card = 1 then law U else 0) ≤
      rho * (pivots g x).card := by
  calc
    _ ≤ ∑ U ∈ sets, ∑ e ∈ pivots g x, if e ∈ U then law U else 0 := by
      refine sum_le_sum fun U _ => ?_
      have pos (e : E) (_ : e ∈ pivots g x) : 0 ≤ if e ∈ U then law U else 0 := by
        split
        · exact nn U
        · exact le_rfl
      split
      next h =>
        obtain ⟨e, one⟩ := card_eq_one.mp h
        obtain ⟨eu, ep⟩ := singleton g x U e one
        have inP : e ∈ pivots g x := mem_filter.mpr ⟨mem_univ _, ep⟩
        simpa only [if_pos eu] using single_le_sum pos inP
      next => exact sum_nonneg pos
    _ ≤ _ := by
      rw [sum_comm]
      calc
        _ ≤ ∑ _ ∈ pivots g x, rho := sum_le_sum fun e _ => cover e
        _ = _ := by rw [sum_const, nsmul_eq_mul, mul_comm]

-- The derivative contract is the finite Margulis-Russo identity for the
-- mean over all draws. It is the only analytic input about the guards.
theorem chooseDensity {I : Type} (draws : Finset I)
    (guard : I → Finset E → Bool) (word : I → Finset E) (mass : ℝ → I → ℝ)
    (massNN : ∀ p ∈ Set.Ioo (1/8 : ℝ) (1/4), ∀ i, 0 ≤ mass p i)
    (sets : Finset (Finset E)) (law : Finset E → ℝ) (nn : ∀ U, 0 ≤ law U)
    (rho : ℝ) (r0 : 0 ≤ rho)
    (cover : ∀ e, (∑ U ∈ sets, if e ∈ U then law U else 0) ≤ rho)
    (F : ℝ → ℝ) (hF : F (1/4) - F (1/8) ≤ 1)
    (cont : ContinuousOn F (Set.Icc (1/8) (1/4)))
    (der : ∀ p ∈ Set.Ioo (1/8) (1/4),
      HasDerivAt F (∑ i ∈ draws, mass p i * (pivots (guard i) (word i)).card) p) :
    ∃ p ∈ Set.Ioo (1/8 : ℝ) (1/4),
      (∑ i ∈ draws, mass p i * ∑ U ∈ sets,
        if (relevant (guard i) (word i) U).card = 1 then law U else 0) ≤ rho * 8 := by
  obtain ⟨p, hp, eq⟩ := exists_hasDerivAt_eq_slope F
    (fun p => ∑ i ∈ draws, mass p i * (pivots (guard i) (word i)).card)
    (by norm_num) cont der
  refine ⟨p, hp, ?_⟩
  calc
    _ ≤ rho * (∑ i ∈ draws, mass p i * (pivots (guard i) (word i)).card) := by
      rw [mul_sum]
      refine sum_le_sum fun i _ => ?_
      rw [mul_left_comm rho]
      exact mul_le_mul_of_nonneg_left (liveCharge _ _ _ law nn rho cover) (massNN p hp i)
    _ ≤ _ := by
      refine mul_le_mul_of_nonneg_left ?_ r0
      rw [eq, div_le_iff₀ (by norm_num : (0:ℝ) < 1/4-1/8)]
      linarith

#print axioms singleton
#print axioms liveCharge
#print axioms chooseDensity
end PoolDensity
