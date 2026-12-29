import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.Ring.Int

/-! A pointwise charge for any paired odd and even paths. The relation
between a word tie and a nondecreasing wire is supplied by the circuit. -/
namespace MarkerBank
open Finset

theorem one (a b : ℕ) (live zero first later other : Bool)
    (le : a ≤ b) (tie : a = b → first ≤ later)
    (pos : live = true → first = true)
    (neg : zero = true → other = false) :
    (!later).toNat + other.toNat + a ≤
      (!live).toNat + (!zero).toNat + b := by
  have fall : first = true → later = false → a < b := by
    intro f g
    have ne : a ≠ b := by
      intro h
      have w := tie h
      rw [f, g] at w
      exact (by decide : ¬(true ≤ false)) w
    omega
  clear tie
  cases live <;> cases zero <;> cases first <;> cases later <;> cases other <;>
    simp_all <;> omega

/-- Telescope over insertion positions for one pair of data values. -/
theorem path (err missing word : ℕ → ℕ)
    (step : ∀ i, err i + word i ≤ missing i + word (i+1)) (m : ℕ) :
    (∑ i ∈ range m, err i) + word 0 ≤
      (∑ i ∈ range m, missing i) + word m := by
  induction m with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, sum_range_succ]
    have h := step n
    omega

/-- Sum the paired charges. No independence of marker replies is needed. -/
theorem total {Y : Type} (ys : Finset Y) (err missing word : Y → ℕ → ℕ)
    (m k : ℕ)
    (step : ∀ y i, err y i + word y i ≤ missing y i + word y (i+1))
    (limit : ∀ y, word y m < 2^k) :
    (∑ y ∈ ys, ∑ i ∈ range m, err y i) ≤
      (∑ y ∈ ys, ∑ i ∈ range m, missing y i) + ys.card * (2^k-1) := by
  have each : ∀ y, (∑ i ∈ range m, err y i) ≤
      (∑ i ∈ range m, missing y i) + (2^k-1) := by
    intro y
    have a := path (err y) (missing y) (word y) (step y) m
    have b := limit y
    omega
  have h := Finset.sum_le_sum (s := ys) (fun y _ => each y)
  simpa [sum_add_distrib] using h

/-- Four times the polynomial for a single clipped group, over integers. -/
theorem threshold (d t u : ℕ) :
    0 < (4*(d:ℤ) - 2 - 4*(t:ℤ)) * (u:ℤ) - 1 ↔
      t < d ∧ 0 < u := by
  constructor
  · intro h
    constructor
    · by_contra hn
      have a : 4*(d:ℤ) - 2 - 4*(t:ℤ) ≤ 0 := by omega
      have b := mul_nonpos_of_nonpos_of_nonneg a (Int.natCast_nonneg u)
      omega
    · by_contra hn
      have : u = 0 := by omega
      subst u
      simp at h
  · rintro ⟨a,b⟩
    have c : 2 ≤ 4*(d:ℤ) - 2 - 4*(t:ℤ) := by omega
    have h := mul_le_mul_of_nonneg_right c (Int.natCast_nonneg u)
    omega

#print axioms one
#print axioms path
#print axioms total
#print axioms threshold
end MarkerBank
