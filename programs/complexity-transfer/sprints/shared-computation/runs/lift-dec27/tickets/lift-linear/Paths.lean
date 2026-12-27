import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Tactic.Ring

namespace LiftLinear

open Finset

private theorem twice (n : ℕ) : 2 * n.choose 2 + n = n^2 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Nat.choose_succ_succ, Nat.choose_one_right]
    calc
      _ = (2 * n.choose 2 + n) + (2*n + 1) := by ring
      _ = (n+1)^2 := by rw [ih]; ring

private theorem excess (n : ℕ) : (n-1)^2 ≤ 2 * n.choose 2 := by
  cases n with
  | zero => simp
  | succ n =>
    have e := twice (n+1)
    rw [show (n+1)^2 = n^2 + 2*n + 1 by ring] at e
    simp only [Nat.add_sub_cancel]
    omega

/-- The hits of an edge are walk identifiers, with repeated visits merged.
    Every walk counted in X uses some crossing edge in B. -/
theorem distinct_edges {E W : Type} [DecidableEq W]
    (B : Finset E) (hits : E → Finset W) (X : Finset W) (C t : ℕ)
    (many : 8*t ≤ X.card) (cross : X ⊆ B.biUnion hits)
    (collisions : ∑ e ∈ B, (hits e).card.choose 2 ≤ C*t) :
    4*t ≤ B.card ∨ 8*t ≤ C*B.card := by
  let f := fun e => (hits e).card - 1
  have h₁ : 8*t ≤ B.card + ∑ e ∈ B, f e := by
    calc
      _ ≤ X.card := many
      _ ≤ (B.biUnion hits).card := card_le_card cross
      _ ≤ ∑ e ∈ B, (hits e).card := card_biUnion_le
      _ ≤ ∑ e ∈ B, (1 + f e) := sum_le_sum fun e _ => by unfold f; omega
      _ = _ := by simp [sum_add_distrib]
  have h₂ : (∑ e ∈ B, f e)^2 ≤ B.card * (2*(C*t)) := by
    calc
      _ ≤ B.card * ∑ e ∈ B, (f e)^2 := by
        simpa using sum_mul_sq_le_sq_mul_sq B (fun _ => (1 : ℕ)) f
      _ ≤ _ := Nat.mul_le_mul_left _ (by
        calc
          _ ≤ ∑ e ∈ B, 2 * (hits e).card.choose 2 := sum_le_sum fun _ _ => excess _
          _ = _ := (Finset.mul_sum ..).symm
          _ ≤ _ := Nat.mul_le_mul_left 2 collisions)
  by_cases h : 4*t ≤ B.card
  · exact .inl h
  right
  have e : (8*t)*(2*t) ≤ (C*B.card)*(2*t) := by
    calc
      _ = (4*t)^2 := by ring
      _ ≤ (∑ i ∈ B, f i)^2 := Nat.pow_le_pow_left (by omega) _
      _ ≤ _ := h₂
      _ = _ := by ring
  exact Nat.le_of_mul_le_mul_right e (by omega)

/-- A middle shore has enough marks unless many private paths were split.
    The size bound uses the retained marks and the cap counts the paths
    at marks inside the shore plus any others split by a boundary edge. -/
theorem middle_side (R t base total side marks boundary : ℕ)
    (size : 7*R*t ≤ 8*total) (middle : total ≤ 3*side)
    (budget : 16*base ≤ R*t) (long : 0 < R)
    (cap : side ≤ base + R*(marks+boundary)) :
    t ≤ 8*marks ∨ t ≤ 16*boundary := by
  by_cases h : t ≤ 16*boundary
  · exact .inr h
  left
  by_contra hc
  have a := Nat.mul_lt_mul_of_pos_left
    (show 16*(marks+boundary) < 3*t by omega) long
  rw [show R * (16*(marks+boundary)) = 16*(R*(marks+boundary)) by ring,
      show R*(3*t) = 3*(R*t) by ring] at a
  rw [Nat.mul_assoc] at size
  omega

/-- Include a final virtual zero in the sequence. -/
theorem transition (f : ℕ → Bool) (k : ℕ)
    (start : f 0 = true) (stop : f k = false) :
    ∃ i < k, f i = true ∧ f (i+1) = false := by
  induction k with
  | zero => simp [start] at stop
  | succ k ih =>
    cases h : f k with
    | false =>
      obtain ⟨i,hi,p⟩ := ih h
      exact ⟨i,Nat.lt_succ_of_lt hi,p⟩
    | true => exact ⟨k,Nat.lt_succ_self _,h,stop⟩

#print axioms LiftLinear.distinct_edges
#print axioms LiftLinear.middle_side
#print axioms LiftLinear.transition
end LiftLinear
