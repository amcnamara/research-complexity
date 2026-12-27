import Mathlib.LinearAlgebra.Matrix.PosDef
import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NoncommRing

/-!
Finite matrix steps in half.md. The matrices need not commute.
In particular the mask M need not preserve the residual subspace Q.
-/
namespace HalfProfile
open Matrix
variable {ι : Type} [Fintype ι] [DecidableEq ι]
local notation "Mat" => Matrix ι ι ℝ

structure Proj (U : Mat) : Prop where
  symm : Uᴴ = U
  idem : U * U = U

omit [DecidableEq ι] in
theorem Proj.psd {U : Mat} (h : Proj U) : U.PosSemidef := by
  exact posSemidef_iff_eq_transpose_mul_self.mpr ⟨U, by rw [h.symm, h.idem]⟩

theorem Proj.compl {U : Mat} (h : Proj U) : Proj (1-U) := by
  constructor
  · rw [conjTranspose_sub, conjTranspose_one, h.symm]
  · rw [sub_mul, one_mul, mul_sub, mul_one, h.idem, sub_self, sub_zero]

omit [DecidableEq ι] in
theorem sandwich {A : Mat} (h : A.PosSemidef) (U : Mat) (sym : Uᴴ = U) :
    (U * A * U).PosSemidef := by
  simpa only [sym] using h.conjTranspose_mul_mul_same U

omit [DecidableEq ι] in
theorem trace_positive {A : Mat} (h : A.PosSemidef) : 0 ≤ trace A := by
  obtain ⟨B, rfl⟩ := posSemidef_iff_eq_transpose_mul_self.mp h
  apply Finset.sum_nonneg
  intro i _
  simp only [diag_apply, mul_apply, conjTranspose_apply, star_trivial]
  exact Finset.sum_nonneg fun j _ => mul_self_nonneg _

omit [DecidableEq ι] in
theorem trace_pair {A B : Mat} (ha : A.PosSemidef) (hb : B.PosSemidef) :
    0 ≤ trace (A * B) := by
  obtain ⟨U, rfl⟩ := posSemidef_iff_eq_transpose_mul_self.mp hb
  rw [← Matrix.mul_assoc, trace_mul_cycle]
  exact trace_positive (ha.mul_mul_conjTranspose_same U)

/-- Realized projection loss before expectation in (2). D is the
diagonal of the new binary column. R is the smaller projection Q'. -/
theorem realized_loss {Q R P D : Mat} (q : Proj Q) (r : Proj R)
    (p : Proj P) (d : Proj D) (qr : Q * R = R) (rq : R * Q = R)
    (left : R * D * P = 0) (right : P * D * R = 0) :
    (Q - R - Q * D * P * D * Q).PosSemidef := by
  let B := Q - R
  have hb : Proj B := by
    unfold B
    constructor
    · rw [conjTranspose_sub, q.symm, r.symm]
    · rw [sub_mul, mul_sub, mul_sub, q.idem, r.idem, qr, rq, sub_self, sub_zero]
  have hc : B * D * P * D * B = Q * D * P * D * Q := by
    unfold B
    rw [sub_mul, sub_mul, left, sub_zero, mul_sub, Matrix.mul_assoc (Q * D * P) D R,
      Matrix.mul_assoc (Q * D) P (D * R), ← Matrix.mul_assoc P D R, right, mul_zero,
      sub_zero]
  rw [← hc]
  change (B - B * D * P * D * B).PosSemidef
  have h := (sandwich d.compl.psd B hb.symm).add
    (sandwich (sandwich p.compl.psd D d.symm) B hb.symm)
  rw [show B * (1-D) * B = B - B * D * B by
    rw [mul_sub B 1 D, mul_one, sub_mul B (B * D), hb.idem],
    show D * (1-P) * D = D - D * P * D by
      rw [mul_sub D 1 P, mul_one, sub_mul D (D * P), d.idem],
    mul_sub B D (D * P * D), sub_mul (B * D) (B * (D * P * D))] at h
  simpa only [← Matrix.mul_assoc, sub_add_sub_cancel] using h

/-- A decomposition at complementary masks. C will be Q A Q. -/
theorem split_trace {G C M N : Mat} (g : G.PosSemidef) (c : C.PosSemidef)
    (m : Proj M) (n : Proj N) (cover : M + N = 1) :
    trace (C * G) ≤ 2 * trace (C * (M * G * M)) + 2 * trace (C * (N * G * N)) := by
  have h := trace_pair c (sandwich g (M-N) (by rw [conjTranspose_sub, m.symm, n.symm]))
  have id : C * ((M+N) * G * (M+N)) + C * ((M-N) * G * (M-N)) =
      C * (M * G * M) + C * (M * G * M) + C * (N * G * N) + C * (N * G * N) := by
    noncomm_ring
  rw [cover, one_mul, mul_one] at id
  have ht := congrArg trace id
  simp only [trace_add] at ht
  linarith only [ht, h]

/-- Weighted inequality (10) using only PSD assumptions on C, L-C and
the two caps. The support equation is QGQ=G. -/
theorem weighted_loss {G Q A M N L : Mat} {τ : ℝ}
    (g : G.PosSemidef) (cap : (1-G).PosSemidef)
    (supp : Q * G * Q = G)
    (m : Proj M) (n : Proj N) (cover : M + N = 1)
    (c : (Q * A * Q).PosSemidef)
    (small : (τ • (1 : Mat) - Q * A * Q).PosSemidef)
    (loss : (L - Q * A * Q).PosSemidef) :
    trace (G * A) ≤ 2 * trace (M * L) + 2 * τ * trace (N * G) := by
  -- Lift the split back from Q A Q to the original trace.
  have part := split_trace g c m n cover
  have eq : trace (Q * A * Q * G) = trace (G * A) := by
    rw [Matrix.mul_assoc Q A Q, Matrix.mul_assoc Q (A * Q) G, trace_mul_comm Q,
      Matrix.mul_assoc A Q G, Matrix.mul_assoc A (Q * G) Q, supp, trace_mul_comm]
  rw [eq] at part
  have lo := trace_pair c (sandwich cap M m.symm)
  rw [mul_sub, mul_one, sub_mul, m.idem, mul_sub, trace_sub] at lo
  have hi := trace_pair small (sandwich g N n.symm)
  rw [sub_mul, smul_mul_assoc, one_mul, trace_sub, trace_smul,
    trace_mul_cycle N G N, n.idem, smul_eq_mul] at hi
  have le := trace_pair loss m.psd
  rw [sub_mul, trace_sub, trace_mul_comm L] at le
  linarith only [part, lo, hi, le]

/-- The amount paid at a single coordinate when the pre-step diagonal
entry is small. A step that crosses the threshold need not be charged. -/
theorem mask_sum (u : ℕ → ℝ) (η : ℝ) (n : ℕ) (hη : 0 ≤ η)
    (hu : ∀ i, 0 ≤ u i) (dec : ∀ i, u (i+1) ≤ u i) :
    (∑ i ∈ Finset.range n, if u i ≤ η then u i - u (i+1) else 0) ≤ η := by
  have bound : ∀ i, (if u i ≤ η then u i - u (i+1) else 0) ≤
      min η (u i) - min η (u (i+1)) := by
    intro i
    by_cases e : u i ≤ η
    · rw [if_pos e, min_eq_right e, min_eq_right ((dec i).trans e)]
    · rw [if_neg e]
      exact sub_nonneg.mpr (min_le_min le_rfl (dec i))
  refine (Finset.sum_le_sum fun i (_ : i ∈ Finset.range n) => bound i).trans ?_
  rw [Finset.sum_range_sub' (fun j => min η (u j))]
  exact (sub_le_self _ (le_min hη (hu _))).trans (min_le_left _ _)

#print axioms mask_sum
#print axioms realized_loss
#print axioms split_trace
#print axioms weighted_loss
end HalfProfile
