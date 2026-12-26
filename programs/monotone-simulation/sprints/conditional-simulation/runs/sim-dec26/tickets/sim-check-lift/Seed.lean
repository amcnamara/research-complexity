import Blocks

/- A simultaneous seed from product-mask success. The seed space is
   independent of the input. The permutation of seeds used to compare
   the averages may depend on both the input and the fixed slots. -/
namespace LiftCheck
open Finset
noncomputable section

variable {α σ X : Type} [DecidableEq α] [Fintype σ]

def everyChoice (P : Finset α → Prop) : List (Block α) → Finset α → Prop
  | [], H => P H
  | B :: L, H => ∀ π : Equiv.Perm (Fin B.n),
      everyChoice P L (H ∪ (B.slot.image π).image B.pos)

theorem reindex (f : σ → Finset α → ℝ) (y : σ → ℝ) (L : List (Block α))
    (H : Finset α)
    (h : everyChoice (fun T => ∃ e : Equiv.Perm σ, ∀ s, f s T = y (e s)) L H) :
    (∑ s, fixedSize (f s) L H) = ∑ s, y s := by
  induction L generalizing H with
  | nil =>
    obtain ⟨e, he⟩ := h
    exact (sum_congr rfl fun s _ => he s).trans (Equiv.sum_comp e y)
  | cons B L ih =>
    simp only [fixedSize, slice]
    rw [← mul_sum, sum_comm]
    have step (π : Equiv.Perm (Fin B.n)) := ih _ (h π)
    simp_rw [step]
    exact slice_const B.slot _

/-- The mean hypothesis here may already be increased by restoring
    negative rails outside the indicated active blocks. -/
theorem freeze [Nonempty σ] [DecidableEq X]
    (U : Finset X) (b δ : ℝ) (r d g : ℕ) (hb : 0 ≤ b) (hb' : b ≤ 1)
    (hr : 0 < r) (hδ : 0 < δ)
    (price : 2 * ((g:ℝ) + Real.log (2*r/δ)) ≤ b * (d - 1 : ℝ))
    (L : X → List (Block α)) (f : X → σ → Finset α → ℝ)
    (count : ∀ x ∈ U, (L x).length ≤ r)
    (size : ∀ x ∈ U, ∀ B ∈ L x, d ≤ B.n + 1 ∧ B.slot.card ≤ g)
    (anti : ∀ x ∈ U, ∀ s, Antitone (f x s))
    (rng : ∀ x ∈ U, ∀ s T, 0 ≤ f x s T ∧ f x s T ≤ 1)
    (mean : (Fintype.card σ : ℝ) * (U.card * δ) ≤
      ∑ x ∈ U, ∑ s, randomMask b (f x s) (L x) ∅)
    (hit : σ → Finset X)
    (same : ∀ x ∈ U, everyChoice
      (fun T => ∃ e : Equiv.Perm σ, ∀ s, f x s T = if x ∈ hit (e s) then 1 else 0)
      (L x) ∅) :
    ∃ s, (U.card : ℝ) * (δ/2) ≤ (U ∩ hit s).card := by
  have row (x : X) (hx : x ∈ U) :
      (∑ s, randomMask b (f x s) (L x) ∅) ≤
      (∑ s, if x ∈ hit s then (1:ℝ) else 0) + Fintype.card σ * (δ/2) := by
    have one (s : σ) := budget b (f x s) hb hb' (anti x hx s) (rng x hx s)
      (L x) r d g δ hr hδ (count x hx) (size x hx) price
    have hh := sum_le_sum (s := univ) (fun s _ => one s)
    rw [sum_add_distrib, reindex (f x) (fun s => if x ∈ hit s then 1 else 0)
      _ _ (same x hx), sum_const, card_univ, nsmul_eq_mul] at hh
    exact hh
  have cap := mean.trans (sum_le_sum row)
  rw [sum_add_distrib, sum_const, nsmul_eq_mul, sum_comm] at cap
  have cnt (s : σ) :
      (∑ x ∈ U, if x ∈ hit s then (1:ℝ) else 0) = ((U ∩ hit s).card : ℝ) := by
    rw [← sum_filter, sum_const, nsmul_eq_mul, mul_one]
    congr 2
  simp_rw [cnt] at cap
  have low : (∑ _ : σ, (U.card : ℝ) * (δ/2)) ≤ ∑ s, ((U ∩ hit s).card : ℝ) := by
    rw [sum_const, card_univ, nsmul_eq_mul]
    linarith
  obtain ⟨s, _, hs⟩ := exists_le_of_sum_le univ_nonempty low
  exact ⟨s, hs⟩

#print axioms reindex
#print axioms freeze
end
end LiftCheck
