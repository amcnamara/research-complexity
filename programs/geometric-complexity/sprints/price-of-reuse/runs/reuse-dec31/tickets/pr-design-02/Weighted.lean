import Mathlib.Data.Matrix.Rank
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The column recovery step (20) and the linear constraint used in (22). -/
open Matrix Module Submodule
namespace WeightedSibling

theorem slope (x c w g z : ℝ) :
    x*c*(1-w) + (x*g+z)*w = x*c + (x*(g-c)+z)*w := by ring

variable {I P B : Type} [Fintype I] [Fintype P] [DecidableEq P]

/-- The common column space U of the measured matrices has dimension at
most 3r from the basis of readings of rank at most three. Each payload p
can be selected by a control, with nonzero weight w. The payload changes
may be different for every batch and control. -/
theorem recover (L : B → Matrix I P ℝ) (K : Matrix I P ℝ)
    (U : Submodule ℝ (I → ℝ)) (r : ℕ) (bound : finrank ℝ U ≤ 3*r)
    (readout : ∀ b p, ∃ (W T S : Matrix P P ℝ) (w : ℝ),
        T*S = 1 ∧ w ≠ 0 ∧ W *ᵥ (Pi.single p 1 : P → ℝ) = w • (Pi.single p 1 : P → ℝ) ∧
        ∀ v, ((L b + K)*W*T) *ᵥ v ∈ U) :
    finrank ℝ (span ℝ (Set.range fun j : B × P => (L j.1).col j.2))
      ≤ 3*r + Fintype.card P := by
  let V := LinearMap.range K.mulVecLin
  have incl : span ℝ (Set.range fun j : B × P => (L j.1).col j.2) ≤ U ⊔ V := by
    apply span_le.mpr
    rintro _ ⟨⟨b,p⟩,rfl⟩
    obtain ⟨W,T,S,w,inv,nz,sel,read⟩ := readout b p
    have ht := read (S *ᵥ (Pi.single p 1 : P → ℝ))
    rw [mulVec_mulVec, Matrix.mul_assoc _ T S, inv, Matrix.mul_one,
        ← mulVec_mulVec, sel, mulVec_smul, U.smul_mem_iff nz, add_mulVec] at ht
    have hk : K *ᵥ (Pi.single p 1 : P → ℝ) ∈ V := ⟨_, rfl⟩
    change (L b).col p ∈ U ⊔ V
    apply mem_sup.mpr
    refine ⟨_, ht, _, V.neg_mem hk, ?_⟩
    rw [add_neg_cancel_right, mulVec_single_one]
    rfl
  have low := finrank_mono incl
  have hi := finrank_sup_add_finrank_inf_eq U V
  have kv : finrank ℝ V ≤ Fintype.card P := K.rank_le_card_width
  omega

omit [Fintype I] [DecidableEq P] in
/-- On a pivot rectangle the equation from any further member of
the batch is injective once left and right inverses have been chosen. -/
theorem pivot {Q H : Type} [Fintype Q] [Fintype H] [DecidableEq Q]
    [DecidableEq H] [Fintype I]
    (A : Matrix I Q ℝ) (Y : Matrix H P ℝ) (X X' : Matrix Q H ℝ)
    (L : Matrix Q I ℝ) (R : Matrix P H ℝ) (ha : L*A = 1) (hy : Y*R = 1)
    (eqn : A*X*Y = A*X'*Y) : X = X' := by
  have h := congrArg (fun Z => L * Z * R) eqn
  simpa only [← Matrix.mul_assoc, ha, Matrix.one_mul, Matrix.mul_assoc X Y R,
    Matrix.mul_assoc X' Y R, hy, Matrix.mul_one] using h

#print axioms slope
#print axioms recover
#print axioms pivot
end WeightedSibling
