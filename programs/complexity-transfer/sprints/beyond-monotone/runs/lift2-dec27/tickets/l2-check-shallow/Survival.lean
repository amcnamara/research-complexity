import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Ring

/-! A finite star-count bound for dependent coordinates.
The cyclic permutation rotates the three values at one site. cost is
one for a star and two for a fixed bit. All arithmetic is integral. -/
namespace ShallowReview
open Finset

variable {ι Ω : Type*} [Fintype Ω]

def triple (e : Equiv.Perm Ω) (g : Ω → ℕ) (x : Ω) : ℕ :=
  g x + g (e x) + g (e (e x))

lemma triple_sum (e : Equiv.Perm Ω) (g : Ω → ℕ) :
    ∑ x, triple e g x = 3 * ∑ x, g x := by
  unfold triple
  rw [sum_add_distrib, sum_add_distrib, Equiv.sum_comp e g,
      Equiv.sum_comp e (fun x => g (e x)), Equiv.sum_comp e g]
  ring

omit [Fintype Ω] in
lemma triple_mul (e : Equiv.Perm Ω) (g h : Ω → ℕ)
    (stable : ∀ x, h (e x) = h x) (x : Ω) :
    triple e (fun y => h y * g y) x = h x * triple e g x := by
  simp only [triple, stable, Nat.mul_add]

-- The three masses consist of the star a and two fixed bits b, c.
lemma site {a b c d : ℕ} (hd : 1 ≤ d) (hm : a+b+c ≤ d*a) :
    d * (a+2*b+2*c) ≤ (2*d-1) * (a+b+c) := by
  have e : (2*d-1) * (a+b+c) + (a+b+c) = 2*d*(a+b+c) := by
    rw [← Nat.succ_mul, Nat.succ_eq_add_one, Nat.sub_add_cancel (by omega)]
  have p : d * (a+2*b+2*c) + d*a = 2*d*(a+b+c) := by ring
  omega

-- In (7), theta = 1/q. The two fill ratios have sum at most 5q/2.
lemma scaled_site {a b c q : ℕ} (hq : 2 ≤ q) (h : 2*(b+c) ≤ 5*(q*a)) :
    (3*q) * (a+2*b+2*c) ≤ (2*(3*q)-1) * (a+b+c) := by
  apply site (by omega)
  have hw : 2*a ≤ q*a := Nat.mul_le_mul_right a hq
  rw [Nat.mul_assoc]
  omega

variable [DecidableEq ι] (m : Ω → ℕ) (cost : ι → Ω → ℕ)
    (rot : ι → Equiv.Perm Ω) (d : ℕ)
    (stable : ∀ i j, j ≠ i → ∀ x, cost j (rot i x) = cost j x)
    (ratio : ∀ i x, d * triple (rot i) (fun y => m y * cost i y) x ≤
      (2*d-1) * triple (rot i) m x)

include stable ratio in
theorem moment (s : Finset ι) :
    d ^ s.card * (∑ x, m x * ∏ i ∈ s, cost i x) ≤
        (2*d-1) ^ s.card * ∑ x, m x := by
  induction s using Finset.induction_on with
  | empty => simp
  | @insert i s hi ih =>
    let h (x : Ω) := ∏ j ∈ s, cost j x
    have fixed : ∀ x, h (rot i x) = h x := by
      intro x
      exact prod_congr rfl fun j hj =>
        stable i j (by intro e; exact hi (e ▸ hj)) x
    have step : d * (∑ x, h x * (m x * cost i x)) ≤ (2*d-1) * ∑ x, h x * m x := by
      have t : ∀ x, d * triple (rot i) (fun y => h y * (m y * cost i y)) x ≤
          (2*d-1) * triple (rot i) (fun y => h y * m y) x := by
        intro x
        rw [triple_mul _ _ _ fixed, triple_mul _ _ _ fixed,
            Nat.mul_left_comm, Nat.mul_left_comm (2*d-1)]
        exact Nat.mul_le_mul_left _ (ratio i x)
      have bound := sum_le_sum (s := univ) (fun x _ => t x)
      rw [← mul_sum, ← mul_sum, triple_sum, triple_sum,
          Nat.mul_left_comm, Nat.mul_left_comm (2*d-1)] at bound
      exact Nat.le_of_mul_le_mul_left bound (by decide)
    rw [card_insert_of_not_mem hi, pow_succ, pow_succ]
    simp_rw [prod_insert hi]
    calc
      _ = d^s.card * (d * ∑ x, h x * (m x * cost i x)) := by
        rw [Nat.mul_assoc]
        congr 2
        exact sum_congr rfl fun x _ => by dsimp [h]; ring
      _ ≤ d^s.card * ((2*d-1) * ∑ x, h x * m x) := Nat.mul_le_mul_left _ step
      _ = (2*d-1) * (d^s.card * ∑ x, m x * ∏ j ∈ s, cost j x) := by
        simp only [h, Nat.mul_comm, Nat.mul_assoc, Nat.mul_left_comm]
      _ ≤ (2*d-1) * ((2*d-1)^s.card * ∑ x, m x) := Nat.mul_le_mul_left _ ih
      _ = _ := by ring

include stable ratio in
theorem lower_tail (s : Finset ι) (bad : Finset Ω) (t : ℕ)
    (few : ∀ x ∈ bad, 2^(s.card-t) ≤ ∏ i ∈ s, cost i x) :
    d^s.card * (2^(s.card-t) * ∑ x ∈ bad, m x) ≤ (2*d-1)^s.card * ∑ x, m x := by
  apply le_trans _ (moment m cost rot d stable ratio s)
  apply Nat.mul_le_mul_left
  rw [mul_sum]
  apply le_trans _ (sum_le_sum_of_subset (f := fun x => m x * ∏ i ∈ s, cost i x)
    (subset_univ bad))
  apply sum_le_sum
  intro x hx
  rw [Nat.mul_comm]
  exact Nat.mul_le_mul_left _ (few x hx)

#print axioms site
#print axioms scaled_site
#print axioms moment
#print axioms lower_tail
end ShallowReview
