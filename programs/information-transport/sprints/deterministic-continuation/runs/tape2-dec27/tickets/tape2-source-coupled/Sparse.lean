import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Two ingredients of the ordered matching lemma. All weights count incidences.
   The random choice of shifts is external to this file. -/
namespace Strips

open Finset

private theorem layers {z n : ℕ} (hz : z ≤ n) :
    (∑ i ∈ range n, if i < z then 1 else 0 : ℕ) = z := by
  rw [← sum_filter]
  have e : (range n).filter (fun i => i < z) = range z := by
    ext i
    simp only [mem_filter, mem_range]
    exact ⟨fun h => h.2, fun h => ⟨lt_of_lt_of_le h hz, h⟩⟩
  rw [e]
  simp

/-- Any bound on the parent edges in each occupied level set extends to
    descendant matchings, even at unequal multiplicities. -/
theorem matching_layers {V E : Type} (s : Finset V) (edges : Finset E)
    (l r : E → V) (z : V → ℕ) (count : E → ℕ) (bound levels : ℕ)
    (limit : ∀ v, z v ≤ levels)
    (matched : ∀ e ∈ edges, count e ≤ min (z (l e)) (z (r e)))
    (sparse : ∀ i < levels,
       (∑ e ∈ edges, if i < z (l e) ∧ i < z (r e) then 1 else 0 : ℕ) ≤
       bound * ∑ v ∈ s, if i < z v then 1 else 0) :
    (∑ e ∈ edges, count e) ≤ bound * ∑ v ∈ s, z v := by
  calc
    _ ≤ ∑ e ∈ edges, min (z (l e)) (z (r e)) := sum_le_sum matched
    _ = ∑ i ∈ range levels, ∑ e ∈ edges,
          if i < z (l e) ∧ i < z (r e) then (1 : ℕ) else 0 := by
        rw [sum_comm]
        refine sum_congr rfl fun e _ => ?_
        simp_rw [← lt_min_iff]
        exact (layers ((min_le_left _ _).trans (limit (l e)))).symm
    _ ≤ ∑ i ∈ range levels, bound * ∑ v ∈ s, if i < z v then 1 else 0 :=
        sum_le_sum (fun i hi => sparse i (mem_range.mp hi))
    _ = _ := by
        rw [← mul_sum, sum_comm]
        simp_rw [layers (limit _)]

def next (a b r x y : ℕ) := max b (r + 1 + min a (x + y) - a)

/-- One step of (2), paying for the floor only on the new edge. -/
theorem one_step {a b r x y : ℕ} (old : b ≤ r) :
    next a b r x y + a ≤ r + 1 + x + y +
      a * (if next a b r x y = b then 1 else 0) := by
  split
  · simp only [mul_one]
    omega
  · simp only [mul_zero]
    unfold next at *
    omega

/-- If a rounded cost increases a child's count by at most twice the parent
    count, all costs on a used path fit in the rounded log volume plus depth. -/
theorem budgets (w x : ℕ → ℕ) (h L : ℕ) (size : w 0 ≤ 2^L)
    (pos : 0 < w h) (inc : ∀ i < h, 2^(x i) * w (i+1) ≤ 2 * w i) :
    (∑ i ∈ range h, x i) ≤ L + h := by
  have prefixBound : ∀ j ≤ h, 2^(∑ i ∈ range j, x i) * w j ≤ 2^(L+j) := by
    intro j
    induction j with
    | zero => intro _; simpa using size
    | succ j ih =>
      intro hj
      have step := inc j hj
      have prev := ih (by omega)
      rw [sum_range_succ, pow_add, ← Nat.add_assoc, pow_succ]
      calc
        _ = 2^(∑ i ∈ range j, x i) * (2^(x j) * w (j+1)) := by rw [mul_assoc]
        _ ≤ 2^(∑ i ∈ range j, x i) * (2 * w j) := Nat.mul_le_mul_left _ step
        _ = (2^(∑ i ∈ range j, x i) * w j) * 2 := by ac_rfl
        _ ≤ _ := Nat.mul_le_mul_right _ prev
  have hp := (Nat.le_mul_of_pos_right _ pos).trans (prefixBound h le_rfl)
  exact (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp hp

/-- Along one selected edge path the endpoint costs appear only once. -/
theorem telescope (a b : ℕ) (r x y : ℕ → ℕ) (init : b ≤ r 0)
    (step : ∀ i, r (i+1) = next a b (r i) (x i) (y i)) (h : ℕ) :
    r h + a*h ≤ r 0 + h + (∑ i ∈ range h, x i) + (∑ i ∈ range h, y i) +
      a * ∑ i ∈ range h, if r (i+1) = b then 1 else 0 := by
  induction h with
  | zero => simp
  | succ h ih =>
    have bh : b ≤ r h := by
      cases h with
      | zero => exact init
      | succ j => rw [step]; exact le_max_left _ _
    have hh := one_step (a := a) (x := x h) (y := y h) bh
    rw [← step h] at hh
    rw [Nat.mul_succ, sum_range_succ, sum_range_succ, sum_range_succ, Nat.mul_add]
    omega

/-- Sum the paths and use a per-depth bound on descendants of floor edges.
    The two endpoint budgets are rounded log volumes plus depth. -/
theorem charge {E : Type} (s : Finset E) (r x y : E → ℕ → ℕ)
    (a b h q L F : ℕ) (start : b ≤ q)
    (initial : ∀ e ∈ s, r e 0 = q)
    (step : ∀ e ∈ s, ∀ i, r e (i+1) = next a b (r e i) (x e i) (y e i))
    (xsum : ∀ e ∈ s, (∑ i ∈ range h, x e i) ≤ L + h)
    (ysum : ∀ e ∈ s, (∑ i ∈ range h, y e i) ≤ L + h)
    (floors : ∀ i < h, (∑ e ∈ s, if r e (i+1) = b then 1 else 0 : ℕ) ≤ F) :
    s.card * (a*h) ≤ s.card * (q + 3*h + 2*L) + a*h*F := by
  have single : ∀ e ∈ s, a*h ≤ q + 3*h + 2*L +
      a * ∑ i ∈ range h, if r e (i+1) = b then 1 else 0 := by
    intro e he
    have ie := initial e he
    have ht := telescope a b (r e) (x e) (y e) (by omega) (step e he) h
    have hx := xsum e he
    have hy := ysum e he
    omega
  have total := sum_le_sum single
  rw [sum_add_distrib] at total
  simp only [sum_const] at total
  rw [← mul_sum, sum_comm (s := s) (t := range h)] at total
  have per := sum_le_sum (s := range h) (fun i hi => floors i (mem_range.mp hi))
  simp only [sum_const, card_range] at per
  rw [mul_assoc a h F]
  exact total.trans (Nat.add_le_add_left (Nat.mul_le_mul_left _ per) _)

theorem density {M q a h L F : ℕ} (positive : 0 < q)
    (gap : 2 * (q + 3*h + 2*L) + q ≤ 2 * (a*h))
    (upper : a*h ≤ 6*q)
    (cost : M * (a*h) ≤ M * (q + 3*h + 2*L) + a*h*F) :
    M ≤ 12*F := by
  have left := Nat.mul_le_mul_left M gap
  have right := Nat.mul_le_mul_right F upper
  apply Nat.le_of_mul_le_mul_right _ positive
  linarith

#print axioms matching_layers
#print axioms budgets
#print axioms telescope
#print axioms charge
#print axioms density

end Strips
