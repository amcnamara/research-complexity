import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Prod
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Direct
open Finset

-- A clock tape authorizes precisely the first H joint transitions.
-- The guarded rows require one remaining mark before taking a step.
def permits (H t : ℕ) : Prop := ∀ j < t, 0 < H - j

theorem clock (H t : ℕ) : permits H t ↔ t ≤ H := by
  constructor
  · intro h
    by_contra! later
    have := h H later
    omega
  · intro h j lt
    omega

-- No additional stop tick is needed. The external deadline already
-- includes every accepting time through the inner ceiling.
theorem timed (times : ℕ → Prop) (H P limit : ℕ) (fits : P+H ≤ limit) :
    (∃ t, times t ∧ permits H t ∧ P+t ≤ limit) ↔ (∃ t, times t ∧ t ≤ H) := by
  constructor
  · rintro ⟨t,a,h,_⟩
    exact ⟨t,a,(clock H t).mp h⟩
  · rintro ⟨t,a,h⟩
    exact ⟨t,a,(clock H t).mpr h,by omega⟩

-- Products with all suffixes preserve both inclusive promise endpoints.
theorem suffixes (good suffix : Finset ℕ) (U : ℕ) (pos : 0 < suffix.card) :
    (3*(good ×ˢ suffix).card ≤ U*suffix.card ↔ 3*good.card ≤ U) ∧
    (2*(U*suffix.card) ≤ 3*(good ×ˢ suffix).card ↔ 2*U ≤ 3*good.card) := by
  rw [card_product, ← Nat.mul_assoc, ← Nat.mul_assoc]
  exact ⟨Nat.mul_le_mul_right_iff pos, Nat.mul_le_mul_right_iff pos⟩

-- f enumerates the free positions for the old block X. The extra
-- possible labels B are outside its image, and never high.
theorem pullback (X H S B O : Finset ℕ) (f : ℕ → ℕ)
    (inj : Set.InjOn f ↑X) (inX : H ⊆ X) (apart : Disjoint (X.image f) B)
    (lo : H.image f ⊆ O) (hi : O ⊆ S.image f ∪ B) (allowed : S ⊆ X) :
    (H.image f).card = H.card ∧ H ⊆ (X.filter fun i => f i ∈ O) ∧
      (X.filter fun i => f i ∈ O) ⊆ S := by
  refine ⟨card_image_of_injOn (inj.mono inX),?_,?_⟩
  · intro i hi'
    exact mem_filter.mpr ⟨inX hi', lo (mem_image_of_mem _ hi')⟩
  · intro i hi'
    obtain ⟨ix,io⟩ := mem_filter.mp hi'
    rcases mem_union.mp (hi io) with h|h
    · obtain ⟨j,hj,eq⟩ := mem_image.mp h
      exact (inj (allowed hj) ix eq) ▸ hj
    · exact (disjoint_left.mp apart (mem_image_of_mem _ ix) h).elim

-- Use a common estimate for distinct joint rows and work columns.
theorem width (k K r u c b l : ℕ) (cost : K ≤ k+c*(r+u+1))
    (rows : r*l ≤ 4*k+b) (cols : u*l ≤ 4*k+b) :
    K*l ≤ k*l + c*(8*k+2*b+l) := by
  calc
    _ ≤ (k+c*(r+u+1))*l := Nat.mul_le_mul_right l cost
    _ = k*l+c*(r*l+u*l+l) := by ring
    _ ≤ _ := Nat.add_le_add_left (Nat.mul_le_mul_left c (by omega)) _

#print axioms clock
#print axioms timed
#print axioms suffixes
#print axioms pullback
#print axioms width
end Direct
