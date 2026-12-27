import Mathlib.Logic.Equiv.Basic
import Mathlib.Tactic.Linarith

namespace BallRealization

def k (q : ℕ) := q + 10
def arm (q : ℕ) := 3 * k q / 4
def capacity (q : ℕ) := arm q - 10
def tail (q : ℕ) := 16 * k q - 8 * arm q + 11
def half (q : ℕ) := 8 * k q + 11

/-- Two side-leaf codes, the original vertex budget per cell,
    the range for both commutation walks, and the residual radius at the fork. -/
theorem layout (q : ℕ) (hq : 10 ≤ q) :
    q ≤ capacity q ^ 2 ∧
    (8 * arm q + 11) + tail q = 2 * half q ∧
    6 * (2 * arm q + 1) ≤ tail q ∧
    (tail q + 2) - (tail q - 2) = 4 ∧ 4 < 9 ∧ 4 < 2 * arm q + 1 := by
  have cap : 5 ≤ capacity q := by unfold capacity arm k; omega
  have lin : 3 * q ≤ 4 * capacity q + 13 := by unfold capacity arm k; omega
  refine ⟨?_, ?_⟩
  · nlinarith [Nat.mul_le_mul_right (capacity q) cap]
  · unfold tail arm k half
    unfold k
    omega

theorem codes (q j : ℕ) (hq : 10 ≤ q) (hj : j < q) :
    let a := 9 + j / capacity q
    let b := 9 + j % capacity q
    9 ≤ a ∧ a ≤ arm q - 2 ∧ 9 ≤ b ∧ b ≤ arm q - 2 ∧
    (a - 9) * capacity q + (b - 9) = j := by
  have cp : 0 < capacity q := by unfold capacity arm k; omega
  have cq : j < capacity q * capacity q := by
    rw [← pow_two]
    exact lt_of_lt_of_le hj (layout q hq).1
  have hi := (Nat.div_lt_iff_lt_mul cp).mpr cq
  have lo := Nat.mod_lt j cp
  have recover := Nat.div_add_mod j (capacity q)
  rw [Nat.mul_comm] at recover
  have fit (i : ℕ) (h : i < capacity q) : 9 + i ≤ arm q - 2 := by
    unfold capacity at h
    omega
  dsimp only
  refine ⟨Nat.le_add_right _ _, fit _ hi, Nat.le_add_right _ _, fit _ lo, ?_⟩
  rw [Nat.add_sub_cancel_left, Nat.add_sub_cancel_left]
  exact recover

/-- Switching destinations fails commutation if v has no return of
    length one or two at the first changed source. -/
theorem switch {α : Type} [DecidableEq α] (h v : α → α) (inj : Function.Injective h) (iv : Function.Injective v)
    (comm : Function.Commute h v) (a b : α) (diff : a ≠ b)
    (one : v a ≠ a) (two : v (v a) ≠ a) :
    ¬ Function.Commute (h ∘ Equiv.swap a b) v := by
  intro eq
  have fixed : ∀ x, Equiv.swap a b (v x) = v (Equiv.swap a b x) := by
    intro x
    apply inj
    rw [comm (Equiv.swap a b x)]
    exact eq x
  -- The commutator at a alone would force v b = v a unless v a = b.
  have step := fixed a
  rw [Equiv.swap_apply_left] at step
  by_cases va : v a = b
  · rw [va, Equiv.swap_apply_right] at step
    exact two (by rw [va, ← step])
  · rw [Equiv.swap_apply_of_ne_of_ne one va] at step
    exact diff (iv step)

#print axioms layout
#print axioms codes
#print axioms switch
end BallRealization
