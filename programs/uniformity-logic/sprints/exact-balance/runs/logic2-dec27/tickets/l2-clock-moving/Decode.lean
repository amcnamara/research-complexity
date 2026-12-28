import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Data.Finset.Card

namespace MovingDecode
open Finset

-- For each panel there is a separate received word. Compare both
-- candidates against that word at the panel supplied by separation.
theorem identify {Panel Word Observation : Type}
    (dis : Panel → Word → Observation → ℝ) (pair : Panel → Word → Word → ℝ)
    (tri : ∀ f x y z, pair f x y ≤ dis f x z + dis f y z)
    (truth guess : Word) (obs : Panel → Observation)
    (δ ρ err : ℝ) (d : Word → Word → ℝ)
    (sep : δ ≤ d truth guess → ∃ f, ρ ≤ pair f truth guess)
    (fit : ∀ f, dis f guess (obs f) ≤ err)
    (data : ∀ f, dis f truth (obs f) ≤ err)
    (margin : 2*err < ρ) :
    d truth guess < δ := by
  by_contra! far
  obtain ⟨f, hf⟩ := sep far
  linarith [tri f truth guess (obs f), fit f, data f]

-- A small exceptional input set contaminates at most one coordinate
-- per member on each leaf. Count a repeated leaf again.
theorem exposure {L I : Type} [DecidableEq I]
    (leaves : Finset L) (bad : Finset I) (f : L → I → I) :
    (leaves.biUnion fun l => bad.image (f l)).card ≤ leaves.card * bad.card := by
  calc
    _ ≤ ∑ l ∈ leaves, (bad.image (f l)).card := card_biUnion_le
    _ ≤ ∑ _l ∈ leaves, bad.card := sum_le_sum fun _ _ => card_image_le
    _ = _ := by simp

-- At most q^5 of the q^6 grid columns can have more than N/q^5
-- ambiguous entries. Other columns have at most N/q errors.
theorem columns (U : Finset ℕ) (a e : ℕ → ℝ) (q N : ℝ)
    (grid : (U.card:ℝ) = q^6)
    (qpos : 1 ≤ q) (mass : ∑ i ∈ U, a i ≤ N)
    (ha : ∀ i ∈ U, 0 ≤ a i)
    (capacity : ∀ i ∈ U, e i ≤ N)
    (close : ∀ i ∈ U, q^5*a i ≤ N → q*e i ≤ N) :
    (∑ i ∈ U, e i) ≤ 2*q^5*N := by
  have hq : 0 < q := by linarith
  have hN : 0 ≤ N := le_trans (sum_nonneg ha) mass
  have h : ∀ i ∈ U, q*e i ≤ N + q^6*a i := by
    intro i hi
    have eq : q^6 * a i = q * (q^5 * a i) := by ring
    rw [eq]
    rcases le_or_gt (q^5*a i) N with lo | big
    · exact (close i hi lo).trans (le_add_of_nonneg_right
        (mul_nonneg hq.le (mul_nonneg (pow_nonneg hq.le _) (ha i hi))))
    · exact (mul_le_mul_of_nonneg_left ((capacity i hi).trans big.le) hq.le).trans
        (le_add_of_nonneg_left hN)
  have hs := sum_le_sum h
  rw [← mul_sum, sum_add_distrib, sum_const, nsmul_eq_mul, grid, ← mul_sum] at hs
  apply le_of_mul_le_mul_left _ hq
  calc
    _ ≤ q^6*N + q^6*N := hs.trans (add_le_add_left
        (mul_le_mul_of_nonneg_left mass (pow_nonneg hq.le _)) _)
    _ = q*(2*q^5*N) := by ring

#print axioms identify
#print axioms exposure
#print axioms columns
end MovingDecode
