import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace ApexSurvival

/-- Any sign retained or forced by a bypass at an absolute value. -/
def arm (x a : ℝ) := a = x ∨ a = -x

def pair (x y : ℝ) := 4*(x+y) - |x-3*y| - |y-3*x|

theorem masks {x y a b : ℝ} (ha : arm (x-3*y) a) (hb : arm (y-3*x) b) :
    let z := 4*(x+y) - a - b
    z = 8*x ∨ z = 8*y ∨ z = 2*(x+y) ∨ z = 6*(x+y) := by
  dsimp
  rcases ha with rfl|rfl <;> rcases hb with rfl|rfl
  · right; right; right; ring
  · right; left; ring
  · left; ring
  · right; right; left; ring

/-- With only the first child zero, both comparison signs are forced. -/
theorem forced {x y a b : ℝ} (hx : 0 ≤ x) (hy : 0 < y)
    (ha : arm (x-3*y) a) (hb : arm (y-3*x) b)
    (zero : 4*(x+y) - a - b = 0) :
    x = 0 ∧ a = -(x-3*y) ∧ b = y-3*x := by
  rcases ha with rfl|rfl <;> rcases hb with rfl|rfl <;>
    constructor <;> first | linarith | exact ⟨rfl, rfl⟩

/-- The identity holds on the entire indicated neighborhood, including
    deviations outside the positive orthant. -/
theorem germ {x y : ℝ} (ha : x < 3*y) (hb : 3*x < y) :
    pair x y = 8*x := by
  unfold pair
  rw [abs_of_neg (by linarith : x-3*y < 0), abs_of_pos (by linarith : 0 < y-3*x)]
  ring

/-- Strictly separated symmetric samples at one cut give a nonzero jump
    independent of every affine contribution. -/
theorem hinge {a h : ℝ} (hh : 0 < h) :
    2 * min a a - min (a-h) a - min (a+h) a = h := by
  rw [min_self, min_eq_left (by linarith : a-h ≤ a), min_eq_right (by linarith : a ≤ a+h)]
  ring

theorem smooth {x y h : ℝ} (left : x + h ≤ y ∧ x - h ≤ y ∧ x ≤ y ∨
    y ≤ x + h ∧ y ≤ x - h ∧ y ≤ x) :
    2 * min x y - min (x-h) y - min (x+h) y = 0 := by
  rcases left with ⟨a,b,c⟩|⟨a,b,c⟩
  · rw [min_eq_left c, min_eq_left b, min_eq_left a]
    ring
  · rw [min_eq_right c, min_eq_right b, min_eq_right a]
    ring

#print axioms masks
#print axioms forced
#print axioms germ
#print axioms hinge
#print axioms smooth

open Module LinearMap

/-- The combined kernel injects into the product of the local interference
    spaces. Nothing requires the images of the groups to be disjoint. -/
theorem joint {I : Type} [Fintype I] {d b : ℕ} {V : Type}
    [AddCommGroup V] [Module ℝ V]
    (A : (I → Fin d → ℝ) →ₗ[ℝ] V)
    (U : I → Submodule ℝ (Fin d → ℝ))
    (obs : I → V →ₗ[ℝ] (Fin d → ℝ))
    (bound : ∀ i, finrank ℝ (U i) ≤ b)
    (test : ∀ c i, c i - obs i (A c) ∈ U i) :
    Fintype.card I * d ≤ finrank ℝ (range A) + Fintype.card I * b := by
  have fits (c : ker A) (i : I) : c.val i ∈ U i := by
    have h := test c.val i
    rw [mem_ker.mp c.property, map_zero, sub_zero] at h
    exact h
  let f : ker A →ₗ[ℝ] ((i : I) → ↥(U i)) :=
    { toFun := fun c i => ⟨c.val i, fits c i⟩
      map_add' := by intros; rfl
      map_smul' := by intros; rfl }
  have inj : Function.Injective f := by
    intro c y h
    apply Subtype.ext
    funext i
    exact congrArg Subtype.val (congrFun h i)
  have small : finrank ℝ (ker A) ≤ Fintype.card I * b := by
    refine (LinearMap.finrank_le_finrank_of_injective inj).trans ?_
    rw [Module.finrank_pi_fintype]
    simpa using (Finset.sum_le_sum (s := Finset.univ) fun i _ => bound i)
  have eq := A.finrank_range_add_finrank_ker
  rw [Module.finrank_pi_fintype] at eq
  simp only [Module.finrank_fintype_fun_eq_card, Fintype.card_fin, Finset.sum_const,
    Finset.card_univ, smul_eq_mul] at eq
  omega

#print axioms joint

/-- On a one-sided linear piece, a relation at the center and at the
    stepped price descends with the same coefficients to first variations.
    Include all raw forms among the columns. -/
theorem variation {I : Type} [Fintype I]
    (a u v : I → ℝ) (x y t : ℝ) (ht : t ≠ 0)
    (base : x = ∑ i, a i * u i)
    (step : x + t * y = ∑ i, a i * (u i + t * v i)) :
    y = ∑ i, a i * v i := by
  apply mul_left_cancel₀ ht
  apply add_left_cancel (a := x)
  rw [step, base, Finset.mul_sum, ← Finset.sum_add_distrib]
  exact Finset.sum_congr rfl fun i _ => by ring

#print axioms variation
end ApexSurvival
