import Mathlib.Data.Nat.Find
import Mathlib.Algebra.Order.Ring.Nat
import Mathlib.Algebra.Order.Monoid.Unbundled.Pow

namespace TorusBoundary

-- Scores count passed thresholds, with one extra level for nonemptiness.
def threshold (d r : ℕ) := 2 ^ (d+1) - 2 ^ (d-r)

theorem positive (d r : ℕ) : 0 < threshold d r := by
  have h : (2 : ℕ) ^ (d-r) < 2 ^ (d+1) :=
    Nat.pow_lt_pow_right (by decide) (by omega)
  unfold threshold
  omega

theorem ordered {d r t : ℕ} (h : r < t) (ht : t ≤ d) :
    threshold d r < threshold d t := by
  have hs : (2 : ℕ) ^ (d-t) < 2 ^ (d-r) :=
    Nat.pow_lt_pow_right (by decide) (by omega)
  have hu : (2 : ℕ) ^ (d-r) < 2 ^ (d+1) :=
    Nat.pow_lt_pow_right (by decide) (by omega)
  unfold threshold
  omega

-- The largest attained index + 1, or zero if there is no such index.
def score (d x : ℕ) : ℕ :=
  Nat.findGreatest (fun j => j = 0 ∨ threshold d (j-1) ≤ x) (d+1)

theorem at_rank {r d : ℕ} (hr : r ≤ d) : score d (threshold d r) = r+1 := by
  unfold score
  apply Nat.findGreatest_eq_iff.mpr
  refine ⟨by omega, by simp, ?_⟩
  · intro n hn hnd
    have h := ordered (d := d) (r := r) (t := n-1) (by omega) (by omega)
    omega

theorem below_rank {r d : ℕ} (_hr : r ≤ d) :
    score d (threshold d r - 1) ≤ r := by
  let n := score d (threshold d r - 1)
  have heq : Nat.findGreatest (fun j => j = 0 ∨ threshold d (j-1) ≤ threshold d r - 1)
      (d+1) = n := rfl
  obtain ⟨hn,hs,_⟩ := Nat.findGreatest_eq_iff.mp heq
  change n ≤ r
  by_contra! hnr
  have h := hs (by omega)
  have hp := positive d r
  rcases h with h|h
  · omega
  by_cases he : n-1 = r
  · rw [he] at h
    omega
  · have hs := ordered (d := d) (r := r) (t := n-1) (by omega) (by omega)
    omega

-- Other groups contribute an arbitrary unchanged score. The selected test
-- deletes a single equation-violation bit from the local count.
theorem decode {r d : ℕ} (hr : r ≤ d) (others : ℕ) (bit : Bool) :
    (others + (r+1) ≤ others + score d (threshold d r - bit.toNat)) ↔
      bit = false := by
  cases bit
  · simp [at_rank hr]
  · have h := below_rank hr
    simp
    omega

#print axioms positive
#print axioms ordered
#print axioms at_rank
#print axioms below_rank
#print axioms decode

end TorusBoundary
