import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.LinearAlgebra.Matrix.PosDef

/-! A zero sum of trace products forces the entire column ranges to
lie in the corresponding row kernels. The orders can vary by block. -/
namespace TwoHits

open Matrix
variable {n : ℕ}
local notation "Mat" d => Matrix (Fin d) (Fin d) ℝ

private theorem trace_sq (A B : Mat n) :
    trace ((Aᴴ * A) * (Bᴴ * B)) = ∑ i, ∑ j, ((A * Bᴴ) j i)^2 := by
  calc
    _ = trace ((A * Bᴴ)ᴴ * (A * Bᴴ)) := by
      rw [trace_mul_cycle' (Aᴴ * A) Bᴴ B, conjTranspose_mul, conjTranspose_conjTranspose]
      simp only [Matrix.mul_assoc]
    _ = _ := by
      generalize A * Bᴴ = D
      simp [trace, Matrix.mul_apply, sq]

theorem trace_nonneg {X Z : Mat n} (hx : X.PosSemidef) (hz : Z.PosSemidef) :
    0 ≤ trace (X * Z) := by
  obtain ⟨A, rfl⟩ := posSemidef_iff_eq_transpose_mul_self.mp hx
  obtain ⟨B, rfl⟩ := posSemidef_iff_eq_transpose_mul_self.mp hz
  rw [trace_sq]
  exact Finset.sum_nonneg fun _ _ => Finset.sum_nonneg fun _ _ => sq_nonneg _

theorem trace_kernel {X Z : Mat n} (hx : X.PosSemidef) (hz : Z.PosSemidef) :
    trace (X * Z) = 0 ↔ LinearMap.range (toLin' Z) ≤ LinearMap.ker (toLin' X) := by
  rw [LinearMap.range_le_ker_iff, ← toLin'_mul]
  constructor
  · obtain ⟨A, rfl⟩ := posSemidef_iff_eq_transpose_mul_self.mp hx
    obtain ⟨B, rfl⟩ := posSemidef_iff_eq_transpose_mul_self.mp hz
    rw [trace_sq]
    intro h
    have h0 : A * Bᴴ = 0 := by
      ext j i
      have hi := (Finset.sum_eq_zero_iff_of_nonneg (fun i _ =>
        Finset.sum_nonneg fun j _ => sq_nonneg ((A * Bᴴ) j i))).mp h i (Finset.mem_univ i)
      have hj := (Finset.sum_eq_zero_iff_of_nonneg (fun j _ =>
        sq_nonneg ((A * Bᴴ) j i))).mp hi j (Finset.mem_univ j)
      exact sq_eq_zero_iff.mp hj
    rw [Matrix.mul_assoc, ← Matrix.mul_assoc A Bᴴ B, h0]
    simp
  · intro h
    have hxz : X * Z = 0 := toLin'.injective (by rw [h, map_zero])
    rw [hxz, trace_zero]

/-- Use one row. For any forbidden columns, if the row total vanishes
there and is positive at b, a block witnesses the subspace event at b. -/
theorem block_witness {ι α : Type*} [Fintype ι] (order : ι → ℕ)
    (X : (i : ι) → Mat (order i)) (Z : (i : ι) → α → Mat (order i))
    (hx : ∀ i, (X i).PosSemidef) (hz : ∀ i a, (Z i a).PosSemidef)
    (forbid : α → Prop) (b : α)
    (zeros : ∀ a, forbid a → ∑ i, trace (X i * Z i a) = 0)
    (pos : 0 < ∑ i, trace (X i * Z i b)) :
    ∃ i, ¬ LinearMap.range (toLin' (Z i b)) ≤
      ⨆ a, ⨆ (_ : forbid a), LinearMap.range (toLin' (Z i a)) := by
  by_contra! hall
  apply pos.ne'
  refine Finset.sum_eq_zero fun i _ => ?_
  apply (trace_kernel (hx i) (hz i b)).mpr
  refine (hall i).trans (iSup_le fun a => iSup_le fun ha => ?_)
  apply (trace_kernel (hx i) (hz i a)).mp
  exact (Finset.sum_eq_zero_iff_of_nonneg (fun j _ =>
    trace_nonneg (hx j) (hz j a))).mp (zeros a ha) i (Finset.mem_univ i)

#print axioms TwoHits.trace_kernel
#print axioms TwoHits.block_witness

end TwoHits
