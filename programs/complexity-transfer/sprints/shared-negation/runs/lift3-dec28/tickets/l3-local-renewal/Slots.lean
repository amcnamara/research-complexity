import Mathlib.Data.Nat.Basic

namespace LocalRenewal

/-- Tape positions are positive, and group numbers start at zero. -/
def window (r b k i : ℕ) := 0 < i ∧ r < i+b ∧ i ≤ r+b+k
def inside (s a i : ℕ) := a*s < i ∧ i ≤ a*s+s
def touch (s r b k a : ℕ) := ∃ i, window r b k i ∧ inside s a i

variable {s r b k j i a a' M : ℕ}

theorem shrink {r' k' : ℕ} (rise : r ≤ r') (cap : r'+k' ≤ r+k)
    (h : touch s r' b k' a) : touch s r b k a := by
  obtain ⟨x,hx,g⟩ := h
  refine ⟨x, ?_, g⟩
  unfold window at *
  omega

theorem reconcile {r₁ r₂ e f : ℕ}
    (de : e ≤ 1) (df : f ≤ 1) (he : r₁ + e = r) (hf : r₂ + f = r)
    (h : touch s r b k a) :
    touch s r₁ b (k+1) a ∧ touch s r₂ b (k+1) a :=
  ⟨shrink (by omega) (by omega) h, shrink (by omega) (by omega) h⟩

theorem withinPeriod (capacity : 2*b+k+s ≤ M*s)
    (left : touch s r b k a) (right : touch s r b k a') :
    a' < a+M := by
  obtain ⟨x,hx,ix⟩ := left
  obtain ⟨y,hy,iy⟩ := right
  apply Nat.lt_of_not_ge
  intro far
  have := Nat.mul_le_mul_right s far
  rw [Nat.add_mul] at this
  unfold window at hx hy
  unfold inside at ix iy
  omega

theorem slotUnique (capacity : 2*b+k+s ≤ M*s)
    (left : touch s r b k a) (right : touch s r b k a')
    (slot : a % M = a' % M) : a = a' := by
  have l := withinPeriod capacity left right
  have u := withinPeriod capacity right left
  have ha := Nat.mod_add_div a M
  have hb := Nat.mod_add_div a' M
  rcases lt_trichotomy (a/M) (a'/M) with lo|same|hi
  · have gap := Nat.mul_le_mul_left M (show a/M+1 ≤ a'/M from lo)
    rw [Nat.mul_add, Nat.mul_one] at gap
    omega
  · rw [same] at ha
    omega
  · have gap := Nat.mul_le_mul_left M (show a'/M+1 ≤ a/M from hi)
    rw [Nat.mul_add, Nat.mul_one] at gap
    omega

/-- This also applies if the last preparation has just one permission. -/
theorem requested (pos : 0 < s) (next : r+b < i) (want : i ≤ r+b+j)
    (short : j ≤ s) (remains : j ≤ k) :
    ∃ a, inside s a i ∧ touch s r b k a ∧
      ((r+b)/s = a ∨ (r+b)/s+1 = a) := by
  have start := Nat.mod_add_div (r+b) s
  have rem := Nat.mod_lt (r+b) pos
  rw [Nat.mul_comm s] at start
  have win : window r b k i := by unfold window; omega
  by_cases cut : i ≤ (r+b)/s*s+s
  · have fit : inside s ((r+b)/s) i := by unfold inside; omega
    exact ⟨_,fit,⟨i,win,fit⟩,Or.inl rfl⟩
  · have fit : inside s ((r+b)/s+1) i := by
      unfold inside
      rw [Nat.add_mul, Nat.one_mul]
      omega
    exact ⟨_,fit,⟨i,win,fit⟩,Or.inr rfl⟩

/-- An entire newly touched group, including the overhang. -/
theorem fresh (radius : 0 < b) (now : touch s r b k a) (old : ¬touch s r b 0 a)
    (h : inside s a i) : r+b < i ∧ i+1 ≤ r+b+k+s := by
  obtain ⟨x,hx,g⟩ := now
  have late : r+b < x := by
    apply Nat.lt_of_not_ge
    intro early
    exact old ⟨x, by unfold window at *; omega, g⟩
  unfold inside at h g
  constructor
  · apply Nat.lt_of_not_ge
    intro insideOld
    exact old ⟨r+b, by unfold window at *; omega, by unfold inside; omega⟩
  · unfold window at *
    omega

theorem pullBack {D : ℕ} (radius : 0 < b) (now : touch s r b k a) (old : ¬touch s r b 0 a)
    (h : inside s a i) (low : i ≤ j+D) (high : j ≤ i+D) (pos : 0 < j) :
    window r (b+D) (k+s-1) j := by
  have := fresh radius now old h
  unfold window
  omega

#print axioms shrink
#print axioms reconcile
#print axioms withinPeriod
#print axioms slotUnique
#print axioms requested
#print axioms fresh
#print axioms pullBack
end LocalRenewal
