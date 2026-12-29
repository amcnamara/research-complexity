import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Nat.Choose.Sum

/- Charge a distinct hit only once. At a given dimension its witnessing
   marks are indices in one physical gate list, with no fan-out factor. -/
namespace CubeCharge
open Finset
variable {s w : ℕ} {X : Type}

theorem oneLevel (hits : Finset X) (marks : X → Finset (Fin s)) (d : ℕ)
    (need : ∀ x ∈ hits, 2^d ≤ 2 * (marks x).card)
    (reuse : ∀ j, (hits.filter (fun x => j ∈ marks x)).card ≤ 16 * w.choose d) :
    hits.card * 2^d ≤ 32 * s * w.choose d := by
  have switch : (∑ x ∈ hits, (marks x).card) =
      ∑ j : Fin s, (hits.filter (fun x => j ∈ marks x)).card := by
    simp only [card_filter]
    rw [sum_comm]
    simp [← card_filter]
  calc
    hits.card * 2^d = ∑ _ ∈ hits, 2^d := by simp
    _ ≤ ∑ x ∈ hits, 2 * (marks x).card := sum_le_sum need
    _ = 2 * ∑ j : Fin s, (hits.filter (fun x => j ∈ marks x)).card := by
      rw [← mul_sum, switch]
    _ ≤ 2 * ∑ _ : Fin s, 16 * w.choose d :=
      Nat.mul_le_mul_left _ (sum_le_sum (fun j _ => reuse j))
    _ = 32 * s * w.choose d := by simp; ring

theorem total (hits : ℕ → Finset X) (marks : X → Finset (Fin s))
    (need : ∀ d ≤ w, ∀ x ∈ hits d, 2^d ≤ 2 * (marks x).card)
    (reuse : ∀ d ≤ w, ∀ j, ((hits d).filter (fun x => j ∈ marks x)).card ≤
        16 * w.choose d) :
    (∑ d ∈ range (w+1), (hits d).card) * 2^w ≤ 32 * s * 3^w := by
  rw [show (3 : ℕ) = 1 + 2 from rfl, add_pow, sum_mul, mul_sum]
  refine sum_le_sum ?_
  intro d h
  have le := Nat.le_of_lt_succ (mem_range.mp h)
  have bound := oneLevel (hits d) marks d (need d le) (reuse d le)
  calc
    (hits d).card * 2^w = (hits d).card * 2^d * 2^(w-d) := by
      rw [mul_assoc, ← pow_add, Nat.add_sub_of_le le]
    _ ≤ (32 * s * w.choose d) * 2^(w-d) := Nat.mul_le_mul_right _ bound
    _ = _ := by simp only [Nat.cast_id]; ring

#print axioms oneLevel
#print axioms total
end CubeCharge
