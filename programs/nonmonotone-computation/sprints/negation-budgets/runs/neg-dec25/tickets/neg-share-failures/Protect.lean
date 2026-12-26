import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Union
import Mathlib.Tactic.Positivity

/-! Last exposure in (7). Select the flag before revealing which unused
vertices are promoted. The set of simultaneous true requirements is paid
once. One vertex per test protects all false requirements. -/
noncomputable section
namespace Protect
open Finset
open scoped Classical
variable {V I Ω : Type*} [Fintype I]

/-- Fixed comparisons must be correct, all specified wins over unused
labels must persist, and all specified losses to them must become true. -/
structure Test (V : Type*) where
  fixedOK : Prop
  wins : Finset V
  losses : Finset V

def passes (c : Test V) (moved : Finset V) : Prop :=
  c.fixedOK ∧ Disjoint c.wins moved ∧ c.losses ⊆ moved

def oneLoss (c : Test V) : Finset V :=
  if h : c.losses.Nonempty then {h.choose} else ∅

theorem cost (c : Test V) : (oneLoss c).card ≤ 1 := by
  unfold oneLoss
  split <;> simp

theorem same (c : Test V) (A D : Finset V)
    (inc : passes c ∅ → c.wins ⊆ D)
    (avoid : Disjoint D A) (safe : Disjoint (oneLoss c) A) :
    passes c A ↔ passes c ∅ := by
  constructor
  · rintro ⟨ok, _, sub⟩
    refine ⟨ok, disjoint_empty_right _, ?_⟩
    intro v hv
    have ne : c.losses.Nonempty := ⟨v,hv⟩
    have mem : ne.choose ∈ oneLoss c := by simp [oneLoss, ne]
    exact False.elim (disjoint_left.mp safe mem (sub ne.choose_spec))
  · intro h
    exact ⟨h.1, avoid.mono_left (inc h), h.2.2.trans (empty_subset _)⟩

variable [DecidableEq V] (c : I → Test V)
def changes (A : Finset V) : Prop :=
  ∃ B ⊆ A, ∃ i, ¬(passes (c i) B ↔ passes (c i) ∅)

theorem critical (D : Finset V)
    (inc : ∀ i, passes (c i) ∅ → (c i).wins ⊆ D) :
    ∃ G : Finset V, G.card ≤ D.card + Fintype.card I ∧
      ∀ A, changes c A → ∃ v ∈ G, v ∈ A := by
  let F := univ.biUnion (fun i => oneLoss (c i))
  have bound : F.card ≤ Fintype.card I := by
    calc
      _ ≤ ∑ i, (oneLoss (c i)).card := card_biUnion_le
      _ ≤ ∑ _i : I, 1 := sum_le_sum fun i _ => cost _
      _ = _ := by simp
  refine ⟨D ∪ F, (card_union_le _ _).trans (Nat.add_le_add_left bound _), ?_⟩
  rintro A ⟨B, sub, i, fail⟩
  by_contra h
  have dis : Disjoint (D ∪ F) B := by
    exact disjoint_left.mpr (fun v hg hb => h ⟨v,hg,sub hb⟩)
  have cov : oneLoss (c i) ⊆ F :=
    fun _ hx => mem_biUnion.mpr ⟨i,mem_univ i,hx⟩
  exact fail (same (c i) B D (inc i) (dis.mono_left subset_union_left)
    (dis.mono_left (cov.trans subset_union_right)))

/-- Any joint distribution on the promoted set works if the indicated
marginal inclusion bound holds. The same estimate protects every submove. -/
theorem probability [Fintype Ω] (D : Finset V)
    (inc : ∀ i, passes (c i) ∅ → (c i).wins ⊆ D)
    (p : Ω → ℝ) (pos : ∀ x, 0 ≤ p x) (A : Ω → Finset V)
    (b : ℝ) (hb : 0 ≤ b)
    (rare : ∀ v, (∑ x, if v ∈ A x then p x else 0) ≤ b) :
    (∑ x, if changes c (A x) then p x else 0) ≤ (D.card + (Fintype.card I : ℝ))*b := by
  obtain ⟨G, bound, hit⟩ := critical c D inc
  calc
    _ ≤ ∑ x, ∑ v ∈ G, if v ∈ A x then p x else (0:ℝ) := by
      refine sum_le_sum ?_
      intro x _
      have hn (v : V) (_ : v ∈ G) : 0 ≤ if v ∈ A x then p x else (0:ℝ) :=
        by split <;> simp [pos]
      split_ifs with h
      · obtain ⟨v, vg, va⟩ := hit _ h
        simpa [va] using single_le_sum hn vg
      · exact sum_nonneg hn
    _ ≤ ∑ _v ∈ G, b := by
      rw [sum_comm]
      exact sum_le_sum fun v _ => rare v
    _ ≤ _ := by
      rw [sum_const, nsmul_eq_mul]
      exact mul_le_mul_of_nonneg_right (by exact_mod_cast bound) hb

#print axioms probability
end Protect
