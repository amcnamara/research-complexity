import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The two incidence counts for columns tested against a common row cube. -/
namespace Coupled
open Finset

variable {I J P : Type} [Fintype I] [Fintype J] [Fintype P]

/-- A port missing on a column is missing on a row when the unique answers
at that column exhaust more choices than its list. -/
theorem someRow {V : Type} [DecidableEq V] (answers : I → V) (L : Finset V)
    (A : I → Bool) (B : Bool)
    (size : L.card < Fintype.card I) (uniq : Function.Injective answers)
    (decode : ∀ i, A i = true → B = false → answers i ∈ L)
    (absent : B = false) : ∃ i, A i = false := by
  by_contra h
  have hs : (univ.image answers) ⊆ L := by
    intro v hv
    obtain ⟨i, _, rfl⟩ := mem_image.mp hv
    exact decode i (by cases hi : A i <;> simp_all) absent
  have hle := card_le_card hs
  rw [card_image_of_injective _ uniq, card_univ] at hle
  exact (Nat.not_le.mpr size) hle

/-- D counts misses of the row union by each column. R counts row holes
inside the same union. A missing port used by a column belongs to K.
The counts may be weighted. Each column misses weight at least a. -/
theorem incidence (R : I → P → ℕ) (D : J → P → ℕ) (K : P → ℕ)
    (l w a : ℕ)
    (rows : ∀ p, K p ≤ ∑ i, R i p)
    (cols : ∀ p, (∑ j, D j p) ≤ l * K p)
    (hit : ∀ j, a ≤ ∑ p, D j p)
    (cut : ∀ i j, (∑ p, R i p) ≤ (∑ p, D j p) + w) :
    Fintype.card J * a ≤ Fintype.card I * l * (a + w) := by
  let s := Fintype.card J
  let q := Fintype.card I
  let z := ∑ p, K p
  have hD : (∑ j, ∑ p, D j p) ≤ l * z := by
    rw [sum_comm]
    unfold z
    rw [mul_sum]
    exact sum_le_sum fun p _ => cols p
  have hR : z ≤ ∑ i, ∑ p, R i p := by
    rw [sum_comm]
    exact sum_le_sum fun p _ => rows p
  have hs : s * a ≤ l * z := by
    have h : (∑ _j : J, a) ≤ ∑ j, ∑ p, D j p :=
      sum_le_sum fun j _ => hit j
    simpa [s] using h.trans hD
  have hbound : s * z ≤ q * (l * z + s * w) := by
    calc
      _ ≤ s * ∑ i, ∑ p, R i p := Nat.mul_le_mul_left _ hR
      _ = ∑ i, ∑ _j : J, ∑ p, R i p := by simp [s, mul_sum]
      _ ≤ ∑ _i : I, ∑ j, ((∑ p, D j p) + w) :=
          sum_le_sum fun i _ => sum_le_sum fun j _ => cut i j
      _ = q * ((∑ j, ∑ p, D j p) + s * w) := by simp [q, s, sum_add_distrib]
      _ ≤ _ := Nat.mul_le_mul_left _ (Nat.add_le_add_right hD _)
  by_cases hz : z = 0
  · have hzero : s * a = 0 := Nat.eq_zero_of_le_zero (by simpa [hz] using hs)
    change s * a ≤ _
    rw [hzero]
    exact Nat.zero_le _
  · change s * a ≤ q * l * (a + w)
    apply Nat.le_of_mul_le_mul_right _ (Nat.pos_of_ne_zero hz)
    calc
      _ = (s * z) * a := by ring
      _ ≤ (q * (l * z + s * w)) * a := Nat.mul_le_mul_right a hbound
      _ = q * (l * z * a + (s * a) * w) := by ring
      _ ≤ q * (l * z * a + (l * z) * w) :=
          Nat.mul_le_mul_left q (Nat.add_le_add_left (Nat.mul_le_mul_right w hs) _)
      _ = _ := by ring

/-- Monotone bin comparison after putting back all allowed union bits.
The ambient negative score b can lie arbitrarily far above the last bin. -/
theorem truncate (low high b L r W : ℕ) (hp : 0 < L) (hr : W < r * L)
    (hl : low ≤ W) (hh : high ≤ W) (hb : high ≤ b)
    (cut : min (r-1) (b / L) ≤ min (r-1) (low / L)) :
    high < low + L := by
  have hlo : low / L < r := (Nat.div_lt_iff_lt_mul hp).mpr (lt_of_le_of_lt hl hr)
  have hhi : high / L < r := (Nat.div_lt_iff_lt_mul hp).mpr (lt_of_le_of_lt hh hr)
  have h : high / L ≤ low / L :=
    le_trans (le_min (by omega) (Nat.div_le_div_right hb)) (cut.trans (min_le_right _ _))
  have h' := (Nat.div_lt_iff_lt_mul hp).mp (Nat.lt_succ_of_le h)
  rw [Nat.succ_mul] at h'
  exact lt_of_lt_of_le h' (Nat.add_le_add_right (Nat.div_mul_le_self _ _) _)

#print axioms someRow
#print axioms incidence
#print axioms truncate
end Coupled
