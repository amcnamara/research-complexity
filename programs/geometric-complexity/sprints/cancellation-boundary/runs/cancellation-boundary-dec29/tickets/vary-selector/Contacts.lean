import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fin.Basic
import Mathlib.Data.Fintype.Pigeonhole
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Nat.ModEq
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace VaryContact

abbrev Grid (d R : ℕ) := Fin (d+1) → Fin R

/-- Each point may have its own correct answer. A center still has
    well-separated witnesses of its color in both directions of every axis. -/
theorem center {d R H L : ℕ} (pos : 0 < L) (wide : (d+1)*2*H*L < R)
    (color : Grid d R → Fin H) :
    ∃ x : Grid d R, ∀ i : Fin (d+1), ∀ side : Bool,
      ∃ y, color y = color x ∧ (∀ j, j ≠ i → y j = x j) ∧
        (if side then (x i).val + L ≤ (y i).val else (y i).val + L ≤ (x i).val) := by
  classical
  by_contra! bad
  choose axis way block using bad
  let key (x : Grid d R) :
      Fin (d+1) × Bool × Fin H × Fin L × (Fin d → Fin R) :=
    (axis x, way x, color x, ⟨(x (axis x)).val % L, Nat.mod_lt _ pos⟩,
      fun j => x ((axis x).succAbove j))
  have size : Fintype.card (Fin (d+1) × Bool × Fin H × Fin L × (Fin d → Fin R)) <
      Fintype.card (Grid d R) := by
    simp only [Grid, Fintype.card_prod, Fintype.card_bool, Fintype.card_fin,
      Fintype.card_fun, pow_succ]
    have rp : 0 < R := by omega
    convert Nat.mul_lt_mul_of_pos_right wide (pow_pos rp d) using 1 <;> ring
  obtain ⟨x,y,ne,eq⟩ := Fintype.exists_ne_map_eq_of_card_lt key size
  simp only [key, Prod.mk.injEq, Fin.mk.injEq] at eq
  obtain ⟨ax,side,clr,res,tail⟩ := eq
  rw [← ax] at res tail
  have rest (j) (h : j ≠ axis x) : x j = y j := by
    obtain ⟨a,rfl⟩ := Fin.exists_succAbove_eq h
    exact congrFun tail a
  have hx := block x y clr.symm (fun j hj => (rest j hj).symm)
  have hy := block y x clr (by rw [← ax]; exact rest)
  rw [← ax, ← side] at hy
  have cong : (x (axis x)).val ≡ (y (axis x)).val [MOD L] := res
  apply ne
  funext j
  by_cases h : j = axis x
  · subst j
    apply Fin.ext
    cases e : way x <;> simp [e] at hx hy <;>
      exact Nat.le_antisymm (cong.le_of_lt_add (by omega)) (cong.symm.le_of_lt_add (by omega))
  exact rest j h

/-- Once one answer supplies three accurate values, one maximizing slope
    at the middle price approximates the affine generator coordinate. -/
theorem slope {L a b u : ℝ} (pos : 0 < L) (ha : L ≤ a) (hb : L ≤ b)
    (lo : -a*u ≤ 2) (hi : b*u ≤ 2) : -2 ≤ L*u ∧ L*u ≤ 2 := by
  rcases le_total u 0 with h|h <;> constructor <;> nlinarith

/-- Any two large cells of one rank-one term force a non-tiny cross cell. -/
theorem cross {x y z w t M e : ℝ} (eq : x*y = z*w)
    (pt : 0 ≤ t) (hx : t ≤ x) (hy : t ≤ y)
    (hw : 0 ≤ w) (cap : w ≤ M) (small : 0 ≤ e) (sep : e*M < t*t) :
    e < z := by
  by_contra! hz
  have h₁ := mul_le_mul hx hy pt (pt.trans hx)
  have h₂ := mul_le_mul_of_nonneg_right hz hw
  have h₃ := mul_le_mul_of_nonneg_left cap small
  linarith

#print axioms center
#print axioms slope
#print axioms cross
end VaryContact
