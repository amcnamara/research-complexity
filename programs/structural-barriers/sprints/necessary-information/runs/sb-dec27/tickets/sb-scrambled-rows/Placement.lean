import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Image
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators

namespace SlotPlacement
open Finset

/- A pair here is the set of positions of a signed row and its mate.
   The predicate tail contains the length, columns, signs and payload
   check for the particular physical word. -/
variable {Slot Key : Type}

def verdict (hits : Set Slot) (pair : Key → Set Slot) (tail : Key → Prop) : Prop :=
  ∃ i, hits = pair i ∧ tail i

theorem blue (hits : Set Slot) (j : Slot) (ha : j ∈ hits)
    (orig target : Key → Set Slot) (unchanged : Key → Prop)
    (left right : Key → Prop)
    (fixed : ∀ i, unchanged i → orig i = target i)
    (agree : ∀ i, unchanged i → (left i ↔ right i))
    (color : ∀ i, j ∈ orig i ∨ j ∈ target i → unchanged i) :
    verdict hits orig left ↔ verdict hits target right := by
  constructor
  · rintro ⟨i, h, v⟩
    have hi := color i (Or.inl (h ▸ ha))
    exact ⟨i, h.trans (fixed i hi), (agree i hi).mp v⟩
  · rintro ⟨i, h, v⟩
    have hi := color i (Or.inr (h ▸ ha))
    exact ⟨i, h.trans (fixed i hi).symm, (agree i hi).mpr v⟩

/- M is movement on the common history, X is the monotone red address.
   Neither is required to have bounded jumps. -/
def bin (M X : ℕ → ℕ) (H j : ℕ) := (j + M j + X j) / H

variable {M X : ℕ → ℕ} {H p j : ℕ}

theorem span (hH : 0 < H) (hp : p ≤ j) (hm : M p ≤ M j) (hx : X p ≤ X j)
    (hb : bin M X H p = bin M X H j) :
    j - p + (M j - M p) + (X j - X p) < H := by
  unfold bin at hb
  have h₁ := Nat.div_add_mod (p + M p + X p) H
  have h₂ := Nat.div_add_mod (j + M j + X j) H
  rw [hb] at h₁
  have h₃ := Nat.mod_lt (j + M j + X j) hH
  omega

theorem copies (S : Finset ℕ) (m T : ℕ) (hH : 0 < H)
    (hS : ∀ i ∈ S, i ≤ 4*m ∧ M i ≤ T ∧ X i ≤ m) :
    (S.image (bin M X H)).card ≤ (5*m+T) / H + 1 := by
  have sub : S.image (bin M X H) ⊆ Finset.range ((5*m+T) / H + 1) := by
    intro x hx
    obtain ⟨i, hi, rfl⟩ := Finset.mem_image.mp hx
    obtain ⟨u, v, z⟩ := hS i hi
    exact Finset.mem_range.mpr (Nat.lt_succ_of_le ((Nat.le_div_iff_mul_le hH).mpr
      ((Nat.div_mul_le_self (i+M i+X i) H).trans (by omega))))
  exact (Finset.card_le_card sub).trans_eq (Finset.card_range _)

theorem local_blocks (q : ℕ) (hq : 0 < q) (hH : 0 < H) (hp : p ≤ j)
    (hm : M p ≤ M j) (hx : X p ≤ X j) (hb : bin M X H p = bin M X H j) :
    X j / q + 1 - X p / q ≤ 2 + H / q := by
  have width := span hH hp hm hx hb
  have h₁ := Nat.div_add_mod (X p) q
  have h₂ := Nat.div_add_mod (X j) q
  have h₃ := Nat.div_add_mod H q
  have h₄ := Nat.mod_lt (X p) hq
  have h₅ := Nat.mod_lt H hq
  have h₆ := Nat.zero_le (H / q)
  by_contra! over
  have enough : X p / q + H / q + 2 ≤ X j / q := by omega
  have big := Nat.mul_le_mul_left q enough
  rw [Nat.mul_add, Nat.mul_add] at big
  omega

theorem red_pair (e v f r sign : ℕ) (hs : sign ≤ 1) (hf : f ≤ r)
    (which : e + v = 4*r + 2*sign) :
    (e+v)/4 - f = r-f ∧ (e+v+1)/4 - f = r-f ∧
    (e+v)/2 % 2 = sign ∧ (e+v+1)/2 % 2 = sign ∧
    (e+v)/4 - f + f = r := by omega

/- Equality (4) for a kernel row and its projection onto the high
   characters. Orthogonality of every low component is an input. -/
theorem two_sums {Y D : Type} [Fintype Y] (low : Finset D)
    (K E g : Y → ℝ) (χ : D → Y → ℝ) (coeff : D → ℝ)
    (decomp : ∀ y, K y = E y + ∑ d ∈ low, coeff d * χ d y)
    (profile : ∀ d ∈ low, ∑ y, χ d y * g y = 0) :
    ∑ y, K y * g y = ∑ y, E y * g y := by
  simp_rw [decomp, add_mul, sum_mul]
  rw [sum_add_distrib, sum_comm (t := low)]
  refine add_eq_left.mpr (sum_eq_zero fun d hd => ?_)
  simp_rw [mul_assoc, ← mul_sum, profile d hd, mul_zero]

#print axioms blue
#print axioms span
#print axioms copies
#print axioms local_blocks
#print axioms red_pair
#print axioms two_sums
end SlotPlacement
