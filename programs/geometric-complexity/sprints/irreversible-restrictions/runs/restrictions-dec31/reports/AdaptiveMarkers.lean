import Mathlib.LinearAlgebra.Vandermonde
import Mathlib.NumberTheory.Bertrand
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Field.ZMod
import Mathlib.Tactic.Linarith

namespace AdaptiveMarkers

theorem smallPrime (b : ℕ) : ∃ q, Nat.Prime q ∧ 2^b < q ∧ q ≤ 2 * 2^b :=
  Nat.exists_prime_lt_and_le_two_mul _ (pow_ne_zero _ (by decide))

-- Combine the bits of each moment by place value before applying this lemma.
theorem uniqueWeights {q n : ℕ} [Fact q.Prime]
    (x : Fin n → ZMod q) (distinct : Function.Injective x)
    (A : Matrix (Fin n) (Fin n) ℤ)
    (moments : ∀ i j, (A i j : ZMod q) = x i ^ j.val)
    (v : Fin n → ℝ)
    (hv : Matrix.vecMul v ((Int.castRingHom ℝ).mapMatrix A) = 0) :
    v = 0 := by
  have he : (Int.castRingHom (ZMod q)).mapMatrix A = Matrix.vandermonde x := by
    ext i j
    exact moments i j
  have hn : A.det ≠ 0 := by
    intro hz
    apply Matrix.det_vandermonde_ne_zero_iff.mpr distinct
    rw [← he, ← RingHom.map_det, hz, map_zero]
  apply Matrix.eq_zero_of_vecMul_eq_zero _ hv
  rw [← RingHom.map_det]
  change (A.det : ℝ) ≠ 0
  exact_mod_cast hn

-- On the retained slice all controller inputs are zero. An active marker
-- strictly passes L and every inactive marker takes min L 0.
theorem readBit (L t : ℝ) (hL : 0 ≤ L) :
    t*L + (1-t)*min L 0 = t*L := by
  rw [min_eq_right hL, mul_zero, add_zero]

-- Ordinary parent inputs have true bits whenever the shared bound is positive.
theorem capBit (L g z β : ℝ) (hL : 0 ≤ L) (hg : 0 ≤ g)
    (hb : g ≤ β) (hz : 0 ≤ z) (bit : 0 < g → z = 0 ∨ z = β) :
    min L (min g z) = 0 ∨ min L (min g z) = min L g := by
  rcases hg.eq_or_lt with h|h
  · right
    rw [← h, min_eq_left hz]
  rcases bit h with hz'|hz'
  · left
    rw [hz', min_eq_right hg, min_eq_right hL]
  · right
    rw [hz', min_eq_left hb]

theorem original (v : ℝ) : max (v-0) 0 - max (-v-0) 0 = v := by
  simp only [sub_zero]
  rcases le_total 0 v with h|h
  · rw [max_eq_left h, max_eq_right (neg_nonpos.mpr h), sub_zero]
  · rw [max_eq_right h, max_eq_left (neg_nonneg.mpr h), zero_sub, neg_neg]

theorem hidden (v e : ℝ) (lo : -e < v) (hi : v < e) :
    max (v-e) 0 = 0 ∧ max (-v-e) 0 = 0 := by
  constructor <;> apply max_eq_right <;> linarith

#print axioms smallPrime
#print axioms uniqueWeights
#print axioms readBit
#print axioms capBit
#print axioms original
#print axioms hidden
end AdaptiveMarkers
