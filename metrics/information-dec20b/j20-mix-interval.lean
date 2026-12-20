import Mathlib.Data.Int.Basic
import Mathlib.Data.Nat.Find
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

namespace IntervalTests

def Cross (s : ℕ → ℤ) (j : ℕ) : Prop := s (j+1) ≤ 0 ∧ 0 < s j

/-- A positive value at a coarser index persists down to every finer index. -/
theorem persists {s : ℕ → ℤ} (rec : ∀ j, 2*s (j+1) ≤ s j)
    {i j : ℕ} (h : i ≤ j) (pos : 0 < s j) : 0 < s i := by
  induction h with
  | refl => exact pos
  | @step k h ih =>
    apply ih
    linarith [rec k]

theorem unique {s : ℕ → ℤ} (rec : ∀ j, 2*s (j+1) ≤ s j)
    {i j : ℕ} (a : Cross s i) (b : Cross s j) : i = j := by
  rcases lt_trichotomy i j with h | h | h
  · exact False.elim (not_lt_of_ge a.1 (persists rec h b.2))
  · exact h
  · exact False.elim (not_lt_of_ge b.1 (persists rec h a.2))

theorem classified {s : ℕ → ℤ} (rec : ∀ j, 2*s (j+1) ≤ s j)
    {L : ℕ} (endpt : s L ≤ 0) :
    0 < s 0 ↔ ∃! j, j < L ∧ Cross s j := by
  constructor
  · intro h
    have ex : ∃ j, s j ≤ 0 := ⟨L, endpt⟩
    have sm := Nat.find_spec ex
    have le := Nat.find_min' ex endpt
    have lo : 0 < Nat.find ex := Nat.pos_of_ne_zero (by
      intro e
      rw [e] at sm
      exact (not_lt_of_ge sm) h)
    let t := Nat.find ex - 1
    have ht : t + 1 = Nat.find ex := Nat.sub_add_cancel lo
    have c : Cross s t := by
      exact ⟨by rwa [ht], lt_of_not_ge (Nat.find_min ex (by omega : t < Nat.find ex))⟩
    exact ⟨t, ⟨by omega, c⟩, fun j a => unique rec a.2 c⟩
  · rintro ⟨j, ⟨_, c⟩, _⟩
    exact persists rec (Nat.zero_le _) c.2

theorem bounded {s : ℕ → ℤ} {j : ℕ} {N : ℤ}
    (rec : s j ≤ 2*s (j+1) + N) (c : Cross s j) :
    -N ≤ s (j+1) ∧ s j ≤ N := by
  rcases c with ⟨a,b⟩
  constructor <;> linarith

theorem digit (w : ℤ) (t : ℕ) :
    0 ≤ w / 2^t - 2*(w / 2^(t+1)) ∧ w / 2^t - 2*(w / 2^(t+1)) ≤ 1 := by
  rw [pow_succ]
  have h : 0 < (2:ℤ)^t := by positivity
  have hh : 0 < (2:ℤ)^t * 2 := by positivity
  have a := Int.mul_ediv_self_le (x := w) h.ne'
  have b := Int.lt_mul_ediv_self_add (x := w) h
  have c := Int.mul_ediv_self_le (x := w) hh.ne'
  have d := Int.lt_mul_ediv_self_add (x := w) hh
  constructor
  · by_contra! no
    have j : w / 2^t + 1 ≤ 2*(w / (2^t*2)) := by omega
    linarith [mul_le_mul_of_nonneg_left j h.le]
  · by_contra! no
    have j : 2*(w / (2^t*2)) + 2 ≤ w / 2^t := by omega
    linarith [mul_le_mul_of_nonneg_left j h.le]

#print axioms persists
#print axioms unique
#print axioms classified
#print axioms bounded
#print axioms digit
end IntervalTests
