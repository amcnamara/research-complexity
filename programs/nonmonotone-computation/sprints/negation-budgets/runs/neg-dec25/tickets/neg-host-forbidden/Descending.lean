import CslibFrontier.Computability.Circuit.Boolean.PackedNegations
import CslibFrontier.Computability.Circuit.Boolean.SignedMargin
import CslibFrontier.Computability.Circuit.Boolean.Substitution

/-!
A descending signed-vote bound for the conjunction of different hard functions.
Compare the rising OR argument for a repeated seed in U. Artsemyeu's
Boolean/PackedNegations.lean in cslib-frontier. Here we work with a product
cube, and separate the deterministic potential argument from the sampler.
-/

namespace Cslib.Circuits.Boolean.Avoid
open Cslib.BitString Finset Convexity Signed
variable {b e n s q r : ℕ}

def flat (x : Fin b → BitString e) : BitString (b*e) :=
  fun j => x (finProdFinEquiv.symm j).1 (finProdFinEquiv.symm j).2

private theorem slice {f : BooleanFunction (b*e)} (hf : IsTest r f)
    (x : Fin b → BitString e) (i : Fin b) :
    IsTest (r+2) (fun y => f (flat (Function.update x i y))) := by
  let wire (j : Fin (b*e)) : Fin e ⊕ Bool :=
    if (finProdFinEquiv.symm j).1 = i then .inl (finProdFinEquiv.symm j).2
    else .inr (flat x j)
  have eq (y : BitString e) : substitute wire y = flat (Function.update x i y) := by
    funext j
    by_cases h : j.divNat = i <;> simp [wire, flat, substitute, h]
  obtain ⟨c, small, zero, eval⟩ := hf
  refine ⟨c.comp (substituteCircuit wire), ?_, ?_, fun y => ?_⟩
  · rw [Circuit.size_comp, size_substituteCircuit]
    omega
  · simp only [Circuit.cost_program_comp, zero, cost_program_substituteCircuit, notCost_const, zero_add]
  · rw [Circuit.eval_comp, eval_substituteCircuit, eq, eval]

/-- Every monotone threshold of P fits the test budget. From any accepted state
with a fresh block we can stay accepted while paying at least gap in 6T. -/
theorem descent (g : Fin b → BooleanFunction e)
    (top : ∀ i, g i (fun _ => true) = true)
    (hard : ∀ i, ¬ IsTest (r+2) (g i))
    (P T : BitString (b*e) → ℕ) (mono : Monotone T)
    (th : ∀ f : ℕ → Bool, Monotone f → IsTest r (fun x => f (P x)))
    (gap : ℕ)
    (sep : ∀ x z : Fin b → BitString e, (∀ j, g j (x j) = true) →
      (∃ i, g i (z i) = false) →
      gap + 6 * (P (flat z) + T (flat x)) ≤ 6 * (P (flat x) + T (flat z))) :
    b * gap ≤ 6 * T (fun _ => true) := by
  classical
  let t (x : Fin b → BitString e) := 6 * T (flat x)
  let start : Fin b → BitString e := fun _ _ => true
  have path (k : ℕ) (le : k ≤ b) :
      ∃ x, (∀ j, g j (x j) = true) ∧ (∀ j : Fin b, k ≤ j.val → x j = start j) ∧
        k * gap + t x ≤ t start := by
    induction k with
    | zero => exact ⟨start, top, fun _ _ => rfl, by simp⟩
    | succ k ih =>
      obtain ⟨x, ok, unused, spent⟩ := ih (by omega)
      let i : Fin b := ⟨k, le⟩
      let put := Function.update x i
      let score (u : BitString e) := P (flat (put u))
      have collision : ∃ y z, g i y = true ∧ g i z = false ∧ score y ≤ score z := by
        by_contra! ordered
        let cut (d : ℕ) := decide (∀ z, g i z = false → score z < d)
        have inc : Monotone cut := by
          intro d d' h
          simp only [Bool.le_iff_imp, cut, decide_eq_true_eq]
          exact fun h' z hz => lt_of_lt_of_le (h' z hz) h
        have correct : g i = fun y => cut (score y) := by
          funext y
          rw [Bool.eq_iff_iff]
          simp only [cut, decide_eq_true_eq]
          exact ⟨fun h z => ordered y z h, fun a => Bool.eq_true_of_not_eq_false
            fun no => (lt_irrefl _ (a y no))⟩
        apply hard i
        rw [correct]
        exact slice (th cut inc) x i
      obtain ⟨y, z, yes, no, rev⟩ := collision
      have keep (j : Fin b) : g j (put y j) = true := by
        by_cases h : j = i
        · simpa [put, h] using yes
        · simpa [put, h] using ok j
      have down : flat (put z) ≤ flat x := by
        intro j
        by_cases h : j.divNat = i
        · simp [flat, h, put, unused i le_rfl, start]
        · simp [flat, h, put]
      refine ⟨put y, keep, ?_, ?_⟩
      · intro j hj
        have ne : j ≠ i := by intro eq; subst j; simp [i] at hj
        simpa [put, ne] using unused j (by omega)
      · have step := sep _ (put z) keep ⟨i, by simpa [put] using no⟩
        have h := mono down
        unfold score at rev
        unfold t at spent ⊢
        rw [Nat.succ_mul]
        omega
  obtain ⟨x, _, _, h⟩ := path b le_rfl
  exact Nat.le_trans (Nat.le_add_right _ (t x)) h

private theorem total {u v : ℕ} (A : Fin u → Fin v → Bool) :
    weight (flat A) = ∑ i, weight (A i) := by
  rw [weight_eq_sum_toNat, ← (finProdFinEquiv (m := u) (n := v)).sum_comp,
    Fintype.sum_prod_type]
  simp only [flat, Equiv.symm_apply_apply, weight_eq_sum_toNat]

/-- The padded product may have ignored coordinates. Each block is charged
against exactly the same vote price as for a homogeneous packing. -/
theorem mixed_and {F : BooleanFunction (b*e)} (g : Fin b → BooleanFunction e)
    (product : ∀ x, F (flat x) = true ↔ ∀ i, g i (x i) = true)
    (top : ∀ i, g i (fun _ => true) = true)
    (hard : ∀ i, ¬ IsTest (voteCost (b*e) s q) (g i))
    {ι : Type*} [Fintype ι] (p : StdSimplex ℝ ι) (c : ι → Circuit signature (b*e) 1)
    (size : ∀ j, (c j).size ≤ s) (neg : ∀ j, (c j).program.cost notCost ≤ q)
    (good : ∀ x, (2 : ℝ) / 3 ≤ ∑ j, p.weights j *
      ((decide ((c j).eval interpretation x 0 = F x)).toNat : ℝ)) :
    b ≤ 6 * (2^q - 1) := by
  let M := trials (b*e) 2
  obtain ⟨draw, margin⟩ := exists_vote_gap p (fun j x => (c j).eval interpretation x 0) F good
  choose pos negs balance using fun i : Fin M =>
    exists_signed_decomposition (c (draw i)) (neg _) (s := s+q+1) (by have := size (draw i); omega)
  let list (j : Fin (M * 2^q)) := pos (finProdFinEquiv.symm j).1 (finProdFinEquiv.symm j).2
  let P (x : BitString (b*e)) := weight fun j => (list j).val x
  let T (x : BitString (b*e)) := ∑ i, weight fun j => (negs i j).val x
  have mono : Monotone T := fun _ _ h =>
    sum_le_sum fun i _ => monotone_weight fun j => (negs i j).property.monotone h
  have eq (x) : P x = T x + weight (fun i => (c (draw i)).eval interpretation x 0) := by
    have h := total (fun i j => (pos i j).val x)
    simp_rw [balance] at h
    rw [sum_add_distrib] at h
    rw [weight_eq_sum_toNat (fun i => (c (draw i)).eval interpretation x 0)]
    exact h
  have pay : b * M ≤ 6 * T (fun _ => true) := by
    apply descent g top (r := M * 2^q * (s+q+1) + 40 * (M*2^q+1)^3 + 4)
      hard P T mono (isTest_vote list) M
    intro x z hx hz
    obtain ⟨i, hi⟩ := hz
    have bad : F (flat z) = false := Bool.eq_false_iff.mpr fun h =>
      Bool.false_ne_true (hi.symm.trans ((product z).mp h i))
    have diff := margin _ _ ((product x).mpr hx) bad
    rw [eq, eq]
    unfold M
    omega
  have cap (x) : T x ≤ M * (2^q - 1) := by
    have h := sum_le_sum (s := univ) fun (i : Fin M) _ =>
      weight_le_length (fun j => (negs i j).val x)
    simpa only [sum_const, card_univ, Fintype.card_fin, smul_eq_mul] using h
  apply Nat.le_of_mul_le_mul_right _ (show M > 0 by simp [M, trials])
  exact pay.trans ((Nat.mul_le_mul_left 6 (cap _)).trans_eq (by ac_rfl))

#print axioms mixed_and
end Cslib.Circuits.Boolean.Avoid
