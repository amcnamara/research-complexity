import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Image

namespace OldClosure
open Finset
variable {R E : Type} [DecidableEq R] (V hot : Finset R) (next : R → Finset R)

def core : ℕ → Finset R
  | 0 => V
  | t+1 => (core t).filter (fun i => i ∈ hot ∨ (next i ∩ core t).Nonempty)

theorem shrink (t : ℕ) : core V hot next (t+1) ⊆ core V hot next t := by
  rw [core]
  exact filter_subset _ _

-- A row outside the retained set misses the seeds and all its fixed
-- dependants leave one round sooner.
theorem safe {x : R} (hx : x ∈ V) (t : ℕ)
    (gone : x ∉ core V hot next (t+1)) :
    x ∉ hot ∧ ∀ y ∈ next x, y ∉ core V hot next t := by
  induction t with
  | zero =>
    rw [core, core, mem_filter] at gone
    constructor
    · intro h
      exact gone ⟨hx, Or.inl h⟩
    · intro y hy h
      exact gone ⟨hx, Or.inr ⟨y,mem_inter.mpr ⟨hy,h⟩⟩⟩
  | succ t ih =>
    by_cases lost : x ∈ core V hot next (t+1)
    · rw [core, mem_filter] at gone
      exact ⟨fun h => gone ⟨lost, Or.inl h⟩, fun y hy h =>
        gone ⟨lost, Or.inr ⟨y,mem_inter.mpr ⟨hy,h⟩⟩⟩⟩
    · obtain ⟨cold,earlier⟩ := ih lost
      exact ⟨cold, fun y hy h => earlier y hy (shrink V hot next t h)⟩

theorem flat_round (k b : ℕ) (size : V.card ≤ k*b) (pos : 0 < k) :
    ∃ t < k, (core V hot next t).card ≤ (core V hot next (t+1)).card + b := by
  by_contra! many
  have drop (i : ℕ) (h : i ≤ k) :
      (core V hot next i).card + i*(b+1) ≤ V.card := by
    induction i with
    | zero => simp [core]
    | succ i ih =>
      have u := ih (by omega)
      have v := many i h
      rw [Nat.succ_mul]
      omega
  have a := drop k le_rfl
  rw [Nat.mul_add, Nat.mul_one] at a
  omega

-- A fixed field has a single address even if it is one of two fields
-- printed at the same output. Charge surviving nonseed addresses only once.
theorem price (t b : ℕ) (fixedHere : Finset E) (read : E → R)
    (paid : ∀ x ∈ core V hot next (t+1), x ∉ hot → ∃ e ∈ fixedHere, read e = x)
    (flat : (core V hot next t).card ≤ (core V hot next (t+1)).card + b)
    (small : hot.card ≤ b) :
    (core V hot next t).card ≤ fixedHere.card + 2*b := by
  have sub : core V hot next (t+1) ⊆ hot ∪ fixedHere.image read := by
    intro x hx
    by_cases h : x ∈ hot
    · exact mem_union_left _ h
    · exact mem_union_right _ (mem_image.mpr (paid x hx h))
  have a := (card_le_card sub).trans (card_union_le _ _)
  have c : (fixedHere.image read).card ≤ fixedHere.card := card_image_le
  omega

-- F = all fixed fields. f = fixed fields inside retained rows.
-- An arbitrary budget b is used for the boundary, seeds and lost digits.
theorem dynamic_charge {u f h F b n m : ℕ}
    (covered : u ≤ f + 2*b) (inside : h + f = 2*u)
    (part : f ≤ F) (digits : 4*m + F ≤ 2*n + b) :
    h + 4*m ≤ 2*n + 5*b := by omega

-- Available digit threshold r positions. k ≥ w-r.
theorem offsets {m w k r b z h : ℕ} (wide : 0 < w) (width : w ≤ k + r)
    (size : z ≤ 4*m) (allowance : m*r ≤ b*w)
    (loss : z*k ≤ h*w + b*w + z*r) : z ≤ h + 9*b := by
  apply Nat.le_of_mul_le_mul_right _ wide
  have c := Nat.mul_le_mul_left z width
  have d := Nat.mul_le_mul_right r size
  rw [Nat.mul_add] at c
  rw [Nat.mul_assoc] at d
  rw [Nat.add_mul, Nat.mul_assoc]
  omega

theorem survives {m n b h z arms live : ℕ}
    (many : 2*m ≤ arms+b)
    (charge : h + 4*m ≤ 2*n + 5*b)
    (dim : z ≤ h + 9*b)
    (loss : 2*arms ≤ 2*live + 8*b + 2*h + z)
    (small : 3*n + 30*b ≤ 8*m) :
    13*b ≤ live := by omega

#print axioms shrink
#print axioms safe
#print axioms flat_round
#print axioms price
#print axioms dynamic_charge
#print axioms offsets
#print axioms survives
end OldClosure
