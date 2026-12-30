import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixedPrice
open Module

variable {V : Type*} [AddCommGroup V] [Module ℝ V] [FiniteDimensional ℝ V]

/-- A tree of subspaces, with one physical block or a merged group per leaf. -/
inductive CostTree (W : Type*) [AddCommGroup W] [Module ℝ W] where
  | leaf (s : Submodule ℝ W)
  | fork (a b : CostTree W)

def whole : CostTree V → Submodule ℝ V
  | .leaf s => s
  | .fork a b => whole a ⊔ whole b

noncomputable def leaves : CostTree V → ℕ
  | .leaf s => finrank ℝ s
  | .fork a b => leaves a + leaves b

noncomputable def collisions : CostTree V → ℕ
  | .leaf _ => 0
  | .fork a b => collisions a + collisions b + finrank ℝ ↥(whole a ⊓ whole b)

/-- The sum of all sibling intersection charges plus the pivot charge. -/
theorem price (t : CostTree V) :
    collisions t + finrank ℝ (whole t) = leaves t := by
  induction t with
  | leaf s => simp [whole, collisions, leaves]
  | fork a b ha hb =>
    simp only [whole, collisions, leaves, ← ha, ← hb]
    have h := (whole a).finrank_sup_add_finrank_inf_eq (whole b)
    omega

omit [FiniteDimensional ℝ V] in
/-- Two participating spaces contained in separate branches. -/
theorem split {a b : CostTree V} {s t : Submodule ℝ V}
    (hs : s ≤ whole a) (ht : t ≤ whole b) :
    s ⊓ t ≤ whole a ⊓ whole b :=
  inf_le_inf hs ht

/-- If the normalized scalar shifts by d, the two closed argument
    intervals overlap. The width is supplied by the pivot. -/
theorem overlap {lo hi d : ℝ} (hw : 1 ≤ hi-lo) (hd : |d| ≤ 1) :
    ∃ x, lo ≤ x ∧ x ≤ hi ∧ lo ≤ x-d ∧ x-d ≤ hi := by
  obtain ⟨h1,h2⟩ := abs_le.mp hd
  rcases le_total 0 d with h|h
  · exact ⟨lo+d, by linarith, by linarith, by linarith, by linarith⟩
  · exact ⟨lo, le_rfl, by linarith, by linarith, by linarith⟩

/-- Equality forced between common exposed endpoints. -/
theorem contact {a b x y t u v : ℝ} (ht : 0 ≤ t) (ht' : t ≤ 1)
    (hA : a ≤ u) (hB : b ≤ v) (hcommon : (1-t)*u + t*v = y)
    (hb : x ≤ (1-t)*a+t*b) (hl : y ≤ x) : x = y := by
  have ha := mul_le_mul_of_nonneg_left hA (sub_nonneg.mpr ht')
  have hd := mul_le_mul_of_nonneg_left hB ht
  linarith

omit [FiniteDimensional ℝ V] in
/-- At a common argument, changes from two different background
    points have the same table derivative modulo the charged span. -/
theorem matchSlope (S : Submodule ℝ V) {a b c : V}
    (ha : a-c ∈ S) (hb : b-c ∈ S) : a-b ∈ S := by
  simpa using S.sub_mem ha hb

#print axioms price
#print axioms split
#print axioms overlap
#print axioms contact
#print axioms matchSlope
end MixedPrice
