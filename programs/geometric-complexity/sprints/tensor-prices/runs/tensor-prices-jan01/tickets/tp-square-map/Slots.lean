import Mathlib.Data.Matrix.Rank
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Prod

namespace OutputSlots
open Matrix Fintype
variable {K : Type} [Field K]

/-- Count scalar separated terms on the fixed paired-slot cut. The two
product indices are allowed to be different for the two copies. -/
theorem slot_bound {I J : Type} [Fintype I] [DecidableEq I] [Fintype J]
    (Q : I → Type) [∀ i, Fintype (Q i)] [∀ i, DecidableEq (Q i)]
    (A : Matrix (∀ i, Q i) ((I → Bool) × J × J) K)
    (B : Matrix ((I → Bool) × J × J) (∀ i, Q i) K)
    (id : A * B = 1) :
    (∏ i, card (Q i)) ≤ 2 ^ card I * (card J * card J) := by
  have h := (rank_mul_le_left A B).trans (rank_le_card_width A)
  rw [id, rank_one, card_prod, card_prod, card_fun, card_bool, card_pi] at h
  exact h

/-- The contributions of both orientations at one site. -/
theorem pair_step {I : Type} [Fintype I] [DecidableEq I] (a b : I → K) :
    (∏ i, (a i + b i)) =
    ∑ ε : I → Bool, ∏ i, if ε i then b i else a i := by
  classical
  let t : I → Bool → K := fun i e => if e then b i else a i
  have h := Fintype.prod_sum t
  simpa [t, add_comm] using h

#print axioms slot_bound
#print axioms pair_step
end OutputSlots
