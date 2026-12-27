import Mathlib.Data.Fintype.BigOperators

/- Prefix of a walk before its first hit. Deleting a nonpositive loop
   in a shortest walk gives the strict increase hypothesis below. -/
namespace FirstGain

open Finset

theorem length_bound {Q : Type} [Fintype Q] {L h : ℕ}
    (v : ℕ → Q) (gain : ℕ → ℤ)
    (start : gain 0 = 0)
    (step : ∀ i, i + 1 < L → gain i ≤ gain (i + 1) + 1)
    (below : ∀ i, i < L → gain i < (h : ℤ))
    (rise : ∀ i j, i < j → j < L → v i = v j → gain i < gain j) :
    L ≤ Fintype.card Q * (h + Fintype.card Q) := by
  classical
  let seen (k : ℕ) := (range k).image v
  -- Only a new vertex can set a new record low.
  have low (i : ℕ) (hi : i < L) : 0 < gain i + ((seen (i + 1)).card : ℤ) := by
    induction i using Nat.strong_induction_on with
    | h i ih =>
      cases i with
      | zero => simp [start, seen]
      | succ k =>
        by_cases old : v (k + 1) ∈ seen (k + 1)
        · obtain ⟨r, hr, eq⟩ := mem_image.mp old
          have lt := mem_range.mp hr
          have inc := rise r (k + 1) lt hi eq
          have sub : seen (r + 1) ⊆ seen (k + 1 + 1) :=
            image_subset_image (range_mono (by omega))
          have := card_le_card sub
          have := ih r lt (by omega)
          omega
        · have size : (seen (k + 1 + 1)).card = (seen (k + 1)).card + 1 := by
            unfold seen
            rw [range_add_one, image_insert, card_insert_of_not_mem old]
          have := ih k (by omega) (by omega)
          have := step k hi
          omega
  have pos (i : Fin L) : 0 < gain i + (Fintype.card Q : ℤ) := by
    have := low i i.isLt
    have := card_le_univ (seen (i.val + 1))
    omega
  let code (i : Fin L) : Q × Fin (h + Fintype.card Q) :=
    (v i, ⟨(gain i + (Fintype.card Q : ℤ)).toNat, by
      have := below i i.isLt
      have := pos i
      omega⟩)
  have inj : Function.Injective code := by
    intro i j eq
    have same : v i = v j := congrArg Prod.fst eq
    have e : (gain i + (Fintype.card Q : ℤ)).toNat =
        (gain j + (Fintype.card Q : ℤ)).toNat := congrArg (fun x => x.2.val) eq
    have := pos i
    have := pos j
    rcases lt_trichotomy i.val j.val with lt | eq' | gt
    · have := rise i j lt j.isLt same
      omega
    · exact Fin.ext eq'
    · have := rise j i gt i.isLt same.symm
      omega
  simpa only [Fintype.card_prod, Fintype.card_fin] using Fintype.card_le_of_injective code inj

#print axioms length_bound

end FirstGain
