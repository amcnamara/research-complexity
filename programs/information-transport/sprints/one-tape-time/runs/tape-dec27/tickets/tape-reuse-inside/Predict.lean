import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace Inside
open Finset
abbrev Word (k : ℕ) := Fin k → Bool
variable {k : ℕ}

def Causal (f : Word k → Word k) : Prop :=
  ∀ b c i, (∀ j, j < i → b j = c j) → f b i = f c i

def errors (f : Word k → Word k) (b : Word k) :=
  univ.filter fun i => b i ≠ f b i

/-- Knowing all the error locations suffices, even if past true
    selectors affect each prediction. -/
theorem decode {f : Word k → Word k} (h : Causal f) :
    Function.Injective (errors f) := by
  intro b c eq
  funext i
  induction i using WellFoundedLT.induction with
  | ind i ih =>
    have e := h b c i ih
    have m : i ∈ errors f b ↔ i ∈ errors f c := by rw [eq]
    simp only [errors, mem_filter, mem_univ, true_and, e] at m
    cases xb : b i <;> cases xc : c i <;> cases xf : f c i <;>
      simp [xb, xc, xf] at m ⊢

/-- Apply to the conditional weights at any fixed preparation, data
    and independent source of random draws. -/
theorem weighted {f : Word k → Word k} (h : Causal f) (r : ℕ)
    (p : Word k → ℝ) (cap : ℝ) (pos : 0 ≤ cap) (bound : ∀ b, p b ≤ cap) :
    (∑ b ∈ univ.filter (fun b => (errors f b).card ≤ r), p b) ≤
      (↑(∑ j ∈ range (r+1), Nat.choose k j) : ℝ) * cap := by
  let s := univ.filter (fun b => (errors f b).card ≤ r)
  let m := (range (r+1)).biUnion fun j => powersetCard j (univ : Finset (Fin k))
  have small : s.image (errors f) ⊆ m := by
    intro u hu
    obtain ⟨b, hb, rfl⟩ := mem_image.mp hu
    exact mem_biUnion.mpr ⟨(errors f b).card,
      mem_range.mpr (Nat.lt_succ_of_le (mem_filter.mp hb).2),
      mem_powersetCard.mpr ⟨subset_univ _, rfl⟩⟩
  have vol : s.card ≤ ∑ j ∈ range (r+1), Nat.choose k j := by
    rw [← card_image_of_injective s (decode h)]
    apply (card_le_card small).trans
    unfold m
    refine card_biUnion_le.trans ?_
    simp [card_powersetCard]
  refine (sum_le_card_nsmul s p cap (fun b _ => bound b)).trans ?_
  rw [nsmul_eq_mul]
  exact mul_le_mul_of_nonneg_right (Nat.cast_le.mpr vol) pos

noncomputable def cheaper (u : Fin k → Bool → ℝ) : Word k :=
  fun i => decide (u i true < u i false)

/-- The common unit is a work displacement. Q = δ p W.
    The u entries count long arcs and t counts split targets, all
    multiplied by W. m is internal movement without scaling. -/
theorem charge (Q : ℝ) (b : Word k)
    (u : Fin k → Bool → ℝ) (t m : Fin k → ℝ)
    (tn : ∀ i, 0 ≤ t i) (mn : ∀ i, 0 ≤ m i)
    (bill : ∀ i, Q ≤ t i ∨
      (48*Q ≤ 24*Q + u i false + u i true + 4*m i ∧ u i (b i) ≤ 2*t i)) :
    (↑(univ.filter fun i => b i ≠ cheaper u i).card : ℝ) * Q ≤
      (∑ i, t i) + ∑ i, m i := by
  have each (i : Fin k) :
      (if b i ≠ cheaper u i then Q else 0) ≤ t i + m i := by
    split
    · rename_i ne
      rcases bill i with h | ⟨many, goal⟩
      · linarith [mn i]
      · have wrong : u i false + u i true ≤ 2*u i (b i) := by
          unfold cheaper at ne
          cases eq : b i <;> simp [eq] at ne ⊢ <;> linarith
        linarith [mn i, tn i]
    · exact add_nonneg (tn i) (mn i)
  have total := sum_le_sum (s := univ) (fun i _ => each i)
  rwa [← sum_filter, sum_const, nsmul_eq_mul, sum_add_distrib] at total

#print axioms charge
#print axioms decode
#print axioms weighted
end Inside
