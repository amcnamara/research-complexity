import Mathlib.Data.ZMod.Basic
import Mathlib.LinearAlgebra.BilinearMap
import Mathlib.Tactic.Ring

/-!
A path of k = n + 1 labels, normalized by diagonal units on labels and rows.
The switch adds d times a primitive isotropic direction to the last column.
Topological input and the conversion to these coordinates are external.
-/
namespace LiftSwitch

abbrev R := ZMod 121

theorem constants :
    (17 : R)^2 + 14^2 = 1 ∧ (2 : R)^2 + 6^2 + 9^2 = 0 ∧
    (2 : R) * 61 = 1 ∧ (17 : R) * 57 = 1 ∧ (14 : R) * 26 = 1 ∧
    (11 : R) ≠ 0 ∧ (11 : R) * 11 = 0 := by decide

/-- Nullity in the normalized path coordinates. -/
def Rel (n : ℕ) (d : R) (x : ℕ → R) : Prop :=
  (∀ i < n, x i - x (i+1) = 0) ∧ d * x n = 0

theorem relations (n : ℕ) (d : R) (x : ℕ → R) :
    Rel n d x ↔ (∀ i ≤ n, x i = x 0) ∧ d * x 0 = 0 := by
  constructor
  · rintro ⟨edge, last⟩
    have c (i : ℕ) (hi : i ≤ n) : x i = x 0 := by
      induction i with
      | zero => rfl
      | succ i ih =>
        exact (sub_eq_zero.mp (edge i hi)).symm.trans (ih (Nat.le_of_succ_le hi))
    exact ⟨c, (c n le_rfl) ▸ last⟩
  · rintro ⟨c, last⟩
    exact ⟨fun i hi => sub_eq_zero.mpr
      ((c i (Nat.le_of_lt hi)).trans (c (i+1) hi).symm), by rw [c n le_rfl, last]⟩

theorem proper (n r : ℕ) (d : R) (x : ℕ → R) (hr : r ≤ n) (hx : x r = 0)
    (h : Rel n d x) : ∀ i ≤ n, x i = 0 := by
  have c := ((relations n d x).mp h).1
  exact fun i hi => (c i hi).trans ((c r hr).symm.trans hx)

/-- Functional on the ordinary path rows, for a sublist missing column r. -/
def cut (r : ℕ) (d : R) (i : ℕ) := if r ≤ i then -d else 0

theorem shearTarget (n r : ℕ) (d : R) (hr : r ≤ n) :
    (∀ i < n, i ≠ r →
      cut r d i - (if i = 0 then 0 else cut r d (i-1)) = 0) ∧
    (n ≠ r → -cut r d (n-1) = d) := by
  constructor
  · intro i _ h
    by_cases lo : i < r
    · simp [cut, Nat.not_le.mpr lo, Nat.not_le.mpr (show i-1 < r by omega)]
    · simp [cut, show i ≠ 0 by omega, show r ≤ i by omega, show r ≤ i-1 by omega]
  · intro h
    simp [cut, show r ≤ n-1 by omega]

section
variable {V : Type} [AddCommGroup V] [Module R V]
  (b : V →ₗ[R] V →ₗ[R] R)

def pairing (u v : V × R × R) :=
  b u.1 v.1 + u.2.1 * v.2.2 + u.2.2 * v.2.1

def shear (z : V) (q : R) (u : V × R × R) : V × R × R :=
  (u.1 - u.2.2 • z, u.2.1 + b z u.1 - u.2.2 * q, u.2.2)

theorem preserves (symm : ∀ x y, b x y = b y x)
    (z : V) (q : R) (hq : b z z = q + q) (u v : V × R × R) :
    pairing b (shear b z q u) (shear b z q v) = pairing b u v := by
  simp only [pairing, shear, map_sub, map_smul, LinearMap.sub_apply,
    LinearMap.smul_apply, smul_eq_mul, hq]
  rw [symm u.1 z]
  ring

theorem inverse (z : V) (q : R) (hq : b z z = q + q) (u : V × R × R) :
    shear b (-z) q (shear b z q u) = u ∧
    shear b z q (shear b (-z) q u) = u := by
  simp only [shear, smul_neg, sub_neg_eq_add, sub_add_cancel, add_sub_cancel_right,
    map_neg, LinearMap.neg_apply, map_add, map_sub, map_smul, smul_eq_mul, hq]
  constructor <;> refine Prod.ext rfl (Prod.ext ?_ rfl) <;> dsimp <;> ring

theorem acts (z : V) (q : R) (x : V) (r : R) :
    shear b z q (x, r, 0) = (x, r + b z x, 0) := by simp [shear]

end

#print axioms constants
#print axioms relations
#print axioms proper
#print axioms shearTarget
#print axioms preserves
#print axioms inverse
#print axioms acts
end LiftSwitch
