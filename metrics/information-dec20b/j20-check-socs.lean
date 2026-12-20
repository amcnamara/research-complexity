import Mathlib.LinearAlgebra.Matrix.PosDef
import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.Data.Real.StarOrdered

namespace SOCSCheck
open Matrix
open scoped Matrix

/-- Evaluation above a stopped scope. `outside` can be an arbitrary
real function on the complementary coordinates. -/
inductive Above {X Y J : Type*} (f : X → J → ℝ) : (X → Y → ℝ) → Prop
  | stopped (j : J) : Above f (fun x _ => f x j)
  | zero : Above f (fun _ _ => 0)
  | add {g h : X → Y → ℝ} : Above f g → Above f h →
      Above f (fun x y => g x y + h x y)
  | outside {g : X → Y → ℝ} (a : Y → ℝ) : Above f g →
      Above f (fun x y => g x y * a y)

theorem expand {X Y J : Type*} [Fintype J] {f : X → J → ℝ}
    {g : X → Y → ℝ} (h : Above f g) :
    ∃ b : Y → J → ℝ, ∀ x y, g x y = ∑ j, f x j * b y j := by
  classical
  induction h with
  | stopped j =>
    refine ⟨fun _ i => if i = j then 1 else 0, ?_⟩
    intros
    simp
  | zero => exact ⟨fun _ _ => 0, by simp⟩
  | add _ _ ih ik =>
    obtain ⟨p,hp⟩ := ih
    obtain ⟨q,hq⟩ := ik
    refine ⟨fun y j => p y j + q y j, ?_⟩
    intros
    simp only [hp, hq, mul_add, Finset.sum_add_distrib]
  | outside a _ ih =>
    obtain ⟨p,hp⟩ := ih
    refine ⟨fun y j => p y j * a y, ?_⟩
    intros
    simp only [hp, Finset.sum_mul, mul_assoc]

/-- All amplitudes share a row dictionary. Product over the row
dictionary index returns one scalar for each amplitude. -/
theorem factor {X Y J I : Type*} [Fintype J] [Fintype I]
    (F : X → Matrix (Fin 1) J ℝ) (G : Y → Matrix J I ℝ)
    (M : X → Y → ℝ) (h : ∀ x y, M x y = ∑ i, ((F x * G y) 0 i)^2) :
    ∃ A : X → Matrix J J ℝ, ∃ B : Y → Matrix J J ℝ,
      (∀ x, (A x).PosSemidef) ∧ (∀ y, (B y).PosSemidef) ∧
      ∀ x y, M x y = (A x * B y).trace := by
  refine ⟨fun x => (F x)ᴴ * F x, fun y => G y * (G y)ᴴ,
    fun x => posSemidef_conjTranspose_mul_self _,
    fun y => posSemidef_self_mul_conjTranspose _, ?_⟩
  intro x y
  rw [h, Matrix.mul_assoc, Matrix.trace_mul_comm]
  have he : F x * (G y * (G y)ᴴ) * (F x)ᴴ =
      (F x * G y) * (F x * G y)ᴴ := by
    rw [Matrix.conjTranspose_mul, ← Matrix.mul_assoc, ← Matrix.mul_assoc]
  rw [he, Matrix.trace_fin_one]
  conv_rhs => rw [Matrix.mul_apply]
  simp [pow_two]

theorem stoppedPSD {X Y J I : Type*} [Fintype J] [Fintype I]
    (f : X → J → ℝ) (g : I → X → Y → ℝ) (hg : ∀ i, Above f (g i)) :
    ∃ A : X → Matrix J J ℝ, ∃ B : Y → Matrix J J ℝ,
      (∀ x, (A x).PosSemidef) ∧ (∀ y, (B y).PosSemidef) ∧
      ∀ x y, (∑ i, (g i x y)^2) = (A x * B y).trace := by
  choose b hb using fun i => expand (hg i)
  apply factor (fun x => Matrix.of fun (_ : Fin 1) j => f x j)
    (fun y => Matrix.of fun j i => b i y j)
  intros
  simp only [Matrix.mul_apply, Matrix.of_apply, hb]

#print axioms expand
#print axioms factor
#print axioms stoppedPSD
end SOCSCheck
