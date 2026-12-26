import Mathlib.Algebra.BigOperators.Field
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Data.Finset.Max
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! Signed measures on finite input sets and their products. -/
noncomputable section
namespace Mixed
open Finset

variable {X Y : Type*} [Fintype X] [DecidableEq X] [Fintype Y] [DecidableEq Y]

def mass {Z : Type*} (u : Z → ℝ) (s : Finset Z) := ∑ i ∈ s, u i

def good (u : X → ℝ) (A C : Finset (Finset X)) (b : ℝ) : Prop :=
  mass u univ = 1 ∧ (∀ s ∈ A, |mass u s| ≤ 1) ∧ (∀ s ∈ C, |mass u s| ≤ b)

/-- Restriction to a maximizing ordinary cube. Only the closure assumptions
    and the two-sided column bounds enter. -/
theorem normalize (u : X → ℝ) (A C : Finset (Finset X)) (whole : univ ∈ A)
    (ca : ∀ s ∈ A, ∀ t ∈ A, s ∩ t ∈ A)
    (cc : ∀ s ∈ C, ∀ t ∈ A, s ∩ t ∈ C)
    (hu : 0 < mass u univ) (hb : ∀ s ∈ C, |mass u s| ≤ 1) :
    ∃ v : X → ℝ, good v A C (mass u univ)⁻¹ ∧ (∀ x, u x = 0 → v x = 0) := by
  obtain ⟨t, ht, hmax⟩ := exists_max_image A (fun s => |mass u s|) ⟨univ, whole⟩
  have hm : mass u univ ≤ |mass u t| := (le_abs_self _).trans (hmax univ whole)
  have hp := hu.trans_le hm
  let v := fun x => if x ∈ t then u x / mass u t else 0
  have restrict (s : Finset X) : mass v s = mass u (s ∩ t) / mass u t := by
    unfold mass v
    rw [← sum_filter, ← sum_div]
    have ez : s.filter (fun x => x ∈ t) = s ∩ t := by ext x; simp
    rw [ez]
    rfl
  refine ⟨v, ⟨?_, ?_, ?_⟩, ?_⟩
  · rw [restrict, univ_inter, div_self (abs_pos.mp hp)]
  · intro s hs
    rw [restrict, abs_div, div_le_iff₀ hp, one_mul]
    exact hmax _ (ca s hs t ht)
  · intro s hs
    rw [restrict, abs_div, ← one_div]
    exact div_le_div₀ zero_le_one (hb _ (cc s hs t ht)) hu hm
  · intro x hx
    simp [v, hx]

def tensor (u : X → ℝ) (v : Y → ℝ) (xy : X × Y) := u xy.1 * v xy.2

omit [Fintype X] [Fintype Y] [DecidableEq X] [DecidableEq Y] in
lemma factor (u : X → ℝ) (v : Y → ℝ) (s : Finset X) (t : Finset Y) :
    mass (tensor u v) (s ×ˢ t) = mass u s * mass v t := by
  simp only [mass, tensor, sum_product, sum_mul, mul_sum]
  exact sum_comm

omit [DecidableEq X] [DecidableEq Y] in
/-- Source on either side, ordinary cube on the other side. -/
theorem combine {u : X → ℝ} {v : Y → ℝ} {b c : ℝ}
    {A C : Finset (Finset X)} {B D : Finset (Finset Y)}
    (hu : good u A C b) (hv : good v B D c) :
    mass (tensor u v) univ = 1 ∧
    ∀ (s : Finset X) (t : Finset Y), (s ∈ C ∧ t ∈ B) ∨ (s ∈ A ∧ t ∈ D) →
      |mass (tensor u v) (s ×ˢ t)| ≤ max b c := by
  constructor
  · have heq : (univ : Finset (X × Y)) = univ ×ˢ univ := by ext xy; simp
    rw [heq, factor, hu.1, hv.1, one_mul]
  · intro s t h
    rw [factor, abs_mul]
    rcases h with ⟨hs, ht⟩ | ⟨hs, ht⟩
    · apply le_trans _ (le_max_left _ _)
      exact (mul_le_of_le_one_right (abs_nonneg _) (hv.2.1 t ht)).trans (hu.2.2 s hs)
    · apply le_trans _ (le_max_right _ _)
      exact (mul_le_of_le_one_left (abs_nonneg _) (hu.2.1 s hs)).trans (hv.2.2 t ht)

#print axioms normalize
#print axioms combine
end Mixed
