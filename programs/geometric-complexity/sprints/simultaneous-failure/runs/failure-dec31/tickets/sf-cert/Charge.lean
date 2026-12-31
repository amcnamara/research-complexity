import Mathlib.Algebra.Module.LinearMap.Basic
import Mathlib.Algebra.Module.Pi
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Pull a signed joint certificate back to the original two slack blocks.
The two blocks of a single atom have the same row factor. -/
namespace JointCharge

abbrev Table (I J : Type) := I → J → ℝ
abbrev Test (I J : Type) := Table I J →ₗ[ℝ] ℝ
variable {I J : Type}

def atom (u : I → ℝ) (v : J → ℝ) : Table I J := fun i j => u i * v j

def valid (A : Table I J) (L : Test I J) : Prop :=
  ∀ (u : I → ℝ) (v : J → ℝ), 0 ≤ u → 0 ≤ v → atom u v ≤ A → L (atom u v) ≤ 1

def joint (C A : Table I J) (N P : Test I J) : Prop :=
  ∀ (u : I → ℝ) (v w : J → ℝ), 0 ≤ u → 0 ≤ v → 0 ≤ w →
    atom u v ≤ C → atom u w ≤ A → N (atom u v) + P (atom u w) ≤ 1

def mix (s : ℝ) (A B : Table I J) : Table I J := (1-s) • A + s • B

theorem pull (A B : Table I J) (N P : Test I J) (s : ℝ)
    (hs : 0 ≤ s) (hl : s ≤ 1) (hb : 0 ≤ B) (hba : B ≤ A)
    (h : joint (mix s A B) A N P) :
    valid A ((1-s) • N + P) ∧ valid B N ∧
    N (mix s A B) + P A = ((1-s) • N + P) A + s * N B := by
  have hq := sub_nonneg.mpr hl
  constructor
  · intro u v hu hv huv
    have nv : 0 ≤ (1-s) • v := fun j => mul_nonneg hq (hv j)
    have he : atom u ((1-s) • v) = (1-s) • atom u v := by
      funext i j
      change u i * ((1-s) * v j) = (1-s) * (u i * v j)
      ring
    have bound : atom u ((1-s) • v) ≤ mix s A B := by
      rw [he]
      intro i j
      exact le_add_of_le_of_nonneg (mul_le_mul_of_nonneg_left (huv i j) hq)
        (mul_nonneg hs (hb i j))
    have charge := h u _ v hu nv hv bound huv
    rw [he, map_smul] at charge
    exact charge
  constructor
  · intro u v hu hv huv
    have bound : atom u v ≤ mix s A B := by
      intro i j
      change atom u v i j ≤ (1-s) * A i j + s * B i j
      nlinarith [huv i j, mul_nonneg hq (sub_nonneg.mpr (hba i j))]
    have zero : atom u (0 : J → ℝ) = 0 := by funext i j; exact mul_zero (u i)
    have charge := h u v 0 hu hv le_rfl bound (by rw [zero]; exact hb.trans hba)
    rwa [zero, map_zero, add_zero] at charge
  · simp only [mix, map_add, map_smul, LinearMap.add_apply, LinearMap.smul_apply,
      smul_eq_mul]
    ring

theorem force (s value pos neg a : ℝ) (hs : 0 ≤ s) (cap : neg ≤ a)
    (split : value = pos + s * neg) : value - s * a ≤ pos := by
  linarith [mul_le_mul_of_nonneg_left cap hs]

#print axioms pull
#print axioms force
end JointCharge
