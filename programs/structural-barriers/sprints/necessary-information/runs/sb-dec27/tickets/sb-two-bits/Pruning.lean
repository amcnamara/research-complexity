import Mathlib.Data.Finset.Card
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! Protection and degree bounds for the two different conflict graphs. -/
namespace Pruning

noncomputable section
variable {I : Type*}

open Classical in
def residual (V A : Finset I) (c : I → I → ℝ) (t : ℝ) : Finset I :=
  V.filter (fun i => ∀ a ∈ A, c a i < t)

def neighbors (V : Finset I) (c : I → I → ℝ) (t : ℝ) (i : I) : Finset I :=
  V.filter (fun j => t ≤ c i j)

def keep (V : Finset I) (c : I → I → ℝ) (b : ℕ) : Finset I :=
  V.filter (fun i => (neighbors V c (24/100) i).card ≤ b)

theorem protect (V A : Finset I) (x y : I → I → ℝ) (b : ℕ) (i : I)
    (hi : i ∈ V)
    (near : ∀ j k, x j k ≤ y j k + 1/100 ∧ y j k ≤ x j k + 1/100)
    (safe : ∀ a ∈ A, x a i < 16/100)
    (stop : (neighbors (residual V A x (20/100)) x (20/100) i).card ≤ b) :
    i ∈ keep (residual V A y (18/100)) y b := by
  classical
  apply Finset.mem_filter.mpr
  constructor
  · apply Finset.mem_filter.mpr
    refine ⟨hi, ?_⟩
    intro a ha
    linarith only [safe a ha, (near a i).2]
  · refine le_trans (Finset.card_le_card ?_) stop
    intro j hj
    obtain ⟨hr, he⟩ := Finset.mem_filter.mp hj
    obtain ⟨hv, hall⟩ := Finset.mem_filter.mp hr
    apply Finset.mem_filter.mpr
    constructor
    · apply Finset.mem_filter.mpr
      refine ⟨hv, ?_⟩
      intro a ha
      linarith only [hall a ha, (near a j).1]
    · linarith only [he, (near i j).2]

theorem opposite (V O : Finset I) (y : I → I → ℝ) (b : ℕ) (i : I)
    (hi : i ∈ keep V y b)
    (sub : O ⊆ keep V y b)
    (conflict : ∀ j ∈ O, 30/100 ≤ y i j) : O.card ≤ b := by
  have h := (Finset.mem_filter.mp hi).2
  refine le_trans (Finset.card_le_card ?_) h
  intro j hj
  apply Finset.mem_filter.mpr
  exact ⟨(Finset.mem_filter.mp (sub hj)).1, by linarith only [conflict j hj]⟩

theorem pair_transfer (s t u v : ℝ)
    (hs : 1/3 ≤ s) (ht : 1/3 ≤ t)
    (hu : s ≤ u + 4/1000 + 2/1000)
    (hv : t ≤ v + 4/1000 + 2/1000) :
    13/40 < u ∧ 13/40 < v := by
  constructor <;> linarith

#print axioms protect
#print axioms opposite
#print axioms pair_transfer
end
end Pruning
