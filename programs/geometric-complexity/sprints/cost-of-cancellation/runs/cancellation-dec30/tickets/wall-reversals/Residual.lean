import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.Pigeonhole
import Mathlib.Data.Fintype.Fin
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace WallReversals

/-- The member of a finite pointwise cover need not be constant along a ray.
Once each function is affine on that ray, M+1 samples suffice. -/
theorem slopeInMenu {M : ℕ} (s : Fin (M+1) → ℝ) (hs : Function.Injective s)
    (y v : ℝ) (a b : Fin M → ℝ)
    (h : ∀ i, ∃ j, y + s i * v = a j + s i * b j) :
    ∃ j, y = a j ∧ v = b j := by
  choose f hf using h
  obtain ⟨i, k, hik, heq⟩ := Fintype.exists_ne_map_eq_of_card_lt f (by simp)
  have h₁ := hf i
  have h₂ := hf k
  rw [← heq] at h₂
  have hmul : (s i - s k) * (v - b (f i)) = 0 := by
    simp only [sub_mul, mul_sub]
    linarith only [h₁, h₂]
  have hv : v = b (f i) :=
    sub_eq_zero.mp ((mul_eq_zero.mp hmul).resolve_left (sub_ne_zero.mpr (hs.ne hik)))
  rw [hv] at h₁
  exact ⟨f i, by linarith, hv⟩

/-- Recover a convex set by intersecting translated slices. At different
test directions the tight slice may have a different index. -/
theorem recover {X V I : Type*} (member : X → Prop) (slice : I → X → Prop)
    (score : V → X → ℝ) (support : V → ℝ) (slack : V → I → ℝ)
    (sep : ∀ x, (∀ v, score v x ≤ support v) → member x)
    (inside : ∀ x, member x → ∀ i, slice i x)
    (bound : ∀ i x, slice i x → ∀ v, score v x ≤ support v + slack v i)
    (tight : ∀ v, ∃ i, slack v i = 0) (x : X) :
    member x ↔ ∀ i, slice i x := by
  refine ⟨inside x, fun hx => sep x (fun v => ?_)⟩
  obtain ⟨i, hi⟩ := tight v
  simpa only [hi, add_zero] using bound i x (hx i) v

theorem remaining (m d g : ℕ) (h : 20*g*d ≤ m) : m ≤ 4*(m-15*g*d) := by
  have h' : 20*(g*d) ≤ m := by simpa only [Nat.mul_assoc] using h
  rw [Nat.mul_assoc 15 g d]
  omega

#print axioms slopeInMenu
#print axioms recover
#print axioms remaining
end WallReversals
