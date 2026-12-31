import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Fintype.Prod
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.Group.Units.Equiv
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! Deterministic and moment steps for pairs.md. -/

namespace ReplacementPairs

open Finset

section Masks

variable {ι : Type} [DecidableEq ι]

/-- The second component is an edge between the fixed sides. The allowed
    edge family is arbitrary. The first component is the erasure mask. -/
def missed (T B : Finset ι) (edge ok : Finset ι → Prop) (p : Finset ι × Finset ι) : Prop :=
  p.1 ⊆ T ∧ p.2 ⊆ T ∧ edge p.2 ∧ Disjoint p.2 (B ∪ p.1) ∧
    ∀ C ⊆ B ∪ p.1, ¬ok (C ∪ p.2)

def forbidden (T B : Finset ι) (edge ok : Finset ι → Prop) (p : Finset ι × Finset ι) : Prop :=
  p.1 ⊆ T ∧ p.2 ⊆ p.1 ∧ edge p.2 ∧
    (∃ C ⊆ T, ok C ∧ C \ p.1 = B \ p.1) ∧
    ∀ C ⊆ T, ok C → C \ p.1 = B \ p.1 → ¬p.2 ⊆ C

def hide (p : Finset ι × Finset ι) : Finset ι × Finset ι := (p.1 ∪ p.2, p.2)

theorem forbid {T B : Finset ι} {edge ok : Finset ι → Prop}
    (hB : B ⊆ T) (hb : ok B) {p : Finset ι × Finset ι} (hp : missed T B edge ok p) :
    forbidden T B edge ok (hide p) := by
  rcases p with ⟨H, e⟩
  rcases hp with ⟨hH, he, he', _, hmiss⟩
  refine ⟨union_subset hH he, subset_union_right, he', ⟨B, hB, hb, rfl⟩, ?_⟩
  change ∀ C ⊆ T, ok C → C \ (H ∪ e) = B \ (H ∪ e) → ¬e ⊆ C
  intro C _ hc heq hsub
  have sub : C \ e ⊆ B ∪ H := by
    intro j hj
    obtain ⟨hmem, hne⟩ := mem_sdiff.mp hj
    by_cases hjH : j ∈ H
    · exact mem_union_right _ hjH
    · have hjC : j ∈ C \ (H ∪ e) := mem_sdiff.mpr
        ⟨hmem, fun h => (mem_union.mp h).elim hjH hne⟩
      rw [heq] at hjC
      exact mem_union_left _ (mem_sdiff.mp hjC).1
  apply hmiss (C \ e) sub
  rwa [sdiff_union_of_subset hsub]

theorem unhide {T B : Finset ι} {edge ok : Finset ι → Prop}
    {p : Finset ι × Finset ι} (hp : missed T B edge ok p) :
    ((hide p).1 \ (hide p).2, (hide p).2) = p := by
  have h : Disjoint p.2 (B ∪ p.1) := hp.2.2.2.1
  have eq : (p.1 ∪ p.2) \ p.2 = p.1 := by
    ext i
    rw [mem_sdiff, mem_union]
    exact ⟨fun hi => hi.1.resolve_right hi.2,
      fun hi => ⟨Or.inl hi, fun he => disjoint_left.mp h he (mem_union_right _ hi)⟩⟩
  simp only [hide, eq, Prod.mk.eta]

open scoped Classical in
theorem count [Fintype ι] {T B : Finset ι} {edge ok : Finset ι → Prop}
    (hB : B ⊆ T) (hb : ok B) :
    (univ.filter (missed T B edge ok)).card ≤ (univ.filter (forbidden T B edge ok)).card := by
  apply card_le_card_of_injOn hide
  · intro p hp
    exact mem_filter.mpr ⟨mem_univ _, forbid hB hb (mem_filter.mp hp).2⟩
  · intro p hp q hq heq
    have ep := unhide (mem_filter.mp hp).2
    have eq := unhide (mem_filter.mp hq).2
    rw [heq] at ep
    exact ep.symm.trans eq

end Masks

/-- A cyclic family of matchings already suffices for both uses in the proof. -/
theorem matchings {ι : Type} [Fintype ι] [AddGroup ι] (f : ι → ι → ℝ) :
    ∑ t, ∑ i, f i (i + t) = ∑ i, ∑ j, f i j := by
  rw [sum_comm]
  exact sum_congr rfl fun i _ => Equiv.sum_comp (Equiv.addLeft i) (f i)

/-- The charged multiplier on a tested zero belongs to [1,2].
    The reciprocal is charged on a one. -/
theorem step (u : ℝ) (h₁ : 1 ≤ u) (h₂ : u ≤ 2) : (u + 2 / u) / 3 ≤ 1 := by
  have h : 2 / u ≤ 3 - u := by
    apply (div_le_iff₀ (by linarith : 0 < u)).mpr
    nlinarith [mul_nonneg (sub_nonneg.mpr h₁) (sub_nonneg.mpr h₂)]
  linarith

/-- Arbitrary previsible choices may vary between the two continuations. -/
inductive ChargeTree
| stop
| branch (u : ℝ) (lo : 1 ≤ u) (hi : u ≤ 2) (zero one : ChargeTree)

noncomputable def moment : ChargeTree → ℝ
| .stop => 1
| .branch u _ _ l r => (u * moment l + 2 / u * moment r) / 3

theorem charge (t : ChargeTree) : moment t ≤ 1 := by
  induction t with
  | stop => simp [moment]
  | branch u lo hi l r hl hr =>
    rw [moment]
    have u0 : 0 ≤ u := by linarith
    have a := mul_le_mul_of_nonneg_left hl u0
    have b := mul_le_mul_of_nonneg_left hr (div_nonneg (by norm_num : (0 : ℝ) ≤ 2) u0)
    linarith [step u lo hi]

/-- Abstract the matching prediction, left and right exposures and erasure
    estimates in (3) through (7). All inputs here are conditional means.
    The parameters c and t are the two logarithmic coefficients. -/
theorem combine (m q d F M D Z c t : ℝ) (hz : 0 ≤ Z)
    (hc : 1/288 ≤ c) (ht : 1/2 ≤ t)
    (predict : c*m^2 - m*q ≤ F+M) (left : D ≤ d + m*q) (right : F ≤ D + m*q)
    (toggle : M ≤ Z) (matching : t*Z ≤ m*q) :
    m^2/288 ≤ d + 5*m*q := by
  linarith [mul_le_mul_of_nonneg_right hc (sq_nonneg m),
    mul_le_mul_of_nonneg_right ht hz]

#print axioms count
#print axioms matchings
#print axioms charge
#print axioms combine

end ReplacementPairs
