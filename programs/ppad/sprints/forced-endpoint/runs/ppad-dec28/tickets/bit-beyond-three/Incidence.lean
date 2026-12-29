import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace SharedDigits

open Finset
abbrev Bit := ZMod 2

variable {V E : Type} [DecidableEq E]

/-- The first argument of the XOR chain is shared between sums. -/
def row (w : V → E → Bit) (x : E → Bit) (s : Finset E)
    (seed : Bit) (v : V) : Bit :=
  seed + ∑ j ∈ s, w v j * x j

/-- For the incidence matrix of a forest, take as C the vertices of
    one component after deleting the desired edge. Works with zero
    values on omitted inputs as well. -/
theorem decode (w : V → E → Bit) (x : E → Bit) (s : Finset E)
    (seed : Bit) (C : Finset V) (e : E) (he : e ∈ s)
    (cut : ∀ j ∈ s, (∑ v ∈ C, w v j) = if j = e then 1 else 0) :
    (∑ v ∈ C, (row w x s seed v - seed)) = x e := by
  simp only [row, add_sub_cancel_left]
  rw [sum_comm]
  calc
    _ = ∑ j ∈ s, (if j = e then (1 : Bit) else 0) * x j := by
      apply sum_congr rfl
      intro j hj
      rw [← sum_mul, cut j hj]
    _ = x e := by simp [ite_mul, he]

/-- A zero restriction does not change any of the other readouts.
    Erasing the contribution does not require computing its mask. -/
theorem bypass (w : V → E → Bit) (x : E → Bit) (s : Finset E)
    (seed : Bit) (e : E) (zero : x e = 0) (v : V) :
    row w x (s.erase e) seed v = row w x s seed v := by
  unfold row
  congr 1
  apply sum_subset (erase_subset e s)
  intro j hj hn
  have : j = e := by
    by_contra h
    exact hn (mem_erase.mpr ⟨h, hj⟩)
  simp [this, zero]

def price (s : Finset E) (overhead : ℕ) : ℕ :=
  overhead + s.card + 2*s.card

theorem three (s : Finset E) (overhead : ℕ) (e : E) (h : e ∈ s) :
    price s overhead = price (s.erase e) overhead + 3 := by
  have hc := card_pos.mpr (show s.Nonempty from ⟨e,h⟩)
  unfold price
  rw [card_erase_of_mem h]
  omega

omit [DecidableEq E] in
theorem telescoping (s t : Finset E) (h : t ⊆ s) (overhead : ℕ) :
    price s overhead = price t overhead + 3*(s.card - t.card) := by
  have := card_le_card h
  unfold price
  omega

/-- Any all-ones test on A split through affine summaries needs to
    distinguish the target from every nonzero translate. -/
theorem singleton {A B : Type} [AddGroup A] [AddGroup B] (f : A → B)
    (d : B → Bool) (target : A)
    (shift : ∀ x y z, f x = f y → f (x+z) = f (y+z))
    (test : ∀ x, d (f x) = true ↔ x = target) : Function.Injective f := by
  intro x y h
  have h' := shift x y (-y + target) h
  rw [← add_assoc y, add_neg_cancel, zero_add] at h'
  have hx : x + (-y + target) = target := (test _).mp (by rw [h']; exact (test _).mpr rfl)
  apply add_right_cancel (b := -y + target)
  rw [hx, ← add_assoc, add_neg_cancel, zero_add]

#print axioms decode
#print axioms bypass
#print axioms three
#print axioms telescoping
#print axioms singleton
end SharedDigits
