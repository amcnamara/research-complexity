import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

import Mathlib.Data.Matrix.Notation
import Mathlib.Tactic.FinCases

namespace Six
open Finset
noncomputable section

abbrev Pattern (k : ℕ) := Fin k → Bool

/-- The two readings at position j pick opposite sides. The equality
    prices every squared difference, regardless of the two queries. -/
theorem encode (k : ℕ) :
    ∃ (z : Pattern k → ℝ) (u v : Pattern k → Fin k → ℝ),
      (∀ s, 1 ≤ z s ∧ z s ≤ 2^(k+1)-1) ∧
      (∀ s j, 0 ≤ u s j ∧ 0 ≤ v s j ∧
        (s j = true → 1 ≤ u s j) ∧ (s j = false → 1 ≤ v s j)) ∧
      ∀ s t, (z s - z t)^2 = ∑ j, (4*u s j*v t j + 4*v s j*u t j) := by
  induction k with
  | zero =>
    refine ⟨fun _ => 1, fun _ _ => 0, fun _ _ => 0, ?_, ?_, ?_⟩
    · norm_num
    · intro _ j
      exact Fin.elim0 j
    · simp
  | succ k ih =>
    obtain ⟨z, u, v, bounds, pos, eq⟩ := ih
    let tail (s : Pattern (k+1)) : Pattern k := s ∘ Fin.succ
    let a (s : Pattern (k+1)) := if s 0 then z (tail s) else 0
    let b (s : Pattern (k+1)) := if s 0 then 0 else z (tail s)
    let push (c : ℝ) (x : Fin k → ℝ) : Fin (k+1) → ℝ :=
      Fin.cons (α := fun _ => ℝ) c x
    refine ⟨fun s => 2^(k+1)+a s-b s, fun s => push (a s) (u (tail s)),
      fun s => push (b s) (v (tail s)), ?_, ?_, ?_⟩
    · intro s
      have h := bounds (tail s)
      rw [pow_succ _ (k+1)]
      cases e : s 0 <;> simp [a,b,e] <;> constructor <;> linarith
    · intro s j
      refine Fin.cases ?_ (fun i => ?_) j
      · have h := bounds (tail s)
        cases e : s 0 <;> simp [push, a, b, e] <;> constructor <;> linarith
      · simpa [push, tail] using pos (tail s) i
    · intro s t
      rw [Fin.sum_univ_succ]
      simp only [push, Fin.cons_succ, Fin.cons_zero, ← eq]
      cases e : s 0 <;> cases g : t 0 <;> simp [a,b,e,g] <;> ring

variable {k : ℕ}

def hit (i j : Fin k) : ℝ := if i = j then 1 else 0

theorem sum_hit (i : Fin k) (f : Fin k → ℝ) : (∑ j, hit i j * f j) = f i := by
  simp [hit, ite_mul]

def Pays (d : Fin k → Fin k → ℝ) : Prop :=
  ∀ i j, (if i = j then (0 : ℝ) else 1) ≤ d i j

theorem cost {d : Fin k → Fin k → ℝ} (hd : Pays d)
    (i j : Fin k) {p x y : ℝ}
    (hx : 0 ≤ x ∧ x ≤ p) (hy : 0 ≤ y ∧ y ≤ p) (same : i = j → x = y) :
    0 ≤ p^2*d i j - (x-y)^2 := by
  have pay := hd i j
  split at pay
  · rename_i h
    rw [same h, sub_self, zero_pow (by decide : 2 ≠ 0), sub_zero]
    exact mul_nonneg (sq_nonneg _) pay
  · have prod := mul_nonneg (show 0 ≤ p-(x-y) by linarith)
      (show 0 ≤ p+(x-y) by linarith)
    nlinarith [mul_le_mul_of_nonneg_left pay (sq_nonneg p)]

theorem endCost {d : Fin k → Fin k → ℝ} (hd : Pays d)
    (i j : Fin k) (p z h t : ℝ)
    (hz : 0 ≤ z ∧ z ≤ p) (ht : 0 ≤ t ∧ t ≤ p) (same : i = j → z = h) :
    0 ≤ p^2*d i j - (z-t)^2 + (h-t)^2 := by
  by_cases e : i = j
  · have pay := hd i j
    rw [if_pos e] at pay
    rw [same e, sub_add_cancel]
    exact mul_nonneg (sq_nonneg _) pay
  · exact add_nonneg (cost hd i j hz ht (fun a => (e a).elim)) (sq_nonneg _)

theorem selectCost {d : Fin k → Fin k → ℝ} (hd : Pays d)
    (i j : Fin k) (p v : ℝ) (hp : 2 ≤ p)
    (hv : 0 ≤ v) (same : i = j → 1 ≤ v) :
    0 ≤ 4*v + p^2*d i j - 4 := by
  have pay := hd i j
  split at pay
  · rename_i h
    linarith [same h, mul_nonneg (sq_nonneg p) pay]
  · nlinarith [mul_le_mul_of_nonneg_left pay (sq_nonneg p)]

/-- The tested coordinate carries its full distance within its existing product. -/
theorem tested {I : Type} [Fintype I] [DecidableEq I] (c : I)
    (u v U V T : I → ℝ) (z w p : ℝ)
    (pair : (z-w)^2 = ∑ i, (4*u i*V i + 4*v i*U i)) :
    (∑ i, (4*(u i - (if c = i then 1 else 0))*V i +
      4*v i*U i + (if c = i then 1 else 0)*(4*V i+p^2*T i-4))) =
       (z-w)^2 + p^2*T c - 4 := by
  have eq (i : I) : 4*(u i - (if c = i then 1 else 0))*V i +
      4*v i*U i + (if c = i then 1 else 0)*(4*V i+p^2*T i-4) =
      (4*u i*V i + 4*v i*U i) + (if c = i then p^2*T i-4 else 0) := by
    split <;> ring
  simp only [eq, sum_add_distrib, sum_ite_eq, mem_univ, if_true] at *
  rw [← pair]
  ring

theorem interpolate (p z w h a b c : ℝ) (hp : 0 < p) :
    p^2*a-(h-w)^2 +
    (p^2*b-(z-0)^2+(h-0)^2)*(1-w/p) +
    (p^2*b-(z-p)^2+(h-p)^2)*(w/p) +
    ((z-w)^2+p^2*c-4) = p^2*(a+b+c-4/p^2) := by
  field_simp
  ring

/-- Six lists for arbitrary costs dominating disagreement. Each side
    uses only its own triple. The positive shift is 4 / (2^(k+1))^2. -/
theorem six {X Y : Type} (A B C : Fin k → Fin k → ℝ)
    (ha : Pays A) (hb : Pays B) (hc : Pays C)
    (F : Fin k → Fin k → Pattern k)
    (a b c : X → Fin k) (f g l : Y → Fin k)
    (yes : ∀ x, F (a x) (b x) (c x) = true)
    (no : ∀ y, F (f y) (g y) (l y) = false) :
    Fintype.card (Fin 6 × Fin k) = 6*k ∧
    ∃ (L : X → Fin 6 × Fin k → ℝ) (R : Y → Fin 6 × Fin k → ℝ),
      (∀ x i, 0 ≤ L x i) ∧ (∀ y i, 0 ≤ R y i) ∧
      ∀ x y, (∑ i, L x i * R y i) =
        A (a x) (f y) + B (b x) (g y) + C (c x) (l y) - 4/((2:ℝ)^(k+1))^2 := by
  let p : ℝ := 2^(k+1)
  have big : 2 ≤ p := by
    unfold p
    rw [pow_succ]
    linarith [one_le_pow₀ (show (1:ℝ) ≤ 2 by norm_num) (n := k)]
  have hp : 0 < p := by linarith
  obtain ⟨Z,U,V,bound,signs,pair⟩ := encode k
  have box (s) : 0 ≤ Z s ∧ Z s ≤ p := by
    change 0 ≤ Z s ∧ Z s ≤ 2^(k+1)
    constructor <;> linarith [bound s]
  let s (x : X) := F (a x) (b x)
  let t (y : Y) := F (f y) (g y)
  let z (x : X) := Z (s x)
  let w (y : Y) := Z (t y)
  let endpt (e : ℝ) (x : X) (j : Fin k) :=
    p^2*B (b x) j - (z x-e)^2 + (Z (F (a x) j)-e)^2
  let first (y : Y) (j : Fin k) :=
    p^2*A j (f y) - (Z (F j (g y))-w y)^2
  let L (x : X) (i : Fin 6 × Fin k) : ℝ :=
    ![hit (a x) i.2, endpt 0 x i.2, endpt p x i.2,
      4*(U (s x) i.2-hit (c x) i.2), 4*V (s x) i.2, hit (c x) i.2] i.1
  let R (y : Y) (i : Fin 6 × Fin k) : ℝ :=
    ![first y i.2, hit (g y) i.2*(1-w y/p), hit (g y) i.2*(w y/p),
      V (t y) i.2, U (t y) i.2, 4*V (t y) i.2+p^2*C i.2 (l y)-4] i.1
  have ih (i j : Fin k) : 0 ≤ hit i j := by unfold hit; split <;> norm_num
  have ep (x : X) (j : Fin k) (e : ℝ) (e' : 0 ≤ e ∧ e ≤ p) : 0 ≤ endpt e x j :=
    endCost hb (b x) j p (z x) (Z (F (a x) j)) e (box (s x)) e'
      (fun h => by rw [← h])
  have ls (x : X) (j : Fin k) : hit (c x) j ≤ U (s x) j := by
    unfold hit
    split
    · rename_i eq
      exact (signs (s x) j).2.2.1 (by rw [← eq]; exact yes x)
    · exact (signs _ _).1
  have lp (x i) : 0 ≤ L x i := by
    obtain ⟨j,i⟩ := i
    fin_cases j <;> simp only [L, Matrix.cons_val_zero, Matrix.cons_val_succ]
    · exact ih _ _
    · exact ep x i 0 ⟨le_rfl,hp.le⟩
    · exact ep x i p ⟨hp.le,le_rfl⟩
    · exact mul_nonneg (by norm_num) (sub_nonneg.mpr (ls x i))
    · exact mul_nonneg (by norm_num) (signs _ _).2.1
    · exact ih _ _
  have rp (y i) : 0 ≤ R y i := by
    obtain ⟨j,i⟩ := i
    fin_cases j <;> simp only [R, Matrix.cons_val_zero, Matrix.cons_val_succ]
    · exact cost ha i (f y) (box _) (box (t y)) (fun h => by rw [h])
    · exact mul_nonneg (ih _ _) (sub_nonneg.mpr ((div_le_one hp).mpr (box (t y)).2))
    · exact mul_nonneg (ih _ _) (div_nonneg (box (t y)).1 hp.le)
    · exact (signs _ _).2.1
    · exact (signs _ _).1
    · exact selectCost hc i (l y) p (V (t y) i) big (signs _ _).2.1
        (fun h => (signs _ _).2.2.2 (by rw [h]; exact no y))
  refine ⟨by simp, fun x i => L x i / p^2, R,
    fun x i => div_nonneg (lp _ _) (sq_nonneg p), rp, ?_⟩
  intro x y
  simp only [div_mul_eq_mul_div, ← sum_div]
  apply (div_eq_iff (pow_ne_zero 2 hp.ne')).mpr
  rw [mul_comm _ (p^2)]
  rw [Fintype.sum_prod_type]
  simp only [Fin.sum_univ_succ, Fin.sum_univ_zero, add_zero,
    L, R, Matrix.cons_val_zero, Matrix.cons_val_succ]
  have epair (e h : ℝ) :
      (∑ j, endpt e x j * (hit (g y) j * h)) = endpt e x (g y) * h := by
    simp [hit, ite_mul, mul_ite]
  have tpair := tested (c x) (U (s x)) (V (s x)) (U (t y)) (V (t y))
    (fun i => C i (l y)) (z x) (w y) p (pair (s x) (t y))
  simp only [sum_add_distrib, add_assoc] at tpair
  rw [sum_hit, epair, epair]
  simp only [hit]
  rw [tpair, ← add_assoc, ← add_assoc]
  exact interpolate p (z x) (w y) (Z (F (a x) (g y))) (A (a x) (f y))
    (B (b x) (g y)) (C (c x) (l y)) hp

#print axioms encode
#print axioms six
end
end Six
