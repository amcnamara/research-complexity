import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-! Keep every coordinate of a fixed finite interface, not just its weight. -/
namespace BallRealization

variable {ι : Type} [Fintype ι]

def mass (u : ι → ℕ) : ℕ := ∑ i, u i

private theorem positive {v : ι → ℕ} (h : v ≠ 0) : 0 < mass v := by
  by_contra! hn
  apply h
  funext i
  have hi : v i ≤ mass v :=
    Finset.single_le_sum (f := v) (fun _ _ => Nat.zero_le _) (Finset.mem_univ i)
  exact Nat.eq_zero_of_le_zero (hi.trans hn)

structure Point (ι : Type) where
  key : ι → ℕ
  val : ℕ

structure Component (ι : Type) where
  base : Point ι
  steps : List (Point ι)

inductive Reach (c : Component ι) : (ι → ℕ) → ℕ → Prop where
| initial : Reach c c.base.key c.base.val
| step {u n} (prev : Reach c u n) (p : Point ι) (hp : p ∈ c.steps) :
    Reach c (u + p.key) (n + p.val)

def member (s : List (Component ι)) (u : ι → ℕ) (n : ℕ) : Prop :=
  ∃ c ∈ s, Reach c u n

private theorem bound {c : Component ι} {C : ℕ} (hb : c.base.val ≤ C)
    (hs : ∀ p ∈ c.steps, p.val ≤ C)
    (no : ∀ p ∈ c.steps, p.key = 0 → p.val = 0)
    {u n} (hr : Reach c u n) : n ≤ C * (mass u + 1) := by
  induction hr with
  | initial =>
    exact hb.trans (Nat.le_mul_of_pos_right _ (Nat.succ_pos _))
  | @step u n _ p hp ih =>
    have gain : p.val ≤ C * mass p.key := by
      by_cases h : p.key = 0
      · rw [no p hp h]
        exact Nat.zero_le _
      · exact (hs p hp).trans (Nat.le_mul_of_pos_right _ (positive h))
    have he : mass (u + p.key) = mass u + mass p.key := by
      simp only [mass, Pi.add_apply, Finset.sum_add_distrib]
    rw [he, Nat.add_right_comm (mass u) (mass p.key) 1, Nat.mul_add]
    exact Nat.add_le_add ih gain

private def cap (c : Component ι) : ℕ :=
  c.base.val + (c.steps.map Point.val).sum

/-- If a fiber exceeds the uniform linear bound, pump from that very value
    with bounded positive step, retaining the whole descriptor. -/
theorem pump (s : List (Component ι)) :
    ∃ C : ℕ, ∀ u n, member s u n → C * (mass u + 1) < n →
      ∃ d : ℕ, 0 < d ∧ d ≤ C ∧ ∀ j : ℕ, member s u (n + j * d) := by
  let C := (s.map cap).sum
  refine ⟨C, ?_⟩
  rintro u n ⟨c, hc, hr⟩ high
  have hc' : cap c ≤ C := List.single_le_sum (fun _ _ => Nat.zero_le _)
    _ (List.mem_map_of_mem hc)
  have hb : c.base.val ≤ C := (Nat.le_add_right _ _).trans hc'
  have hs : ∀ p ∈ c.steps, p.val ≤ C := by
    intro p hp
    have hh : p.val ≤ (c.steps.map Point.val).sum :=
      List.single_le_sum (fun _ _ => Nat.zero_le _) _ (List.mem_map_of_mem hp)
    exact hh.trans ((Nat.le_add_left _ _).trans hc')
  have bad : ¬ ∀ p ∈ c.steps, p.key = 0 → p.val = 0 :=
    fun no => Nat.not_le.mpr high (bound hb hs no hr)
  push_neg at bad
  obtain ⟨p, hp, he, hn⟩ := bad
  refine ⟨p.val, Nat.pos_of_ne_zero hn, hs p hp, ?_⟩
  intro j
  refine ⟨c, hc, ?_⟩
  induction j with
  | zero => simpa using hr
  | succ j ih =>
    have h := Reach.step ih p hp
    rw [he, add_zero] at h
    rw [Nat.succ_mul, ← Nat.add_assoc]
    exact h

#print axioms pump
end BallRealization
