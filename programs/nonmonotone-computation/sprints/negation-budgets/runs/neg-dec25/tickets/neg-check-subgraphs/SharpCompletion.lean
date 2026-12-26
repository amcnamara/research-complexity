import Hole

/- Use only the pinned Hole.failure, which counts one tree at a time.
   The same completion must work for a fraction (k-3d)/(k-2d) of all
   the zero argument positions, including positions with repeated wires. -/
namespace SharpCompletion

open Finset Hole
open Equiv (Perm)
variable {α E : Type} [Fintype α] [DecidableEq α] {dummy : α} {d : ℕ}

/-- The prescribed row pairs restrict the completions to Ω. Moving
    the unmatched row to any unpinned row preserves Ω. -/
theorem simultaneous (S : Finset α) (Ω : Finset (Perm α)) (D : Finset E)
    (trees : E → Tree dummy d) (nonempty : Ω.Nonempty)
    (closed : ∀ π ∈ Ω, ∀ u ∉ S, move dummy π u ∈ Ω)
    (short : S.card ≤ d) (slack : 3 * d < Fintype.card α) :
    ∃ π ∈ Ω, D.card * (Fintype.card α - 3*d) ≤
      (D.filter fun e => π.symm dummy ∉ trace (trees e) π).card *
        (Fintype.card α - 2*d) := by
  let m := Fintype.card α - 2*d
  let r := Fintype.card α - 3*d
  have eq : r + d = m := by unfold r m; omega
  have each (e : E) :
      (Ω.filter fun π => π.symm dummy ∈ trace (trees e) π).card * m ≤ Ω.card * d := by
    have le : m ≤ Fintype.card α - S.card - d := by unfold m; omega
    exact (Nat.mul_le_mul_left _ le).trans (failure (trees e) S Ω closed)
  have small : ∃ π ∈ Ω, (D.filter fun e => π.symm dummy ∈ trace (trees e) π).card *
      m ≤ D.card * d := by
    by_contra! tooMany
    have low := sum_lt_sum_of_nonempty nonempty (fun π hp => tooMany π hp)
    have high := sum_le_sum (s := D) (fun e _ => each e)
    simp only [card_filter, ← sum_mul] at low high
    rw [sum_comm, show (∑ _π ∈ Ω, D.card) = Ω.card * D.card by simp] at low
    rw [show (∑ _e ∈ D, Ω.card) = D.card * Ω.card by simp, Nat.mul_comm D.card Ω.card] at high
    exact (not_lt_of_ge high) low
  obtain ⟨π, hπ, lost⟩ := small
  refine ⟨π, hπ, ?_⟩
  let miss (e : E) := π.symm dummy ∈ trace (trees e) π
  have total : (D.filter miss).card * m + (D.filter fun e => ¬ miss e).card * m =
      D.card * r + D.card * d := by
    rw [← Nat.add_mul, filter_card_add_filter_neg_card_eq_card, ← Nat.mul_add, eq]
  change (D.filter miss).card * m ≤ D.card * d at lost
  change D.card * r ≤ (D.filter fun e => ¬ miss e).card * m
  omega

/-- Under the per-tree semantic implication, the initial call label
    admits a completion at the exact rational threshold, without rounding. -/
theorem admit (S : Finset α) (Ω : Finset (Perm α)) (D : Finset E)
    (trees : E → Tree dummy d) (nonempty : Ω.Nonempty)
    (closed : ∀ π ∈ Ω, ∀ u ∉ S, move dummy π u ∈ Ω)
    (short : S.card ≤ d) (slack : 3*d < Fintype.card α)
    (w : ℕ) (manyZeros : w < D.card)
    (label : E → Perm α → Prop) [∀ π, DecidablePred (fun e => label e π)]
    (call : Perm α → Prop)
    (safe : ∀ π ∈ Ω, ∀ e ∈ D, π.symm dummy ∉ trace (trees e) π → label e π)
    (rule : ∀ π ∈ Ω, w * (Fintype.card α - 3*d) ≤
        (D.filter fun e => label e π).card * (Fintype.card α - 2*d) → call π) :
    ∃ π ∈ Ω, call π := by
  obtain ⟨π, hπ, mass⟩ := simultaneous S Ω D trees nonempty closed short slack
  refine ⟨π, hπ, rule π hπ ?_⟩
  refine ((Nat.mul_le_mul_right _ manyZeros.le).trans mass).trans ?_
  apply Nat.mul_le_mul_right
  apply card_le_card
  intro e he
  obtain ⟨mem, free⟩ := mem_filter.mp he
  exact mem_filter.mpr ⟨mem, safe π hπ e mem free⟩

end SharpCompletion

#print axioms SharpCompletion.simultaneous
#print axioms SharpCompletion.admit
