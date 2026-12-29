import Mathlib.Tactic

/- Accounting for one fixed hierarchy. All volumes and costs here are
   upper bounds. Existential wiring and reliability are separate arguments. -/
namespace LiftThree.ScalePrice

/-- Pruning at a node cannot discard too many entire children. -/
theorem pruning (discard base irregular edges levels rate : ℝ)
    (hr : 0 < rate)
    (hd : rate * (discard - base) ≤ levels * irregular + edges + rate * discard / 2) :
    discard ≤ 2 * base + 2 * (levels * irregular + edges) / rate := by
  rw [← sub_le_iff_le_add', le_div_iff₀ hr]
  linarith

/-- One child step in a transfer between clusters costs a broadcast
    and one transfer per lane. The number of steps is s. -/
theorem stepPrice (s R n A : ℕ) :
    s * (A * n * s * R^2 + s * (A * n * R^2)) =
      2 * A * n * (s*R)^2 := by ring

/-- Each of s children spreads s packets to its own descendants. -/
theorem spreadPrice (s R n A : ℕ) :
    s * (A * n * (s*R)^2) + s*s * (A * n * s * R^2) =
      2*A*n*s*(s*R)^2 := by ring

/-- Amortization with real costs for the time, tree and repetition factors. -/
theorem totalPrice (s R Q n : ℝ) (hR : R ≠ 0) (hQ : Q ≠ 0) :
    (n/Q) * (Q/R) * (n/R) * (n*s*R^2) = n^3*s := by
  field_simp
  ring

theorem interval (x r R j : ℕ) (hj : 0 < j) (later : x = r ∨ x = r + 1) :
    r ≤ x ∧ x + R + (j-1) ≤ r + R + j := by omega

/-- Holes on one path cost only their union. -/
theorem pathLoss {α : Type} [DecidableEq α] (n amount : ℕ) (lost : ℕ → Finset α)
    (small : ∀ i, (lost i).card ≤ amount) :
    ((Finset.range n).biUnion lost).card ≤ n * amount := by
  calc
    _ ≤ ∑ i ∈ Finset.range n, (lost i).card := Finset.card_biUnion_le
    _ ≤ ∑ _i ∈ Finset.range n, amount := Finset.sum_le_sum (fun i _ => small i)
    _ = _ := by simp

#print axioms pruning
#print axioms stepPrice
#print axioms spreadPrice
#print axioms totalPrice
#print axioms interval
#print axioms pathLoss
end LiftThree.ScalePrice
