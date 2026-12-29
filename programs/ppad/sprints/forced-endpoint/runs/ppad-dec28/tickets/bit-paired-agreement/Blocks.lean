import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Pi

/-!
A score may depend on all the hidden indices. The single-block bound
holds after every fixing of the other indices. Averaging gives one
vector defeating many blocks simultaneously.
-/
namespace PairedAgreement
open Finset
variable {I W : Type} [Fintype I] [DecidableEq I] [Fintype W] [Nonempty W]

def trade (i : I) (p : (I → W) × W) : (I → W) × W :=
  (Function.update p.1 i p.2, p.1 i)

omit [Fintype I] [Fintype W] [Nonempty W] in
theorem trade_twice (i : I) (p : (I → W) × W) :
    trade i (trade i p) = p := by
  simp [trade]

omit [Nonempty W] in
theorem fixed_block (s : (I → W) → ℕ) (i : I) (h : ℕ)
    (bound : ∀ x, (∑ w, s (Function.update x i w)) ≤ h) :
    ∑ x : I → W, s x * Fintype.card W ≤ ∑ _x : I → W, h := by
  let e : ((I → W) × W) ≃ ((I → W) × W) :=
    ⟨trade i, trade i, trade_twice i, trade_twice i⟩
  have eq := Equiv.sum_comp e (fun p => s p.1)
  simp only [Fintype.sum_prod_type, e, Equiv.coe_fn_mk, trade] at eq
  calc
    _ = ∑ x : I → W, ∑ _w : W, s x := by simp [Nat.mul_comm]
    _ = ∑ x : I → W, ∑ w : W, s (Function.update x i w) := eq.symm
    _ ≤ _ := sum_le_sum fun x _ => bound x

theorem common_vector (score : I → (I → W) → ℕ) (h : ℕ)
    (bound : ∀ i x, (∑ w, score i (Function.update x i w)) ≤ h) :
    ∃ x ∈ univ, (∑ i, score i x) * Fintype.card W ≤ Fintype.card I * h := by
  apply exists_le_of_sum_le (s := univ) univ_nonempty
  simp only [sum_mul]
  have hb := sum_le_sum (s := univ) (fun i _ => fixed_block (score i) i h (bound i))
  rw [sum_comm]
  rw [sum_comm (s := (univ : Finset I)) (t := (univ : Finset (I → W)))
        (f := fun _ _ => h)] at hb
  simpa using hb

#print axioms trade_twice
#print axioms fixed_block
#print axioms common_vector
end PairedAgreement
