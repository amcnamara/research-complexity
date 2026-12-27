import Mathlib.Data.Nat.Choose.Vandermonde
import Mathlib.Data.Fintype.Card

/- Each edge is a logical interior boundary of a row.  Its charge can sum
   moves across many physical copies.  The coordinate selects one shift. -/
namespace WitnessGrid
open Finset

variable {α : Type}

theorem count (w : ℕ) (edges : Finset α) (shift : α → Fin w) :
    ∑ i : Fin w, (edges.filter (fun e => shift e = i)).card = edges.card := by
  exact (card_eq_sum_card_fiberwise (f := shift) (s := edges) (t := univ)
    (fun _ _ => mem_univ _)).symm

theorem moves (w m t : ℕ) (edges : Finset α) (shift : α → Fin w)
    (charge : α → ℕ)
    (per : ∀ i : Fin w,
      m ≤ (edges.filter (fun e => shift e = i)).card)
    (heavy : ∀ e ∈ edges, t ≤ charge e) :
    w * m * t ≤ ∑ e ∈ edges, charge e := by
  have enough : w * m ≤ edges.card := by
    rw [← count w edges shift]
    simpa using (sum_le_sum (s := (univ : Finset (Fin w))) (fun i _ => per i))
  calc
    _ ≤ edges.card * t := Nat.mul_le_mul_right _ enough
    _ = ∑ _e ∈ edges, t := by simp
    _ ≤ _ := sum_le_sum heavy

#print axioms count
#print axioms moves
end WitnessGrid
