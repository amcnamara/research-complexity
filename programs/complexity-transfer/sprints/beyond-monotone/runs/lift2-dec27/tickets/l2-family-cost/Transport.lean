import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- This file checks which smaller orders are present in the cubic cores.
   It takes the guest counts and the skeleton construction as hypotheses. -/
namespace FamilyCost

theorem jump (V M M' e e' r r' : ℕ)
    (old : 5*r + 2*M + 2*e = 4*V)
    (next : 5*r' + 2*M' + 2*e' = 4*(V+1))
    (fill : e ≤ 4) (mono : M ≤ M') : r' ≤ r+2 := by omega

theorem density (V N M e r : ℕ)
    (identity : 5*r + 2*M + 2*e = 4*V)
    (fill : e ≤ 4) (subcubic : 2*M ≤ 3*N)
    (cost : 10*N ≤ V) (big : 160 ≤ V) :
    73*V ≤ 100*r ∧ r ≤ V := by omega

theorem bounded (J V v r : ℕ)
    (big : 72 ≤ v) (dense : 73*V ≤ 100*r)
    (lo : 90*J*v ≤ r) (hi : r < 90*J*(v+1)) (size : r ≤ V) :
    90*J*v ≤ V ∧ V ≤ 125*J*v := by
  exact ⟨lo.trans size, by linarith only [dense, hi, Nat.mul_le_mul_left J big]⟩

/-- A large downward jump is permitted. The first crossing suffices. -/
theorem hit (R : ℕ → ℕ) (J b v : ℕ)
    (pos : 1 ≤ J) (big : 72 ≤ v) (start : b ≤ v)
    (dense : ∀ x, b ≤ x → 73*x ≤ 100*R x)
    (size : ∀ x, b ≤ x → R x ≤ x)
    (step : ∀ x, b ≤ x → R (x+1) ≤ R x+2) :
    ∃ V, b ≤ V ∧ 90*J*v ≤ V ∧ V ≤ 125*J*v ∧
      90*J*v ≤ R V ∧ R V < 90*J*(v+1) := by
  have gap : b < 90*J*v := by
    linarith only [start, big, Nat.mul_le_mul_right v pos]
  have ex : ∃ x, b ≤ x ∧ 90*J*v ≤ R x := by
    have ok : b ≤ 125*J*v := by
      linarith only [gap, Nat.zero_le (J*v)]
    exact ⟨_, ok, by linarith only [dense _ ok, Nat.zero_le (J*v)]⟩
  let V := Nat.find ex
  have hv : b ≤ V ∧ 90*J*v ≤ R V := Nat.find_spec ex
  have lt : b < V := gap.trans_le (hv.2.trans (size V hv.1))
  have prev : ¬(b ≤ V-1 ∧ 90*J*v ≤ R (V-1)) :=
    Nat.find_min ex (show V-1 < V by omega)
  have aux := step (V-1) (by omega)
  rw [Nat.sub_add_cancel (by omega : 1 ≤ V)] at aux
  have hi : R V < 90*J*(v+1) := by
    rw [Nat.mul_add]
    omega
  have hv' := bounded J V v (R V) big (dense V hv.1) hv.2 hi (size V hv.1)
  exact ⟨V, hv.1, hv'.1, hv'.2, hv.2, hi⟩

#print axioms jump
#print axioms density
#print axioms bounded
#print axioms hit
end FamilyCost
