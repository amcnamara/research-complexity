import Mathlib.Data.Nat.Log
import Mathlib.Data.Finset.Lattice.Fold
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/- The threshold step, outside equality test and final integer budget.
   Child answers away from their specified index can be arbitrary. -/
namespace SharedWindow
open Finset

/-- At lower weight t, child (t-j) is asked to certify j+1 tokens.
    Invalid child indices may be filled with false. -/
def tokens (t w : ℕ) (child : ℕ → Bool) : ℕ :=
  (range (t+1)).sup fun j => if j ≤ w ∧ child (t-j) then j+1 else 0

theorem full (t w : ℕ) (child : ℕ → Bool)
    (le : w ≤ t) (hit : child (t-w)) : w+1 ≤ tokens t w child := by
  unfold tokens
  have hw : w ∈ range (t+1) := mem_range.mpr (by omega)
  apply le_trans _ (le_sup (f := fun j => if j ≤ w ∧ child (t-j) then j+1 else 0) hw)
  simp [hit]

theorem short (t w : ℕ) (child : ℕ → Bool)
    (miss : w ≤ t → child (t-w) = false) : tokens t w child ≤ w := by
  unfold tokens
  apply Finset.sup_le
  intro j hj
  have hj' := mem_range.mp hj
  split
  · next h =>
      by_cases he : j = w
      · subst j
        have := miss (by omega)
        simp [this] at h
      · have := h.1
        omega
  · omega

variable {I : Type} (bins : Finset I) (w : I → ℕ) (child : I → ℕ → Bool)

theorem accept (t : ℕ) (bottom : ∑ i ∈ bins, w i = t)
    (hits : ∀ i ∈ bins, child i (t - w i)) :
    t + bins.card ≤ ∑ i ∈ bins, tokens t (w i) (child i) := by
  have h : ∑ i ∈ bins, (w i + 1) ≤ ∑ i ∈ bins, tokens t (w i) (child i) := by
    apply sum_le_sum
    intro i hi
    apply full _ _ _ _ (hits i hi)
    rw [← bottom]
    exact single_le_sum (f := w) (fun _ _ => Nat.zero_le _) hi
  simpa [sum_add_distrib, bottom] using h

theorem reject (t g : ℕ) (arity : g < bins.card)
    (top : ∑ i ∈ bins, w i ≤ t+g)
    (misses : ∀ i ∈ bins, w i ≤ t → child i (t - w i) = false) :
    ∑ i ∈ bins, tokens t (w i) (child i) < t + bins.card := by
  have h : ∑ i ∈ bins, tokens t (w i) (child i) ≤ ∑ i ∈ bins, w i :=
    sum_le_sum fun i hi => short _ _ _ (misses i hi)
  omega

/-- A parent has outside weight o. The removed bin has weight w.
    On a matched child the only passing guess of its weight is w. -/
theorem unique (a t o w j : ℕ) (matched : o + w + t = a) :
    (a ≤ o + (t+j) ∧ j ≤ w) ↔ j = w := by omega

/-- The actual parent outside equality follows at that guess. -/
theorem parent (a t o w : ℕ) (matched : o + w + t = a) :
    o + (t+w) = a := by omega

/-- Lifting a threshold on the exterior through one bin. -/
theorem outside (a t o w b : ℕ) (cap : w ≤ b) :
    a ≤ o + w + t ↔ ∃ j ≤ b, a ≤ o + (t+j) ∧ j ≤ w := by
  constructor
  · exact fun h => ⟨w,cap,by omega,le_rfl⟩
  · rintro ⟨j,_,h,h'⟩
    omega

/-- Rank loss for an intersection with a locally absent equation. -/
theorem sameRank (r s j : ℕ) (sat : Prop) (keep : sat → s = r)
    (drop : ¬sat → s < r) (matchWeight : j = r) : j ≤ s ↔ sat := by
  by_cases h : sat
  · simp [h,keep h,matchWeight]
  · have := drop h
    simp [h, show ¬ j ≤ s by omega]

/-- The width-eight bound includes both extreme ranks. -/
theorem budget (D v : ℕ) (big : 1000000 ≤ v) (cut : 10000 * D ≤ 9 * v) :
    Nat.clog 2 ((D+8)/8) + 17 ≤ Nat.clog 2 (16*v) := by
  have hb := Nat.clog_mono_right 2 (show 2^17 ≤ 16*v by omega)
  rw [Nat.clog_pow 2 17 (by decide)] at hb
  have ht := (show (D+8)/8 * 2^17 ≤ 16*v by omega).trans
    (Nat.le_pow_clog (b := 2) (by decide) (16*v))
  have split : 2 ^ Nat.clog 2 (16*v) =
      2 ^ (Nat.clog 2 (16*v) - 17) * 2 ^ 17 := by
    rw [← pow_add, Nat.sub_add_cancel hb]
  rw [split] at ht
  have hle := Nat.le_of_mul_le_mul_right ht (Nat.pow_pos (by decide : 0 < 2))
  have := (Nat.le_pow_iff_clog_le (by decide : 1 < 2)).mp hle
  omega

#print axioms accept
#print axioms reject
#print axioms unique
#print axioms parent
#print axioms outside
#print axioms sameRank
#print axioms budget
end SharedWindow
