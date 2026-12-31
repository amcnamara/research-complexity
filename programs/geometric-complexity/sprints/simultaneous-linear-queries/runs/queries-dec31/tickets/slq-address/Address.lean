import Mathlib.Data.Real.Archimedean
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

/- Nonlinear signed address composition, followed by one common table.
   Bounds b and c in this file are inclusive. In proof.md they are
   2^t - 1 and 2^t' - 1. -/
namespace SignedAddress

open Finset
noncomputable section

structure Stage (I J L : Type) [DecidableEq J] [Fintype L] (b c : ℕ) where
  addr : (I → ℤ) → L → ℤ
  D : L → I → J → ℝ
  v : L → J → ℝ
  bound : ∀ a, (∀ i, |a i| ≤ (b : ℤ)) → ∀ l, |addr a l| ≤ (c : ℤ)
  correct : ∀ a, (∀ i, |a i| ≤ (b : ℤ)) → ∀ (i : I) (j e : J),
    (∑ l, (addr a l : ℝ) * D l i j * v l e) = if j = e then (a i : ℝ) else 0

variable {I J L I' J' L' : Type} [DecidableEq J] [DecidableEq J']
  [Fintype L] [Fintype L'] {b c d : ℕ}

def nest (s : Stage I J L b c) (t : Stage I' J' L' c d) :
    Stage (I × I') (J × J') (L × L') b d where
  addr a p := t.addr (fun r => s.addr (fun i => a (i,r)) p.1) p.2
  D p i j := s.D p.1 i.1 j.1 * t.D p.2 i.2 j.2
  v p e := s.v p.1 e.1 * t.v p.2 e.2
  bound a ha p := t.bound _ (fun r => s.bound _ (fun i => ha (i,r)) p.1) p.2
  correct := by
    intro a ha i j e
    let w (l : L) (r : I') := s.addr (fun x => a (x,r)) l
    have hw (l r) : |w l r| ≤ (c : ℤ) := s.bound _ (fun x => ha (x,r)) l
    rw [Fintype.sum_prod_type]
    calc
      _ = ∑ l, (∑ k, (t.addr (w l) k : ℝ) * t.D k i.2 j.2 * t.v k e.2) *
            s.D l i.1 j.1 * s.v l e.1 := by
        apply sum_congr rfl
        intro l _
        rw [sum_mul, sum_mul]
        apply sum_congr rfl
        intro k _
        dsimp [w]
        ring
      _ = _ := by
        simp_rw [t.correct _ (hw _) i.2 j.2 e.2]
        by_cases h : j.2 = e.2
        · simp only [h, if_true, w]
          rw [s.correct _ (fun x => ha (x,i.2))]
          simp [Prod.ext_iff, h]
        · simp [h, Prod.ext_iff]

#print axioms nest


/- Adapt the signed code and padded placement of slq-construct/Tables.lean
   (3c37c6027079c26f98b873eb820c34210e9ec46d) to independent row and column
   types, arbitrary nonlinear addresses and a single final bundle. -/
def code (c : ℕ) (x : ℤ) : Fin (2*c+1) :=
  ⟨min (x+c).toNat (2*c), by omega⟩

def decode {c : ℕ} (v : Fin (2*c+1)) : ℤ := (v.val : ℤ) - c

theorem decode_code {x : ℤ} (h : |x| ≤ (c : ℤ)) : decode (code c x) = x := by
  rw [abs_le] at h
  simp only [decode, code]
  omega

/-- One paid reading at each l. The evaluation point is independent of e and W. -/
def ListScheme (u slots storage : ℕ) : Prop :=
  ∃ (T B : Type) (_ : Fintype T) (_ : Fintype B),
    Fintype.card T = slots ∧ Fintype.card (T × B) = storage ∧
    ∃ (D : T × B → Fin u → Fin u → ℝ)
      (pick : (Fin u → Fin (u^4)) → T → B) (coeff : T → Fin u → ℝ),
      ∀ (a : Fin u → Fin (u^4)) (W : Fin u → Fin u → ℝ) (e : Fin u),
        (∑ l : T, coeff l e * ∑ i, ∑ j, D (l, pick a l) i j * W i j) =
        ∑ i, ((a i).val : ℝ) * W i e

theorem bundle [Fintype I] [Fintype J] {u P Q g : ℕ}
    (hu : 0 < u) (ha : u^4 ≤ b+1)
    (hp : u ≤ P * (Fintype.card I*g)) (hq : u ≤ Q * Fintype.card J)
    (s : Stage I J L b c) :
    ListScheme u (P*Q*Fintype.card L) (P*Q*Fintype.card L*(2*c+1)^g) := by
  classical
  letI : Nonempty (Fin u) := ⟨⟨0, hu⟩⟩
  obtain ⟨row⟩ : Nonempty (Fin u ↪ Fin P × I × Fin g) :=
    Function.Embedding.nonempty_of_card_le (by simpa using hp)
  obtain ⟨col⟩ : Nonempty (Fin u ↪ Fin Q × J) :=
    Function.Embedding.nonempty_of_card_le (by simpa using hq)
  let X (a : Fin u → Fin (u^4)) (p : Fin P) (r : Fin g) (i : I) : ℤ :=
    (a (Function.invFun row (p,i,r))).val
  have bx (a p r i) : |X a p r i| ≤ (b : ℤ) := by
    have h := (a (Function.invFun row (p,i,r))).isLt
    simp only [X, Int.abs_natCast, Int.ofNat_le]
    omega
  let D (d : (Fin P × Fin Q × L) × (Fin g → Fin (2*c+1))) (i j : Fin u) : ℝ :=
    if (row i).1 = d.1.1 then
      if (col j).1 = d.1.2.1 then
        (decode (d.2 (row i).2.2) : ℝ) * s.D d.1.2.2 (row i).2.1 (col j).2
      else 0
    else 0
  let pick (a : Fin u → Fin (u^4)) (l : Fin P × Fin Q × L) (r : Fin g) :=
    code c (s.addr (X a l.1 r) l.2.2)
  let coeff (l : Fin P × Fin Q × L) (e : Fin u) :=
    if l.2.1 = (col e).1 then s.v l.2.2 (col e).2 else 0
  refine ⟨Fin P × Fin Q × L, Fin g → Fin (2*c+1), inferInstance, inferInstance,
    by simp [mul_assoc], by simp [Fintype.card_fun, mul_assoc], D, pick, coeff, ?_⟩
  have basis (a : Fin u → Fin (u^4)) (e i j : Fin u) :
      (∑ l, coeff l e * D (l, pick a l) i j) =
        if j = e then ((a i).val : ℝ) else 0 := by
    rw [Fintype.sum_prod_type, sum_eq_single (row i).1]
    · rw [Fintype.sum_prod_type, sum_eq_single (col j).1]
      · by_cases hj : (col j).1 = (col e).1
        · calc
            _ = ∑ l, (s.addr (X a (row i).1 (row i).2.2) l : ℝ) *
                s.D l (row i).2.1 (col j).2 * s.v l (col e).2 := by
              apply sum_congr rfl
              intro l _
              simp only [D, pick, coeff, if_true, decode_code (s.bound _ (bx _ _ _) _), hj]
              ring
            _ = _ := by
              rw [s.correct _ (bx _ _ _)]
              have hj' : (col j).2 = (col e).2 ↔ j = e := by
                rw [← col.injective.eq_iff, Prod.ext_iff]
                simp [hj]
              simp [hj', X, Function.leftInverse_invFun row.injective i]
        · have jne : j ≠ e := fun he => hj (by rw [he])
          simp [coeff, hj, jne]
      · intro q _ hn
        simp [D, Ne.symm hn]
      · simp
    · intro p _ hn
      simp [D, Ne.symm hn]
    · simp
  intro a W e
  simp_rw [mul_sum]
  rw [sum_comm]
  apply sum_congr rfl
  intro i _
  rw [sum_comm]
  simp_rw [← mul_assoc, ← sum_mul, basis]
  simp

#print axioms bundle

end
end SignedAddress
