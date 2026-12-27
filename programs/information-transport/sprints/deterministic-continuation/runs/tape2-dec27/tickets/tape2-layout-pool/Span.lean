import Mathlib.Data.Nat.Choose.Vandermonde
import Mathlib.Data.Finset.Max
import Mathlib.Data.Fintype.Card

namespace PoolSpan
open Finset

inductive Tag (I Γ : Type)
  | constant (a : Γ)
  | literal (i : I) (code : Bool → Γ)

variable {X Y I Γ E : Type}

def read (bits : Y → I → Bool) (y : Y) : Tag I Γ → Γ
  | .constant a => a
  | .literal i code => code (bits y i)

/-- X indexes target runs in the class. Y includes every comparison
    input, even those not in the class. The initial tape at the cut is
    a function of Y alone. Offsets are relative to the cut head. -/
theorem halves (runs : Finset X) (live : runs.Nonempty)
    (lo hi : X → ℤ) (span : ∀ x ∈ runs, lo x ≤ 0 ∧ 0 ≤ hi x)
    (bits : Y → I → Bool) (initial : Y → ℤ → Γ) (tag : X → ℤ → Tag I Γ)
    (ok : ∀ x ∈ runs, ∀ j, lo x ≤ j → j ≤ hi x →
      ∀ y, read bits y (tag x j) = initial y j) :
    ∃ l ∈ runs, ∃ r ∈ runs, ∀ x ∈ runs, ∀ j, lo x ≤ j → j ≤ hi x →
      ∀ y, read bits y (if j < 0 then tag l j else tag r j) = initial y j := by
  obtain ⟨l, hl, below⟩ := exists_min_image runs lo live
  obtain ⟨r, hr, above⟩ := exists_max_image runs hi live
  refine ⟨l, hl, r, hr, ?_⟩
  intro x hx j low high y
  split
  · next neg =>
      exact ok l hl j ((below x hx).trans low)
        (neg.le.trans (span l hl).2) y
  · next pos =>
      exact ok r hr j ((span r hr).1.trans (le_of_not_gt pos))
        (high.trans (above x hx)) y

/-- The charge counts heavy physical edges even if the number of moves is
    unbounded. Choose one shift and keep both adjacent blocks literally. -/
theorem shift (edges : Finset E) {w : ℕ} (pos : 0 < w) (color : E → Fin w) :
    ∃ c : Fin w, w * (edges.filter (fun e => color e = c)).card ≤ edges.card := by
  let n := fun c : Fin w => (edges.filter (fun e => color e = c)).card
  have total : ∑ c, n c = edges.card :=
    (card_eq_sum_card_fiberwise (f := color) (s := edges) (t := univ)
      (fun _ _ => mem_univ _)).symm
  have nonempty : (univ : Finset (Fin w)).Nonempty := ⟨⟨0,pos⟩, mem_univ _⟩
  obtain ⟨c, _, least⟩ := exists_min_image univ n nonempty
  refine ⟨c, ?_⟩
  change w * n c ≤ edges.card
  rw [← total]
  simpa using (sum_le_sum (s := (univ : Finset (Fin w))) least)

#print axioms halves
#print axioms shift
end PoolSpan
