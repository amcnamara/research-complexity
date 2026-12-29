import Read
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-!
Convert a projected-table guarantee into an exact count on ordered
samples with replacement. The accepted subcollection need not be
invariant under reordering the sample.
-/
namespace BlockReview
open Finset
variable {I X K A : Type} [DecidableEq I] {k : ℕ}

def draws (pool : Finset I) (t : ℕ) : Finset (Fin t → I) :=
  Fintype.piFinset (fun _ : Fin t => pool)

theorem countAvoiding (pool bad : Finset I) (inside : bad ⊆ pool)
    (gap : pool.card ≤ 8 * bad.card)
    (yes : Finset (Fin k → I)) (valid : yes ⊆ draws pool k)
    (avoid : ∀ w ∈ yes, ∀ i, w i ∉ bad) :
    8^k * yes.card ≤ 7^k * (draws pool k).card := by
  have inc : yes ⊆ draws (pool \ bad) k := by
    intro w hw
    exact Fintype.mem_piFinset.mpr fun i =>
      mem_sdiff.mpr ⟨Fintype.mem_piFinset.mp (valid hw) i, avoid w hw i⟩
  refine le_trans (Nat.mul_le_mul_left _ (card_le_card inc)) ?_
  unfold draws
  rw [Fintype.card_piFinset_const, Fintype.card_piFinset_const, ← mul_pow, ← mul_pow]
  apply Nat.pow_le_pow_left
  have a := card_le_card inside
  rw [card_sdiff inside]
  omega

theorem oneLabel (pool : Finset I) (dist : ℕ)
    (length : dist ≤ pool.card) (gap : pool.card ≤ 8 * dist)
    (fiber : Set X) (key : X → K) (read : X → I → Bool)
    (label : K) (target : I → Bool) (inj : Set.InjOn key fiber)
    (apart : ∀ y ∈ fiber, key y = label → ∃ bad : Finset I, bad ⊆ pool ∧
      dist ≤ bad.card ∧ ∀ i ∈ bad, read y i ≠ target i)
    (yes : Finset (Fin k → I)) (valid : yes ⊆ draws pool k)
    (presence : ∀ w ∈ yes, ∃ y ∈ fiber, key y = label)
    (upper : ∀ w ∈ yes, ∀ j, ∃ y ∈ fiber, key y = label ∧ read y (w j) = target (w j)) :
    8^k * yes.card ≤ 7^k * (draws pool k).card := by
  let accepts := fun S : Finset I => ∃ w ∈ yes, S = univ.image w
  have has : ∀ S, accepts S → ∃ y ∈ fiber, key y = label := by
    rintro _ ⟨w, hw, _⟩
    exact presence w hw
  have agrees : ∀ S, accepts S → ∀ i ∈ S,
      ∃ y ∈ fiber, key y = label ∧ read y i = target i := by
    rintro _ ⟨w, hw, rfl⟩ i hi
    obtain ⟨j, _, rfl⟩ := mem_image.mp hi
    exact upper w hw j
  obtain ⟨bad, inside, size, avoid⟩ :=
    CommonLaws.terminal inj label target pool dist length apart accepts has agrees
  apply countAvoiding pool bad inside (le_trans gap (Nat.mul_le_mul_left 8 size)) yes valid
  intro w hw j
  exact avoid _ ⟨w, hw, rfl⟩ _ (mem_image_of_mem w (mem_univ j))

/-- A common sample is used everywhere. No independence across cells. -/
theorem unionCount (pool : Finset I) (cells : Finset A)
    (yes : A → Finset (Fin k → I)) (error : Finset (Fin k → I))
    (witness : ∀ w ∈ error, ∃ a ∈ cells, w ∈ yes a)
    (bound : ∀ a ∈ cells, 8^k * (yes a).card ≤ 7^k * (draws pool k).card) :
    8^k * error.card ≤ cells.card * (7^k * (draws pool k).card) := by
  classical
  have inc : error ⊆ cells.biUnion yes := fun w hw => mem_biUnion.mpr (witness w hw)
  have upper := le_trans (card_le_card inc) (card_biUnion_le (t := yes))
  refine le_trans (Nat.mul_le_mul_left (8^k) upper) ?_
  rw [mul_sum]
  have h := sum_le_sum bound
  rw [sum_const] at h
  exact h

#print axioms countAvoiding
#print axioms oneLabel
#print axioms unionCount
end BlockReview
