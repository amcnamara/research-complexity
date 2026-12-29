import Mathlib.Tactic

/-! Counting aids for deficient prefixes. Probability laws, event
factorizations, and the matrix embedding are separate assumptions. -/
namespace LiftThree.Defect

open Finset

/-- At an invertible preceding square, each auxiliary coefficient word
determines at most one continuation of the exposed target prefix. -/
theorem tails {C X : Type*} [DecidableEq X] (coeff : Finset C) (available : Finset X)
    (predict : C → X) (cost : 2 * coeff.card ≤ available.card) :
    available.card ≤ 2 * (available \ coeff.image predict).card := by
  have e := card_image_le (f := predict) (s := coeff)
  have h := le_card_sdiff (t := available) (s := coeff.image predict)
  omega

/-- A union bound using raw counts. It permits unrelated orderings and
different bad events on every attempt. -/
theorem missAll {I X : Type*} [DecidableEq X]
    (scans : Finset I) (passes : I → Finset X) (positive : Finset X) (B : ℕ)
    (small : ∀ i ∈ scans, (passes i).card ≤ B)
    (budget : scans.card * B < positive.card) :
    ∃ x ∈ positive, ∀ i ∈ scans, x ∉ passes i := by
  have h : (scans.biUnion passes).card < positive.card := by
    calc
      _ ≤ ∑ i ∈ scans, (passes i).card := card_biUnion_le
      _ ≤ ∑ _i ∈ scans, B := sum_le_sum small
      _ = scans.card * B := by simp
      _ < _ := budget
  by_contra! contra
  have sub : positive ⊆ scans.biUnion passes := by
    intro x hx
    obtain ⟨i, hi, hp⟩ := contra x hx
    exact mem_biUnion.mpr ⟨i, hi, hp⟩
  exact (not_le.mpr h) (card_le_card sub)

/-- The same union bound for the small flats, retaining the complement size. -/
theorem halfSamples {I X : Type*} [DecidableEq X]
    (flats : Finset I) (under : I → Finset X) (allSamples : Finset X) (B : ℕ)
    (small : ∀ i ∈ flats, (under i).card ≤ B)
    (budget : 2 * (flats.card * B) ≤ allSamples.card) :
    allSamples.card ≤ 2 * (allSamples \ flats.biUnion under).card := by
  have t : (flats.biUnion under).card ≤ flats.card * B := by
    calc
      _ ≤ ∑ i ∈ flats, (under i).card := card_biUnion_le
      _ ≤ ∑ _i ∈ flats, B := sum_le_sum small
      _ = flats.card * B := by simp
  have h := le_card_sdiff (t := allSamples) (s := flats.biUnion under)
  omega

/-- No target name can recur on the exact path after all lists lost it. -/
theorem erased (has : ℕ → Prop) (s : ℕ) (none : ¬has s)
    (update : ∀ i, s ≤ i → has (i+1) → has i) :
    ∀ i, s ≤ i → ¬has i := by
  intro i hi
  induction i, hi using Nat.le_induction with
  | base => exact none
  | succ i hi ih => exact fun h => ih (update i hi h)

theorem shortage (w k c d r : ℕ) (deficit : r + k ≤ w) (small : c + d < k) :
    r + d < w - c := by omega

theorem flatSize (k t i : ℕ) (upper : t ≤ 6*k) (before : i < t) :
    2*k ≤ 8*k - i := by omega

theorem exponent (a k : ℕ) (bound : k + 3 ≤ a) :
    k*k + 5*k + a + 6 ≤ a*a := by
  nlinarith

/-- If each low history reaches all tables in at least three quarters
of an odd bank, more than half the trials carry over half the histories.
The parameter m bounds twice the total incidences from below. -/
theorem poison (N D m z : ℕ) (odd : N % 2 = 1) (nonempty : 0 < D)
    (many : 3 * N * D ≤ 2 * m)
    (caps : m ≤ z * (2 * D) + (N-z) * D) :
    N < 2 * z := by
  by_contra! h
  have hz : z ≤ N := by omega
  have low : 2 * z < N := by omega
  have eq : (N-z) * D + z * D = N * D := by
    rw [← Nat.add_mul, Nat.sub_add_cancel hz]
  have step : (2 * z) * D < N * D := Nat.mul_lt_mul_of_pos_right low nonempty
  nlinarith

end LiftThree.Defect

open LiftThree.Defect
#print axioms tails
#print axioms missAll
#print axioms halfSamples
#print axioms erased
#print axioms shortage
#print axioms flatSize
#print axioms exponent
#print axioms poison
