import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.RankNullity
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Ring

/-! Rank of the four transitions in (23). Index the cyclic shift by
(Px) i = x (i+1), equivalent to the other convention by reversal. -/

namespace EvenDirections

open Module LinearMap

private theorem walk (s : Fin 17) (span : ∀ i : Fin 17, ∃ j : Fin 17, j*s=i)
    (p : Fin 17 → Prop) (start : p 0) (step : ∀ i, p i → p (i+s)) :
    ∀ i, p i := by
  have all (n : ℕ) : p ((n : Fin 17)*s) := by
    induction n with
    | zero => simpa using start
    | succ n ih => simpa [Nat.cast_succ, add_mul] using step _ ih
  intro i
  obtain ⟨j, rfl⟩ := span i
  simpa using all j.val

abbrev Strings (W : Type) := Fin 17 → W

variable {W : Type} [AddCommGroup W] [Module ℝ W]

theorem oddCycle (f : Strings W) (h : ∀ i, f i + f (i+1) = 0) :
    ∀ i, f i = 0 := by
  have h2 (i : Fin 17) : f (i+2) = f i := by
    have a := h (i+1)
    rw [add_assoc, show (1:Fin 17)+1 = 2 by decide] at a
    exact add_left_cancel (a.trans (by rw [add_comm]; exact (h i).symm))
  have c := walk 2 (by decide) (fun i => f i = f 0) rfl (fun i hi => (h2 i).trans hi)
  intro i
  have z := h i
  rw [c (i+1), ← c i] at z
  have k : (2:ℝ) • f i = 0 := by simpa [two_smul] using z
  exact (smul_eq_zero.mp k).resolve_left (by norm_num)

noncomputable def four (A B : W →ₗ[ℝ] W) :
    (Strings W × Strings W) →ₗ[ℝ] (Strings W × Strings W) where
  toFun z :=
    (fun i => -(z.1 i + z.1 (i+1)) + (z.2 (i+2) - z.2 i),
     fun i => -(A (z.1 i) + A (z.1 (i+2))) + (B (z.2 (i+1)) - B (z.2 i)))
  map_add' x y := by
    ext i <;> simp <;> abel
  map_smul' a x := by
    ext i <;> simp [smul_add, smul_sub]

noncomputable def residual (A B : W →ₗ[ℝ] W) (y : Strings W) (i : Fin 17) :=
  B (y i) - A (y i) - A (y (i+2))

theorem eliminate (A B : W →ₗ[ℝ] W) (x y : Strings W) (h : four A B (x,y) = 0) :
    (∀ i, x i = y (i+1) - y i) ∧
    (∀ i, residual A B y i = residual A B y 0) := by
  have top (i : Fin 17) : -(x i + x (i+1)) + (y (i+2) - y i) = 0 :=
    congrFun (congrArg Prod.fst h) i
  have bot (i : Fin 17) :
      -(A (x i) + A (x (i+2))) + (B (y (i+1)) - B (y i)) = 0 :=
    congrFun (congrArg Prod.snd h) i
  have t := oddCycle (fun i => x i - (y (i+1) - y i)) (by
    intro i
    dsimp
    rw [add_assoc, show (1:Fin 17)+1 = 2 by decide]
    rw [← neg_eq_zero, ← top i]
    abel)
  have e (i : Fin 17) := sub_eq_zero.mp (t i)
  refine ⟨e, walk 1 (by decide) _ rfl ?_⟩
  intro i hi
  apply Eq.trans _ hi
  rw [← sub_eq_zero]
  have b := bot i
  rw [e, e, map_sub, map_sub] at b
  unfold residual
  rw [show i + 1 + 2 = i + 2 + 1 by abel, ← b]
  abel

noncomputable def record (A B : W →ₗ[ℝ] W) :
    (Strings W × Strings W) →ₗ[ℝ] W × W where
  toFun x := (x.2 0, residual A B x.2 0)
  map_add' x y := by
    ext <;> simp [residual]
    abel
  map_smul' a x := by ext <;> simp [residual, smul_sub]

theorem recordInjective (A B : W →ₗ[ℝ] W) (ha : Function.Injective A) :
    Function.Injective ((record A B).domRestrict (ker (four A B))) := by
  apply (injective_iff_map_eq_zero _).mpr
  rintro ⟨⟨x,y⟩, h⟩ hz
  have h0 : y 0 = 0 := congrArg Prod.fst hz
  have r0 : residual A B y 0 = 0 := congrArg Prod.snd hz
  obtain ⟨e, c⟩ := eliminate A B x y (mem_ker.mp h)
  have all := walk 2 (by decide) (fun i => y i = 0) h0 (by
    intro i hi
    have z := (c i).trans r0
    apply ha
    simpa [residual, hi] using z)
  apply Subtype.ext
  apply Prod.ext
  · funext i
    exact (e i).trans (by simp [all])
  · exact funext all

theorem fourRank [FiniteDimensional ℝ W] (A B : W →ₗ[ℝ] W)
    (ha : Function.Injective A) :
    32 * finrank ℝ W ≤ finrank ℝ (range (four A B)) := by
  have z := LinearMap.finrank_le_finrank_of_injective (recordInjective A B ha)
  have d := (four A B).finrank_range_add_finrank_ker
  rw [Module.finrank_prod] at z
  have e : finrank ℝ (Strings W) = 17 * finrank ℝ W := by
    unfold Strings
    rw [Module.finrank_pi_fintype]
    simp
  rw [Module.finrank_prod, e] at d
  omega

#print axioms oddCycle
#print axioms eliminate
#print axioms recordInjective
#print axioms fourRank

end EvenDirections
