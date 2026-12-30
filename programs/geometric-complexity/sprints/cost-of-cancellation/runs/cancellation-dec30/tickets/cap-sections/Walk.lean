import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Defs
import Mathlib.LinearAlgebra.Dimension.Constructions

/-!
The occurrences of a walk are separate indices, even on repeated visits.
The edge vector is that of the section. A Boolean records strict positivity.
The geometric argument establishing the local slope hypotheses is in cycles.md.
-/

namespace CapSections

open Function Submodule Module

variable {J V : Type} [AddCommGroup V] [Module ℝ V]

structure Walk (J V : Type) [AddCommGroup V] [Module ℝ V] where
  next : J → J
  cyclic : ∀ e f, ∃ n : ℕ, next^[n] e = f
  edge : J → V
  bit : J → ℕ → Bool
  slope : J → ℕ → V
  first : J → ℕ
  flip : ∀ e, bit e (first e) ≠ bit (next e) (first e)
  fixedBit : ∀ e i, i < first e → bit e i = bit (next e) i
  fixedSlope : ∀ e i, i ≤ first e → slope e i = slope (next e) i
  continuous : ∀ e i, ∃ a : ℝ, slope (next e) i - slope e i = a • edge e
  vanishes : ∀ e i, bit e i ≠ bit (next e) i → ∃ a : ℝ, slope e i = a • edge e
  normal : ∀ e, ∃ a : ℝ, edge e = a • slope e (first e)

namespace Walk

variable (w : Walk J V)

def color (e : J) : Bool := w.bit e (w.first e)

theorem propagate (p : J → Prop) (h : ∀ e, p e → p (w.next e)) (e f : J) (he : p e) :
    p f := by
  obtain ⟨n, rfl⟩ := w.cyclic e f
  induction n with
  | zero => exact he
  | succ n ih =>
    rw [iterate_succ_apply']
    exact h _ ih

theorem opposite (e : J) :
    ∃ f, w.bit f (w.first e) ≠ w.color e ∧ w.bit (w.next f) (w.first e) = w.color e := by
  by_contra h
  have keep : ∀ f, w.bit f (w.first e) ≠ w.color e →
      w.bit (w.next f) (w.first e) ≠ w.color e :=
    fun f hf ht => h ⟨f, hf, ht⟩
  exact w.propagate _ keep (w.next e) e (Ne.symm (w.flip e)) rfl

theorem slopeMod (U : Submodule ℝ V) (i : ℕ) (hearly : ∀ e, w.first e < i → w.edge e ∈ U)
    (e f : J) : w.slope f i - w.slope e i ∈ U := by
  apply w.propagate (fun j => w.slope j i - w.slope e i ∈ U) _ e f
  · simp
  intro j hj
  by_cases h : w.first j < i
  · obtain ⟨a, ha⟩ := w.continuous j i
    have hh := U.smul_mem a (hearly j h)
    rw [← ha] at hh
    simpa only [sub_add_sub_cancel] using U.add_mem hh hj
  · rwa [← w.fixedSlope j i (le_of_not_gt h)]

/-- At the first index escaping any subspace, an opposite occurrence of
the same first index escapes, with proportional images modulo the subspace. -/
theorem mate (U : Submodule ℝ V) (e : J) (he : w.edge e ∉ U)
    (h : ∀ j, w.first j < w.first e → w.edge j ∈ U) :
    ∃ f, w.first f = w.first e ∧ w.color f ≠ w.color e ∧ w.edge f ∉ U ∧
      ∃ a : ℝ, w.edge e - a • w.edge f ∈ U := by
  obtain ⟨f, hf, hf'⟩ := w.opposite e
  have dif : w.bit f (w.first e) ≠ w.bit (w.next f) (w.first e) := by
    rwa [hf']
  have le : w.first f ≤ w.first e := le_of_not_gt fun gt => dif (w.fixedBit f _ gt)
  obtain ⟨a, ha⟩ := w.normal e
  obtain ⟨b, hb⟩ := w.vanishes f _ dif
  have rel : w.edge e - (a * b) • w.edge f ∈ U := by
    rw [ha, mul_smul, ← hb, ← smul_sub]
    exact U.smul_mem a (w.slopeMod U _ h f e)
  have outside : w.edge f ∉ U := by
    intro hin
    exact he (by simpa using U.add_mem rel (U.smul_mem (a * b) hin))
  have eq : w.first f = w.first e := le_antisymm le (le_of_not_gt fun ht => outside (h f ht))
  refine ⟨f, eq, ?_, outside, a * b, rel⟩
  exact (show w.bit f (w.first f) ≠ w.color e by rwa [eq])

/-- Each direction of the first flip suffices to span the whole walk. -/
theorem spans (U : Submodule ℝ V) (c : Bool)
    (hc : ∀ e, w.color e = c → w.edge e ∈ U) (e : J) : w.edge e ∈ U := by
  suffices ∀ n j, w.first j = n → w.edge j ∈ U from this _ e rfl
  intro n
  induction n using Nat.strong_induction_on with
  | h n ih =>
    intro j hj
    by_contra out
    obtain ⟨f, _, hne, hf, _⟩ := w.mate U j out fun l hl =>
      ih _ (hl.trans_eq hj) l rfl
    have h₁ : w.color j ≠ c := fun t => out (hc j t)
    have h₂ : w.color f ≠ c := fun t => hf (hc f t)
    cases h₃ : w.color j <;> cases h₄ : w.color f <;> cases c <;>
      simp_all only [Bool.false_eq_true, Bool.true_eq_false, ne_eq, not_true_eq_false]

variable [Fintype J]

theorem rankColor (p : J → Prop) [DecidablePred p] (c : Bool)
    (hp : ∀ e, w.color e = c → p e) :
    finrank ℝ (span ℝ (Set.range w.edge)) ≤ Fintype.card {e // p e} := by
  let d : {e // p e} → V := fun e => w.edge e.val
  let U := span ℝ (Set.range d)
  have sub : span ℝ (Set.range w.edge) ≤ U := by
    apply span_le.mpr
    rintro _ ⟨e, rfl⟩
    apply w.spans U c _ e
    exact fun j hj => subset_span (Set.mem_range_self (f := d) ⟨j, hp j hj⟩)
  haveI : FiniteDimensional ℝ U := FiniteDimensional.span_of_finite ℝ (Set.finite_range d)
  exact (Submodule.finrank_mono sub).trans (finrank_range_le_card (R := ℝ) d)

theorem twiceRank :
    2 * finrank ℝ (span ℝ (Set.range w.edge)) ≤ Fintype.card J := by
  let p := fun j => w.color j = true
  have h₁ := w.rankColor p true fun _ h => h
  have h₂ := w.rankColor (fun j => ¬p j) false (by
    intro j hj
    simp [p, hj])
  rw [Fintype.card_subtype_compl p] at h₂
  omega

end Walk

#print axioms Walk.mate
#print axioms Walk.spans
#print axioms Walk.twiceRank

end CapSections
