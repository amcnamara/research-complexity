import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset

/- Finite amplification and the dual greedy argument.
   bad w x says that the copy w misses the true input x.
   Every copy must separately meet the upper rejection requirement. -/
namespace CommonList
open Finset
variable {X W : Type} (bad : W → X → Bool)

def left (s : Finset X) : List W → Finset X
  | [] => s
  | w :: ws => left (s.filter (fun x => bad w x = true)) ws

theorem mem_left (x : X) (s : Finset X) (ws : List W) :
    x ∈ left bad s ws ↔ x ∈ s ∧ ∀ w ∈ ws, bad w x = true := by
  induction ws generalizing s with
  | nil => simp [left]
  | cons w ws ih => simp [left, ih, and_assoc]

theorem step [Fintype W] [Nonempty W] (s : Finset X) (p q : ℕ)
    (frac : ∀ x ∈ s, p * (univ.filter (fun w => bad w x)).card ≤ q * Fintype.card W) :
    ∃ w, p * (s.filter (fun x => bad w x = true)).card ≤ q * s.card := by
  by_contra! h
  have gt := sum_lt_sum_of_nonempty (univ_nonempty (α := W)) (fun w _ => h w)
  have le := sum_le_sum (s := s) (fun x hx => frac x hx)
  simp_rw [Finset.card_filter] at le gt
  rw [← mul_sum, sum_const, nsmul_eq_mul, Nat.cast_id] at le
  rw [sum_const, card_univ, nsmul_eq_mul, Nat.cast_id, ← mul_sum, sum_comm] at gt
  rw [show Fintype.card W * (q * s.card) = s.card * (q * Fintype.card W)
      by ac_rfl] at gt
  exact (not_lt_of_ge le) gt

theorem shrink (all : Finset X) (p q : ℕ)
    (stepOK : ∀ s ⊆ all, ∃ w, p * (s.filter (fun x => bad w x = true)).card ≤ q * s.card)
    (n : ℕ) (s : Finset X) (hs : s ⊆ all) :
    ∃ ws : List W, ws.length = n ∧ p^n * (left bad s ws).card ≤ q^n * s.card := by
  induction n generalizing s with
  | zero => exact ⟨[], rfl, by simp [left]⟩
  | succ n ih =>
    obtain ⟨w, hw⟩ := stepOK s hs
    obtain ⟨ws, hn, h⟩ := ih _ (Subset.trans (filter_subset (fun x => bad w x = true) s) hs)
    refine ⟨w :: ws, by simp [hn], ?_⟩
    rw [left, pow_succ', pow_succ, Nat.mul_assoc, Nat.mul_assoc]
    exact le_trans (Nat.mul_le_mul_left _ h)
      (by rw [Nat.mul_left_comm p]; exact Nat.mul_le_mul_left _ hw)

theorem covering (all : Finset X) (p q n : ℕ)
    (stepOK : ∀ s ⊆ all, ∃ w, p * (s.filter (fun x => bad w x = true)).card ≤ q * s.card)
    (budget : q^n * all.card < p^n) :
    ∃ ws : List W, ws.length = n ∧ ∀ x ∈ all, ∃ w ∈ ws, bad w x = false := by
  obtain ⟨ws, hn, small⟩ := shrink bad all p q stepOK n all (by exact Subset.rfl)
  refine ⟨ws, hn, ?_⟩
  intro x hx
  by_contra! missed
  have mem : x ∈ left bad all ws :=
    (mem_left bad x all ws).mpr ⟨hx, fun w hw => by simpa using missed w hw⟩
  have pos := Nat.mul_le_mul_left (p^n) (show 1 ≤ (left bad all ws).card from
    Finset.card_pos.mpr ⟨_, mem⟩)
  rw [Nat.mul_one] at pos
  exact (not_le_of_gt budget) (le_trans pos small)

theorem sampler [Fintype W] [Nonempty W] (all : Finset X) (p q n : ℕ)
    (frac : ∀ x ∈ all, p * (univ.filter (fun w => bad w x)).card ≤ q * Fintype.card W)
    (budget : q^n * all.card < p^n) :
    ∃ ws : List W, ws.length = n ∧ ∀ x ∈ all, ∃ w ∈ ws, bad w x = false :=
  covering bad all p q n
    (fun s hs => step bad s p q (fun x hx => frac x (hs hx))) budget

theorem hard [Nonempty W] (all : Finset X) (p q n : ℕ)
    (budget : q^n * all.card < p^n)
    (noList : ¬ ∃ ws : List W, ws.length = n ∧ ∀ x ∈ all, ∃ w ∈ ws, bad w x = false) :
    ∃ s ⊆ all, s.Nonempty ∧ ∀ w, q * s.card < p * (s.filter (fun x => bad w x = true)).card := by
  have nope := mt (fun ok => covering bad all p q n ok budget) noList
  push_neg at nope
  obtain ⟨s, hs, h⟩ := nope
  refine ⟨s, hs, ?_, h⟩
  by_contra empty
  obtain ⟨w⟩ := ‹Nonempty W›
  specialize h w
  simp [not_nonempty_iff_eq_empty.mp empty] at h

#print axioms mem_left
#print axioms step
#print axioms shrink
#print axioms covering
#print axioms sampler
#print axioms hard
end CommonList
