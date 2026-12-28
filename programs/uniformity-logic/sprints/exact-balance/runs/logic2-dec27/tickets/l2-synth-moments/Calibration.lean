import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Nat.Factorial.Basic
import Mathlib.Tactic.Ring

/- Finite counting given the graph factors. No graph or machine compiler is assumed in
   the tuple lemma. The ratio lemma takes both factor identities as inputs. -/
namespace Calibration
open Fintype

theorem tuples {W : Type*} [Fintype W] (H : W → Type*) [∀ w, Fintype (H w)]
    (j : ℕ) :
    card (Σ w : W, Fin j → H w) = ∑ w : W, (card (H w))^j := by
  simp only [card_sigma, card_fun, card_fin]

theorem project {W : Type*} (H : W → Type*) (w : W) {j : ℕ} (h : 0 < j) :
    Nonempty (Fin j → H w) ↔ Nonempty (H w) := by
  constructor
  · rintro ⟨f⟩
    exact ⟨f ⟨0, h⟩⟩
  · rintro ⟨x⟩
    exact ⟨fun _ => x⟩

theorem noCollision {c : ℕ} (hc : 1 < c) (s t : ℕ) :
    2*c*s^2 ≠ 2*c*t^2+2 := by
  intro e
  have q := congrArg (fun m => m % (2*c)) e
  dsimp only at q
  rw [Nat.mul_mod_right, Nat.mul_add_mod, Nat.mod_eq_of_lt (by omega : 2 < 2*c)] at q
  omega

theorem extract (n a h first second : ℕ) (ha : 0 < a)
    (data : first = n.factorial*a*h)
    (unit : 2*second = (n+2).factorial*a) :
    0 < second ∧ ((n+1)*(n+2)*first)/(2*second) = h := by
  have step : 0 < 2*second :=
    unit.symm ▸ (Nat.mul_pos (Nat.factorial_pos (n+2)) ha)
  refine ⟨by omega, Nat.div_eq_of_eq_mul_left step ?_⟩
  rw [data, unit, Nat.factorial_succ (n+1), Nat.factorial_succ n]
  ring

#print axioms tuples
#print axioms project
#print axioms noCollision
#print axioms extract
end Calibration
