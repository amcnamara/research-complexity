import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.FreeModule.Finite.Matrix
import Mathlib.LinearAlgebra.Span.Basic
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

namespace ApexCounters
open Module LinearMap

variable {F X W : Type} [Field F] [AddCommGroup X] [Module F X]
  [AddCommGroup W] [Module F W]

/-- At a maximal evaluation, the kernel consists of symmetric operators
    landing in the image. Restrict them to probes dual to that image. -/
theorem rankCost [FiniteDimensional F W] [FiniteDimensional F X]
    (A : W →ₗ[F] (X →ₗ[F] X)) (faithful : Function.Injective A)
    (dot : X → X → F) (symmetric : ∀ w x y, dot (A w x) y = dot (A w y) x)
    (ev : W →ₗ[F] X)
    (lands : ∀ w ∈ ker ev, ∀ x, A w x ∈ range ev)
    (probe : range ev →ₗ[F] X)
    (separates : ∀ x ∈ range ev, ∀ y ∈ range ev,
       (∀ b, dot x (probe b) = dot y (probe b)) → x = y) :
    finrank F W ≤ finrank F (range ev) + finrank F (range ev) ^ 2 := by
  let cut : ker ev →ₗ[F] (range ev →ₗ[F] range ev) :=
    { toFun := fun w =>
        ((A w.val).comp probe).codRestrict _ (fun b => lands w.val w.property (probe b))
      map_add' := by intros; ext; simp
      map_smul' := by intros; ext; simp }
  have inj : Function.Injective cut := by
    intro w z h
    have eq : ∀ b, A w.val (probe b) = A z.val (probe b) :=
      fun b => congrArg Subtype.val (DFunLike.congr_fun h b)
    apply Subtype.ext
    apply faithful
    ext x
    apply separates _ (lands _ w.property x) _ (lands _ z.property x)
    intro b
    rw [symmetric, symmetric z.val, eq]
  have bound := LinearMap.finrank_le_finrank_of_injective inj
  rw [Module.finrank_linearMap] at bound
  rw [← ev.finrank_range_add_finrank_ker, pow_two]
  exact Nat.add_le_add_left bound _

/-- Compression only has to detect the projection of a surviving row.
    If all tight labels pass all the tests, so does their entire span. -/
theorem projectedZero {Y J : Type} [AddCommGroup Y] [Module F Y]
    (S : Set W) (U : Submodule F W) (compress : W →ₗ[F] X) (project : W →ₗ[F] Y)
    (test : J → X →ₗ[F] X)
    (level : ∀ j, ∀ s ∈ S, test j (compress s) = 0)
    (detected : ∀ x ∈ Submodule.map compress U, (∀ j, test j x = 0) → x = 0)
    (payload : ker compress ≤ ker project)
    (v : W) (hv : v ∈ U) (hs : v ∈ Submodule.span F S) :
    project v = 0 := by
  apply LinearMap.mem_ker.mp
  apply payload
  apply LinearMap.mem_ker.mpr
  apply detected _ (Submodule.mem_map.mpr ⟨v,hv,rfl⟩)
  intro j
  have sub : Submodule.span F S ≤ ker ((test j).comp compress) := by
    apply Submodule.span_le.mpr
    intro s h
    exact mem_ker.mpr (level j s h)
  exact mem_ker.mp (sub hs)

/-- Postmultiplying all test columns by an invertible basis change
    preserves precisely the matrices that vanish on them. -/
theorem columnChange (A : X →ₗ[F] X) (g : W →ₗ[F] X) (u : W ≃ₗ[F] W) :
    (∀ w, A (g (u w)) = 0) ↔ (∀ w, A (g w) = 0) := by
  constructor
  · intro h w
    simpa using h (u.symm w)
  · exact fun h w => h (u w)

/-- Drop in square-root potential at a successful column. -/
theorem step {r q t : ℝ} (ht : 0 ≤ t) (hq : 0 ≤ q) (hr : 0 < r)
    (bound : r ≤ 2*q^2) (remaining : t + q = r) :
    Real.sqrt t + 1/(2*Real.sqrt 2) ≤ Real.sqrt r := by
  have h : Real.sqrt r ≤ Real.sqrt 2 * q := by
    rw [← Real.sqrt_sq hq, ← Real.sqrt_mul (by norm_num : (0:ℝ) ≤ 2)]
    exact Real.sqrt_le_sqrt bound
  have hm := Real.sqrt_le_sqrt (show t ≤ r by linarith)
  have h₂ : 0 < Real.sqrt 2 := by positivity
  have hr' : 0 < Real.sqrt r := by positivity
  have a := Real.sq_sqrt ht
  have b := Real.sq_sqrt hr.le
  rw [add_comm, ← le_sub_iff_add_le, div_le_iff₀ (by positivity)]
  apply le_of_mul_le_mul_right _ hr'
  have prod : (Real.sqrt r - Real.sqrt t) * (Real.sqrt r + Real.sqrt t) = q := by nlinarith
  have mul := mul_le_mul_of_nonneg_left
    (show (Real.sqrt r - Real.sqrt t) * (Real.sqrt r + Real.sqrt t) ≤
           (Real.sqrt r - Real.sqrt t) * (2*Real.sqrt r) by
           exact mul_le_mul_of_nonneg_left (by linarith) (by linarith))
    h₂.le
  rw [prod] at mul
  nlinarith

#print axioms rankCost
#print axioms projectedZero
#print axioms columnChange
#print axioms step
end ApexCounters
