import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.BigOperators

/-! Aggregation of accepted traces. No circuit encoding is assumed in the packing lemma. -/
namespace Charge
open Finset

/-- Normalize the absorbing value to false. The three flags indicate requested
    left absorbing, right absorbing and nonabsorbing certificates. Each
    nonabsorbing certificate requests both operands. -/
def bit (b : Bool) : ℕ := if b then 1 else 0

def args (l r both : Bool) : ℕ := bit l + bit r + 2 * bit both

def demands (l r both : Bool) : ℕ := bit (l || r) + bit both

theorem localBound (l r both : Bool) :
    args l r both ≤ demands l r both + 1 + bit (l && r && both) := by
  cases l <;> cases r <;> cases both <;> decide

theorem splitNecessary : args true true true > demands true true true + 1 := by
  decide

/-- Duplicating a restriction is legitimate only within the total gate budget.
    The natural weights are numerators with common denominator cap. -/
theorem pack {I G : Type} [Fintype I] [Fintype G]
    (a d : I → G → ℕ) (raw w : I → ℕ) (cap : ℕ)
    (cover : ∀ i, raw i + ∑ g, d i g ≤ 1 + ∑ g, a i g)
    (load : ∀ g, ∑ i, w i * (a i g - d i g) ≤ cap) :
    ∑ i, w i * (raw i - 1) ≤ Fintype.card G * cap := by
  have row (i : I) : raw i - 1 ≤ ∑ g, (a i g - d i g) := by
    have h : ∑ g, a i g ≤ ∑ g, (a i g - d i g) + ∑ g, d i g := by
      rw [← sum_add_distrib]
      exact sum_le_sum (fun g _ => by omega)
    have := cover i
    omega
  calc
    _ ≤ ∑ i, w i * ∑ g, (a i g - d i g) :=
      sum_le_sum fun i _ => Nat.mul_le_mul_left _ (row i)
    _ = ∑ g, ∑ i, w i * (a i g - d i g) := by
      simp_rw [mul_sum]
      rw [sum_comm]
    _ ≤ ∑ _g : G, cap := sum_le_sum fun g _ => load g
    _ = _ := by simp

#print axioms localBound
#print axioms splitNecessary
#print axioms pack
end Charge
