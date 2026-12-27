import Mathlib.FieldTheory.Finiteness
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

/-! Algebra behind a class of runs agreeing at a tape boundary. -/
namespace TapeClaims

open Module LinearMap
variable {K V : Type} [Field K] [AddCommGroup V] [Module K V]

/-- Mix by the side projection D. On the graph of x ↦ A x + b, the offset
    cancels and the obstruction is the commutator D A - A D. -/
theorem mixed_iff (D A : V →ₗ[K] V) (b x y : V) :
    (A y + b) + D ((A x + b) - (A y + b)) = A (y + D (x - y)) + b ↔
    (D.comp A - A.comp D) (x - y) = 0 := by
  rw [add_sub_add_right_eq_sub, ← map_sub, map_add A, LinearMap.sub_apply,
    LinearMap.comp_apply, LinearMap.comp_apply, sub_eq_zero]
  constructor
  · intro h
    rw [add_right_comm] at h
    exact add_left_cancel (add_right_cancel h)
  · intro h
    rw [h, add_right_comm]

/-- One member of a nonempty accepted mixing class suffices as an anchor. -/
theorem class_size [Finite V] [FiniteDimensional K V] (D A : V →ₗ[K] V)
    (b : V) {T : Type} (data : T → V) (hinj : Function.Injective data)
    (anchor : T)
    (sound : ∀ t, (A (data anchor) + b) +
        D ((A (data t) + b) - (A (data anchor) + b)) =
        A (data anchor + D (data t - data anchor)) + b) :
    Nat.card T ≤ Nat.card K ^
      (finrank K V - finrank K (LinearMap.range (D.comp A - A.comp D))) := by
  let B := D.comp A - A.comp D
  let f : T → LinearMap.ker B := fun t =>
    ⟨data t - data anchor, LinearMap.mem_ker.mpr ((mixed_iff D A b _ _).mp (sound t))⟩
  have hf : Function.Injective f := by
    intro s t h
    have e : data s - data anchor = data t - data anchor := congrArg Subtype.val h
    exact hinj (sub_left_inj.mp e)
  have h := Nat.card_le_card_of_injective f hf
  rw [Module.natCard_eq_pow_finrank (K := K) (V := ↥(LinearMap.ker B))] at h
  have eq := B.finrank_range_add_finrank_ker
  rw [← eq, Nat.add_sub_cancel_left]
  exact h

/-- Rank of a lower block triangular map dominates the sum of its diagonal ranks. -/
theorem diagonal_ranks [FiniteDimensional K V] (C : V × V →ₗ[K] V × V)
    (L R : V →ₗ[K] V) (top : ∀ x y, (C (x, y)).1 = L x)
    (bot : ∀ y, (C (0, y)).2 = R y) :
    finrank K (LinearMap.range L) + finrank K (LinearMap.range R) ≤
    finrank K (LinearMap.range C) := by
  let P := (LinearMap.fst K V V).comp (LinearMap.range C).subtype
  have hL : LinearMap.range L ≤ LinearMap.range P := by
    rintro _ ⟨x, rfl⟩
    exact ⟨⟨C (x, 0), ⟨(x, 0), rfl⟩⟩, top x 0⟩
  let Q := ((LinearMap.snd K V V).comp (LinearMap.range C).subtype).comp
    (LinearMap.ker P).subtype
  have hR : LinearMap.range R ≤ LinearMap.range Q := by
    rintro _ ⟨y, rfl⟩
    let v : LinearMap.range C := ⟨C (0, y), ⟨(0, y), rfl⟩⟩
    have hv : v ∈ LinearMap.ker P := by
      rw [LinearMap.mem_ker]
      exact (top 0 y).trans (map_zero L)
    exact ⟨⟨v, hv⟩, bot y⟩
  exact (Nat.add_le_add (Submodule.finrank_mono hL)
    ((Submodule.finrank_mono hR).trans Q.finrank_range_le)).trans_eq
      P.finrank_range_add_finrank_ker

/-- A block probed on the chosen coordinates has an injective image.
    In the application its matrix is unit upper triangular. -/
theorem minor_rank [FiniteDimensional K V] {U W : Type}
    [AddCommGroup U] [Module K U] [AddCommGroup W] [Module K W]
    (C : V →ₗ[K] V) (ins : U →ₗ[K] V) (sel : V →ₗ[K] W)
    (h : Function.Injective (fun u => sel (C (ins u)))) :
    finrank K U ≤ finrank K (LinearMap.range C) := by
  apply LinearMap.finrank_le_finrank_of_injective (f := C.rangeRestrict.comp ins)
  intro x y e
  exact h (congrArg sel (congrArg Subtype.val e))

#print axioms mixed_iff
#print axioms class_size
#print axioms diagonal_ranks
#print axioms minor_rank
end TapeClaims
