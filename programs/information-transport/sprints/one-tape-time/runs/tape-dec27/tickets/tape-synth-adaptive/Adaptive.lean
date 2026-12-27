import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring

/-! Physical grid labels and averaging with split-labelled outcomes.
Here b and d stand for half of B and D in (2) of halves.md. -/
namespace MovingHalf
open Finset

def pos (R D B r g j : ℕ) := r + R * (g + D*j/B)

variable {R D B G r g j r' g' k : ℕ}

private theorem spacing (bp : 0 < B) (room : B*G ≤ D) (jk : j < k) :
    D*j/B + G ≤ D*k/B := by
  apply (Nat.le_div_iff_mul_le bp).mpr
  rw [Nat.add_mul, Nat.mul_comm G B]
  exact (Nat.add_le_add (Nat.div_mul_le_self (D*j) B) room).trans
    (by simpa [Nat.mul_add] using Nat.mul_le_mul_left D jk)

private theorem earlier (hr : r < R) {u v : ℕ} (h : u < v) :
    r + R*u < R*v := by
  have step : R * (u+1) ≤ R*v := Nat.mul_le_mul_left R h
  rw [Nat.mul_succ] at step
  omega

theorem inRange (bp : 0 < B) (room : B*G ≤ D)
    (hr : r < R) (hg : g < G) (hj : j < B) : pos R D B r g j < R*D := by
  have gap := spacing bp room hj
  rw [Nat.mul_div_cancel D bp] at gap
  exact earlier hr (by omega : g + D*j/B < D)

private theorem beforeColumn (bp : 0 < B) (room : B*G ≤ D)
    (hr : r < R) (hg : g < G) (hj : j < k) :
    pos R D B r g j < pos R D B r' g' k := by
  have gap := spacing bp room hj
  exact (earlier hr (by omega : g + D*j/B < g' + D*k/B)).trans_le
    (Nat.le_add_left _ r')

theorem unique (bp : 0 < B) (room : B*G ≤ D) (hr : r < R) (hg : g < G)
    (hr' : r' < R) (hg' : g' < G) (same : pos R D B r g j = pos R D B r' g' k) :
    r = r' ∧ g = g' ∧ j = k := by
  rcases lt_trichotomy j k with h|h|h
  · exact ((beforeColumn bp room hr hg h).ne same).elim
  · subst k
    unfold pos at same
    rcases lt_trichotomy g g' with f|f|f
    · have e := earlier hr (Nat.add_lt_add_right f (D*j/B))
      omega
    · subst g'
      exact ⟨Nat.add_right_cancel same, rfl, rfl⟩
    · have e := earlier hr' (Nat.add_lt_add_right f (D*j/B))
      omega
  · exact ((beforeColumn bp room hr' hg' h).ne same.symm).elim

variable {b d a : ℕ}

theorem opposite (hb : 0 < b) :
    pos R (2*d) (2*b) r g (b+j) = pos R (2*d) (2*b) r g j + R*d := by
  unfold pos
  rw [show 2*d*(b+j) = 2*d*j + 2*b*d by ring, Nat.add_mul_div_left _ _ (by omega)]
  ring

def inside (a H t : ℕ) : ℕ := if a ≤ t ∧ t < a+H then 1 else 0

/-- All half intervals split this very same block into b and b positions. -/
theorem block (hb : 0 < b) (room : (2*b)*G ≤ 2*d) (hr : r < R)
    (hg : g < G) (ha : a ≤ R*d) :
    ∑ j ∈ range (2*b), inside a (R*d) (pos R (2*d) (2*b) r g j) = b := by
  have bp : 0 < 2*b := by omega
  have pair (i) (hi : i ∈ range b) :
      inside a (R*d) (pos R (2*d) (2*b) r g i) +
      inside a (R*d) (pos R (2*d) (2*b) r g (b+i)) = 1 := by
    have endp := inRange bp room hr hg
      (show b+i < 2*b from by have := mem_range.mp hi; omega)
    rw [opposite hb, show R*(2*d) = R*d + R*d by ring] at endp
    rw [opposite hb]
    unfold inside
    split <;> split <;> omega
  -- Split just the summation length, keeping the column denominator intact.
  rw [show range (2*b) = range (b+b) by rw [two_mul], sum_range_add,
      ← sum_add_distrib, sum_congr rfl pair]
  simp

#print axioms inRange
#print axioms unique
#print axioms opposite
#print axioms block
end MovingHalf

namespace MovingHalf
open Finset
variable {X O I : Type}

/-- O can be the set of allowed pairs of split and safe rectangle.
    For indicators f, cap bounds the count on the SAME S for each pair. -/
theorem mixed (S : Finset X) (T : Finset O) (f : O → X → ℝ) (w : O → ℝ)
    (ε : ℝ) (nonneg : ∀ o ∈ T, 0 ≤ w o) (law : ∑ o ∈ T, w o = 1)
    (cap : ∀ o ∈ T, ∑ x ∈ S, f o x ≤ S.card * ε) :
    ∑ x ∈ S, ∑ o ∈ T, w o * f o x ≤ S.card * ε := by
  rw [sum_comm]
  calc
    _ ≤ ∑ o ∈ T, w o * (S.card * ε) := by
      apply sum_le_sum
      intro o ho
      rw [← mul_sum]
      exact mul_le_mul_of_nonneg_left (cap o ho) (nonneg o ho)
    _ = _ := by rw [← sum_mul, law, one_mul]

private theorem small (S : Finset X) (s : S.Nonempty) (f : X → ℝ) (ε : ℝ)
    (cost : ∑ x ∈ S, f x ≤ S.card * ε) : ∃ x ∈ S, f x ≤ ε := by
  by_contra fail
  have h (x) (hx : x ∈ S) : ε < f x :=
    lt_of_not_ge (fun he ↦ fail ⟨x,hx,he⟩)
  have bad := sum_lt_sum_of_nonempty s h
  rw [sum_const, nsmul_eq_mul] at bad
  exact not_lt_of_ge cost bad

theorem witness (S : Finset X) (s : S.Nonempty) (T : Finset O) (f : O → X → ℝ)
    (w : O → ℝ) (ε : ℝ) (nonneg : ∀ o ∈ T, 0 ≤ w o) (law : ∑ o ∈ T, w o = 1)
    (cap : ∀ o ∈ T, ∑ x ∈ S, f o x ≤ S.card * ε) :
    ∃ x ∈ S, ∑ o ∈ T, w o * f o x ≤ ε :=
  small S s _ ε (mixed S T f w ε nonneg law cap)

/-- Choosing from a previously fixed menu after seeing the word
    incurs at most the menu size as a factor in the probability bound. -/
theorem menu (S : Finset X) (s : S.Nonempty) (A : Finset I) (p : I → X → ℝ) (ε : ℝ)
    (nonneg : ∀ i ∈ A, ∀ x ∈ S, 0 ≤ p i x)
    (cost : ∀ i ∈ A, ∑ x ∈ S, p i x ≤ S.card * ε) :
    ∃ x ∈ S, ∀ i ∈ A, p i x ≤ A.card * ε := by
  have total : ∑ x ∈ S, ∑ i ∈ A, p i x ≤ S.card * (A.card * ε) := by
    rw [sum_comm]
    calc
      _ ≤ ∑ _i ∈ A, (S.card : ℝ) * ε := sum_le_sum cost
      _ = _ := by rw [sum_const, nsmul_eq_mul]; ring
  obtain ⟨x,hx,low⟩ := small S s (fun x ↦ ∑ i ∈ A, p i x) _ total
  exact ⟨x, hx, fun i hi ↦
    (single_le_sum (f := fun j ↦ p j x) (fun j hj ↦ nonneg j hj x hx) hi).trans low⟩

#print axioms mixed
#print axioms witness
#print axioms menu
end MovingHalf
