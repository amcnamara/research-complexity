import Mathlib.Data.Finset.Powerset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Tauto

/-! The optimized single-bit count in (10)-(11). Fix one assigned destination.
S is the selected subset of the other destinations in its group. N is the
set of others whose right sign is opposite to the distinguished sign. -/

namespace MatchedFlips

open Finset

variable {ι : Type*} [DecidableEq ι]

def margin (N S : Finset ι) : ℤ :=
  ((S \ N).card : ℤ) - (S ∩ N).card

def toggle (N S : Finset ι) : Finset ι := (S \ N) ∪ (N \ S)

lemma twice (N S : Finset ι) : toggle N (toggle N S) = S := by
  ext x
  simp only [toggle, mem_union, mem_sdiff]
  tauto

lemma stays {T N S : Finset ι} (hn : N ⊆ T) (hs : S ⊆ T) : toggle N S ⊆ T := by
  exact union_subset (Subset.trans sdiff_subset hs) (Subset.trans sdiff_subset hn)

lemma zero_iff (N S : Finset ι) : margin N S = 0 ↔ (toggle N S).card = N.card := by
  have dis : Disjoint (S \ N) (N \ S) := by
    rw [disjoint_left]
    intro x hx hy
    exact (mem_sdiff.mp hx).2 (mem_sdiff.mp hy).1
  have split := card_sdiff_add_card_inter N S
  rw [inter_comm N S] at split
  rw [toggle, card_union_of_disjoint dis, margin]
  omega

lemma zeros (T N : Finset ι) (hn : N ⊆ T) :
    (T.powerset.filter (fun S => margin N S = 0)).card = T.card.choose N.card := by
  rw [← card_powersetCard]
  apply card_bij (fun S _ => toggle N S)
  · intro S h
    obtain ⟨hs, hz⟩ := mem_filter.mp h
    exact mem_powersetCard.mpr ⟨stays hn (mem_powerset.mp hs), (zero_iff N S).mp hz⟩
  · intro S _ R _ h
    simpa only [twice] using congrArg (toggle N) h
  · intro R hr
    obtain ⟨hs, hc⟩ := mem_powersetCard.mp hr
    refine ⟨toggle N R, mem_filter.mpr ⟨mem_powerset.mpr (stays hn hs), ?_⟩, twice N R⟩
    rw [zero_iff, twice, hc]

/-- For this choice on the other destinations, score both possible
values of the distinguished bit. A strict positive sum predicts one. -/
def correct (z : ℤ) : ℕ :=
  (if z ≤ 0 then 1 else 0) + (if z + 1 > 0 then 1 else 0)

lemma advantage (z : ℤ) :
    correct z = 1 + (if z = 0 then 1 else 0) := by
  unfold correct
  split_ifs <;> omega

/-- Number of successful readings on the entire group cube. The
complementary prediction cannot do better. -/
theorem successes (T N : Finset ι) (hn : N ⊆ T) :
    (∑ S ∈ T.powerset, correct (margin N S)) = 2^T.card + T.card.choose N.card := by
  simp only [advantage, sum_add_distrib, sum_const, nsmul_one,
    card_powerset, sum_boole, Nat.cast_id]
  rw [zeros T N hn]

#print axioms successes

end MatchedFlips
