import Minor

/- One fixed bank of real scalar linear maps, every sign word, all outputs
   read with a single address function. -/
namespace SignedDictionary
open Finset QuadraticTag SignLayers SignDensity
noncomputable section
variable {P C Ω : Type} [Fintype P] [DecidableEq P] [Fintype C] [LinearOrder C]
  [Fintype Ω] [DecidableEq Ω]

abbrev DataMatrix (P Ω : Type) := P × P → Ω → ℝ

def pad (J : Ω → G P C) (W : DataMatrix P Ω) (i : P × P) (s : G P C) : ℝ :=
  ∑ j, if s = J j then W i j else 0

def store (r : ℕ) (J : Ω → G P C) (h y : G P C) : DataMatrix P Ω →ₗ[ℝ] ℝ where
  toFun W := SignRecovery.table (perm (P := P) (C := C) (r := r))
    (fun a => weight a.1) mask (pad J W) h y
  map_add' W U := by
    have add (i s) : pad J (W+U) i s = pad J W i s + pad J U i s := by
      unfold pad
      rw [← sum_add_distrib]
      apply sum_congr rfl
      intro j _
      split <;> simp
    simp only [SignRecovery.table, add, mul_add, sum_add_distrib]
  map_smul' x W := by
    have scalar (i s) : pad J (x • W) i s = x * pad J W i s := by
      simp [pad, mul_sum, mul_ite]
    simp only [SignRecovery.table, scalar, RingHom.id_apply, smul_eq_mul, mul_sum]
    apply sum_congr rfl
    intro i _
    apply sum_congr rfl
    intro a _
    ring

omit [DecidableEq Ω] in
theorem restrictSum (J : Ω → G P C) (W : DataMatrix P Ω) (i : P × P)
    (f : G P C → ℝ) :
    ∑ s, f s * pad J W i s = ∑ j, f (J j) * W i j := by
  simp only [pad, mul_sum, mul_ite, mul_zero]
  rw [sum_comm]
  simp

omit [DecidableEq Ω] in
theorem projected {r : ℕ} (hs : Fintype.card C = 4*r)
    (J : Ω → G P C) (W : DataMatrix P Ω) (z : P × P → F)
    (w : Row P C) (hw : good r w) :
    (∑ h, walsh w h * (pm (dot z (S h)) * store r J h (addr z h) W)) =
      ∑ j, walsh w (J j) * (pm (dot z (S (J j))) * ∑ i, pm (z i) * W i j) := by
  apply Eq.trans (dictionary hs z (pad J W) w hw)
  simp_rw [mul_sum, ← mul_assoc]
  rw [sum_comm, sum_comm (f := fun j i => walsh w (J j) * pm (dot z (S (J j))) *
          pm (z i) * W i j)]
  apply sum_congr rfl
  intro i _
  exact restrictSum J W i (fun s => walsh w s * pm (dot z (S s)) * pm (z i))

/-- At every h use just the single address addr z h, uniformly in j.
    The stored maps are linear in W, fixed before both z and W. -/
theorem recover {r : ℕ} (hs : Fintype.card C = 4*r) (w : Ω → Row P C)
    (inj : Function.Injective w) (hw : ∀ i, good r (w i)) :
    ∃ (M : G P C → G P C → DataMatrix P Ω →ₗ[ℝ] ℝ)
      (coeff : (P × P → F) → Ω → G P C → ℝ),
      ∀ (z : P × P → F) (W : DataMatrix P Ω) (j : Ω),
        ∑ h, coeff z j h * M h (addr z h) W = ∑ i, pm (z i) * W i j := by
  obtain ⟨J, B, _, inverse⟩ := minor w inj
  refine ⟨store r J, fun z j h => pm (dot z (S (J j))) *
    ∑ v, B j v * (walsh (w v) h * pm (dot z (S h))), ?_⟩
  intro z W j
  have sign (s : Ω) : pm (dot z (S (J s))) * pm (dot z (S (J s))) = 1 := by
    unfold pm
    split <;> norm_num
  have identity := SignRecovery.untag (fun v s => walsh (w v) (J s)) B
    (fun s => pm (dot z (S (J s)))) (fun s => ∑ i, pm (z i) * W i s)
    (fun v => ∑ h, walsh (w v) h * (pm (dot z (S h)) * store r J h (addr z h) W))
    inverse sign (fun v => projected hs J W z (w v) (hw v)) j
  apply Eq.trans _ identity
  simp only [mul_sum, sum_mul, mul_assoc]
  rw [sum_comm]


open Classical in
def keep (P C : Type) [Fintype P] [DecidableEq P] [Fintype C] [LinearOrder C] (b : ℕ) :
    Finset (Row P C) := univ.filter (good (8*b))

/-- The entire sign result with the same structural parameters as signs.md.
    Both address components lie in G. The bank has |G|² labels and each
    request reads exactly one label for every h in G. -/
theorem allSigns (b : ℕ) (fit : 2 * Fintype.card P ≤ 2^b) (hs : Fintype.card C = 4*(8*b)) :
    Fintype.card (G P C) = 2^(2 * Fintype.card P * Fintype.card C) ∧
    Fintype.card (G P C) ≤ 2 * Fintype.card ↥(keep P C b) ∧
    ∃ (M : G P C → G P C → DataMatrix P ↥(keep P C b) →ₗ[ℝ] ℝ)
      (coeff : (P × P → F) → ↥(keep P C b) → G P C → ℝ),
      ∀ (z : P × P → F) (W : DataMatrix P ↥(keep P C b)) (j : ↥(keep P C b)),
        ∑ h, coeff z j h * M h (addr z h) W = ∑ i, pm (z i) * W i j := by
  classical
  have size : Fintype.card (G P C) = Fintype.card (Row P C) := by
    simp [G, Fintype.card_fun, F, ZMod.card, Row, Fintype.card_finset]
  refine ⟨?_, ?_, ?_⟩
  · rw [size]
    simp only [Row, Fintype.card_prod, Fintype.card_fun, Fintype.card_finset,
      ← pow_add, ← pow_mul]
    congr 1
    ring
  · rw [size, Fintype.card_coe]
    exact SignDensity.half hs (SignDensity.room _ b fit)
  · apply recover hs (fun i : ↥(keep P C b) => i.val) Subtype.val_injective
    intro i
    exact (mem_filter.mp i.property).2

#print axioms allSigns

#print axioms projected
#print axioms recover
end
end SignedDictionary
