import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.GroupWithZero.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/- I indexes the independent coordinates of a surviving term.
H is the current nonempty affine space. Each assignment occurs c times.
T is a finite random seed for marking one coordinate. -/
namespace MixedPins
open Finset
variable {I H T : Type} [Fintype I] [DecidableEq I] [Fintype H] [Fintype T]

theorem project (bits : H → I → Bool) (c : ℕ)
    (uniform : ∀ b, (univ.filter (fun x => bits x = b)).card = c)
    (weight : (I → Bool) → ℕ) :
    (∑ x, weight (bits x)) = c * ∑ b, weight b := by
  rw [← sum_fiberwise' univ bits weight, mul_sum]
  apply sum_congr rfl
  intro b _
  rw [sum_const, uniform, nsmul_eq_mul, Nat.cast_id]

/-- Count exactly the choices of a point and independent pin seeds that fail
to pin any of the selected coordinates against the term. Dividing by
c * 2^|I| * |T|^|I| gives the probability (1 - rho / 2)^|I|. -/
theorem escape (bits : H → I → Bool) (c : ℕ)
    (uniform : ∀ b, (univ.filter (fun x => bits x = b)).card = c)
    (target : I → Bool) (pin : T → Bool) :
    (∑ x, ∑ seeds : I → T,
      if ∀ i, bits x i = target i ∨ pin (seeds i) = false then (1 : ℕ) else 0)
      = c * (Fintype.card T + (univ.filter (fun t => pin t = false)).card) ^ Fintype.card I := by
  let good (i : I) (b : Bool) (t : T) : ℕ :=
    if b = target i ∨ pin t = false then 1 else 0
  let weight (b : I → Bool) := ∏ i, ∑ t, good i (b i) t
  have expand (b : I → Bool) : weight b =
      ∑ seeds : I → T, if ∀ i, b i = target i ∨ pin (seeds i) = false then 1 else 0 := by
    unfold weight
    rw [Fintype.prod_sum]
    apply sum_congr rfl
    intro seeds _
    unfold good
    exact Fintype.prod_boole (p := fun i => b i = target i ∨ pin (seeds i) = false)
  have one (i : I) : (∑ b : Bool, ∑ t, good i b t) =
      Fintype.card T + (univ.filter (fun t => pin t = false)).card := by
    cases hi : target i <;> simp [Fintype.sum_bool, good, hi, Nat.add_comm]
  have totals : (∑ b, weight b) =
      (Fintype.card T + (univ.filter (fun t => pin t = false)).card) ^ Fintype.card I := by
    have eq := Fintype.prod_sum (κ := fun _ : I => Bool) (fun i b => ∑ t, good i b t)
    rw [← show (∏ i, ∑ b, ∑ t, good i b t) = ∑ b, weight b from eq]
    simp_rw [one]
    rw [prod_const, card_univ]
  rw [← totals, ← project bits c uniform weight]
  exact sum_congr rfl fun x _ => (expand (bits x)).symm

#print axioms project
#print axioms escape
end MixedPins
