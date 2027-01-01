import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace MixtureCommon

open Finset Module
variable {ι : Type*} (c : Set ι → ℝ)

/-- A symmetric submodular function is posimodular. -/
theorem differences (sym : ∀ x, c xᶜ = c x)
    (sub : ∀ x y, c (x ∩ y) + c (x ∪ y) ≤ c x + c y) (x y : Set ι) :
    c (x \ y) + c (y \ x) ≤ c x + c y := by
  have h := sub x yᶜ
  have e : (x ∪ yᶜ)ᶜ = y \ x := by
    ext i
    simp [Set.mem_diff, and_comm]
  rw [sym y, ← sym (x ∪ yᶜ), e] at h
  exact h

/-- Inserting a new cut can clip a disjoint family at a cost paid only once. -/
theorem clip (pos : ∀ x y, c (x \ y) + c (y \ x) ≤ c x + c y)
    (nonneg : ∀ x, 0 ≤ c x) (F : Finset (Set ι))
    (hd : ∀ x ∈ F, ∀ y ∈ F, x ≠ y → Disjoint x y) (s : Set ι) :
    ∑ x ∈ F, c (x \ s) ≤ ∑ x ∈ F, c x + c s := by
  classical
  induction F using Finset.induction_on generalizing s with
  | empty => simpa using nonneg s
  | @insert x F h ih =>
    have hx : ∀ y ∈ F, Disjoint x y := by
      intro y hy
      exact hd x (by simp) y (by simp [hy]) (by rintro rfl; contradiction)
    have hf : ∀ u ∈ F, ∀ v ∈ F, u ≠ v → Disjoint u v := by
      intro u hu v hv
      exact hd u (by simp [hu]) v (by simp [hv])
    have e : ∑ y ∈ F, c (y \ s) = ∑ y ∈ F, c (y \ (s \ x)) := by
      apply sum_congr rfl
      intro y hy
      congr 1
      ext i
      simp only [Set.mem_diff]
      exact and_congr_right (fun hi => by simp [Set.disjoint_left.mp (hx y hy).symm hi])
    rw [sum_insert h, sum_insert h, e]
    linarith [ih hf (s \ x), pos x s]

theorem penalty (pos : ∀ x y, c (x \ y) + c (y \ x) ≤ c x + c y)
    (nonneg : ∀ x, 0 ≤ c x) (F : Finset (Set ι))
    (hd : ∀ x ∈ F, ∀ y ∈ F, x ≠ y → Disjoint x y) (s : Set ι)
    (reward : ℝ)
    (opt : ∑ x ∈ F, c x + reward ≤ ∑ x ∈ F, c (x \ s) + c s) :
    reward ≤ 2 * c s := by
  linarith [clip c pos nonneg F hd s]

section
variable {k V : Type*} [Field k] [AddCommGroup V] [Module k V] [FiniteDimensional k V]

/-- Two tests on the very same physical subspace X. -/
theorem payment (X B D : Submodule k V) (r missing : ℕ)
    (hb : finrank k X ≤ finrank k (X ⊓ B : Submodule k V) + r)
    (hd : finrank k (X ⊓ D : Submodule k V) + missing ≤ finrank k X) :
    finrank k (B ⊓ D : Submodule k V) + missing ≤ finrank k B + r := by
  have h := Submodule.finrank_sup_add_finrank_inf_eq (X ⊓ B : Submodule k V) (B ⊓ D)
  have h₁ := Submodule.finrank_mono
    (show (X ⊓ B) ⊔ (B ⊓ D) ≤ B from sup_le inf_le_right inf_le_left)
  have h₂ := Submodule.finrank_mono
    (show (X ⊓ B) ⊓ (B ⊓ D) ≤ X ⊓ D from
      le_inf (inf_le_left.trans inf_le_left) (inf_le_right.trans inf_le_right))
  omega

/-- Passing to a support restriction cannot increase the cut charge. -/
theorem cut_bound (L A B Y : Submodule k V) (h : Y ≤ L)
    (hs : Y ⊓ (A ⊔ B) ≤ (Y ⊓ A) ⊔ (Y ⊓ B))
    (ha : A ≤ L) (hb : B ≤ L) :
    finrank k Y + finrank k (A ⊔ B : Submodule k V) ≤
      finrank k L + finrank k ((Y ⊓ A) ⊔ (Y ⊓ B) : Submodule k V) := by
  have hu := Submodule.finrank_mono (sup_le h (sup_le ha hb))
  have hi := Submodule.finrank_mono hs
  have hdim := Submodule.finrank_sup_add_finrank_inf_eq Y (A ⊔ B)
  omega
end

#print axioms differences
#print axioms clip
#print axioms penalty
#print axioms payment
#print axioms cut_bound
end MixtureCommon
