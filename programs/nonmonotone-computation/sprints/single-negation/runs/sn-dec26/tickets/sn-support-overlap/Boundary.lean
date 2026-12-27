import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Tauto

/- Only occurrence proofs are needed. A step records the chosen OR edge.
   A tree can contain multiple independent uses of a single physical gate. -/
namespace SupportOverlap

open Finset

variable {α : Type} [DecidableEq α]

/-- A pair of child states in one group can be joined, even if their
    original records were different and even when E has unused labels. -/
def Glue (A B E : Finset α) : Prop :=
  A \ E = B \ E

/-- Soundness permits unused credits and arbitrary independently chosen children. -/
theorem billBound {A B E : Finset α} (h : Glue A B E) (S T : Finset α) :
    ((S ∪ T) \ E).card ≤
      (S \ A).card + (T \ B).card + (A \ E).card := by
  have sub : (S ∪ T) \ E ⊆ ((S \ A) ∪ (T \ B)) ∪ (A \ E) := by
    intro x hx
    have agree : x ∈ A \ E ↔ x ∈ B \ E := Finset.ext_iff.mp h x
    simp only [mem_sdiff, mem_union] at agree hx ⊢
    tauto
  exact (card_le_card sub).trans ((card_union_le _ _).trans
    (Nat.add_le_add_right (card_union_le _ _) _))

theorem actualGlue (S T O : Finset α) :
    Glue (S ∩ (O ∪ T)) (T ∩ (O ∪ S)) ((S ∪ T) ∩ O) := by
  unfold Glue
  ext x
  simp only [mem_sdiff, mem_union, mem_inter]
  tauto

/-- Actual outside occurrences make the bill exact. -/
theorem billExact (S T O : Finset α) :
    ((S ∪ T) \ ((S ∪ T) ∩ O)).card =
      (S \ (S ∩ (O ∪ T))).card + (T \ (T ∩ (O ∪ S))).card +
      ((S ∩ (O ∪ T)) \ ((S ∪ T) ∩ O)).card := by
  let A := S ∩ (O ∪ T)
  let B := T ∩ (O ∪ S)
  let E := (S ∪ T) ∩ O
  have eq : (S ∪ T) \ E = ((S \ A) ∪ (T \ B)) ∪ (A \ E) := by
    ext x
    simp only [A, B, E, mem_inter, mem_union, mem_sdiff]
    tauto
  have d₁ : Disjoint (S \ A) (T \ B) := by
    rw [disjoint_left]
    intro x hx hy
    simp only [A, B, mem_inter, mem_union, mem_sdiff] at hx hy
    tauto
  have d₂ : Disjoint ((S \ A) ∪ (T \ B)) (A \ E) := by
    rw [disjoint_left]
    intro x hx hy
    simp only [A, B, E, mem_inter, mem_union, mem_sdiff] at hx hy
    tauto
  change ((S ∪ T) \ E).card =
      (S \ A).card + (T \ B).card + (A \ E).card
  rw [eq, card_union_of_disjoint d₂, card_union_of_disjoint d₁]

/-- Proof trees after the choices at OR. Zero contributes no tree. -/
inductive Proof (α : Type) where
  | one
  | var (x : α)
  | step (t : Proof α)
  | both (s t : Proof α)

namespace Proof

def supp : Proof α → Finset α
  | one => ∅
  | var x => {x}
  | step t => supp t
  | both s t => supp s ∪ supp t

/-- At each occurrence the set O contains exactly the labels in its context. -/
def narrow (d : ℕ) : Proof α → Finset α → Prop
  | one, _ => True
  | var x, O => (({x} : Finset α) ∩ O).card ≤ d
  | step t, O => narrow d t O
  | both s t, O =>
      ((s.supp ∪ t.supp) ∩ O).card ≤ d ∧
      narrow d s (O ∪ t.supp) ∧ narrow d t (O ∪ s.supp)

theorem rootWidth (d : ℕ) (t : Proof α) (O : Finset α) (h : narrow d t O) :
    (t.supp ∩ O).card ≤ d := by
  induction t with
  | one => simp [supp]
  | var x => exact h
  | step t ih => exact ih h
  | both s t _ _ => exact h.1

/-- A derivation at the state (E,j). A variable still requires its input.
    We keep only j < p in the finite DAG. -/
inductive Paid (d : ℕ) : Proof α → Finset α → ℕ → Prop
  | one {E} (h : E.card ≤ d) : Paid d .one E 0
  | var {E} (h : E.card ≤ d) (x : α) : Paid d (.var x) E (({x} : Finset α) \ E).card
  | step {E j t} (h : Paid d t E j) : Paid d (.step t) E j
  | both {s t A B E i l} (w : E.card ≤ d) (g : Glue A B E)
      (hs : Paid d s A i) (ht : Paid d t B l) :
      Paid d (.both s t) E (i+l+(A \ E).card)

theorem sound {d j : ℕ} {E : Finset α} {t : Proof α} (h : Paid d t E j) :
    (t.supp \ E).card ≤ j := by
  induction h with
  | one => simp [supp]
  | var => exact le_rfl
  | step _ ih => exact ih
  | both _ g _ _ ih₁ ih₂ =>
    exact (billBound g _ _).trans (Nat.add_le_add_right (Nat.add_le_add ih₁ ih₂) _)

theorem exactPay {d : ℕ} (t : Proof α) (O : Finset α) (h : narrow d t O) :
    Paid d t (t.supp ∩ O) (t.supp \ (t.supp ∩ O)).card := by
  induction t generalizing O with
  | one => simp only [supp, empty_inter, empty_sdiff, card_empty]
           exact .one (by simp)
  | var x => exact .var h x
  | step t ih => exact .step (ih O h)
  | both s t ih₁ ih₂ =>
    simp only [supp, billExact]
    exact .both h.1 (actualGlue _ _ _) (ih₁ _ h.2.1) (ih₂ _ h.2.2)

theorem complete {d : ℕ} (t : Proof α) (h : narrow d t ∅) :
    Paid d t ∅ t.supp.card := by
  simpa using exactPay t ∅ h

end Proof
end SupportOverlap

#print axioms SupportOverlap.billBound
#print axioms SupportOverlap.actualGlue
#print axioms SupportOverlap.billExact
#print axioms SupportOverlap.Proof.rootWidth
#print axioms SupportOverlap.Proof.sound
#print axioms SupportOverlap.Proof.exactPay
#print axioms SupportOverlap.Proof.complete
