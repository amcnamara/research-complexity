import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Basic
import Mathlib.Data.Finset.Max
import Mathlib.Data.Real.Basic
import Mathlib.Logic.Equiv.Basic
import Mathlib.Tactic.Linarith

/-! A crossed-distance test for four directed edges, allowing repetitions.
The hypotheses hold for C i j = distance from start i to end j.
Only the quadrangle inequality is needed, not symmetry of C. -/

open Finset
namespace RegisterEnergy

private theorem product_bound {x y a b : ℝ}
    (hx : 0 < x) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (h : y ≤ a + x + b) (h₁ : x ≤ 4 * a) (h₂ : x ≤ 4 * b) :
    x * y ≤ 24 * a * b := by
  nlinarith only [mul_le_mul_of_nonneg_left h hx.le, mul_le_mul h₁ h₂ hx.le (by linarith),
    mul_le_mul_of_nonneg_right h₁ hb, mul_le_mul_of_nonneg_left h₂ ha]

section
variable {ι : Type*} (C : ι → ι → ℝ)

private def close (i j : ι) : Prop := 4 * C i j < min (C i i) (C j j)

variable (pos : ∀ i, 0 < C i i) (nn : ∀ i j, 0 ≤ C i j)
  (quad : ∀ i j k, C j j ≤ C i j + C i k + C j k)

include pos nn quad in
private theorem orient {i j : ι} (h : 24 * C i j * C j i < C i i * C j j) :
    close C i j ∨ close C j i := by
  by_contra! hs
  obtain ⟨h₁, h₂⟩ := hs
  unfold close at h₁ h₂
  rw [min_comm (C j j)] at h₂
  replace h₁ := le_of_not_gt h₁
  replace h₂ := le_of_not_gt h₂
  rcases le_total (C i i) (C j j) with hij | hji
  · rw [min_eq_left hij] at h₁ h₂
    exact not_le.mpr h (product_bound (pos i) (nn i j) (nn j i) (quad i j i) h₁ h₂)
  · rw [min_eq_right hji] at h₁ h₂
    linarith only [h, product_bound (pos j) (nn j i) (nn i j) (quad j i j) h₂ h₁]

include pos quad in
private theorem triangle {i j k : ι} (h : C i i ≤ C j j ∨ C k k ≤ C j j)
    (ij : close C i j) (ik : close C i k) (jk : close C j k) : False := by
  have a := (lt_min_iff.mp ij).2
  have b := (lt_min_iff.mp jk).1
  have c : 4 * C i k < C j j :=
    h.elim ((lt_min_iff.mp ik).1.trans_le) ((lt_min_iff.mp ik).2.trans_le)
  linarith only [quad i j k, pos j, a, b, c]

include pos nn quad in
/-- Among any four edges at least one pair has a large crossed product. -/
theorem four {a b c d : ι} (ab : C a a ≤ C b b) (ac : C a a ≤ C c c) (ad : C a a ≤ C d d) :
    let big := fun i j => C i i * C j j ≤ 24 * C i j * C j i
    big a b ∨ big a c ∨ big a d ∨ big b c ∨ big b d ∨ big c d := by
  dsimp only
  by_contra! bad
  obtain ⟨x, y, z, u, v, w⟩ := bad
  have impossible : ∀ {i j}, C a a ≤ C i i → C a a ≤ C j j →
      24 * C i j * C j i < C i i * C j j →
      (close C a i → close C a j → False) ∧ (close C i a → close C j a → False) := by
    intro i j ai aj h
    rcases orient C pos nn quad h with ij | ji
    · exact ⟨fun p q => triangle C pos quad (.inl ai) p q ij,
        fun p q => triangle C pos quad (.inr aj) ij p q⟩
    · exact ⟨fun p q => triangle C pos quad (.inl aj) q p ji,
        fun p q => triangle C pos quad (.inr ai) ji q p⟩
  obtain ⟨bc, cb⟩ := impossible ab ac u
  obtain ⟨bd, db⟩ := impossible ab ad v
  obtain ⟨cd, dc⟩ := impossible ac ad w
  rcases orient C pos nn quad x with p | p <;>
    rcases orient C pos nn quad y with q | q
  · exact bc p q
  · exact (orient C pos nn quad z).elim (bd p) (dc q)
  · exact (orient C pos nn quad z).elim (cd q) (db p)
  · exact cb p q

end

variable {ι : Type*} (C K : ι → ι → ℝ)
    (pos : ∀ i, 0 < C i i) (nn : ∀ i j, 0 ≤ C i j)
    (quad : ∀ i j k, C j j ≤ C i j + C i k + C j k)
    (hK : ∀ i j, 0 ≤ K i j) (symm : ∀ i j, K i j = K j i)
    (δ : ℝ) (detect : ∀ i j, C i i * C j j ≤ 24 * C i j * C j i → δ ≤ K i j)

include pos nn quad hK symm detect in
theorem fourSum (a b c d : ι) :
    δ ≤ K a b + K a c + K a d + K b c + K b d + K c d := by
  have h : ∀ (i j k l : ι), C i i ≤ C j j → C i i ≤ C k k → C i i ≤ C l l →
      δ ≤ K i j + K i k + K i l + K j k + K j l + K k l := by
    intro i j k l ij ik il
    rcases four C pos nn quad ij ik il with f | f | f | f | f | f <;>
      linarith only [detect _ _ f, hK i j, hK i k, hK i l, hK j k, hK j l, hK k l]
  rcases le_total (C a a) (C b b) with ab | ba
  · rcases le_total (C a a) (C c c) with ac | ca
    · rcases le_total (C a a) (C d d) with ad | da
      · exact h a b c d ab ac ad
      · linarith only [h d a b c da (da.trans ab) (da.trans ac), symm a d, symm b d, symm c d]
    · rcases le_total (C c c) (C d d) with cd | dc
      · linarith only [h c a b d ca (ca.trans ab) cd, symm a c, symm b c]
      · linarith only [h d a b c (dc.trans ca) (dc.trans (ca.trans ab)) dc,
          symm a d, symm b d, symm c d]
  · rcases le_total (C b b) (C c c) with bc | cb
    · rcases le_total (C b b) (C d d) with bd | db
      · linarith only [h b a c d ba bc bd, symm a b]
      · linarith only [h d a b c (db.trans ba) db (db.trans bc), symm a d, symm b d, symm c d]
    · rcases le_total (C c c) (C d d) with cd | dc
      · linarith only [h c a b d (cb.trans ba) cb cd, symm a c, symm b c]
      · linarith only [h d a b c (dc.trans (cb.trans ba)) (dc.trans cb) dc,
          symm a d, symm b d, symm c d]

variable [Fintype ι] (x : ι → ℝ)
private def avg (f : ι → ℝ) : ℝ := ∑ i, x i * f i

private theorem avg_add (f g : ι → ℝ) :
    avg x (fun i => f i + g i) = avg x f + avg x g := by
  simp only [avg, mul_add, sum_add_distrib]

private theorem avg_const (hx : ∑ i, x i = 1) (v : ℝ) :
    avg x (fun _ => v) = v := by
  simp only [avg, ← sum_mul, hx, one_mul]

include pos nn quad hK symm detect in
/-- Energy of any probability vector on a finite list with one common metric. -/
theorem energy (hx : ∑ i, x i = 1) (hx₀ : ∀ i, 0 ≤ x i) :
    δ ≤ 6 * (∑ i, x i * ∑ j, x j * K i j) := by
  have lower : ∀ {f : ι → ℝ}, (∀ i, δ ≤ f i) → δ ≤ avg x f := by
    intro f hf
    calc
      _ = avg x (fun _ => δ) := (avg_const x hx δ).symm
      _ ≤ avg x f := sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (hf i) (hx₀ i)
  have h := lower fun i => lower fun j => lower fun k => lower fun l =>
    fourSum C K pos nn quad hK symm δ detect i j k l
  simp only [avg_add, avg_const x hx] at h
  simp only [avg] at h
  linarith only [h]

#print axioms four
#print axioms energy
end RegisterEnergy
