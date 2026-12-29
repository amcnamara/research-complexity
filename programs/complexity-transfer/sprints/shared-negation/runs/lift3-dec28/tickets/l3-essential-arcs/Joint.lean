import Mathlib.Tactic

namespace DirectArcs.Joint

/-- At a fixed word the ordinary input vectors must be ordered.
The two assigned signs are fixed, so the mismatch vectors have equal sums. -/
theorem equalMismatch {I : Type} [Fintype I] {f g : I → ℕ}
    (mono : ∀ i, f i ≤ g i)
    (sum : ∑ i, f i = ∑ i, g i) (w : I → ℕ) :
    {i | f i ≠ w i} = {i | g i ≠ w i} := by
  have eq : f = g := by
    funext i
    by_contra h
    have lt : ∑ i, f i < ∑ i, g i :=
      Finset.sum_lt_sum (fun j _ => mono j)
        ⟨i, Finset.mem_univ i, lt_of_le_of_ne (mono i) h⟩
    exact (ne_of_lt lt) sum
  rw [eq]

def mark (a : ℕ → Bool) (t h : ℕ) :=
  ∀ i, t < i → i ≤ t+h → a i ≠ a t

/-- Before the real discrepancy, a candidate block either contains mixed
honest digits or includes the changed digit and its opposite. -/
theorem firstMark (a w : ℕ → Bool) (j t h : ℕ)
    (lt : t < j)
    (same : ∀ i, i < j → w i = a i)
    (next : w (j+1) ≠ w j)
    (mix : ∀ b, ∃ i, t < i ∧ i < t+h ∧ a i = b) :
    ¬ mark w t h := by
  intro m
  by_cases early : t+h ≤ j
  · obtain ⟨i,ti,ih,hi⟩ := mix (w t)
    exact m i ti ih.le ((same i (by omega)).trans hi)
  · have left := m j lt (by omega)
    have right := m (j+1) (by omega) (by omega)
    cases hw : w t <;> simp_all

theorem fromPast (w z : ℕ → Bool) (j h k : ℕ)
    (ok : j+h < k) (same : ∀ i, i < k → w i = z i)
    (m : mark w j h) : mark z j h := by
  intro i lo hi
  rw [← same i (by omega), ← same j (by omega)]
  exact m i lo hi

/-- Normalize the variance bound by the size of the whole payload cube. -/
theorem fewSmall (t d z : ℝ) (dt : 0 < d*t) (small : z ≤ d*t/8)
    (variance : (4*z-d*t)^2 ≤ 3*t*d) : d*t ≤ 12 := by
  have lo : (d*t/2)^2 ≤ (4*z-d*t)^2 := by
    rw [← neg_sq (4*z-d*t)]
    exact pow_le_pow_left₀ (by positivity) (by linarith) 2
  by_contra! bad
  nlinarith [mul_pos dt (show 0 < d*t-12 by linarith)]

#print axioms equalMismatch
#print axioms firstMark
#print axioms fromPast
#print axioms fewSmall
end DirectArcs.Joint
