import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Card

/-! Counting the negative transcript of translated-square tests.
The residue image estimate and the graph supply are separate. -/
namespace Sparse
open Finset

/-- In one state, a track with more points than the combined collision
budget must either be listed or be accepted by default. -/
theorem forced (W probes : Finset ℕ) (hits : ℕ → Finset ℕ)
    {id cap : ℕ} (acc : Prop)
    (cover : ∀ w ∈ W, acc ∨ ∃ d ∈ probes, w ∈ hits d)
    (diff : ∀ d ∈ probes, d ≠ id → (hits d).card ≤ cap)
    (large : probes.card * cap < W.card) : acc ∨ id ∈ probes := by
  classical
  by_contra! bad
  have sub : W ⊆ probes.biUnion hits := by
    intro w hw
    exact mem_biUnion.mpr ((cover w hw).resolve_left bad.1)
  have bound : W.card ≤ probes.card * cap := calc
    _ ≤ (probes.biUnion hits).card := card_le_card sub
    _ ≤ ∑ i ∈ probes, (hits i).card := card_biUnion_le
    _ ≤ ∑ _i ∈ probes, cap := sum_le_sum fun i hi =>
       diff i hi (fun e => bad.2 (e ▸ hi))
    _ = _ := by simp
  omega

/-- Each distinct translated track meets at least A residue states.
Rejection by default costs one exact shift for each track in that state. -/
theorem incidence (tracks states accept : Finset ℕ)
    (reach probes : ℕ → Finset ℕ) {A T : ℕ}
    (many : ∀ z ∈ tracks, A ≤ (reach z).card)
    (size : ∀ r ∈ states, (probes r).card ≤ T)
    (forcedHit : ∀ z ∈ tracks, ∀ r ∈ reach z, r ∈ accept ∨ (r ∈ states ∧ z ∈ probes r)) :
    tracks.card * A ≤ tracks.card * accept.card + states.card * T := by
  classical
  let idx (z : ℕ) := states.filter (fun r => z ∈ probes r)
  have small (z : ℕ) (hz : z ∈ tracks) : A ≤ accept.card + (idx z).card := by
    have sub : reach z ⊆ accept ∪ idx z := by
      intro r hr
      rcases forcedHit z hz r hr with ha | hs
      · exact mem_union_left _ ha
      · exact mem_union_right _ (mem_filter.mpr hs)
    exact (many z hz).trans ((card_le_card sub).trans (card_union_le _ _))
  have total : (∑ z ∈ tracks, (idx z).card) ≤ states.card*T := calc
    _ = ∑ z ∈ tracks, ∑ r ∈ states, if z ∈ probes r then 1 else 0 := by
      simp [idx, ← Finset.sum_filter]
    _ = ∑ r ∈ states, ∑ z ∈ tracks, if z ∈ probes r then 1 else 0 := sum_comm
    _ ≤ ∑ _r ∈ states, T := by
      refine sum_le_sum ?_
      intro r hr
      rw [← Finset.sum_filter]
      simp
      exact (card_le_card (show tracks.filter (fun z => z ∈ probes r) ⊆ probes r from
        fun _ hz => (mem_filter.mp hz).2)).trans (size r hr)
    _ = _ := by simp
  have bound := Finset.sum_le_sum small
  rw [Finset.sum_add_distrib] at bound
  simp at bound
  omega

#print axioms forced
#print axioms incidence
end Sparse
