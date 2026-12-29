import Mathlib.Algebra.Group.Hom.Defs
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.ZMod.Basic

namespace ChosenRanks

/-- A consistent set of tests on a uniform binary seed has density at
    least the reciprocal of the size of its target. No independence of
    the rows of the test is needed. -/
theorem density {V W : Type} [AddCommGroup V] [AddCommGroup W]
    [Fintype V] [Fintype W] [DecidableEq W] (f : V →+ W) (w : V) :
    Fintype.card V ≤ Fintype.card {v : V // f v = f w} * Fintype.card W := by
  classical
  have reps (t : W) : ∃ v : V, (∃ u, f u = t) → f v = t := by
    by_cases h : ∃ u, f u = t
    · obtain ⟨v, hv⟩ := h
      exact ⟨v, fun _ => hv⟩
    · exact ⟨0, fun e => False.elim (h e)⟩
  let r (t : W) := Classical.choose (reps t)
  have hr (x : V) : f (r (f x)) = f x :=
    Classical.choose_spec (reps (f x)) ⟨x, rfl⟩
  let code : V → {v : V // f v = f w} × W := fun x =>
    (⟨x - r (f x) + w, by rw [map_add, map_sub, hr, sub_self, zero_add]⟩, f x)
  have inj : Function.Injective code := by
    intro x y eq
    have same : f x = f y := congrArg Prod.snd eq
    have main : x - r (f x) + w = y - r (f y) + w :=
      congrArg (fun a => a.1.val) eq
    rw [same] at main
    simp only [sub_eq_add_neg] at main
    exact add_right_cancel (add_right_cancel main)
  simpa only [Fintype.card_prod] using Fintype.card_le_of_injective code inj

theorem binary {V : Type} [AddCommGroup V] [Fintype V] (K : ℕ)
    (f : V →+ (Fin (K + 1) → ZMod 2)) (w : V) :
    Fintype.card V ≤ Fintype.card {v : V // f v = f w} * 2 ^ (K + 1) := by
  simpa only [Fintype.card_fun, Fintype.card_fin, ZMod.card] using density f w

/-- Each of the three true regions is identifiable using positive threshold
    tests at the selected score. Only the dominance conditions are needed. -/
def score (r c a : ℕ) (inside above : Bool) : ℕ :=
  max r (max (if inside then c else 0) (if above then r + a else 0))

theorem decode (r c a : ℕ) (inside above : Bool)
    (guard : above → inside) (shift : 0 < a)
    (entry : inside → ¬ above → r < c) (exit : above → c < r + a) :
    let s := score r c a inside above
    (s ≤ r ↔ ¬ inside) ∧
    (inside ∧ s ≤ c ↔ inside ∧ ¬ above) ∧
    (above → s = r + a) := by
  cases inside <;> cases above <;> simp [score] at * <;> omega

/-- At a matched middle score, deletion of a visible conjunct lowers
    the score even if the input leaves the middle downwards. -/
theorem deletion (r c r' c' a : ℕ) (still : Bool) (entry : r < c)
    (below : r' ≤ r) (drop : still → c' < c) :
    score r' c' a still false < score r c a true false := by
  cases still <;> simp [score] at * <;> omega

/-- Sum of excesses is insensitive to all openings in a previously
    unused component up to its allowance. -/
theorem fresh (other starting final K : ℕ) (before : starting ≤ K) (after : final ≤ K) :
    other + (starting - K) = other + (final - K) := by omega

#print axioms density
#print axioms binary
#print axioms decode
#print axioms deletion
#print axioms fresh

end ChosenRanks
