import Std

/- Arithmetic after the one-isolate parser. S a m means that m cells can be
   partitioned into a accepted square areas, with repetition allowed.
   No graph parser, machine or geometric extraction is assumed verified. -/
namespace BalanceGap

def bonus (j : Nat) : Nat := if j = 1 then 1 else 0

/-- Graph and square premises from the hand argument. The last implication
    only applies if the missing votes cannot pay for an entire cell. -/
structure Ledger (S : Nat → Nat → Prop) (c n b m a j r d : Nat) : Prop where
  guard : 0 < j
  size : n + a = 2 * (c*m) + j + r
  votes : b + a + d = c*m + bonus j
  full : 0 < m → d + 1 < c → 0 < a ∧ d = 0 ∧ r ≠ 1 ∧ S a m

variable {S : Nat → Nat → Prop} {c n b m a j r d e K : Nat}

/-- The deficit cap is one-sided here. In this range it forces there
    to be no surplus, no missing eligible vote and at least one square. -/
theorem clean (h : Ledger S c n b m a j r d)
    (large : 2*e + 2 < n) (small : e + 1 < c) (near : n ≤ 2*(b+e)) :
    0 < a ∧ d = 0 ∧ r ≠ 1 ∧ S a m ∧ 2*b ≤ n ∧
    2*(c*m) ≤ n + 2*e ∧ n ≤ 2*(c*m) + 2*e := by
  have hj := h.guard
  have hs := h.size
  have hb := h.votes
  have hb1 : bonus j ≤ 1 := by unfold bonus; split <;> omega
  have pos : 0 < m := by
    by_cases hz : m = 0
    · rw [hz, Nat.mul_zero] at hb
      omega
    · omega
  have hd : d ≤ e := by omega
  obtain ⟨ha, hd0, hr, has⟩ := h.full pos (by omega)
  exact ⟨ha, hd0, hr, has, by omega, by omega, by omega⟩

/-- A nearby multiple cannot change by one full cell. -/
private theorem uniqueArea {u : Nat}
    (small : e + u < c) (left : 2*(c*m) ≤ 2*(c*K) + 2*u + 2*e)
    (right : 2*(c*K) + 2*u ≤ 2*(c*m) + 2*e) : m = K := by
  rcases Nat.lt_trichotomy m K with h | h | h
  · have le := Nat.mul_le_mul_left c (show m + 1 ≤ K from h)
    rw [Nat.mul_succ] at le
    omega
  · exact h
  · have le := Nat.mul_le_mul_left c (show K + 1 ≤ m from h)
    rw [Nat.mul_succ] at le
    omega

/-- At a cell multiple, separate the one-isolate and other-isolate
    cases. A single spare nonisolated vertex is forbidden. -/
theorem aligned (h : Ledger S c n b m a j r d)
    (large : 2*e + 2 < n) (small : e + 1 < c) (loss : n = 2*(b+e))
    (size : n = 2*(c*K)) :
    m = K ∧ S a K ∧ j + r = a ∧ d = 0 ∧
    ((e = 0 ∧ a = 1 ∧ j = 1 ∧ r = 0) ∨
      (2 ≤ e ∧ ((j = 1 ∧ a = e+1 ∧ r = e) ∨ (2 ≤ j ∧ a = e)))) := by
  obtain ⟨ha, hd, hr, has, _, h1, h2⟩ := clean h large small (by omega)
  have mk : m = K := uniqueArea (u := 0) (e := e) (c := c) (by omega) (by omega) (by omega)
  subst m
  have hj := h.guard
  have hs := h.size
  have hb := h.votes
  unfold bonus at hb
  split at hb <;> exact ⟨rfl, has, by omega, hd, by omega⟩

/-- At the positive edge of a narrow band, every qualifying graph
    has exactly one accepted square and exactly the allowed shortfall. -/
theorem upperEdge (h : Ledger S c n b m a j r d)
    (large : 2*e + 2 < n) (small : e + 1 < c) (gap : e + e < c)
    (near : n ≤ 2*(b+e)) (size : n = 2*(c*K) + 2*e) :
    S 1 K ∧ m = K ∧ a = 1 ∧ j = 1 ∧ r = 2*e ∧ d = 0 ∧ n = 2*(b+e) := by
  obtain ⟨ha, hd, _, has, _, h1, h2⟩ := clean h large small near
  have mk : m = K := uniqueArea gap (by omega) (by omega)
  subst m
  have hs := h.size
  have hb := h.votes
  unfold bonus at hb
  have one : a = 1 := by split at hb <;> omega
  subst a
  split at hb <;> exact ⟨has, rfl, rfl, by omega, by omega, hd, by omega⟩

#print axioms clean
#print axioms aligned
#print axioms upperEdge
end BalanceGap
